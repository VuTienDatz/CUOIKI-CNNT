# Đối chiếu yêu cầu đề 10

Căn cứ phiếu giao đề 10 và mục hồ sơ chung trong [phiếu giao đề](<Phiếu giao đề của giảng viên.docx>). Báo cáo nhóm gồm 16 trang, trong đó có 14 trang chính.

| Yêu cầu | Vị trí đối chiếu |
|---|---|
| Hiện trạng và phụ thuộc ba dịch vụ. Quyết định chuyển và giữ | Báo cáo nhóm mục 1.2–1.3. Sơ đồ hiện trạng và kiến trúc mục tiêu. |
| Kiến trúc trước/sau. So sánh IaaS, PaaS và SaaS theo bốn tiêu chí | Mục 2.1–2.3. Ba sơ đồ, bảng tài nguyên, IP và quyền. |
| Chi phí có đơn vị, giả định và đủ lưu trữ, truyền, sao lưu, vận hành | Mục 3.1 và bảng chi phí. Giá giả định ngày 16/11/2026. |
| Triển khai chuyển dịch vụ giữa hai môi trường | Mục 4.1–4.3 và 5.1. Hai container Linux. Máy khách giữ một URL gateway. |
| KT1, nguồn khỏe và dữ liệu mẫu | `KT1_http.json`, `KT1_data.json`, `source_manifest.json`. |
| KT2, truy cập đích và dữ liệu khớp | `KT2_http.json`, `KT2_data.json`, `target_manifest.json`, `cutover_route.json`. |
| KT3, gây lỗi, quay về nguồn và đo gián đoạn | `probes.csv`, `rollback_timing.json`, `rollback_route.json`, `KT3_http.json`, `KT3_data.json`. |
| Bảng kiểm và dữ liệu gốc có thời gian | `test_results.csv`, `events.jsonl` và `summary.json` trong hồ sơ Docker của báo cáo. |
| README, mã nguồn, cấu hình, cách dựng và chạy kiểm thử | Hướng dẫn chạy trong thư mục 06. |
| Video demo 5–7 phút | Clip chính dài 6 phút 56 giây. |
| Sản phẩm kỹ thuật và phiếu đóng góp theo từng người | Báo cáo SV1–SV4, bảng phân công, mục minh chứng và phiếu xác nhận. |
| Dữ liệu giả, nguồn và cách dùng AI | Mục 1.1, 6.2 và 7.2. |

KT4 và KT5 là ca bổ sung. Báo cáo dẫn kết quả từ Docker. Bản hai VM có hướng dẫn và biểu mẫu dành cho lần thực hiện riêng.
