#!/usr/bin/env python3
# Локальный сервер для просмотра сайта РТМ-Клиники.
# Запрещает кэширование — браузер всегда показывает файл с диска.
# Запуск:  python3 serve.py
import http.server, socketserver, os

PORT = 8811
os.chdir(os.path.dirname(os.path.abspath(__file__)))


class NoCacheHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-store, no-cache, must-revalidate, max-age=0")
        self.send_header("Pragma", "no-cache")
        self.send_header("Expires", "0")
        super().end_headers()

    def log_message(self, *args):
        pass


socketserver.TCPServer.allow_reuse_address = True
with socketserver.TCPServer(("", PORT), NoCacheHandler) as httpd:
    print(f"Сайт: http://localhost:{PORT}/rtm_homepage_v8.html")
    print("Кэширование отключено. Остановить — Ctrl+C")
    httpd.serve_forever()
