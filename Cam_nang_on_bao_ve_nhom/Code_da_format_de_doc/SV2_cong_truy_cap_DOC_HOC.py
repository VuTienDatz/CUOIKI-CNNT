"""
[BẢN FORMAT ĐỂ HỌC - KHÔNG NỘP]
Bản gốc nộp bài: Đề 10 MPL Logistics/06_Ma_nguon_va_chay_lai/Dich_vu/cong_truy_cap.py

SV2 PHỤ TRÁCH: Phạm Minh Đức (B24DCCC071)
Nhiệm vụ: Cổng truy cập ổn định (Gateway / Reverse Proxy) ở cổng 18080.
          Khách hàng luôn vào đúng 1 URL `http://127.0.0.1:18080`, còn phía sau
          Gateway đọc file `route.json` để chuyển tiếp sang `source` (18081) hoặc `target` (18082).
          (Mô phỏng Reverse Proxy / Nginx / điểm đổi endpoint — KHÔNG phải ALB chia tải nhiều máy!)
"""

import argparse
import json
import urllib.error
import urllib.request
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--route", required=True)       # Đường dẫn tới tờ giấy chỉ đường `route.json`
    p.add_argument("--host", default="127.0.0.1")
    p.add_argument("--port", type=int, default=18080)
    a = p.parse_args()
    route = Path(a.route)

    # Tắt proxy hệ thống để yêu cầu nội bộ tới 127.0.0.1 không bị proxy VPN/công ty chặn
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            try:
                # Đọc `route.json` MỚI NHẤT trên từng request -> đổi tuyến KHÔNG cần restart Gateway!
                backend = json.loads(route.read_text(encoding="utf-8"))["backend"].rstrip("/")

                # Chỉ cho phép đúng 5 đường dẫn cố định đi qua Gateway; đường dẫn lạ trả 404
                allowed = ["/", "/index.html", "/health", "/data/shipments.json", "/files/readme.txt"]
                if self.path.split("?")[0] not in allowed:
                    self.send_error(404)
                    return

                # Chuyển tiếp yêu cầu tới backend (timeout 1 giây).
                # Nếu backend sống nhưng trả lỗi HTTP (ví dụ 503 ở KT3/KT4) -> giữ nguyên mã 503 trả cho khách!
                try:
                    res = opener.open(backend + self.path, timeout=1)
                except urllib.error.HTTPError as e:
                    res = e

                with res:
                    body = res.read()
                    self.send_response(res.code)
                    self.send_header("Content-Type", res.headers.get("Content-Type", "application/json"))
                    self.send_header("X-MPL-Instance", res.headers.get("X-MPL-Instance", "unknown"))
                    self.send_header("Content-Length", str(len(body)))
                    self.send_header("Cache-Control", "no-store")
                    self.end_headers()
                    self.wfile.write(body)

            # Nếu không kết nối được backend (chết hẳn / sai cổng / lỗi đọc route.json) -> trả HTTP 502 Bad Gateway
            except Exception as e:
                body = json.dumps({"error": "backend unavailable", "detail": type(e).__name__}).encode()
                self.send_response(502)
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)

        # Chặn mọi thao tác ghi (POST) -> trả HTTP 405
        def do_POST(self):
            self.send_error(405, "read only")

        def log_message(self, fmt, *args):
            print(datetime.now(timezone.utc).isoformat(), "gateway", fmt % args, flush=True)

    s = ThreadingHTTPServer((a.host, a.port), Handler)
    try:
        s.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        s.server_close()


if __name__ == "__main__":
    main()
