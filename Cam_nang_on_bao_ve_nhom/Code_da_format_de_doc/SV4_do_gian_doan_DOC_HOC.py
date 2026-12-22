"""
[BẢN FORMAT ĐỂ HỌC - KHÔNG NỘP]
Bản gốc nộp bài: Đề 10 MPL Logistics/06_Ma_nguon_va_chay_lai/Cong_cu/do_gian_doan.py

SV4 PHỤ TRÁCH: Trần Thị Lan Anh (B24DCCC028)
Nhiệm vụ: Công cụ thăm dò `/health` liên tục dành riêng cho nhánh 2 VM THỦ CÔNG
          (chạy 60 giây, lưu chuỗi HTTP vào probes_vm.csv và tính thời gian gián đoạn bằng monotonic).
Lưu ý: Nhánh 2 VM hiện ở trạng thái CHƯA CHẠY (`vm_tested: false`), nhưng hiểu file này
       giúp giải thích rõ cơ chế probe & 2 cận gián đoạn (observed vs upper_bound)!
"""

import argparse
import csv
import json
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--url", required=True)               # Ví dụ: http://127.0.0.1:18080/health
    p.add_argument("--seconds", type=float, default=60)  # Tổng thời gian theo dõi (mặc định 60s)
    p.add_argument("--interval", type=float, default=0.1) # Nhịp probe mỗi 0,1 giây
    p.add_argument("--out", default="probes_vm.csv")
    a = p.parse_args()

    op = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    rows = []
    end = time.monotonic() + a.seconds

    # 3 mốc đo chính (A = lastgood, B = bad, C = recovered)
    bad = None        # Mốc B: lần đầu phát hiện lỗi (status != 200)
    recovered = None  # Mốc C: lần đầu thấy HTTP 200 trở lại SAU khi đã lỗi
    lastgood = None   # Mốc A: lần HTTP 200 cuối cùng TRƯỚC khi lỗi

    while time.monotonic() < end:
        instance = ""
        try:
            with op.open(a.url, timeout=1) as r:
                status = r.code
                instance = r.headers.get("X-MPL-Instance", "")
        except urllib.error.HTTPError as e:
            status = e.code
        except Exception:
            status = 0

        mono = time.monotonic()  # Đồng hồ bấm giờ tiến đều để trừ thời lượng
        stamp = datetime.now(timezone.utc).isoformat(timespec="milliseconds")  # Mốc UTC ghi log

        row = {
            "timestamp_utc": stamp,
            "monotonic_seconds": mono,
            "status": status,
            "instance": instance,
        }
        rows.append(row)

        if status != 200 and bad is None:
            bad = row
        if bad is None and status == 200:
            lastgood = row
        if bad and recovered is None and status == 200:
            recovered = row

        print(stamp, status, instance, flush=True)
        time.sleep(a.interval)

    out = Path(a.out)
    with out.open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)

    summary = {
        "url": a.url,
        "samples": len(rows),
        "first_failure": bad,
        "first_recovery": recovered,
        "observed_outage_seconds": (
            recovered["monotonic_seconds"] - bad["monotonic_seconds"]
            if bad and recovered
            else None
        ),
        "upper_bound_seconds": (
            recovered["monotonic_seconds"] - lastgood["monotonic_seconds"]
            if recovered and lastgood
            else None
        ),
        "status": "RECOVERY_OBSERVED" if recovered else "NOT_VERIFIED",
        # Cảnh báo trung thực: mới đo /health 200, PHẢI chạy so_sanh_du_lieu_http.py riêng để kiểm dữ liệu!
        "scope": "HTTP health recovery only; verify actual data separately",
    }
    out.with_suffix(".summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
