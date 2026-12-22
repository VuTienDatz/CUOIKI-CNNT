# Hồ sơ đề 10 MPL Logistics

Lớp **RIPT1304-20261-01**. Nhóm gồm bốn sinh viên, thực hiện từ 05–25/11/2026. Ngày nộp báo cáo 28/11/2026. Bài trình bày phương án chuyển Web chỉ đọc lên IaaS, giữ dữ liệu nghiệp vụ và chia sẻ tập tin ở trụ sở. Hai container Linux chung host mô phỏng hai môi trường thử nghiệm.

## Báo cáo và tài liệu kỹ thuật

| Tài liệu | Nội dung |
|---|---|
| [Báo cáo nhóm](<01 - Báo cáo nhóm đề 10.docx>) | 16 trang tổng, 14 trang nội dung. Hiện trạng, lựa chọn IaaS, kiến trúc, chi phí, triển khai, kiểm thử và kết luận. |
| [Đối chiếu yêu cầu của đề](<08 - Tài liệu tham chiếu/Đối chiếu yêu cầu đề 10.md>) | Vị trí từng nội dung bắt buộc và từng ca nghiệm thu. |
| [Sơ đồ, tài nguyên, quyền và chi phí](<03 - Thiết kế và dự toán>) | As-Is, To-Be và luồng di chuyển. Tổng chi phí giả định gồm sao lưu, truyền ra và vận hành. |
| [Hướng dẫn chạy demo](<06_Ma_nguon_va_chay_lai/Hướng dẫn dựng và chạy demo.docx>) | Python 3.10 trở lên. Có cách chạy cục bộ, Docker và nhánh thực hành hai VM. |

## Video và minh chứng gốc

- [Video trực tiếp 6 phút 56 giây](<04 - Video demo/01 - Demo trực tiếp KT1-KT3.mp4>). Khoảng **00:29** bắt đầu KT1, **01:30** hiện hai container, **02:40–04:10** đối chiếu và chuyển sang đích, **04:40–05:15** phát hiện 503 và quay lui, **06:25–06:56** xem kết quả và chuỗi HTTP. Clip ghi run `20261118T173319_517108Z` với gián đoạn quan sát **2,188 giây**. Số đo của clip đọc được trên màn hình. Bộ nộp lưu hồ sơ gốc của lần chạy báo cáo ở liên kết bên dưới.
- [Hồ sơ gốc KT1–KT3 dùng trong báo cáo](<05_Minh_chung_kiem_thu/01_Docker_cua_bao_cao>). Run `20261116T163608_953213Z` có **2,093 giây** gián đoạn quan sát và cận trên **2,125 giây**. Mở [bảng kết quả](<05_Minh_chung_kiem_thu/01_Docker_cua_bao_cao/test_results.csv>), [tóm tắt lần chạy](<05_Minh_chung_kiem_thu/01_Docker_cua_bao_cao/summary.json>), [chuỗi 503 → 200](<05_Minh_chung_kiem_thu/01_Docker_cua_bao_cao/probes.csv>) và [archive di chuyển](<05_Minh_chung_kiem_thu/01_Docker_cua_bao_cao/transfer.zip>). Nguồn, đích và nguồn sau quay lui trả cùng dữ liệu với 200 vận đơn, 3 tệp nội dung, tổng 27.882 byte.
- [Bản minh họa 6 phút](<04 - Video demo/02 - Minh họa tham khảo/Video minh họa 6 phút.mp4>) kèm sơ đồ và bảng chi phí. Ảnh, log và số đo **2,140 giây** của bản này thuộc [lần quay minh họa 16/11](<05_Minh_chung_kiem_thu/02_Docker_cua_video_minh_hoa>).
- [Hướng dẫn đọc các file minh chứng](<05_Minh_chung_kiem_thu/Cách đọc minh chứng.md>). Mọi số gián đoạn là kết quả lab có khoảng giữ lỗi chủ động khoảng 2 giây. Nhánh hai VM nằm trong hướng dẫn và đang ở trạng thái chưa chạy.

## Đóng góp và bảo vệ

| Thành viên | MSSV | Phần kỹ thuật và thao tác bảo vệ | Minh chứng mở cùng |
|---|---|---|---|
| SV1 [Đặng Thái An](<02 - Báo cáo cá nhân/SV1 - Đặng Thái An.docx>) | B24DCCC002 | Khảo sát, chọn IaaS và chốt phạm vi. Mở sơ đồ hiện trạng, chỉ đường xuất dữ liệu đã lọc và giải thích khi nào phải đánh giá lại lựa chọn. | Sơ đồ hiện trạng, kiến trúc và bảng tài nguyên. |
| SV2 [Phạm Minh Đức](<02 - Báo cáo cá nhân/SV2 - Phạm Minh Đức.docx>) | B24DCCC071 | Dựng môi trường đích, gateway và kiểm tra trước chuyển hướng. Chỉ hai container, cổng 18081/18082 và chạy kiểm tra đích rỗng, sau đó kiểm cùng một URL. | container_inspect.json, events.jsonl, cutover_route.json. |
| SV3 [Vũ Tiến Đạt](<02 - Báo cáo cá nhân/SV3 - Vũ Tiến Đạt.docx>) | B24DCCC062 | Tạo 200 vận đơn giả, đóng gói và so dữ liệu. Mở archive, chạy so hai manifest và minh họa việc phát hiện một hash thay đổi trên bản sao. | transfer.zip, hai manifest, kết quả KT1 và KT2. |
| SV4 [Trần Thị Lan Anh](<02 - Báo cáo cá nhân/SV4 - Trần Thị Lan Anh.docx>) | B24DCCC028 | Tính chi phí, nghiệm thu và quay lui. Chỉ các phí ngoài compute, quan sát 503 rồi đọc nguồn, kiểm lại dữ liệu và giải thích khoảng đo gián đoạn. | Bảng chi phí, probes.csv, rollback_timing.json và KT3_http.json. |

[Phiếu đóng góp của bốn thành viên](<07 - Phiếu đóng góp/Phiếu đóng góp 4 thành viên.docx>) ghi phần việc, file tạo hoặc sửa, ca kiểm thử, lỗi hoặc vướng mắc và xác nhận sinh viên. Báo cáo cá nhân dẫn kết quả chung. Mỗi sinh viên xác nhận phần trực tiếp thực hiện và hỗ trợ đã nhận theo trải nghiệm thực tế.

Từ thư mục gốc, kiểm tra toàn vẹn bằng `python 06_Ma_nguon_va_chay_lai/Cong_cu/kiem_tra_ho_so.py`.
