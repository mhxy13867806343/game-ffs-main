#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

if [[ -x "$HOME/.pyenv/shims/python3" ]] && $HOME/.pyenv/shims/python3 -c "from PyQt5.QtWidgets import QApplication" >/dev/null 2>&1; then
    PY="$HOME/.pyenv/shims/python3"
elif python3 -c "from PyQt5.QtWidgets import QApplication" >/dev/null 2>&1; then
    PY="python3"
else
    echo "错误：未找到已安装 PyQt5 的 python3，请先安装 PyQt5。" >&2
    exit 1
fi

exec "$PY" "$SCRIPT_DIR/main.py" "$@"
