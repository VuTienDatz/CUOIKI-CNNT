# Cách đọc minh chứng thử nghiệm

| Thư mục | Lần chạy và phạm vi |
|---|---|
| [01 Docker của báo cáo](<01_Docker_cua_bao_cao>) | 20261116T163608_953213Z. Hai container Linux. Bộ đầy đủ cho báo cáo. |
| [02 Docker của video minh họa](<02_Docker_cua_video_minh_hoa>) | 20261116T170342_097580Z. Dùng cho clip minh họa và ảnh. |
| [03 Chạy cục bộ](<03_Chay_cuc_bo>) | 20261116T163440_724371Z. Hai tiến trình trên một host. |
| [04 Ảnh video minh họa](<04_Anh_video_minh_hoa>) | Sáu ảnh từ lần 02, kèm mốc UTC và console gốc. |

| Muốn xem | Mở file |
|---|---|
| Kết quả có đầu vào, kỳ vọng, thực tế và mốc giờ | `test_results.csv` và `summary.json` |
| KT1 nguồn chạy và ghi nhận dữ liệu | `KT1_http.json`, `KT1_data.json`, `source_manifest.json` |
| KT2 đích phục vụ và dữ liệu khớp | `KT2_http.json`, `KT2_data.json`, `target_manifest.json`, `cutover_route.json` |
| Kiểm toàn vẹn gói 3 tệp | `transfer.zip` ở lần 01 và hai manifest nguồn, đích |
| KT3 đích trả 503, quay về nguồn và đọc lại | `probes.csv`, `rollback_timing.json`, `rollback_route.json`, `KT3_http.json`, `KT3_data.json` |
| Ca bổ sung và cấu hình | `events.jsonl`, `negative_manifest.json`, `environment.json`, `docker_version.json`, `container_inspect.json` |
| Chi tiết lần chạy và dấu thời gian ảnh | Log nguồn, đích, gateway trong từng lần. `capture_metadata.json` và `console_capture.txt` trong thư mục ảnh. |

Tên file do chương trình sinh được giữ đồng bộ với các đường dẫn trong log và bảng kiểm thử. Mốc ngày giờ gốc là UTC. Giờ Việt Nam bằng UTC cộng 7 giờ.

Video trực tiếp là run `20261118T173319_517108Z`, số đo quan sát 2,188 giây, cận trên 2,266 giây. Thời gian và ID đọc từ `summary.json` trên màn hình video. Báo cáo sử dụng hồ sơ 01 ở trên.
