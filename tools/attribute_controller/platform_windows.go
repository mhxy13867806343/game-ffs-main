package main

import (
	"fmt"
	"os"
	"path/filepath"
	"syscall"
	"unsafe"
)

func defaultDir() string {
	if root := os.Getenv("APPDATA"); root != "" {
		return filepath.Join(root, "Godot", "app_userdata", "godot-2d-turn-based")
	}
	return ""
}

func lock(dir string) (*os.File, error) {
	name := filepath.Join(dir, "controller.lock")
	path, err := syscall.UTF16PtrFromString(name)
	if err != nil {
		return nil, err
	}
	h, err := syscall.CreateFile(path, syscall.GENERIC_WRITE, 0, nil, syscall.OPEN_ALWAYS, syscall.FILE_ATTRIBUTE_NORMAL, 0)
	if err != nil {
		return nil, fmt.Errorf("请检查写权限或已打开的控制器窗口。%w", err)
	}
	return os.NewFile(uintptr(h), name), nil
}

func openBrowser(url string) error {
	p, err := syscall.UTF16PtrFromString(url)
	if err != nil {
		return err
	}
	r, _, _ := syscall.NewLazyDLL("shell32.dll").NewProc("ShellExecuteW").Call(0, 0, uintptr(unsafe.Pointer(p)), 0, 0, 1)
	if r <= 32 {
		return fmt.Errorf("无法打开默认浏览器，错误码 %d", r)
	}
	return nil
}

func alert(message string) {
	msg, _ := syscall.UTF16PtrFromString(message)
	title, _ := syscall.UTF16PtrFromString("旅团 · 属性控制器")
	syscall.NewLazyDLL("user32.dll").NewProc("MessageBoxW").Call(0, uintptr(unsafe.Pointer(msg)), uintptr(unsafe.Pointer(title)), 16)
}
