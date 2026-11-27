# Cách xem video đề 10

| Video | Nội dung |
|---|---|
| [Demo trực tiếp KT1–KT3](<01 - Demo trực tiếp KT1-KT3.mp4>) | 6 phút 56 giây. Dựng hai container, xem nguồn, đổi truy cập, so dữ liệu và quay về nguồn. Run 20261118T173319_517108Z. |
| [Video minh họa](<02 - Minh họa tham khảo/Video minh họa 6 phút.mp4>) | 6 phút. Có sơ đồ, chi phí giả định và ảnh demo có chú thích. Run 20261116T170342_097580Z. |

| Mốc gần đúng | Video demo trực tiếp |
|---|---|
| 00:20–00:55 | KT1, HTTP nguồn và 200 vận đơn giả |
| 01:30–02:20 | Hai container và health của nguồn |
| 02:40–03:55 | Hai manifest, KT2 và cấu hình đổi đích |
| 04:05–04:35 | Truy cập lại cùng gateway, thấy target và dữ liệu |
| 04:40–05:15 | Đích trả 503 trong log, route quay lại nguồn và số đo 2,188 giây |
| 05:45–06:55 | So hash KT1/KT3, mở bảng PASS và chuỗi 503 target → 200 source |
