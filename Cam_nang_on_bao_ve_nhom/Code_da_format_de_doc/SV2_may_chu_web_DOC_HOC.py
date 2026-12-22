"""
[BẢN FORMAT ĐỂ HỌC - KHÔNG NỘP]
Bản gốc nộp bài: Đề 10 MPL Logistics/06_Ma_nguon_va_chay_lai/Dich_vu/may_chu_web.py

SV2 PHỤ TRÁCH: Phạm Minh Đức (B24DCCC071)
Nhiệm vụ: Máy chủ Web chỉ đọc (chạy cho cả Nguồn `source` cổng 18081 và Đích `target` cổng 18082).
Lưu ý: Dùng ThreadingHTTPServer (thư viện chuẩn Python, xử lý nhiều request song song)
       chỉ dùng mô phỏng học tập — triển khai thật thay bằng Nginx + HTTPS/TLS.
"""

import argparse
import json
import mimetypes
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--root", required=True)        # Thư mục chứa nội dung Web (content/)
    p.add_argument("--instance", required=True)    # Nhãn định danh: "source" hoặc "target"
    p.add_argument("--host", default="127.0.0.1")  # Local: 127.0.0.1 | Docker/VM: 0.0.0.0
    p.add_argument("--port", type=int, default=8080)
    a = p.parse_args()
    root = Path(a.root).resolve()

    class Handler(BaseHTTPRequestHandler):
        # Hàm dùng chung để trả phản hồi HTTP kèm 2 header cực quan trọng:
        # 1) Cache-Control: no-store -> Cấm trình duyệt cache trang cũ khi đổi backend!
        # 2) X-MPL-Instance          -> Cho biết máy nào ("source" hay "target") vừa trả hàng!
        def reply(self, code, body, kind="application/json; charset=utf-8"):
            self.send_response(code)
            self.send_header("Content-Type", kind)
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.send_header("X-MPL-Instance", a.instance)
            self.end_headers()
            self.wfile.write(body)

        def do_GET(self):
            path = urlsplit(self.path).path

            # BƯỚC 1 (Phục vụ KT3 — giả lập đích lỗi):
            # Kiểm tra file cờ `content.fault` nằm CẠNH thư mục `content/`.
            # Có file cờ -> trả HTTP 503 ngay, KHÔNG xóa dữ liệu Web!
            if (root.parent / (root.name + ".fault")).exists():
                return self.reply(503, b'{"error":"simulated target failure"}')

            # BƯỚC 2 (Phục vụ KT4 — chặn đích rỗng):
            # Dù container/tiến trình đã chạy, nhưng chưa có `index.html` -> vẫn báo 503!
            if not (root / "index.html").is_file():
                return self.reply(503, b'{"error":"content not deployed"}')

            # BƯỚC 3 (Endpoint kiểm tra sức khỏe cho Health Gate & probe):
            if path == "/health":
                return self.reply(
                    200,
                    json.dumps({"status": "ok", "instance": a.instance}).encode(),
                )

            # BƯỚC 4 (Whitelist cố định 4 URL -> chỉ đọc đúng 3 file công khai, chặn đọc file lạ):
            names = {
                "/": "index.html",
                "/index.html": "index.html",
                "/data/shipments.json": "data/shipments.json",
                "/files/readme.txt": "files/readme.txt",
            }
            if path not in names:
                return self.reply(404, b'{"error":"not found"}')

            f = root / names[path]
            if not f.is_file():
                return self.reply(404, b'{"error":"missing file"}')

            kind = mimetypes.guess_type(str(f))[0] or "application/octet-stream"
            return self.reply(200, f.read_bytes(), kind + "; charset=utf-8")

        # Chặn mọi thao tác ghi (POST) vì Web S1 chỉ đọc -> trả HTTP 405 Method Not Allowed
        def do_POST(self):
            self.reply(405, b'{"error":"read only"}')

        # Ghi log mỗi request kèm dấu giờ UTC để đối chiếu bằng chứng
        def log_message(self, fmt, *args):
            print(
                datetime.now(timezone.utc).isoformat(),
                a.instance,
                fmt % args,
                flush=True,
            )

    server = ThreadingHTTPServer((a.host, a.port), Handler)
    print(
        json.dumps(
            {
                "instance": a.instance,
                "root": str(root),
                "host": a.host,
                "port": a.port,
            }
        ),
        flush=True,
    )
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
