#!/usr/bin/env python3
"""
動画→音声 変換ツール - ローカルサーバー
SharedArrayBuffer を有効にするために必要な HTTP ヘッダーを付与します。
"""

import http.server
import socketserver
import webbrowser
import threading
import os
import sys

PORT = 8765
DIR  = os.path.dirname(os.path.abspath(__file__))


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIR, **kwargs)

    def end_headers(self):
        # SharedArrayBuffer (ffmpeg.wasm) に必須のヘッダー
        self.send_header("Cross-Origin-Opener-Policy",   "same-origin")
        self.send_header("Cross-Origin-Embedder-Policy", "require-corp")
        super().end_headers()

    def log_message(self, fmt, *args):
        # ログを少し整形
        pass  # 静かに動作させる場合はコメントアウトを外す
        # print(f"  [{self.address_string()}] {fmt % args}")


def open_browser():
    url = f"http://localhost:{PORT}"
    print(f"  ブラウザを開いています: {url}")
    webbrowser.open(url)


def main():
    os.chdir(DIR)

    print("=" * 50)
    print("  🎵 動画→音声 変換ツール")
    print("=" * 50)
    print(f"  サーバー起動中... http://localhost:{PORT}")
    print("  停止するには Ctrl+C を押してください")
    print("-" * 50)

    threading.Timer(1.2, open_browser).start()

    try:
        with socketserver.TCPServer(("", PORT), Handler) as httpd:
            httpd.serve_forever()
    except OSError as e:
        if e.errno == 98:   # Address already in use (Linux)
            print(f"\n  ポート {PORT} はすでに使用中です。")
            print(f"  ブラウザで http://localhost:{PORT} を開いてください。")
        else:
            raise
    except KeyboardInterrupt:
        print("\n\n  サーバーを停止しました。")
        sys.exit(0)


if __name__ == "__main__":
    main()
