# 01 — Cẩm Nang Bảo Vệ Riêng Cho SV1: Đặng Thái An (`B24DCCC002`)

> **Vai trò:** **SV1 (Sinh viên 1) — Khảo sát hiện trạng, lựa chọn mô hình Cloud IaaS và chốt phạm vi thiết kế**  
> **Báo cáo cá nhân:** [SV1 - Đặng Thái An.docx](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/02%20-%20Báo%20cáo%20cá%20nhân/SV1%20-%20Đặng%20Thái%20An.docx)  
> **Đọc kèm tài liệu chung cả nhóm:** [00_Huong_dan_chung_va_Bo_de_thuc_chien.md](./00_Huong_dan_chung_va_Bo_de_thuc_chien.md) *(có đủ bảng giải nghĩa mọi chữ viết tắt và 7 câu thầy vừa hỏi nhóm cùng đề!)*

---

## 1. Bản Đồ Công Việc & Minh Chứng Của SV1 (Thuộc Trong 1 Phút)

| Mã | Nội dung chính | Sản phẩm / Minh chứng phải mở được trong 3 giây |
|---|---|---|
| **CV01** | Kiểm kê 3 dịch vụ **S1** (Web công khai), **S2** (Dữ liệu nghiệp vụ MySQL), **S3** (Chia sẻ tập tin nội bộ SMB) và mô tả mối phụ thuộc. | **MC01:** [01 - Hiện trạng MPL.png](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/03%20-%20Thiết%20kế%20và%20dự%20toán/01%20-%20Hiện%20trạng%20MPL.png) + Mục 1.2 báo cáo nhóm. |
| **CV02** | Chọn dịch vụ chuyển (S1) vs giữ lại (S2, S3); so sánh **IaaS / PaaS / SaaS** theo 4 tiêu chí. | **MC02:** [02 - Kiến trúc sau chuyển đổi.png](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/03%20-%20Thiết%20kế%20và%20dự%20toán/02%20-%20Kiến%20trúc%20sau%20chuyển%20đổi.png) + Mục 1.3 & 2.1 báo cáo nhóm. |
| **CV03** | Chuẩn hóa sơ đồ mục tiêu (*To-Be*), bảng tài nguyên/IP/quyền và điều kiện nghiệm thu **KT1–KT3**; xác nhận chuẩn gốc (*baseline*) **KT1**. | **MC02 & MC03:** [Bảng tài nguyên IP và quyền.csv](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/03%20-%20Thiết%20kế%20và%20dự%20toán/Bảng%20tài%20nguyên%20IP%20và%20quyền.csv), [Sơ đồ luồng truy cập.mmd](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/03%20-%20Thiết%20kế%20và%20dự%20toán/Sơ%20đồ%20luồng%20truy%20cập.mmd), [KT1_http.json](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/05_Minh_chung_kiem_thu/01_Docker_cua_bao_cao/KT1_http.json), [source_manifest.json](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/05_Minh_chung_kiem_thu/01_Docker_cua_bao_cao/source_manifest.json). |

- **Liên kết với cả nhóm:** SV1 chốt phạm vi dữ liệu công khai + bảng IP/cổng/quyền -> bàn giao cho **SV2** dựng môi trường đích & Gateway, cho **SV3** chuyển đúng bộ dữ liệu đã lọc, cho **SV4** lập dự toán cùng phạm vi và nghiệm thu **KT1–KT3**.
- **Mốc kiểm chứng gắn với SV1 trong run báo cáo (`20261116T163608_953213Z`):** **KT1 đạt lúc `16:36:11.496 UTC`** (HTTP 200, `instance = source`, 200 mã vận đơn duy nhất, 3 file, tổng `27.882 byte`).

---

## 2. Kiến Thức Cốt Lõi SV1 Bắt Buộc Nắm Sâu

### 2.1. Hiện trạng 3 dịch vụ (S1, S2, S3) & Chiến lược chuyển/giữ (*Rehost* vs *Retain*)

Công ty giả định **MPL (Công ty Logistics Minh Phát — 3 kho Hà Nội `HN`, Hải Phòng `HP`, Bắc Ninh `BN`, 80 nhân viên)** có 3 dịch vụ chạy tại trụ sở (*On-Premises*):

| Dịch vụ | Cấu hình máy chủ cũ tại trụ sở | Phụ thuộc & dữ liệu | Quyết định | Lý do quyết định (nói rõ từng ý) |
|---|---|---|---|---|
| **S1 — Web công khai** | `4 lõi CPU`, `8 GiB RAM`, `120 GiB đĩa` | Web tĩnh **chỉ đọc**; chỉ nhận **bản xuất đã lọc** 4 trường (`id`, `warehouse`, `status`, `published_at`) từ S2; **không gọi thẳng MySQL**; không chứa tên/địa chỉ/thanh toán khách hàng. | **CHUYỂN lên Cloud IaaS** (*Rehost* — bê nguyên dịch vụ sang nhà mới) | Ít phụ thuộc thời gian thực; dữ liệu công khai an toàn; đóng gói được; kiểm toàn vẹn bằng mã băm **SHA-256**; giữ nguồn cũ để quay lui (*rollback*) dễ dàng. |
| **S2 — Dữ liệu nghiệp vụ** | `8 lõi CPU`, `16 GiB RAM`, `400 GiB đĩa` | **MySQL (CSDL nghiệp vụ)** + ứng dụng nội bộ; nhân viên 3 kho vào qua **VPN (mạng riêng ảo)**; liên kết mã chứng từ với S3. | **GIỮ tại trụ sở** (*Retain*) | Dữ liệu hạn chế/nhạy cảm, có giao dịch ghi liên tục -> chuyển lên Cloud đòi hỏi đồng bộ nhất quán và bảo mật phức tạp vượt phạm vi demo. |
| **S3 — Chia sẻ tập tin** | `4 lõi CPU`, `8 GiB RAM`, `1 TiB đĩa` | Giao thức **SMB (ổ đĩa dùng chung nội bộ)** chứa chứng từ, gắn chặt với S2 và tài khoản nội bộ. | **GIỮ tại trụ sở** (*Retain*) | Phục vụ nhân viên nội bộ, gắn chặt với S2; tuyệt đối không phơi giao thức SMB ra Internet và tránh làm xáo trộn quy trình nhân viên. |

> **Điểm yếu của hiện trạng (*As-Is*):** Web công khai S1 phụ thuộc hoàn toàn vào phòng máy và đường mạng trụ sở -> mất điện/mạng trụ sở là Web công khai chết theo. Tách S1 lên Cloud giúp Web độc lập khỏi sự cố phòng máy nội bộ (còn S2, S3 ở lại trụ sở vẫn cần tiếp tục sao lưu và quản trị riêng).

---

### 2.2. So sánh 3 mô hình Cloud theo chuẩn **NIST SP 800-145** (Viện Tiêu chuẩn Mỹ)

| Tiêu chí | **IaaS** (*Hạ tầng như dịch vụ* — nhóm chọn) | **PaaS** (*Nền tảng như dịch vụ*) | **SaaS** (*Phần mềm như dịch vụ*) |
|---|---|---|---|
| **Quyền kiểm soát** | Cao nhất: quản trị **OS (hệ điều hành)**, Web server, thư mục và 1 phần mạng. | Trung bình: chỉ quản lý mã nguồn, nội dung, cấu hình ứng dụng; nhà cung cấp lo OS. | Thấp nhất: chỉ cấu hình tài khoản & tính năng sản phẩm cho phép. |
| **Tài nguyên** | Tự chọn **vCPU, RAM, đĩa, mạng**; tự đo để nâng/hạ (*sizing*). | Chọn gói/mức chạy; bị giới hạn runtime (môi trường chạy) và lưu trữ. | Dùng theo hạn mức tài khoản/dung lượng gói thuê bao. |
| **Bảo mật** | Tự vá OS, phân quyền, cấu hình **firewall (tường lửa)**, **TLS (mã hóa)**, **backup (sao lưu)**. | Tự bảo vệ mã, dữ liệu, tài khoản; hãng quản phần nền. | Quản trị người dùng, chia sẻ dữ liệu và cấu hình thuê bao. |
| **Vận hành** | **Công sức lớn nhất** (tự giám sát, vá lỗi, sao lưu, phục hồi). | Nhẹ hơn IaaS nhưng phụ thuộc nền tảng hãng. | Ít quản trị hạ tầng nhất, phụ thuộc tính năng & khả năng xuất dữ liệu. |

- **Tại sao chọn IaaS có điều kiện?** IaaS giúp thể hiện rõ toàn bộ kiến thức học phần (cấp tài nguyên máy ảo, phân quyền OS, chuyển tập tin, cấu hình Web). **Đánh đổi:** MPL vẫn phải tự vận hành, vá lỗi và sao lưu VM.
- **Mô hình trách nhiệm chung (*AWS Shared Responsibility*):** Nhà cung cấp chỉ bảo vệ hạ tầng vật lý/ảo hóa của họ; với EC2 (IaaS), **doanh nghiệp vẫn phải tự chịu trách nhiệm** về OS, ứng dụng, tường lửa, tài khoản, dữ liệu và sao lưu. **Lên IaaS không tự sinh ra HA (sẵn sàng cao) hay tự bảo vệ dữ liệu!**

---

### 2.3. Thiết kế tài nguyên (*Sizing*), Mạng & Quyền truy cập (*To-Be*)

- **Cấu hình 1 VM (máy ảo) Web IaaS mục tiêu (chưa triển khai Cloud thật):**
  - **`2 vCPU`, `4 GiB RAM`, `80 GiB đĩa`** (phân bổ đĩa: `20 GiB` OS + `10 GiB` nội dung Web + `10 GiB` log tạm + `40 GiB` dự phòng tăng trưởng).
  - **Tính toán tăng trưởng dữ liệu (thuộc công thức!):** Giả định ban đầu Web có `10 GiB`, tăng `0,5 GiB/tháng` -> Sau 12 tháng = **`10 + 12 × 0,5 = 16 GiB`** (vẫn nằm gọn trong ổ 80 GiB, nhưng phải theo dõi cả log và OS).
  - **Backup độc lập:** **`20 GiB`** (nội dung + cấu hình đã nén; lịch thiết kế: sao lưu hằng ngày, giữ **7 bản ngày + 4 bản tuần** tách khỏi ổ đĩa vận hành). *Lưu ý: dung lượng backup tính theo số phiên bản và tỷ lệ thay đổi, không suy trực tiếp từ 80 GiB đĩa cấp phát!*
  - **Giới hạn đã công bố thẳng:** 1 VM là **điểm lỗi đơn** (*Single Point of Failure*), **chưa có Load Balancer (ALB), chưa có nhiều AZ (vùng sẵn sàng), chưa có SLA**.
- **Bảng phân quyền 4 nhóm chủ thể (Mục 2.3 báo cáo):**
  1. **Người xem Web:** Chỉ `GET` nội dung công khai (thực tế qua **HTTPS cổng 443**; lab qua HTTP) — cấm ghi dữ liệu, cấm đọc file ngoài danh sách URL.
  2. **Tiến trình Web:** Chỉ được đọc thư mục nội dung (`:ro` trong Docker) và ghi log ra stdout — cấm sửa nội dung Web.
  3. **Người triển khai:** Đóng gói, kiểm hash, đẩy qua **SSH cổng 22** (chỉ mở cho IP quản trị, dùng khóa SSH), đổi `route.json` — không mang dữ liệu nhạy cảm nghiệp vụ lên Web.
  4. **Nhân viên nội bộ:** Dùng S2/S3 qua tài khoản nội bộ & VPN — cấm tuyệt đối Internet kết nối trực tiếp vào DB (MySQL) hay SMB.
- **Vấn đề thực tế SV1 đã xử lý (Mục 6 báo cáo cá nhân):** Tài liệu tham khảo bối cảnh V2 ở thư mục `08` mở rộng quá lớn (WMS/OMS Spring Boot, 2 AZ, 65 triệu/tháng, TCO 36 tháng), trong khi Phiếu giao đề 10 chỉ yêu cầu chuyển 1 dịch vụ có kiểm dữ liệu và quay lui. SV1 đã chủ trì **thu gọn phạm vi về Web chỉ đọc**, giữ S2/S3 nội bộ, gắn từng yêu cầu YC1–YC4 với bằng chứng cụ thể và dàn báo cáo chung đúng quy định `14 trang nội dung chính` (16 trang tổng).

---

## 3. Kịch Bản Trình Bày & Thao Tác Trực Tiếp Của SV1 Khi Bảo Vệ

1. **Mở [01 - Hiện trạng MPL.png](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/03%20-%20Thiết%20kế%20và%20dự%20toán/01%20-%20Hiện%20trạng%20MPL.png):** Chỉ rõ 3 dịch vụ S1/S2/S3, chỉ mũi tên **"Xuất bản đã lọc"** từ S2 sang S1 để chứng minh S1 không truy vấn trực tiếp MySQL và không chứa thông tin cá nhân khách hàng.
2. **Mở [02 - Kiến trúc sau chuyển đổi.png](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/03%20-%20Thiết%20kế%20và%20dự%20toán/02%20-%20Kiến%20trúc%20sau%20chuyển%20đổi.png) và [Bảng tài nguyên IP và quyền.csv](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/03%20-%20Thiết%20kế%20và%20dự%20toán/Bảng%20tài%20nguyên%20IP%20và%20quyền.csv):** Giải thích vì sao chuyển S1 lên IaaS (`2 vCPU / 4 GiB / 80 GiB`, HTTPS 443, đẩy qua SSH, backup 20 GiB), giữ S2/S3 tại trụ sở, và giải thích ô **"Nguồn Web cũ"** (giữ trong kỳ quay lui + đóng thay đổi xuất bản).
3. **Thao tác kiểm tra KT1 (khi đang chạy demo tương tác ở mốc KT1):**
   ```powershell
   curl.exe -i http://127.0.0.1:18080/health
   ```
   Xác nhận trả về `HTTP/1.0 200 OK`, header `X-MPL-Instance: source`, nội dung `{"status": "ok", "instance": "source"}`, sau đó mở [KT1_http.json](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/05_Minh_chung_kiem_thu/01_Docker_cua_bao_cao/KT1_http.json) và [source_manifest.json](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/05_Minh_chung_kiem_thu/01_Docker_cua_bao_cao/source_manifest.json) chỉ rõ 200 vận đơn, 3 file, `27.882 byte`.

---

## 4. Bộ Câu Hỏi Vấn Đáp Sát Sườn Xoáy Thẳng Vào SV1

*(Nhớ học thêm 7 câu thực chiến chung ở [00_Huong_dan_chung_va_Bo_de_thuc_chien.md](./00_Huong_dan_chung_va_Bo_de_thuc_chien.md) — trong đó các câu về `2 vCPU`, `tăng request`, `Nguồn Web cũ`, `ALB`, `Data web đẩy lên không` rơi TRÚNG PHÓC vào sơ đồ của SV1!)*

1. **Thầy hỏi: "Nếu sếp yêu cầu thêm tính năng cho khách đặt đơn hàng mới (ghi dữ liệu) ngay trên Web Cloud thì thiết kế của em thay đổi thế nào?"**
   - **Trả lời:** Khi đó giả định "Web chỉ đọc" không còn đúng, phải đánh giá lại quyết định *Rehost* đơn giản:
     - Cần thiết kế kênh kết nối bảo mật (VPN Site-to-Site / Private Link + TLS) về DB nghiệp vụ hoặc dựng tầng ứng dụng + CSDL/hàng đợi riêng trên Cloud.
     - Bảo mật phải bổ sung xác thực người dùng, phân quyền API, WAF và mã hóa dữ liệu nhạy cảm.
     - Di chuyển và quay lui không thể chỉ đóng gói file tĩnh và đổi `route.json` — phải có khung đóng băng ghi hoặc nhân bản DB liên tục và phương án hòa giải dữ liệu nếu quay lui.
2. **Thầy hỏi: "Vì sao không chọn PaaS hoặc Amazon S3 tĩnh cho rẻ và đỡ quản trị hơn mà lại chọn IaaS?"**
   - **Trả lời:** Em hoàn toàn đồng ý: nếu triển khai doanh nghiệp thật chỉ phục vụ Web tĩnh đọc-only thì **PaaS** hoặc **Object Storage (Amazon S3) + CDN** sẽ giảm đáng kể công sức vá OS và tiền thuê VM 24/7. Nhóm chọn **IaaS có điều kiện** (đã nêu rõ tại Mục 2.1.1) vì trong phạm vi học phần Nhập môn Công nghệ nền tảng, IaaS giúp nhóm trình bày và kiểm soát rõ nhất các lớp hạ tầng: cấp phát vCPU/RAM/đĩa, hệ điều hành, quyền thư mục, cổng mạng và quy trình chuyển máy chủ.
3. **Thầy hỏi: "Hiện trạng S1 là `4 lõi CPU, 8 GiB RAM, 120 GiB đĩa`, tại sao lên Cloud em lại hạ xuống `2 vCPU, 4 GiB RAM, 80 GiB đĩa`?"**
   - **Trả lời:** Máy vật lý 4 CPU/8 GiB ở trụ sở thường bị mua dư công suất. Vì S1 chỉ phục vụ Web tĩnh chỉ đọc (không chạy MySQL), chọn cấu hình khởi điểm `2 vCPU / 4 GiB / 80 GiB` giúp tối ưu tiền thuê theo giờ trên Cloud; khi vận hành thật sẽ đo CPU/RAM/dung lượng thực tế rồi mới mở rộng (*Scale Up / Scale Out*).
4. **Thầy hỏi: "Vì sao dung lượng ổ đĩa là `80 GiB` mà dung lượng backup chỉ tính `20 GiB`?"**
   - **Trả lời:** Không suy dung lượng backup từ dung lượng ổ đĩa cấp phát (`80 GiB` chứa cả OS `20 GiB`, log tạm `10 GiB` và phần trống dự phòng `40 GiB`). Ta chỉ sao lưu **nội dung Web + file cấu hình đã nén** (ban đầu ~10 GiB chưa nén) theo lịch 7 bản ngày + 4 bản tuần, nên giả định `20 GiB` là hợp lý ở mức thiết kế và cần xác nhận lại theo tỷ lệ thay đổi thực tế khi chạy thật.
5. **Thầy hỏi: "Đặt S2 và S3 tại trụ sở có nghĩa là S2 và S3 an toàn tuyệt đối rồi đúng không?"**
   - **Trả lời:** **Không ạ!** Báo cáo mục 1.2 nêu rõ: S2 và S3 vẫn mang rủi ro riêng (hỏng phần cứng phòng máy, mất điện, xóa nhầm, ransomware nội bộ), nên vẫn phải tiếp tục sao lưu tách biệt, phân quyền chặt và quản trị bình thường dù Web S1 đã chuyển lên Cloud.
6. **Thầy hỏi: "Tại sao tài liệu bối cảnh ở thư mục `08` ghi WMS/OMS, 2 AZ, 65 triệu/tháng còn báo cáo nhóm lại ghi Web chỉ đọc, 1 VM, 3,1 triệu/tháng?"**
   - **Trả lời:** Tài liệu ở thư mục `08` là bản bối cảnh tham khảo mở rộng ban đầu. Đối chiếu với Phiếu giao đề 10 (chỉ yêu cầu 4 YC và KT1–KT3 cho 1 dịch vụ di chuyển có quay lui), em đã cùng nhóm giữ lại bối cảnh doanh nghiệp MPL (3 kho, 80 nhân viên) và thu gọn phạm vi về 1 Web chỉ đọc để mọi kết luận kỹ thuật đều có bằng chứng kiểm chứng thật, không thổi phồng.
