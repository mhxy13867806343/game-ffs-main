package main

import (
	"crypto/rand"
	_ "embed"
	"encoding/hex"
	"encoding/json"
	"errors"
	"fmt"
	"os"
	"path/filepath"
	"strings"
	"unicode/utf8"
)

//go:embed catalog.json
var catalogBytes []byte

type Target struct {
	ID     string   `json:"id"`
	Unique bool     `json:"unique"`
	Rest   bool     `json:"rest"`
	Fields []string `json:"fields"`
}

func (t Target) supports(key string) bool {
	for _, field := range t.Fields {
		if field == key {
			return true
		}
	}
	return false
}

type Catalog struct {
	Schema struct {
		Version int                 `json:"version"`
		Fields  map[string][]string `json:"fields"`
		Limits  map[string][]any    `json:"limits"`
		Monster map[string][]any    `json:"monster_limits"`
	} `json:"schema"`
	Groups map[string][]Target `json:"groups"`
	byID   map[string]map[string]Target
}
type Rule struct {
	Kind   string         `json:"kind"`
	Multi  bool           `json:"multi"`
	All    bool           `json:"all"`
	IDs    []string       `json:"ids"`
	Values map[string]int `json:"values"`
}
type Tab struct {
	Name  string `json:"name"`
	Rules []Rule `json:"rules"`
}
type Mapping map[string]map[string]map[string]int
type Book struct {
	Version  int     `json:"version"`
	Revision string  `json:"revision"`
	Selected int     `json:"selected"`
	Tabs     []Tab   `json:"tabs"`
	Mapping  Mapping `json:"mapping"`
}

// 栖息地有数千个独立身份。单选或多选按编号查找，避免每个字段都遍历完整名册。
func (c *Catalog) index() error {
	c.byID = make(map[string]map[string]Target)
	for kind, group := range c.Groups {
		items := make(map[string]Target, len(group))
		for _, entry := range group {
			if _, exists := items[entry.ID]; exists || entry.ID == "" || entry.ID == "*" {
				return fmt.Errorf("无效或重复的目录编号 %s / %s", kind, entry.ID)
			}
			items[entry.ID] = entry
		}
		c.byID[kind] = items
	}
	return nil
}

// 同一目标的不同字段合并；重叠字段以靠后的规则为准。每次仅从选中的标签重建。
func (c *Catalog) expand(tab Tab) (Mapping, error) {
	out := Mapping{}
	if strings.TrimSpace(tab.Name) == "" || utf8.RuneCountInString(tab.Name) > 40 || len(tab.Rules) > 128 {
		return nil, errors.New("标签名称须为 1–40 个字符，每个标签最多 128 组")
	}
	for i, r := range tab.Rules {
		targets, ok := c.Groups[r.Kind]
		if !ok || r.Values == nil || (r.All && len(r.IDs) != 0) || (!r.All && len(r.IDs) == 0) {
			return nil, fmt.Errorf("第 %d 组需要有效的对象和属性", i+1)
		}
		if !r.All {
			seen := map[string]bool{}
			targets = make([]Target, 0, len(r.IDs))
			for _, id := range r.IDs {
				if seen[id] {
					return nil, errors.New("目标重复")
				}
				seen[id] = true
				entry, exists := c.byID[r.Kind][id]
				if !exists || len(entry.Fields) == 0 {
					return nil, errors.New("目标不存在或只读")
				}
				targets = append(targets, entry)
			}
		} else if r.Kind == "monster" {
			// 全选只写一组公共值。后来的全选覆盖同名例外，保留其他属性。
			targets = []Target{{ID: "*", Fields: c.Schema.Fields[r.Kind]}}
			for id, overrides := range out[r.Kind] {
				if id == "*" {
					continue
				}
				for key := range r.Values {
					delete(overrides, key)
				}
				if len(overrides) == 0 {
					delete(out[r.Kind], id)
				}
			}
		}
		if len(r.Values) > 0 && out[r.Kind] == nil {
			out[r.Kind] = map[string]map[string]int{}
		}
		matched := 0
		for _, t := range targets {
			if len(t.Fields) == 0 {
				continue
			}
			matched++
			if len(r.Values) == 0 {
				continue
			}
			dest := out[r.Kind][t.ID]
			if dest == nil {
				dest = map[string]int{}
				out[r.Kind][t.ID] = dest
			}
			for k, v := range r.Values {
				if k == "count" && t.Unique && v > 1 {
					return nil, fmt.Errorf("%s 限量 1 件", t.ID)
				}
				valid := t.supports(k)
				// 旧版全装备价格规则仍覆盖所有商品。开局套装没有交易入口。
				if !valid && r.All && r.Kind == "gear" && (k == "price" || k == "sell_price") {
					continue
				}
				bounds := c.Schema.Limits[k]
				if r.Kind == "monster" && c.Schema.Monster[k] != nil {
					bounds = c.Schema.Monster[k]
				}
				// 旧标签仍保存休息道具的旧值。混选时只把同一字段发给真正读取它的药品。
				inactive := r.Kind == "item" && t.Rest && (k == "heal_all" || k == "revive")
				if (!valid && !inactive) || len(bounds) != 3 {
					return nil, fmt.Errorf("第 %d 组中 %s 不支持 %s", i+1, t.ID, k)
				}
				if float64(v) < bounds[1].(float64) || float64(v) > bounds[2].(float64) {
					return nil, fmt.Errorf("%s 的范围为 %v – %v", bounds[0], bounds[1], bounds[2])
				}
				if !inactive {
					dest[k] = v
				}
			}
			if len(dest) == 0 {
				delete(out[r.Kind], t.ID)
			}
		}
		if matched == 0 {
			return nil, errors.New("目标不存在或只读")
		}
		if len(out[r.Kind]) == 0 {
			delete(out, r.Kind)
		}
	}
	for id, m := range out["hero"] {
		for _, k := range []string{"hp", "mp"} {
			if max, ok := m["max_"+k]; ok && m[k] > max {
				return nil, fmt.Errorf("%s 的 %s 超过所设上限", id, k)
			}
		}
	}
	return out, nil
}

func (c *Catalog) compile(b *Book) error {
	if b.Version != c.Schema.Version || len(b.Tabs) == 0 || len(b.Tabs) > 9 || b.Selected < 0 || b.Selected >= len(b.Tabs) {
		return errors.New("配置版本或当前标签无效，最多 9 个标签")
	}
	for i, t := range b.Tabs {
		mapping, err := c.expand(t)
		if err != nil {
			return fmt.Errorf("标签 %d · %w", i+1, err)
		}
		if i == b.Selected {
			b.Mapping = mapping
		}
	}
	return nil
}

func nonce() string {
	var b [16]byte
	if _, err := rand.Read(b[:]); err != nil {
		panic(err)
	}
	return hex.EncodeToString(b[:])
}

// 临时文件与目标在同一目录。写入失败不会截断旧配置。
func replace(path string, data []byte) error {
	f, err := os.CreateTemp(filepath.Dir(path), ".writing-*")
	if err != nil {
		return err
	}
	defer os.Remove(f.Name())
	_, err = f.Write(data)
	if err == nil {
		err = f.Sync()
	}
	closeErr := f.Close()
	if err != nil {
		return err
	}
	if closeErr != nil {
		return closeErr
	}
	return os.Rename(f.Name(), path)
}

const maxBytes = 2 << 20

type Store struct {
	path    string
	catalog Catalog
	book    Book
	saved   []byte
}

func (s *Store) load() error {
	if err := json.Unmarshal(catalogBytes, &s.catalog); err != nil {
		return err
	}
	if err := s.catalog.index(); err != nil {
		return err
	}
	raw, err := os.ReadFile(s.path)
	var b Book
	if os.IsNotExist(err) {
		hero := s.catalog.Groups["hero"][0].ID
		b = Book{Version: 1, Tabs: []Tab{
			{"日常", []Rule{}},
			{"单人", []Rule{{Kind: "hero", IDs: []string{hero}, Values: map[string]int{}}}},
			{"全队", []Rule{{Kind: "hero", All: true, IDs: []string{}, Values: map[string]int{}}}},
			{"自选", []Rule{{Kind: "hero", Multi: true, IDs: []string{hero}, Values: map[string]int{}}}},
		}}
	}
	if err == nil {
		if len(raw) > maxBytes || json.Unmarshal(raw, &b) != nil {
			return errors.New("配置文件损坏，已保留原件。请检查 profiles.json 或其 .bak 备份")
		}
		s.saved = raw
	} else if !os.IsNotExist(err) {
		return err
	}
	return s.commit(b)
}

func (s *Store) commit(b Book) error {
	if err := s.catalog.compile(&b); err != nil {
		return err
	}
	b.Revision = nonce()
	raw, err := json.Marshal(b)
	if err != nil {
		return err
	}
	if len(raw) > maxBytes {
		return errors.New("配置超过 2 MiB，请减少规则")
	}
	if s.saved != nil {
		current, err := os.ReadFile(s.path)
		if err != nil || string(current) != string(s.saved) {
			return errors.New("磁盘配置已被外部修改，拒绝覆盖，请重启控制器")
		}
		if err = replace(s.path+".bak", s.saved); err != nil {
			return err
		}
	}
	if err = replace(s.path, raw); err != nil {
		return err
	}
	s.saved = raw
	s.book = b
	return nil
}
