//go:build !windows

package main

import (
	"errors"
	"fmt"
	"os"
	"path/filepath"
	"syscall"
)

// 非 Windows 仅供显式指定隔离目录的开发测试。
func defaultDir() string         { return "" }
func openBrowser(_ string) error { return errors.New("开发测试请传入 -no-browser") }
func alert(message string)       { fmt.Fprintln(os.Stderr, message) }
func lock(dir string) (*os.File, error) {
	f, err := os.OpenFile(filepath.Join(dir, "controller.lock"), os.O_CREATE|os.O_WRONLY, 0600)
	if err != nil {
		return nil, err
	}
	if err = syscall.Flock(int(f.Fd()), syscall.LOCK_EX|syscall.LOCK_NB); err != nil {
		f.Close()
		return nil, err
	}
	return f, nil
}
