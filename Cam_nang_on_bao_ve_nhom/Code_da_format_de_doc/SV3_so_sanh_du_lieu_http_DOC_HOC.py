"""
[BẢN FORMAT ĐỂ HỌC - KHÔNG NỘP]
Bản gốc nộp bài nằm tại: Đề 10 MPL Logistics/06_Ma_nguon_va_chay_lai/Cong_cu/so_sanh_du_lieu_http.py

SV3 PHỤ TRÁCH: Vũ Tiến Đạt (B24DCCC062)
Nhiệm vụ: Đối chiếu dữ liệu phản hồi HTTP qua Gateway (KT1 vs KT2 và KT1 vs KT3)
          theo đúng 3 điều kiện bắt buộc (3 dòng assert).
"""

import argparse
import hashlib
import json
from pathlib import Path

p = argparse.ArgumentParser()
p.add_argument("--left", required=True)
p.add_argument("--right", required=True)
a = p.parse_args()

# Đọc toàn bộ byte gốc của 2 file phản hồi HTTP (ví dụ KT1_data.json và KT2_data.json)
x = Path(a.left).read_bytes()
y = Path(a.right).read_bytes()

# Giải mã JSON thành danh sách các bản ghi vận đơn
lx = json.loads(x)
ly = json.loads(y)

# KIỂM TRA TẦNG 1: Cả 2 bên phải có đúng 200 bản ghi vận đơn
assert len(lx) == len(ly) == 200, "Expected 200 shipments"

# KIỂM TRA TẦNG 2: Đưa tất cả trường 'id' vào tập hợp (set) -> phải đủ 200 mã DUY NHẤT (không trùng ID!)
assert len({r["id"] for r in lx}) == len({r["id"] for r in ly}) == 200, "IDs must be unique"

# KIỂM TRA TẦNG 3: So sánh từng byte thô (lệch dù 1 khoảng trắng hay ký tự UTF-8 là FAIL ngay!)
assert x == y, "FAIL: response bytes differ"

# In kết quả PASS kèm mã băm SHA-256 của dữ liệu HTTP (59ca45c66d9e1b4e...)
print(
    "PASS: 200 unique IDs; exact bytes and SHA256 match",
    hashlib.sha256(x).hexdigest(),
)
