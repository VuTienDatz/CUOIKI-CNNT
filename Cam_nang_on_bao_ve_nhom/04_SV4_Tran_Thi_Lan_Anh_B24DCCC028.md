# 04 — Cẩm Nang Bảo Vệ Riêng Cho SV4: Trần Thị Lan Anh (`B24DCCC028`)

> **Vai trò:** **SV4 (Sinh viên 4) — Lập dự toán chi phí, tổ chức kiểm thử nghiệm thu, gây lỗi đích & thực hiện quay lui (*rollback*) có đo thời gian gián đoạn (KT3)**  
> **Báo cáo cá nhân:** [SV4 - Trần Thị Lan Anh.docx](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/02%20-%20Báo%20cáo%20cá%20nhân/SV4%20-%20Trần%20Thị%20Lan%20Anh.docx)  
> **Đọc kèm tài liệu chung cả nhóm:** [00_Huong_dan_chung_va_Bo_de_thuc_chien.md](./00_Huong_dan_chung_va_Bo_de_thuc_chien.md) *(có bảng giải nghĩa toàn bộ chữ viết tắt và 7 câu thầy vừa hỏi nhóm cùng đề!)*

---

## 1. Bản Đồ Công Việc & Minh Chứng Của SV4 (Thuộc Trong 1 Phút)

| Mã | Nội dung chính | Sản phẩm / Minh chứng phải mở được trong 3 giây |
|---|---|---|
| **CV01** | Lập bảng dự toán chi phí giả định đủ các khoản (Compute, đĩa, backup, truyền ra, IPv4, DNS, log, vận hành, giữ lại, dự phòng 10%, chuyển đổi 1 lần). | **MC01:** [Bảng chi phí giả định.csv](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/03%20-%20Thiết%20kế%20và%20dự%20toán/Bảng%20chi%20phí%20giả%20định.csv) + Mục 3.1 báo cáo nhóm. |
| **CV02** | Điều phối kịch bản kiểm thử nghiệm thu (**KT1–KT5**) đầy đủ đầu vào, thao tác, kỳ vọng, thực tế, kết luận và dấu thời gian UTC. | **MC02:** [chay_demo.py](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/06_Ma_nguon_va_chay_lai/chay_demo.py), [test_results.csv](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/05_Minh_chung_kiem_thu/01_Docker_cua_bao_cao/test_results.csv), [events.jsonl](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/05_Minh_chung_kiem_thu/01_Docker_cua_bao_cao/events.jsonl), [summary.json](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/05_Minh_chung_kiem_thu/01_Docker_cua_bao_cao/summary.json). |
| **CV03** | Tạo lỗi đích (**HTTP 503**), đo chuỗi gián đoạn, kiểm nguồn còn khỏe, quay lui (**Rollback**) và đối chiếu lại dữ liệu **KT3 == KT1**. | **MC03:** [do_gian_doan.py](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/06_Ma_nguon_va_chay_lai/Cong_cu/do_gian_doan.py), [probes.csv](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/05_Minh_chung_kiem_thu/01_Docker_cua_bao_cao/probes.csv), [rollback_timing.json](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/05_Minh_chung_kiem_thu/01_Docker_cua_bao_cao/rollback_timing.json), [rollback_route.json](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/05_Minh_chung_kiem_thu/01_Docker_cua_bao_cao/rollback_route.json), [KT3_http.json](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/05_Minh_chung_kiem_thu/01_Docker_cua_bao_cao/KT3_http.json), [KT3_data.json](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/05_Minh_chung_kiem_thu/01_Docker_cua_bao_cao/KT3_data.json). |

- **Liên kết với cả nhóm:** Dùng phạm vi của **SV1** để lập bảng chi phí cùng phạm vi; nhận đầu truy cập Gateway từ **SV2** và chuẩn gốc (*baseline*) đã kiểm từ **SV3** để tổ chức nghiệm thu **KT1–KT3**, gây lỗi 503, quay lui và chốt bảng kết quả cuối.
- **Mốc kiểm chứng gắn với SV4 trong run báo cáo (`20261116T163608_953213Z`):** **KT3** phát hiện lỗi đầu lúc **`16:36:11.697 UTC`**, xác nhận dữ liệu phục hồi từ `source` lúc **`16:36:13.797 UTC`** -> Gián đoạn quan sát **`2,093` giây**, cận trên **`2,125` giây** (có giữ lỗi chủ động `2` giây).

---

## 2. Thuộc Nằm Lòng Từng Con Số Trong Bảng Chi Phí (Trọng Tâm Thầy Hỏi Rất Kỹ!)

> **Câu thần chú phải nói đầu tiên khi nói về chi phí:** Toàn bộ đơn giá là **giả định học tập lập ngày `16/11/2026`**, tỷ giá quy ước **`1 USD = 25.000 VND`**, **trước thuế (chưa gồm VAT)**, tham khảo cấu trúc phí của AWS EC2/EBS nhưng **không phải báo giá chính thức của nhà cung cấp**.

### 2.1. Chi tiết từng dòng dự toán hằng tháng (1 VM Web IaaS chạy 24/7 = `730 giờ/tháng`)

| Hạng mục | Số lượng / tháng | Đơn giá giả định | Thành tiền | Ghi nhớ để trả lời thầy |
|---|---|---|---|---|
| **1. Compute (Thuê máy ảo VM)** | `730 VM-giờ` (`365 × 24 / 12`) | `0,05 USD/giờ` | **`36,50 USD`** | Chỉ chiếm ~56% tiền Cloud — nếu chỉ nhìn dòng này sẽ bỏ sót 6 dòng dưới! |
| **2. Đĩa khối (Block Storage / EBS)** | `80 GiB-tháng` | `0,10 USD/GiB` | **`8,00 USD`** | Kể cả khi dừng máy ảo vẫn bị tính tiền ổ đĩa! |
| **3. Backup độc lập (Sao lưu)** | `20 GiB-tháng` | `0,03 USD/GiB` | **`0,60 USD`** | Nén nội dung + cấu hình, giữ tách khỏi đĩa vận hành. |
| **4. Truyền ra Internet (Egress)** | `100 GB` | `0,10 USD/GB` | **`10,00 USD`** | Chiều đẩy lên Cloud thường miễn phí, **chiều khách tải ra mới tốn tiền** — rất dễ đội giá khi tải tăng! |
| **5. Public IPv4 (IP công khai)** | `730 IP-giờ` | `0,005 USD/giờ` | **`3,65 USD`** | Phí thực tế các hãng Cloud (như AWS từ 2024) tính riêng cho địa chỉ IPv4 công khai. |
| **6. DNS (Tên miền)** | `1 gói/tháng` | `1,00 USD` | **`1,00 USD`** | Dịch vụ phân giải tên miền công khai. |
| **7. Log & giám sát** | `1 gói/tháng` | `5,00 USD` | **`5,00 USD`** | Ghi nhật ký và cảnh báo sức khỏe dịch vụ. |
| **TỔNG DỊCH VỤ CLOUD** | | `× 25.000 VND/USD` | **`64,75 USD` = `1.618.750 VND`** | |
| **8. Nhân sự vận hành Web** | `4 giờ/tháng` | `100.000 VND/giờ` | **`400.000 VND`** | Vá OS, kiểm tra backup/log vì dùng IaaS phải tự quản OS. |
| **9. Vận hành hệ thống giữ lại (S2, S3)** | `1 gói/tháng` | `800.000 VND` | **`800.000 VND`** | S2 (MySQL) và S3 (SMB) vẫn ở trụ sở nên vẫn tốn tiền vận hành! |
| **CỘNG TRƯỚC DỰ PHÒNG** | | | **`2.818.750 VND`** | `1.618.750 + 400.000 + 800.000` |
| **10. Dự phòng rủi ro (10%)** | `10%` | | **`281.875 VND`** | Phòng biến động tỷ giá, lưu lượng truyền ra hoặc log. |
| **TỔNG ĐỊNH KỲ / THÁNG** | | | **`3.100.625 VND/tháng`** | |

### 2.2. Chi phí chuyển đổi 1 lần & So sánh tổng năm đầu với giữ nguyên nội bộ

- **Chi phí chuyển đổi một lần = `1.200.000 VND`**, gồm:
  - `8 giờ kỹ thuật × 100.000` = `800.000 VND` *(tách riêng, **không cộng trùng** vào 4 giờ vận hành định kỳ hằng tháng!)*
  - Chạy song song Nguồn cũ & Đích mới trong kỳ theo dõi = `300.000 VND`
  - Quỹ truyền dữ liệu một lần = `100.000 VND`
- **Tổng năm đầu (Cloud IaaS + giữ S2/S3):** `12 × 3.100.625 + 1.200.000` = **`38.407.500 VND`** (trước thuế).
- **Mốc giữ nguyên nội bộ giả định:** Web (`1.150.000`) + S2/S3 (`800.000`) = `1.950.000 VND/tháng` × 12 = **`23.400.000 VND/năm`**.
- **Chênh lệch:** Phương án Cloud **CAO HƠN `15.007.500 VND`** trong năm đầu theo giả định này!
  - **Kết luận thẳng thắn (rất được thầy đánh giá cao):** **Không kết luận chuyển lên Cloud để tiết kiệm chi phí!** Giá trị chính là tách Web công khai S1 ra khỏi rủi ro điện/mạng của phòng máy trụ sở, cô lập khỏi S2/S3 và xây dựng quy trình chuyển đổi/quay lui kiểm soát được.
  - **Các khoản CHƯA bao gồm:** Thuế VAT, gói hỗ trợ trả phí của hãng Cloud, kiến trúc sẵn sàng cao (HA / ALB / 2 AZ), giấy phép phần mềm thương mại và nâng cấp đường truyền WAN.

---

## 3. Hiểu Sâu Cơ Chế Quay Lui KT3 & Cách Đo Thời Gian Gián Đoạn

### 3.1. Luồng 5 bước của KT3 trong `chay_demo.py` (Dòng 116–146)
1. **Chụp mốc khỏe cuối trước lỗi:** Lưu `lastgood` (UTC) và `lastgood_mono = time.monotonic()`; xác nhận Gateway `/health` đang trả `HTTP 200`.
2. **Tiêm lỗi có chủ đích:** Tạo tệp cờ `content.fault` nằm **bên cạnh** thư mục `target/content/` (không xóa hay làm hỏng dữ liệu). `may_chu_web.py` thấy cờ này lập tức trả **HTTP 503** (`simulated target failure`).
3. **Phát hiện & giữ lỗi chủ động 2 giây:** Vòng lặp gọi `GET /health` qua Gateway mỗi **`0,1` giây** (`probe_interval_seconds = 0.1`), ghi từng mẫu vào `probes.csv`. Ngay khi thấy `status != 200`, ghi `firstbad` (`time.monotonic()`) và `firstbad_iso` (UTC), rồi **chủ động giữ trạng thái lỗi 2 giây** (`intentional_fault_hold_seconds = 2`) để mắt thường quan sát rõ chuỗi HTTP 503.
4. **Kiểm tra Nguồn & Quay lui (*Rollback*):** Gọi `route(routefile, source)` — hàm này **kiểm tra `source/health` phải trả `HTTP 200 / ok` trước**, sau đó mới thay tệp `route.json` nguyên tử về `18081` (`source`).
5. **Xác nhận dữ liệu & Chốt mốc khôi phục:** **Không kết luận phục hồi chỉ từ `/health` 200!** Chương trình gọi `snapshot('KT3')` đọc lại đủ **200 vận đơn** qua Gateway, kiểm `KT3_data == KT1_data` từng byte và `X-MPL-Instance == 'source'`, rồi mới chốt `restored = time.monotonic()` và ghi `rollback_timing.json`.

### 3.2. Phân biệt chuẩn 2 con số gián đoạn & 2 loại đồng hồ (Hay bị hỏi xoáy!)
- **Tại sao dùng CẢ đồng hồ UTC lẫn `time.monotonic()`?**
  - **UTC (giờ chuẩn quốc tế, cộng 7 tiếng = giờ Việt Nam):** Dùng để đánh dấu thời điểm trong log/minh chứng giúp dễ đối chiếu kiểm toán.
  - **`time.monotonic()` (đồng hồ đếm tiến đều):** Dùng để trừ hai mốc tính thời lượng gián đoạn (`restored - firstbad`), vì nếu máy tính tự đồng bộ giờ hệ thống qua **NTP** giữa lúc đang đo thì hiệu giờ hệ thống có thể bị lệch hoặc âm, còn `monotonic` luôn tiến đều!
  - *(Mẹo ăn điểm tuyệt đối)*: Nếu thầy lấy `16:36:13.797 - 16:36:11.697 = 2,100 s` rồi hỏi *"sao `observed_outage_seconds` lại là `2,093 s`?"*, trả lời ngay: *"Vì `2,093 s` tính từ `time.monotonic()` có độ phân giải cao, còn 2 mốc UTC trên Windows có độ phân giải làm tròn ~15ms nên chênh 7 mili-giây là bình thường ạ."*
- **Phân biệt `observed_outage_seconds` (`2,093 s`) vs `upper_bound_seconds` (`2,125 s`):**
  - **Gián đoạn quan sát (`2,093 s`)** = `thời điểm đọc xong dữ liệu KT3 sau quay lui` − `mốc phát hiện lỗi 503 đầu tiên`.
  - **Cận trên quan sát (`2,125 s`)** = `thời điểm đọc xong dữ liệu KT3 sau quay lui` − `lần kiểm tra thành công cuối cùng trước lỗi` (tính gộp cả khoảng "mù" ~29ms giữa nhịp probe cuối trước lỗi và nhịp phát hiện lỗi đầu tiên).
- **Công cụ `Cong_cu/do_gian_doan.py`:** Dùng riêng cho **nhánh 2 VM thủ công** (probe liên tục 60 giây, xuất `probes_vm.csv` và `.summary.json` kèm cảnh báo `"scope": "HTTP health recovery only; verify actual data separately"`). Nhánh 2 VM hiện ở trạng thái **`Chưa chạy`** (`vm_tested: false`).

---

## 4. Kịch Bản Thao Tác Trực Tiếp Của SV4 Khi Bảo Vệ

### Thao tác 1: Mở bảng chi phí & toàn bộ minh chứng KT3 của lần chạy báo cáo
- Mở [Bảng chi phí giả định.csv](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/03%20-%20Thiết%20kế%20và%20dự%20toán/Bảng%20chi%20phí%20giả%20định.csv): chỉ rõ các khoản **ngoài Compute** (đĩa 8 USD, backup 0,6 USD, truyền ra 10 USD, IPv4 3,65 USD, DNS 1 USD, log 5 USD, nhân sự 400k, giữ lại 800k, dự phòng 10%, chuyển 1 lần 1,2 triệu).
- Mở [probes.csv](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/05_Minh_chung_kiem_thu/01_Docker_cua_bao_cao/probes.csv) (thấy rõ 18 dòng `503,target` nối tiếp nhau rồi chuyển sang `200,source`), [rollback_timing.json](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/05_Minh_chung_kiem_thu/01_Docker_cua_bao_cao/rollback_timing.json) (`2,093 s / 2,125 s`), [KT3_http.json](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/05_Minh_chung_kiem_thu/01_Docker_cua_bao_cao/KT3_http.json) (`instance: source`) và [test_results.csv](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/05_Minh_chung_kiem_thu/01_Docker_cua_bao_cao/test_results.csv) (đủ KT1–KT5 PASS).

### Thao tác 2: Chạy đối chiếu dữ liệu sau quay lui (`KT3` so với `KT1`) & chạy thử demo tương tác
```powershell
# Từ thư mục gốc "Nộp giảng viên - Đề 10 MPL Logistics":
python 06_Ma_nguon_va_chay_lai/Cong_cu/so_sanh_du_lieu_http.py --left "05_Minh_chung_kiem_thu/01_Docker_cua_bao_cao/KT1_data.json" --right "05_Minh_chung_kiem_thu/01_Docker_cua_bao_cao/KT3_data.json"
```
- **Kết quả kỳ vọng:** `PASS: 200 unique IDs; exact bytes and SHA256 match 59ca45c66d9e1b4e6532946db72ab42e79412ba4ea0f7012df315fbdece78424`.
- **Nếu thầy muốn xem trực tiếp KT3:** Chạy `python chay_demo.py --interactive` (trong thư mục `06_Ma_nguon_va_chay_lai`), đến mốc KT2 bấm Enter để gây 503 và tự quay lui, sau đó refresh `http://127.0.0.1:18080` chứng minh đã quay về `source`.

---

## 5. Bộ Câu Hỏi Vấn Đáp Sát Sườn Xoáy Thẳng Vào SV4

1. **Câu chuẩn bị bắt buộc trong Phiếu giao đề 10: "Chi phí nào dễ bị bỏ sót nếu chỉ so sánh giá thuê máy chủ (VM)?"**
   - **Trả lời:** Giá thuê Compute chỉ là `36,50 USD/tháng` (chưa tới 57% tiền Cloud). Nếu chỉ nhìn giá thuê máy chủ sẽ bỏ sót **10 nhóm chi phí**: (1) Ổ đĩa khối EBS (`8 USD`), (2) Backup độc lập (`0,6 USD`), (3) Băng thông truyền ra Internet / Egress (`10 USD`), (4) Public IPv4 (`3,65 USD`), (5) DNS (`1 USD`), (6) Log & giám sát (`5 USD`), (7) Nhân sự vận hành Web hằng tháng (`400k`), (8) Chi phí duy trì hệ thống giữ lại S2/S3 (`800k`), (9) Chi phí chuyển đổi 1 lần & chạy song song (`1,2 triệu`), và (10) Dự phòng 10%, thuế VAT, gói hỗ trợ, giấy phép thương mại và HA nếu mở rộng.
2. **Thầy hỏi: "EC2 tính phí thế nào? Em tối ưu chi phí bằng cách nào?"**
   - *(Thuộc lòng câu 4 và câu 5 trong Mục 4.1 của [00_Huong_dan_chung_va_Bo_de_thuc_chien.md](./00_Huong_dan_chung_va_Bo_de_thuc_chien.md) — nhắc đủ 730 giờ × 0,05 USD, các khoản tách hóa đơn, Reserved Instances/Savings Plans, cân nhắc S3+CDN hoặc PaaS cho Web tĩnh, nén Gzip/cache giảm Egress!)*
3. **Thầy hỏi: "Lên Cloud đắt hơn giữ nguyên nội bộ tận `15.007.500 VND` năm đầu, vậy chuyển làm gì?"**
   - **Trả lời:** Nhóm trung thực không kết luận "tiết kiệm tiền". Lý do chuyển S1 là **giảm rủi ro vận hành** — tách trang Web công khai ra khỏi điểm lỗi đơn về điện/mạng của phòng máy trụ sở, cô lập hoàn toàn vùng công khai với S2/S3 nhạy cảm, và có sẵn hạ tầng linh hoạt dễ mở rộng (*Scale Up / Scale Out / CDN*) khi doanh nghiệp tăng trưởng mà không phải đầu tư mua máy chủ vật lý mới.
4. **Thầy hỏi: "Số đo gián đoạn `2,093` giây có phải là RTO (thời gian khôi phục) hay SLA cam kết của Cloud thật không?"**
   - **Trả lời:** **Không ạ.** Con số `2,093` giây là kết quả phòng lab có **chủ động giữ lỗi 2 giây** để quan sát chuỗi 503 (thời gian thực sự đổi `route.json` cục bộ chỉ ~93ms). Trên Cloud thật không thể lấy số này làm RTO/SLA vì còn phụ thuộc thời gian phát hiện sự cố, thời gian lan truyền DNS (**TTL**) hoặc Load Balancer health check và quy trình duyệt vận hành.
5. **Thầy hỏi: "Tại sao trong Báo cáo ghi `2,093` giây mà trong Video trực tiếp lại hiện `2,188` giây?"**
   - **Trả lời:** Đó là **2 lần chạy (`Run ID`) khác nhau** ở 2 ngày khác nhau: báo cáo dẫn hồ sơ gốc ngày 16/11 (`20261116T163608_953213Z` -> `2,093 s`), còn video trực tiếp quay ngày 18/11 (`20261118T173319_517108Z` -> `2,188 s`). Nhóm giữ nguyên số thật của từng lần chạy, không sửa hay trộn lẫn.
6. **Thầy hỏi: "Lúc Đích lỗi 503 mà Nguồn cũng chết luôn thì quay lui kiểu gì?"**
   - **Trả lời:** Trước khi đổi `route.json` về Nguồn, hàm `route()` luôn gọi kiểm tra `source/health` (**Health Gate**). Nếu Nguồn cũng chết, hệ thống **từ chối đổi route mù sang nguồn lỗi**, giữ trạng thái sự cố để cảnh báo vận hành sửa Nguồn hoặc khôi phục dịch vụ từ **bản sao lưu độc lập (backup 20 GiB)**, tuyệt đối không đánh dấu KT3 đạt.
7. **Thầy hỏi: "Tại sao sau khi đổi `route.json` về Nguồn và `/health` báo 200 vẫn chưa được kết luận KT3 PASS ngay?"**
   - **Trả lời:** Vì `/health` trả 200 chỉ chứng minh máy chủ đang phản hồi HTTP, chưa chứng minh dữ liệu bên trong còn nguyên vẹn. Do đó KT3 bắt buộc thực hiện bước đọc lại đầy đủ 200 vận đơn qua Gateway (`KT3_data.json`) và so từng byte với chuẩn gốc `KT1_data.json` rồi mới chốt `PASS`.
