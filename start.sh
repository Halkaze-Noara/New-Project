#!/bin/bash
# 動画→音声 変換ツール - 起動スクリプト (macOS / Linux)

echo "================================================"
echo "  動画→音声 変換ツール を起動しています..."
echo "================================================"

DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$DIR"

# Python を探す
if command -v python3 &>/dev/null; then
    python3 server.py
elif command -v python &>/dev/null; then
    python server.py
else
    echo ""
    echo "[エラー] Python が見つかりません。"
    echo "以下のいずれかをインストールしてください:"
    echo "  macOS: brew install python3"
    echo "  Ubuntu/Debian: sudo apt install python3"
    echo ""
    echo "または Node.js がある場合は: node start_node.js"
    exit 1
fi
