# 00 — Cẩm Nang Chung Cả Nhóm & Bộ Đề Thực Chiến Bảo Vệ Đề 10 (MPL Logistics)

> **Học phần:** Nhập môn Công nghệ nền tảng (`RIPT1304`) — Lớp `RIPT1304-20261-01` — GVHD (Giảng viên hướng dẫn): **Nguyễn Xuân Dũng**  
> **Đề tài (Phiếu giao đề 10):** Thiết kế giải pháp chuyển đổi hạ tầng máy chủ doanh nghiệp lên Cloud (điện toán đám mây) — tình huống **MPL (Công ty Logistics Minh Phát)**  
> **Cả 4 thành viên đều phải đọc file này trước, sau đó đọc kỹ file cẩm nang riêng mang tên mình:**
> - **SV1 (Sinh viên 1) — Đặng Thái An (`B24DCCC002`):** [01_SV1_Dang_Thai_An_B24DCCC002.md](./01_SV1_Dang_Thai_An_B24DCCC002.md)
> - **SV2 (Sinh viên 2) — Phạm Minh Đức (`B24DCCC071`):** [02_SV2_Pham_Minh_Duc_B24DCCC071.md](./02_SV2_Pham_Minh_Duc_B24DCCC071.md)
> - **SV3 (Sinh viên 3) — Vũ Tiến Đạt (`B24DCCC062`):** [03_SV3_Vu_Tien_Dat_B24DCCC062.md](./03_SV3_Vu_Tien_Dat_B24DCCC062.md)
> - **SV4 (Sinh viên 4) — Trần Thị Lan Anh (`B24DCCC028`):** [04_SV4_Tran_Thi_Lan_Anh_B24DCCC028.md](./04_SV4_Tran_Thi_Lan_Anh_B24DCCC028.md)

---

## 1. Bảng Giải Nghĩa Toàn Bộ Chữ Viết Tắt (Dành Cho Người Chưa Biết Gì)

### Nhóm A: Ký hiệu riêng của bài tập lớn Đề 10
| Viết tắt | Nghĩa đầy đủ & giải thích dễ hiểu |
|---|---|
| **MPL** | **Công ty Logistics Minh Phát** (*Minh Phát Logistics*) — tên công ty vận tải **giả định** làm bối cảnh đề tài (có trong mục 3.1 tài liệu bối cảnh tham khảo). |
| **HN, HP, BN** | 3 kho hàng giả định của MPL tại **Hà Nội, Hải Phòng, Bắc Ninh** (tổng 80 nhân viên). |
| **S1, S2, S3** | 3 dịch vụ (*Service 1, 2, 3*) tại trụ sở MPL: **S1** = Web công khai (chuyển lên Cloud), **S2** = Dữ liệu nghiệp vụ MySQL (giữ tại trụ sở), **S3** = Chia sẻ tập tin nội bộ SMB (giữ tại trụ sở). |
| **SV1 – SV4** | 4 thành viên theo phân vai phiếu giao đề 10 (An — Đức — Đạt — Lan Anh). |
| **KT1 – KT5** | 5 ca **Kiểm thử** (*Test Case*): **KT1** (nguồn chạy tốt, chụp chuẩn gốc), **KT2** (di chuyển sang đích, khớp dữ liệu, đổi đường truy cập), **KT3** (gây lỗi đích 503, quay lui về nguồn, đo giờ gián đoạn), **KT4** (bổ sung: chặn chuyển sang đích rỗng), **KT5** (bổ sung: sửa giả 1 mã SHA-256 trên bản sao để chứng minh phát hiện lỗi). |
| **YC1 – YC4** | 4 **Yêu cầu bắt buộc** trong phiếu giao đề 10. |
| **CV01 – CV03** | 3 mã **Công việc** cá nhân trong từng báo cáo cá nhân. |
| **MC01 – MC03** | 3 mã **Minh chứng** (file code, log, dữ liệu gốc) chứng minh từng bạn đã làm thật. |
| **As-Is / To-Be** | **As-Is** = Kiến trúc **hiện trạng** (trước chuyển đổi); **To-Be** = Kiến trúc **mục tiêu** (sau chuyển đổi). |
| **WMS / OMS** | **Hệ thống quản lý kho** (*Warehouse Management System*) / **Hệ thống quản lý đơn hàng** (*Order Management System*) — hệ thống lớn trong tài liệu bối cảnh tham khảo cũ; nhóm đã **thu gọn** phạm vi demo về 1 trang Web chỉ đọc cho đúng đề 10. |
| **Go / No-Go** | Điều kiện quyết định **Cho chuyển tiếp (Go)** hay **Dừng ngay không chuyển (No-Go)** khi dữ liệu lệch hoặc đích chưa khỏe. |
| **Cutover / Rollback** | **Cutover** = Bật công tắc **chuyển người dùng** sang máy chủ Đích; **Rollback** = **Quay lui** chuyển người dùng ngược về máy chủ Nguồn khi Đích gặp lỗi. |
| **Baseline** | **Bản chuẩn gốc** chụp ở nguồn lúc KT1 (`KT1_data.json`, `source_manifest.json`) để đem ra đối chiếu ở KT2 và KT3. |

### Nhóm B: Viết tắt về Cloud (Đám mây) & Ảo hóa
| Viết tắt | Nghĩa đầy đủ & giải thích dễ hiểu |
|---|---|
| **On-Premises** | **Tại chỗ / tại trụ sở** — tự mua máy chủ vật lý đặt trong phòng máy công ty. |
| **IaaS** | **Infrastructure as a Service** (*Hạ tầng như một dịch vụ*) — thuê máy ảo trần trên Cloud, mình tự lo hệ điều hành, cài Web, vá lỗi, sao lưu. (Mô hình nhóm chọn). |
| **PaaS** | **Platform as a Service** (*Nền tảng như một dịch vụ*) — nhà cung cấp quản sẵn hệ điều hành/nền tảng, mình chỉ đưa code/nội dung lên chạy. |
| **SaaS** | **Software as a Service** (*Phần mềm như một dịch vụ*) — phần mềm làm sẵn dùng ngay (như Gmail, Google Drive). |
| **Rehost / Retain** | 2 chiến lược trong khung **7Rs** của AWS: **Rehost** = "bê nguyên" dịch vụ sang môi trường mới (áp dụng cho Web S1); **Retain** = "giữ nguyên" ở trụ sở không chuyển (áp dụng cho S2, S3). |
| **VM / vCPU / RAM / OS** | **VM** (*Virtual Machine* — máy ảo); **vCPU** (lõi CPU ảo); **RAM** (bộ nhớ tạm); **OS** (*Operating System* — hệ điều hành như Windows/Linux). |
| **HA / SLA** | **HA** (*High Availability* — tính sẵn sàng cao, nhiều máy dự phòng); **SLA** (*Service Level Agreement* — cam kết chất lượng dịch vụ, ví dụ sống 99,9%). Bài mình chỉ thiết kế 1 VM nên **chưa có HA và không kết luận SLA**. |
| **RTO / RPO** | **RTO** (*Recovery Time Objective* — thời gian gián đoạn tối đa chấp nhận được khi sự cố); **RPO** (*Recovery Point Objective* — khoảng dữ liệu tối đa chấp nhận mất tính theo thời gian). |
| **AZ** | **Availability Zone** (*Vùng sẵn sàng độc lập* — trung tâm dữ liệu tách riêng điện/mạng của nhà cung cấp Cloud). |
| **AWS / EC2 / EBS / Amazon S3** | **AWS** (hãng Cloud Amazon); **EC2** (dịch vụ thuê máy ảo); **EBS** (ổ đĩa khối gắn vào máy ảo EC2); **Amazon S3** (dịch vụ lưu trữ đối tượng/file tĩnh tách khỏi máy ảo — **đừng nhầm với ký hiệu S3 chia sẻ tập tin SMB của MPL!**). |
| **ALB / Auto Scaling** | **ALB** (*Application Load Balancer* — bộ cân bằng tải chia truy cập cho nhiều máy ảo Web); **Auto Scaling** (tự động thêm máy ảo khi đông khách, tắt bớt khi vắng). |
| **CDN / WAF** | **CDN** (*Content Delivery Network* — mạng phân phối nội dung đặt gần người dùng để gánh tải cho Web tĩnh); **WAF** (tường lửa bảo vệ ứng dụng Web). |
| **Scale Up / Scale Out** | **Scale Up** (mở rộng dọc — tăng cấu hình 1 máy ảo to hơn); **Scale Out** (mở rộng ngang — thêm nhiều máy ảo chạy song song sau ALB). |
| **On-Demand / Egress** | **On-Demand** (trả tiền thuê máy ảo theo từng giờ sử dụng); **Egress** (lưu lượng truyền dữ liệu từ Cloud ra Internet — chiều này bị tính tiền theo GB). |
| **NIST (SP 800-145)** | **Viện Tiêu chuẩn và Công nghệ Quốc gia Mỹ** — chuẩn định nghĩa IaaS/PaaS/SaaS trích trong báo cáo. |
| **TCO** | **Total Cost of Ownership** (*Tổng chi phí sở hữu*) — cộng toàn bộ tiền mua/thuê, vận hành, nhân sự, bảo trì. |

### Nhóm C: Viết tắt về Mạng, Web, Bảo mật & Dữ liệu
| Viết tắt | Nghĩa đầy đủ & giải thích dễ hiểu |
|---|---|
| **IP / IPv4 / Loopback** | **IP** (địa chỉ mạng của máy tính, giống địa chỉ tòa nhà). `127.0.0.1` là địa chỉ nội bộ (*loopback / localhost*) trỏ về chính máy đang ngồi. **Public IPv4** là địa chỉ IP công khai ngoài Internet. |
| **TCP / Port** | **TCP** (giao thức truyền dữ liệu tin cậy); **Port** (*Cổng*, giống số phòng: `18080` Gateway, `18081` Nguồn, `18082` Đích, `8080` trong container, `443` HTTPS, `22` SSH). |
| **HTTP / HTTPS / TLS** | **HTTP** (giao thức Web không mã hóa — dùng trong lab); **HTTPS** (HTTP có mã hóa an toàn nhờ **TLS** — dùng trên Internet thật ở cổng `443`). |
| **HTTP 200 / 404 / 405 / 502 / 503** | **200** = Thành công (*OK*); **404** = Không thấy đường dẫn; **405** = Cấm ghi/POST vì Web chỉ đọc; **502** = Gateway không nối được backend (*Bad Gateway*); **503** = Dịch vụ lỗi hoặc chưa sẵn sàng (*Service Unavailable*). |
| **URL / DNS / TTL** | **URL** (đường dẫn trang Web); **DNS** (danh bạ đổi tên miền sang IP); **TTL** (*Time To Live* — thời gian máy khách nhớ địa chỉ DNS cũ). |
| **VPN / SMB / SSH / SCP** | **VPN** (mạng riêng ảo mã hóa cho nhân viên 3 kho); **SMB** (chia sẻ ổ đĩa nội bộ — dịch vụ S3); **SSH** (điều khiển Linux từ xa cổng `22`); **SCP** (chép file an toàn qua SSH). |
| **DB / CSDL / MySQL** | **DB** (*Database*) = **CSDL** (*Cơ sở dữ liệu*); **MySQL** là hệ quản trị CSDL của dịch vụ S2. |
| **API / GET / POST** | **API** (cổng gọi dữ liệu); **GET** = đọc dữ liệu; **POST** = gửi/ghi dữ liệu mới (bị chặn 405 trong demo). |
| **SHA-256 / Manifest** | **SHA-256** (dấu vân tay toán học dài 64 ký tự duy nhất của mỗi file); **Manifest** (biên bản kiểm kê ghi tên đường dẫn, số byte và mã SHA-256 của từng file). |
| **JSON / CSV / CLI / UTF-8** | **JSON** (file dữ liệu dạng `{khóa: giá trị}`); **CSV** (file bảng mở bằng Excel); **CLI** (gõ lệnh ở cửa sổ dòng lệnh); **UTF-8** (mã hóa tiếng Việt có dấu). |
| **UTC / NTP / Monotonic** | **UTC** (giờ chuẩn quốc tế — **giờ Việt Nam = UTC + 7 tiếng**); **NTP** (đồng bộ giờ mạng tự động); **Monotonic** (đồng hồ đếm tiến đều để đo thời lượng không bị sai khi máy chỉnh giờ). |
| **`:ro` / GiB vs GB** | **`:ro`** = *Read-Only* (gắn thư mục vào Docker ở chế độ chỉ đọc); **GiB** (cơ số $1024^3$ byte dùng cho RAM/đĩa); **GB** (cơ số $1000^3$ byte dùng cho lưu lượng mạng). |

---

## 2. Hiểu Cả Dự Án Trong 2 Phút (Bằng Hình Ảnh Tòa Nhà Văn Phòng)

### 2.1. Bức tranh lớn
Công ty giả định **MPL (Công ty Logistics Minh Phát — 3 kho HN, HP, BN, 80 nhân viên)** có 3 dịch vụ tại trụ sở:
- **S1 — Web công khai** (*bảng tin tra cứu ngoài sảnh*): Chỉ đọc (*read-only*), hiển thị bản trích xuất đã lọc (chỉ 4 trường: `id`, `warehouse`, `status`, `published_at` — **không có thông tin cá nhân khách hàng**), **không nối thẳng vào MySQL** -> **CHUYỂN lên Cloud IaaS** (chiến lược **Rehost**).
- **S2 — Dữ liệu nghiệp vụ MySQL** (*phòng sổ cái kế toán*): Nhạy cảm, nhân viên 3 kho truy cập qua **VPN (mạng riêng ảo)**, ghi/sửa liên tục -> **GIỮ tại trụ sở** (chiến lược **Retain**).
- **S3 — Chia sẻ tập tin SMB** (*tủ hồ sơ chứng từ nội bộ*): Gắn chặt với S2 -> **GIỮ tại trụ sở** (**Retain**), không mở SMB ra Internet.

### 2.2. Kể chuyện trọn luồng Demo KT1 → KT5 (Ai cũng kể lại được)
Hãy hình dung **Server IP** là *địa chỉ tòa nhà*, **Port** là *số phòng*, **Gateway (`cong_truy_cap.py`)** là *cô lễ tân ở sảnh phòng `18080`*, **Docker Image (`python:3.12-slim`)** là *đĩa game đóng hộp*, **2 Docker Container** là *2 chiếc máy chạy độc lập ở phòng `18081` (`source`) và `18082` (`target`)*, còn **Docker Volume (`:ro`)** là *ổ USB chỉ đọc gắn vào máy*.

1. **KT1 (Ghi nhận Nguồn):** Bạn đứng trước quầy lễ tân `127.0.0.1:18080` xin 200 vận đơn. Cô lễ tân nhìn tờ giấy chỉ đường `route.json` thấy ghi phòng `18081` (`source`), chạy vào lấy bộ 200 vận đơn kèm dấu `X-MPL-Instance: source` và mã `HTTP 200`. SV3 lập biên bản niêm phong `source_manifest.json` (**3 file, 27.882 byte**).
2. **KT4 (Chặn Đích rỗng — Health Gate):** Trước khi chuyển dữ liệu, SV2 thử đổi `route.json` sang phòng `18082` (`target`) đang trống trơn. Cuộc gọi kiểm tra `/health` lập tức nhận `HTTP 503` (`content not deployed`) vì chưa có `index.html`, nên hệ thống từ chối chuyển hướng và giữ nguyên tuyến nguồn `18081`.
3. **Di chuyển & KT5 (Kiểm toàn vẹn):** SV3 đóng gói 3 file vào thùng `transfer.zip` kèm `_manifest.json`, mang sang phòng `18082` giải nén vào thư mục sạch (có chống Zip Slip — trèo thư mục), kiểm tra `target_manifest.json == source_manifest.json` khớp 100%, đồng thời chạy ca âm **KT5** (sửa 1 mã SHA-256 trên bản sao manifest để chứng minh bộ so sánh bắt được sai lệch).
4. **KT2 (Chuyển hướng — Cutover):** Phòng `18082` đã có dữ liệu nên `/health` báo `HTTP 200 / ok`. Hệ thống thay tệp `route.json` nguyên tử sang `18082`. Bạn vẫn đứng nguyên quầy `18080` bấm F5 mà đã thấy dấu `X-MPL-Instance: target` và nhận đúng 200 vận đơn giống hệt từng byte.
5. **KT3 (Gây lỗi Đích & Quay lui — Rollback):** SV4 đặt tấm biển hỏng `content.fault` trước cửa phòng `18082`, khiến quầy `18080` trả về chuỗi `HTTP 503` suốt **2 giây giữ lỗi chủ động** trong lab. Bộ giám sát ghi mốc lỗi đầu tiên vào `probes.csv`, kiểm tra phòng cũ `18081` vẫn sống (`HTTP 200`), rồi đổi `route.json` ngược về `18081`. Bạn nhận lại `HTTP 200` từ `source` với đủ 200 vận đơn khớp từng byte, khép lại với gián đoạn quan sát **`2,093` giây** (cận trên **`2,125` giây**) trong hồ sơ báo cáo.

```mermaid
flowchart LR
    U["Trình duyệt / Client"] -->|"Luôn giữ 1 URL 127.0.0.1:18080"| G["Gateway cong_truy_cap.py :18080"]
    R["route.json thay nguyên tử"] -.-> G
    G -->|"KT1 & KT3 sau Rollback"| S["Container SOURCE :18081"]
    G -->|"KT2 sau Cutover"| T["Container TARGET :18082"]
    S -->|"SV3: transfer.zip + SHA-256"| T
    DB["S2 MySQL giữ trụ sở"] -.->|"Bản xuất đã lọc 4 trường"| S
    DB --- SMB["S3 Chia sẻ file SMB giữ trụ sở"]
```

---

## 3. Phân Vai, Đường Dây Bàn Giao & 4 Lần Chạy (Không Trộn Số!)

| Vai trò | Họ tên & MSSV | Phụ trách chính | File / Minh chứng cầm tay khi bảo vệ |
|---|---|---|---|
| **SV1** | Đặng Thái An (`B24DCCC002`) | Khảo sát S1/S2/S3, chọn IaaS, chốt phạm vi & sizing | `01 - Hiện trạng MPL.png`, `02 - Kiến trúc sau chuyển đổi.png`, `Bảng tài nguyên IP và quyền.csv`, `KT1_http.json` |
| **SV2** | Phạm Minh Đức (`B24DCCC071`) | Dựng nguồn/đích, Gateway `18080`, cổng & Health Gate (KT4) | `may_chu_web.py`, `cong_truy_cap.py`, `Cau_hinh/`, `container_inspect.json`, `cutover_route.json`, `events.jsonl` |
| **SV3** | Vũ Tiến Đạt (`B24DCCC062`) | Tạo 200 vận đơn giả, `pack/unpack`, so manifest & HTTP (KT1, KT2, KT5) | `thao_tac_di_chuyen.py`, `so_sanh_du_lieu_http.py`, `transfer.zip`, 2 manifest, `KT1/KT2_data.json`, `negative_manifest.json` |
| **SV4** | Trần Thị Lan Anh (`B24DCCC028`) | Dự toán chi phí, điều phối kiểm thử, gây lỗi 503, quay lui & đo giờ (KT3) | `Bảng chi phí giả định.csv`, `chay_demo.py`, `do_gian_doan.py`, `test_results.csv`, `probes.csv`, `rollback_timing.json` |

**Chuỗi bàn giao:** `SV1 (Phạm vi, sơ đồ, IP/cổng)` → `SV2 (Môi trường nguồn/đích, Gateway, Health Gate)` → `SV3 (Dữ liệu, đóng gói, giải nén, đối chiếu SHA-256 & HTTP)` → `SV4 (Dự toán chi phí, gây lỗi KT3, quay lui, đo gián đoạn & tổng hợp bảng kiểm)`.

### Bảng đối chiếu 4 lần chạy (TUYỆT ĐỐI KHÔNG TRỘN SỐ!)
| Hồ sơ / Video | Run ID (Mã lần chạy) | Môi trường | Gián đoạn quan sát | Cận trên | Dùng ở đâu |
|---|---|---|---|---|---|
| `05_Minh_chung_kiem_thu/01_Docker_cua_bao_cao` | `20261116T163608_953213Z` | 2 container Linux | **2,093 s** | **2,125 s** | **SỐ CHÍNH TRONG BÁO CÁO NHÓM & 4 BÁO CÁO CÁ NHÂN** |
| `04 - Video demo/01 - Demo trực tiếp KT1-KT3.mp4` | `20261118T173319_517108Z` | 2 container Linux | **2,188 s** | **2,266 s** | Số hiện trên màn hình video trực tiếp 6p56s |
| `05_Minh_chung_kiem_thu/02_Docker_cua_video_minh_hoa` | `20261116T170342_097580Z` | 2 container Linux | **2,140 s** | **2,156 s** | Lần chạy chụp 6 ảnh demo & clip minh họa |
| `05_Minh_chung_kiem_thu/03_Chay_cuc_bo` | `20261116T163440_724371Z` | 2 tiến trình local | **2,063 s** | **2,094 s** | Chạy không cần Docker để test nhanh |

---

## 4. Bộ Đề Thực Chiến Từ Nhóm Cùng Đề Đã Thi (Thầy Nguyễn Xuân Dũng Hỏi Gần 1 Tiếng!)

> **Quy tắc vàng khi vào phòng thi:**
> - Thầy hỏi **nhóm trước** (nhìn thẳng vào sơ đồ `02 - Kiến trúc sau chuyển đổi.png` và bảng chi phí), sau đó mới hỏi **từng cá nhân**.
> - **Cấm tuyệt đối câu "phần này bạn khác làm / bạn khác tính"** — ai cũng phải nắm trọn 7 câu chung dưới đây!
> - **2 chi tiết nhỏ đã rà sẵn:** (1) Trang 11 báo cáo nhóm còn chữ `lab.route` -> giải thích đó là hàm `route()` trong `Cong_cu/thao_tac_di_chuyen.py` (tên file bản nháp trước khi Việt hóa là `lab.py`); (2) Thư mục nộp `Nộp giảng viên - Đề 10 MPL Logistics` đã kiểm tra `python 06_Ma_nguon_va_chay_lai/Cong_cu/kiem_tra_ho_so.py` -> **`PASS 112/112`**.

### 4.1. 7 câu hỏi nóng hổi thầy vừa hỏi nhóm cùng đề

1. **"Sao em chọn `2 vCPU` (`4 GiB RAM`, `80 GiB đĩa`) mà không phải lớn hơn? (Hiện trạng S1 là `4 lõi CPU, 8 GiB RAM` cơ mà?)"**
   - **Đáp án:** (1) Web S1 là **Web tĩnh chỉ đọc**, không chạy MySQL hay xử lý logic nặng nên rất nhẹ CPU/RAM; (2) Máy vật lý 4 CPU/8 GiB ở trụ sở là cấu hình mua sẵn dư công suất — lên Cloud trả tiền theo giờ (`730 giờ/tháng`) nên hạ xuống `2 vCPU / 4 GiB` để tránh lãng phí (*Right-sizing*); (3) Đây là **cấu hình khởi điểm ở mức thiết kế** — khi chạy thật sẽ đo CPU/RAM thực tế rồi mới nâng cấp theo ưu điểm linh hoạt của Cloud.

2. **"Ví dụ lượng truy cập (*request*) tăng đột biến thì sao? Web có sập không hay xử lý thế nào?"**
   - **Đáp án:** Thẳng thắn thừa nhận đúng giới hạn: kiến trúc thiết kế hiện tại chỉ có **1 VM (máy ảo) duy nhất và chưa có ALB (bộ cân bằng tải) hay Auto Scaling**, nên nếu lượng truy cập vượt sức chịu đựng của `2 vCPU / 4 GiB RAM` thì web sẽ **chậm dần, nghẽn kết nối hoặc trả lỗi 503/timeout (sập tạm thời)** — báo cáo mục 2.2 đã ghi rõ *"Một VM là điểm lỗi đơn, chấp nhận trong phạm vi bài."*
   - **4 cách xử lý khi lên sản xuất thật:** (1) **Thêm CDN (mạng phân phối nội dung) + Cache** — hiệu quả và rẻ nhất cho Web tĩnh chỉ đọc, gánh 80–90% truy cập ở biên; (2) **Scale Up (mở rộng dọc)** lên `4 vCPU / 8 GiB`; (3) **Scale Out (mở rộng ngang) + ALB + Auto Scaling** nhiều VM chạy song song; (4) **Rate Limiting / WAF (tường lửa Web)** chặn truy cập bất thường/DDoS.

3. **"Ô `Nguồn Web cũ` trên sơ đồ sau chuyển đổi là như nào kia? Để làm gì, bao giờ tắt?"**
   - **Đáp án:** Là máy chủ Web S1 cũ tại trụ sở, được **giữ chạy song song trong giai đoạn theo dõi sau chuyển đổi (kỳ quay lui)** để nếu Cloud Đích gặp sự cố (như **KT3** trả 503) thì đổi hướng quay về nguồn ngay. Trong kỳ này phải **Đóng thay đổi xuất bản** (*Publish Freeze*) để dữ liệu nguồn và đích giống hệt nhau, tránh quay lui bị lệch dữ liệu. Chỉ tắt hẳn máy cũ sau khi Cloud chạy ổn định qua kỳ nghiệm thu (đã tính `300.000 VND` chạy song song trong chi phí chuyển 1 lần).

4. **"Em có tính chi phí sao cho tối ưu nhất không?"**
   - **Đáp án (2 vế):**
     - **Đã tối ưu trong thiết kế:** Chỉ chuyển S1 (Web chỉ đọc) — giữ S2/S3 ở trụ sở; chọn cấu hình khởi điểm `2 vCPU / 4 GiB` vừa đủ; tính đủ các khoản ẩn và nói trung thực tổng năm đầu (`38.407.500 VND`) cao hơn nội bộ (`23.400.000 VND`) `15.007.500 VND` (không tô hồng "lên Cloud là rẻ hơn").
     - **Tối ưu thêm khi triển khai thật:** (1) Dùng gói cam kết 1–3 năm (**Reserved Instances / Savings Plans**) thay *On-Demand* giảm 30–40% tiền Compute; (2) Với Web tĩnh chỉ đọc, thực tế có thể chuyển hẳn sang **Object Storage (Amazon S3) + CDN** hoặc **PaaS** để bỏ tiền thuê VM 24/7 (`36,50 USD/tháng`) và giảm nhân công quản trị OS (`400k/tháng`) — bài chọn IaaS để thể hiện đúng nội dung học phần; (3) Bật nén Gzip/Brotli + cache giảm tiền truyền ra (`10 USD/tháng`) và giới hạn thời gian giữ log (`5 USD/tháng`).

5. **"EC2 (máy ảo Cloud) kia tính phí như nào?"**
   - **Đáp án:** Tham khảo cấu trúc **AWS EC2 On-Demand (trả theo giờ chạy)** & **Amazon EBS (ổ đĩa)**, dùng **đơn giá giả định ngày 16/11/2026** (không phải báo giá AWS). Compute = `730 giờ/tháng` (`365 × 24 / 12`) × `0,05 USD/VM-giờ` = **`36,50 USD/tháng`**. Ngoài Compute còn tính riêng: **Đĩa EBS** (`80 GiB × 0,10 = 8,00 USD`, tắt máy vẫn tính), **Backup độc lập** (`20 GiB × 0,03 = 0,60 USD`), **Public IPv4** (`730 giờ × 0,005 = 3,65 USD`), **Truyền ra Internet / Egress** (`100 GB × 0,10 = 10,00 USD`), **DNS** (`1,00 USD`), **Log/giám sát** (`5,00 USD`) -> Tổng Cloud = **`64,75 USD/tháng`** (`1.618.750 VND`).

6. **"Có ALB (Application Load Balancer — Bộ cân bằng tải) không?"**
   - **Đáp án:** **KHÔNG ạ.** Mục 2.2 báo cáo nêu rõ: chỉ có **1 VM duy nhất**, **chưa có ALB, chưa có nhiều AZ, chưa có SLA**. Nếu chỉ có 1 VM mà gắn ALB sẽ tăng tiền cố định mà vẫn chưa có HA (dự phòng cao). Trong lab, `cong_truy_cap.py` (Gateway) chỉ mô phỏng đầu truy cập ổn định để đổi tuyến nguồn/đích, không phải ALB chia tải. Khi cần HA mới nâng lên **ALB + tối thiểu 2 VM ở 2 AZ khác nhau**.

7. **"Data web (dữ liệu web) có đẩy lên Cloud không? Dùng dịch vụ / cơ chế nào?"**
   - **Đáp án:** **CÓ đẩy dữ liệu Web công khai**, nhưng **KHÔNG đẩy CSDL MySQL gốc (S2) hay ổ SMB nội bộ (S3)**. Chỉ đẩy **bản xuất tĩnh đã lọc sạch thông tin khách hàng** (`index.html`, `data/shipments.json` gồm 4 trường `id`, `warehouse`, `status`, `published_at`, và `files/readme.txt`).
   - **Cơ chế/dịch vụ:** Theo sơ đồ `02 - Kiến trúc sau chuyển đổi.png`, từ trụ sở đẩy lên VM IaaS qua **SSH / SCP** (mã hóa, chỉ mở cổng 22 cho IP quản trị; trong lab dùng `thao_tac_di_chuyen.py` đóng gói `transfer.zip` + kiểm SHA-256); lưu trên **ổ đĩa khối EBS (`80 GiB`)** gắn vào VM (Web chỉ đọc) và sao lưu sang **kho Backup độc lập (`20 GiB`)**; phục vụ khách qua **HTTPS cổng `443`** (lab dùng `may_chu_web.py` qua HTTP).

---

### 4.2. 6 cặp con số thầy hay hỏi vặn "Sao ở đây ghi khác chỗ kia?"

| Cặp con số | Giải thích ngắn gọn, chắc nịch |
|---|---|
| **`4 CPU/8 GiB` vs `2 vCPU/4 GiB` vs `1 vCPU/1 GiB`** | 3 môi trường khác nhau: Máy vật lý cũ có sẵn ở trụ sở vs Cấu hình Cloud khởi điểm tối ưu cho Web tĩnh vs Cấu hình nhẹ để chạy lab 2 VM (`27.882 byte`). |
| **`3,1 triệu/tháng` (báo cáo nộp) vs `65 triệu/tháng` (file bối cảnh thư mục `08`)** | File thư mục `08` là tài liệu bối cảnh tham khảo ban đầu (WMS/OMS, 2 AZ). Nhóm chỉ kế thừa bối cảnh MPL và **thu gọn phạm vi** về 1 Web chỉ đọc cho đúng đề 10 (ghi rõ Mục 1.1.1 & Báo cáo SV1). |
| **`2,093 s` vs `2,188 s` vs `2,140 s` vs `2,063 s`** | 4 lần chạy (`Run ID`) độc lập khác ngày/chế độ — nhóm tuyệt đối không trộn hay sửa số giữa các lần chạy. |
| **UTC `13.797 - 11.697 = 2,100 s` vs `2,093 s`** | Thời lượng `2,093 s` đo bằng đồng hồ **`time.monotonic()`** (chính xác cao, không bị NTP làm lệch), còn mốc UTC chỉ để đánh dấu log theo đồng hồ Windows (độ phân giải ~15ms) nên chênh 7ms là bình thường. |
| **`27.882 byte` (~27 KB) vs `10 GiB` vs `80 GiB` đĩa** | `27.882 byte` là dữ liệu mẫu nhỏ chạy lab kiểm tính đúng quy trình; `10 GiB` (+0,5 GiB/tháng -> 16 GiB/năm) là giả định thiết kế doanh nghiệp để tính ổ `80 GiB` (OS 20 + nội dung 10 + log 10 + dự phòng 40) và backup `20 GiB`. |
| **`12 × 3.100.625 = 37.207.500` vs Năm đầu `38.407.500 VND`** | Cộng thêm **`1.200.000 VND`** chi phí chuyển đổi 1 lần (8 giờ kỹ thuật 800k + chạy song song 300k + truyền 1 lần 100k), tách riêng để không cộng trùng vào 4 giờ vận hành định kỳ hằng tháng. |
