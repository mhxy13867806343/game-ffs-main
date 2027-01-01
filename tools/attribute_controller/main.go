package main

import (
	"embed"
	"encoding/json"
	"errors"
	"flag"
	"fmt"
	"io"
	"io/fs"
	"net"
	"net/http"
	"os"
	"path/filepath"
	"sync"
	"time"
)

//go:embed web/*
var web embed.FS

type server struct {
	mu               sync.Mutex
	host, token, dir string
	store            Store
	clients          int
	idle             time.Time
	stop             chan struct{}
	once             sync.Once
}

func (s *server) handler() http.Handler {
	sub, _ := fs.Sub(web, "web")
	ui := http.FileServer(http.FS(sub))
	return http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		w.Header().Set("Cache-Control", "no-store")
		w.Header().Set("X-Content-Type-Options", "nosniff")
		w.Header().Set("Content-Security-Policy", "default-src 'self'; object-src 'none'; frame-ancestors 'none'; base-uri 'none'; form-action 'none'")
		if r.Host != s.host || (r.Header.Get("Origin") != "" && r.Header.Get("Origin") != "http://"+s.host) {
			http.Error(w, "仅限本机控制器", 403)
			return
		}
		switch r.URL.Path {
		case "/", "/app.js", "/style.css":
			ui.ServeHTTP(w, r)
			return
		}
		if r.Header.Get("X-Controller") != s.token {
			http.Error(w, "窗口已失效，请重新打开", 403)
			return
		}
		w.Header().Set("Content-Type", "application/json; charset=utf-8")
		switch r.URL.Path {
		case "/connect":
			// 保持与页面的本机连接，浏览器切到后台也不会因定时器节流而掉线。
			s.mu.Lock()
			s.clients++
			s.mu.Unlock()
			defer func() {
				s.mu.Lock()
				defer s.mu.Unlock()
				s.clients--
				s.idle = time.Now()
			}()
			w.Header().Set("Content-Type", "text/plain")
			fmt.Fprintln(w, "online")
			w.(http.Flusher).Flush()
			select {
			case <-r.Context().Done():
			case <-s.stop:
			}
		case "/catalog":
			w.Write(catalogBytes)
		case "/status":
			data, err := os.ReadFile(filepath.Join(s.dir, "status.json"))
			if err != nil || !json.Valid(data) {
				data = []byte("{}")
			}
			w.Write(data)
		case "/book":
			s.mu.Lock()
			defer s.mu.Unlock()
			if r.Method == "POST" {
				var next Book
				dec := json.NewDecoder(http.MaxBytesReader(w, r.Body, maxBytes))
				dec.DisallowUnknownFields()
				if dec.Decode(&next) != nil || dec.Decode(new(any)) != io.EOF {
					http.Error(w, "请检查标签内容，属性仅接受整数", 400)
					return
				}
				if next.Revision != s.store.book.Revision {
					http.Error(w, "另一窗口已更新配置，请刷新页面", 409)
					return
				}
				if err := s.store.commit(next); err != nil {
					http.Error(w, err.Error(), 400)
					return
				}
			} else if r.Method != "GET" {
				http.Error(w, "method", 405)
				return
			}
			json.NewEncoder(w).Encode(s.store.book)
		case "/quit":
			if r.Method != "POST" {
				http.Error(w, "method", 405)
				return
			}
			fmt.Fprint(w, "{}")
			s.once.Do(func() { close(s.stop) })
		default:
			http.NotFound(w, r)
		}
	})
}

func (s *server) run(noBrowser bool) error {
	if err := os.MkdirAll(s.dir, 0700); err != nil {
		return err
	}
	guard, err := lock(s.dir)
	if err != nil {
		return err
	}
	defer guard.Close()
	ln, err := net.Listen("tcp4", "127.0.0.1:0")
	if err != nil {
		return err
	}
	defer ln.Close()
	s.host = ln.Addr().String()
	s.token = nonce()
	s.stop = make(chan struct{})
	s.store.path = filepath.Join(s.dir, "profiles.json")
	if err = s.store.load(); err != nil {
		return err
	}
	s.idle = time.Now()
	srv := http.Server{Handler: s.handler(), ReadHeaderTimeout: 5 * time.Second, ReadTimeout: 10 * time.Second, MaxHeaderBytes: 16384}
	done := make(chan error, 1)
	go func() { done <- srv.Serve(ln) }()
	link := "http://" + s.host + "/#" + s.token
	if noBrowser {
		fmt.Println(link)
	} else if err = openBrowser(link); err != nil {
		return err
	}
	lease := filepath.Join(s.dir, "online")
	defer os.Remove(lease)
	tick := time.NewTicker(time.Second)
	defer tick.Stop()
	started := false
	for {
		select {
		case <-s.stop:
			time.Sleep(150 * time.Millisecond)
			return nil
		case err = <-done:
			return err
		case now := <-tick.C:
			s.mu.Lock()
			connected, idle := s.clients > 0, now.Sub(s.idle)
			s.mu.Unlock()
			if !connected && (idle > 45*time.Second || (started && idle > 5*time.Second)) {
				return nil
			}
			if !started && !connected {
				continue
			}
			if !started {
				err = replace(lease, []byte("1"))
			} else {
				err = os.Chtimes(lease, now, now)
			}
			if err != nil {
				return err
			}
			started = true
		}
	}
}

func start() error {
	root := flag.String("data", defaultDir(), "游戏的 user:// 目录")
	quiet := flag.Bool("no-browser", false, "开发测试时只输出本机地址")
	flag.Parse()
	if *root == "" || !filepath.IsAbs(*root) {
		return errors.New("请用 -data 指定游戏用户目录的绝对路径")
	}
	s := server{dir: filepath.Join(*root, "attribute_controller")}
	return s.run(*quiet)
}
func main() {
	if err := start(); err != nil {
		alert(err.Error())
		os.Exit(1)
	}
}
