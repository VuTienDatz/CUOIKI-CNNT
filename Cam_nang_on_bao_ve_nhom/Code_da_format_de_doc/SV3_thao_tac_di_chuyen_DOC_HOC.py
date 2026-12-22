"""
[BẢN FORMAT ĐỂ HỌC - KHÔNG NỘP]
Bản gốc nộp bài nằm tại: Đề 10 MPL Logistics/06_Ma_nguon_va_chay_lai/Cong_cu/thao_tac_di_chuyen.py
(Giữ nguyên bản gốc để kiem_tra_ho_so.py luôn PASS 112/112)

SV3 PHỤ TRÁCH: Vũ Tiến Đạt (B24DCCC062)
Nhiệm vụ: Tạo dữ liệu mẫu (seed), lập biên bản SHA-256 (manifest), đóng gói (pack),
          giải nén an toàn (unpack), đối chiếu (compare), đổi tuyến có Health Gate (route),
          và bật/tắt cờ lỗi giả lập (fault).
"""

import argparse
import hashlib
import json
import os
import zipfile
from pathlib import Path
from urllib.request import ProxyHandler, build_opener


# ==============================================================================
# HÀM 1: write_json — Ghi file JSON NGUYÊN TỬ (Atomic Write)
# Tại sao phải tạo file .tmp rồi mới os.replace?
# -> Vì Gateway đọc route.json liên tục; ghi trực tiếp có thể làm Gateway đọc
#    trúng file ghi dở gây lỗi HTTP 502. Đổi tên nguyên tử đảm bảo chỉ thấy
#    bản cũ trọn vẹn hoặc bản mới trọn vẹn!
# ==============================================================================
def write_json(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(
        json.dumps(value, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    os.replace(tmp, path)


# ==============================================================================
# HÀM 2: seed — Sinh 200 vận đơn giả & 3 file Web TẤT ĐỊNH (Deterministic)
# Kết quả cố định: 3 file, tổng đúng 27.882 byte:
#   - data/shipments.json : 27.005 byte (SHA-256: 59ca45c6...)
#   - files/readme.txt    :     75 byte (SHA-256: 851e08b4...)
#   - index.html          :    802 byte (SHA-256: 71cf55f4...)
# ==============================================================================
def seed(root):
    root = Path(root)

    # CHỐT AN TOÀN 1: Cấm ghi đè thư mục đã tồn tại để tránh xóa nhầm dữ liệu
    if root.exists():
        raise FileExistsError("Use a fresh root; existing content is never deleted")

    (root / "data").mkdir(parents=True)
    (root / "files").mkdir()

    # Tạo 200 vận đơn MPL-0001 -> MPL-0200, luân phiên 3 kho HN/HP/BN và 3 trạng thái.
    # CỐ TÌNH gán cứng published_at để chạy ở máy nào/ngày nào cũng ra đúng 1 mã SHA-256!
    rows = [
        {
            "id": f"MPL-{i:04d}",
            "warehouse": ["HN", "HP", "BN"][(i - 1) % 3],
            "status": ["RECEIVED", "IN_TRANSIT", "DELIVERED"][(i - 1) % 3],
            "published_at": "2026-11-16T00:00:00+00:00",
        }
        for i in range(1, 201)
    ]
    write_json(root / "data/shipments.json", rows)

    (root / "files/readme.txt").write_text(
        "MPL public demo dataset\n200 fictional shipments\nNo customer information\n",
        encoding="utf-8",
    )

    # Trang chủ HTML: có đoạn JavaScript gọi /health để hiện "Dịch vụ: source | ok" hoặc "target | ok"
    (root / "index.html").write_text(
        """<!doctype html><html lang="vi"><meta charset="utf-8">
<title>MPL Logistics Demo</title><style>body{font:18px Arial;max-width:880px;margin:50px auto;background:#f5f7fa;color:#152b42}main{background:white;padding:30px;border-radius:12px}a{color:#075ca8}pre{white-space:pre-wrap}</style>
<main><h1>MPL Logistics</h1><p>Cổng dữ liệu công khai thử nghiệm</p>
<p>Dữ liệu giả định gồm 200 vận đơn không có thông tin khách hàng.</p>
<p><a href="/data/shipments.json">Mở 200 vận đơn mẫu</a> · <a href="/files/readme.txt">Tải tập tin mẫu</a></p>
<pre id="status">Đang kiểm tra dịch vụ</pre></main>
<script>fetch('/health').then(r=>r.json()).then(v=>document.getElementById('status').textContent='Dịch vụ: '+v.instance+' | '+v.status)</script></html>""",
        encoding="utf-8",
    )


# ==============================================================================
# HÀM 3: manifest — Lập biên bản niêm phong (đường dẫn, số byte, SHA-256)
# ==============================================================================
def manifest(root):
    root = Path(root)
    if not root.is_dir():
        raise FileNotFoundError(root)

    # Dùng sorted() để thứ tự file luôn cố định;
    # Dùng .as_posix() để chuẩn hóa dấu '\' (Windows) thành '/' (Linux) cho khớp giữa 2 HĐH!
    files = [
        {
            "path": p.relative_to(root).as_posix(),
            "bytes": p.stat().st_size,
            "sha256": hashlib.sha256(p.read_bytes()).hexdigest(),
        }
        for p in sorted(root.rglob("*"))
        if p.is_file()
    ]
    return {
        "files": files,
        "file_count": len(files),
        "total_bytes": sum(x["bytes"] for x in files),
    }


# ==============================================================================
# HÀM 4: pack — Đóng gói 3 file Web + nhét kèm _manifest.json vào transfer.zip
# Lưu ý: route.json nằm ngoài thư mục content/ nên KHÔNG bị gói lẫn vào zip!
# ==============================================================================
def pack(root, archive):
    archive = Path(archive)
    if archive.exists():
        raise FileExistsError(archive)  # Cấm ghi đè file zip cũ

    m = manifest(root)
    # Mở zip với mode 'x' (exclusive create: chỉ tạo mới, cấm đè)
    with zipfile.ZipFile(archive, "x", zipfile.ZIP_DEFLATED) as z:
        for f in m["files"]:
            z.write(Path(root) / f["path"], f["path"])
        # Nhét kèm biên bản kiểm kê vào trong gói zip
        z.writestr("_manifest.json", json.dumps(m, ensure_ascii=False))
    return m


# ==============================================================================
# HÀM 5: unpack — Giải nén an toàn với 4 LỚP BẢO VỆ (Hàm ăn điểm nhất của SV3!)
# ==============================================================================
def unpack(archive, target):
    target = Path(target)

    # LỚP 1: Cấm giải nén đè lên thư mục đích đã tồn tại
    if target.exists():
        raise FileExistsError("Use a fresh target root")

    with zipfile.ZipFile(archive) as z:
        expected = json.loads(z.read("_manifest.json"))
        for name in z.namelist():
            # LỚP 2: Không bung file nội bộ _manifest.json ra thư mục Web công khai
            if name == "_manifest.json":
                continue

            # LỚP 3: Chống tấn công Zip Slip (Path Traversal) — chặn đường dẫn kiểu ../../he_thong
            dest = (target / name).resolve()
            if not dest.is_relative_to(target.resolve()):
                raise ValueError("Unsafe archive path")

            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(z.read(name))

    # LỚP 4: Tự tính lại manifest sau giải nén và so khớp; lệch dù 1 byte -> chặn cutover!
    actual = manifest(target)
    if actual != expected:
        raise ValueError("Transfer manifest mismatch; do not cut over")
    return actual


# ==============================================================================
# HÀM 6: route — Đổi tuyến Gateway có Health Gate (kiểm tra /health trước!)
# (Lưu ý: trang 11 báo cáo nhóm còn ghi tên cũ lab.route -> chính là hàm này!)
# ==============================================================================
def route(path, backend):
    # ProxyHandler({}) tắt proxy hệ thống để không chặn nhầm localhost 127.0.0.1
    opener = build_opener(ProxyHandler({}))
    with opener.open(backend.rstrip("/") + "/health", timeout=2) as r:
        if r.code != 200 or json.load(r)["status"] != "ok":
            raise ValueError("Backend unhealthy")
    write_json(path, {"backend": backend.rstrip("/")})


# ==============================================================================
# CLI (main): 7 lệnh con — seed, manifest, pack, unpack, compare, route, fault
# ==============================================================================
def main():
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("seed")
    s.add_argument("--root", required=True)

    s = sub.add_parser("manifest")
    s.add_argument("--root", required=True)
    s.add_argument("--out", required=True)

    s = sub.add_parser("pack")
    s.add_argument("--root", required=True)
    s.add_argument("--archive", required=True)

    s = sub.add_parser("unpack")
    s.add_argument("--archive", required=True)
    s.add_argument("--target", required=True)

    s = sub.add_parser("compare")
    s.add_argument("--left", required=True)
    s.add_argument("--right", required=True)

    s = sub.add_parser("route")
    s.add_argument("--file", required=True)
    s.add_argument("--backend", required=True)

    s = sub.add_parser("fault")
    s.add_argument("--root", required=True)
    s.add_argument("--state", choices=["on", "off"], required=True)

    a = p.parse_args()
    if a.cmd == "seed":
        seed(a.root)
    elif a.cmd == "manifest":
        write_json(a.out, manifest(a.root))
    elif a.cmd == "pack":
        print(json.dumps(pack(a.root, a.archive)))
    elif a.cmd == "unpack":
        print(json.dumps(unpack(a.archive, a.target)))
    elif a.cmd == "compare":
        left = json.loads(Path(a.left).read_text(encoding="utf-8"))
        right = json.loads(Path(a.right).read_text(encoding="utf-8"))
        # So sánh 2 dict JSON: kiểm đồng thời mọi đường dẫn, kích thước và SHA-256
        if left != right:
            raise SystemExit("FAIL manifest mismatch")
        print("PASS exact paths, sizes, and SHA-256 match")
    elif a.cmd == "route":
        route(a.file, a.backend)
    elif a.cmd == "fault":
        # Tạo/xóa file cờ content.fault nằm CẠNH thư mục content/ (không làm đổi manifest!)
        root = Path(a.root)
        flag = root.parent / (root.name + ".fault")
        if a.state == "on":
            flag.write_text("simulated failure", encoding="utf-8")
        else:
            flag.unlink(missing_ok=True)


if __name__ == "__main__":
    main()
