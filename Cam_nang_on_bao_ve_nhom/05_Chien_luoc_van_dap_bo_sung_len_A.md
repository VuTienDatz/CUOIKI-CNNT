# 05 — Đại Cẩm Nang Vấn Đáp Bổ Sung Quyết Chiến Lấy Điểm `A` (`7,5 → 7,8–8,0`) — Vũ Tiến Đạt (`SV3`)

> **Tình hình điểm đã xác nhận:**
> - Điểm quá trình (50%): `9 (10%) + 9,8 (20%) + 8,8 (20%) = 4,62` (quá xuất sắc!).
> - Hiện tại BTL `7,5` → Tổng kết `8,37` (làm tròn `8,4` — **`B+`**).
> - **Mục tiêu:** Tăng **`+0,2`** (`7,7 → 8,47` làm tròn `8,5`) hoặc chắc chắn tuyệt đối **`+0,3 → +0,5`** (`7,8 → 8,52` tới `8,0 → 8,62`) = **ĐIỂM `A` (`3,7`)**!
> - **Vùng đệm an toàn:** Muốn rớt xuống `B` (`< 7,95`), BTL phải bị trừ tận **`-0,9` đến `-1,0`** (`7,5 → 6,6`).
> - **Lưu ý sinh tử:** Nhớ điền form đăng ký **TRƯỚC 9h00 sáng 23/12** và chọn **Ca CHIỀU 23/12**!

---

## MỤC 0: Từ Điển Toàn Bộ Từ Viết Tắt Nâng Cao (Đọc Trước Để Không Bao Giờ Bị Khớp!)

| Viết tắt / Thuật ngữ | Nghĩa đầy đủ & Giải thích bình dân |
|---|---|
| **VPC** (*Virtual Private Cloud*) | **Mạng riêng ảo trên Cloud** — giống như thuê 1 khu đất riêng có tường rào bao quanh trên AWS, tự chia đường nội bộ không chung đụng công ty khác. |
| **Public / Private Subnet** | **Mạng con công khai** (mở cửa ra Internet qua *Internet Gateway* — đặt Web/ALB) vs **Mạng con riêng tư** (không có IP công khai — đặt DB/BE nội bộ). |
| **IGW** (*Internet Gateway*) | **Cổng lớn nối VPC ra Internet** (chỉ gắn cho Public Subnet). |
| **UFW / Security Group** | **Tường lửa** (anh bảo vệ ngoài cửa): `UFW` là tường lửa trong Linux Ubuntu; `Security Group` là tường lửa ảo bao ngoài máy ảo AWS EC2. |
| **Nginx** | Phần mềm **Web Server & Reverse Proxy** chuẩn sản xuất (nhanh, nhẹ, hỗ trợ HTTPS, nén Gzip, Cache, Rate Limiting — thay thế `http.server` Python học tập). |
| **Let's Encrypt / Certbot** | Dịch vụ & công cụ cài đặt **chứng chỉ HTTPS/TLS miễn phí** và tự động gia hạn cho tên miền trên Linux. |
| **`systemd`** | **Trình quản lý dịch vụ nền của Linux** — giúp Web tự động bật lại sau khi máy chủ bị khởi động lại (*reboot*) hoặc tự cứu nếu tiến trình bị crash. |
| **RPS / Throughput** | **Requests Per Second** (*Thông lượng* — số yêu cầu trang Web xử lý được mỗi giây). |
| **Latency (`avg`, `p95`, `p99`)** | **Độ trễ phản hồi**: `avg` = trung bình; **`p95`** = 95% người dùng nhanh hơn mốc này (chỉ 5% chậm hơn); **`p99`** = 99% nhanh hơn mốc này. |
| **Bottleneck** | **Nút thắt cổ chai** — thành phần yếu nhất bị nghẽn trước (CPU, RAM, đĩa, mạng hay DB) khiến cả hệ thống chậm theo. |
| **HMAC / Digital Signature** | **HMAC** (*mã băm có khóa bí mật chung*) & **Chữ ký số** (*ký bằng Private Key ở nguồn, xác minh bằng Public Key ở đích*) — chống hacker cố tình sửa đồng bộ cả file lẫn manifest! |
| **EFS** (*Elastic File System*) | **Ổ đĩa mạng dùng chung trên AWS** — cho phép nhiều máy ảo EC2 ở nhiều AZ cùng gắn vào đọc chung 1 thư mục dữ liệu. |
| **RDS / DMS** | **AWS RDS** (dịch vụ Database quản lý sẵn như MySQL trên Cloud); **AWS DMS** (công cụ di chuyển Database liên tục ít gián đoạn). |
| **Binlog / CDC** | **Binary Log** (nhật ký ghi mọi thay đổi của MySQL); **CDC** (*Change Data Capture* — đọc nhật ký đó để nhân bản giao dịch mới sang máy đích theo thời gian thực). |
| **Stateless** | **Không lưu trạng thái/dữ liệu riêng trên từng máy Web** — mọi VM Web giống hệt nhau, đọc dữ liệu từ 1 kho chung (S3/EFS/DB) nên thêm/bớt VM không bị lệch dữ liệu! |
| **Cache Invalidation** | **Lệnh xóa bộ nhớ đệm chủ động** trên CDN (CloudFront) ngay khi có dữ liệu mới để khách không bị xem nhầm dữ liệu cũ. |
| **Blue-Green / Canary** | 2 cách chuyển đổi sản xuất: **Blue-Green** (bật 100% từ cũ sang mới, giữ cũ để quay lui); **Canary** (chuyển dần 5% → 20% → 100% khách để thử lửa an toàn). |
| **CI/CD** | **Tự động hóa kiểm thử & triển khai** (như GitHub Actions — đẩy code/dữ liệu là máy tự test, tự `rsync`/deploy, tự kiểm SHA-256 & `/health`). |

---

## MỤC 1: Tâm Thế & Câu Mở Màn 1-1 Với Thầy Nguyễn Xuân Dũng

> **Chiến thuật tâm lý:** Hôm trước thầy chê bài nhóm là **"khung xương, quá mỏng, không có gì để hỏi"**. Ngày mai vào thi cá nhân:
> - **TUYỆT ĐỐI KHÔNG cãi lại hay đổ lỗi cho nhóm.**
> - **Thẳng thắn nhận diện đúng điểm mỏng của bài nhóm + chủ động dẫn thầy vào phần kiến thức thực tế mình đã đào sâu!**

**Câu mở màn mẫu (20 giây, vừa khiêm tốn vừa bản lĩnh):**
> *"Dạ thưa thầy, hôm bảo vệ thầy nhận xét rất chuẩn là bài nhóm em mới dừng ở khung xương tối thiểu (Web tĩnh 27 KB chạy trên 2 container chung host). Điểm quá trình của em là `9 / 9,8 / 8,8` và em chỉ thiếu `0,2` điểm BTL nữa là được `A`. Hôm nay em xin phép trả lời để chứng minh em nắm chắc không chỉ toàn bộ nền gốc 7 file của bài mà còn hiểu sâu **những phần bài nhóm còn thiếu ở môi trường doanh nghiệp thật** — từ triển khai VM/EC2, Nginx + HTTPS, HA (ALB + 2 AZ), đo hiệu năng cho tới bảo mật toàn vẹn nâng cao và chuyển CSDL có ghi ạ!"*

---

## MỤC 2: NỀN GỐC BẤT KHẢ XÂM PHẠM — Nắm Sạch 100% Toàn Bộ 7 File Code Hiện Tại

*(Trước khi nói mở rộng, anh phải thuộc lòng **hệ thống hiện tại đang làm gì đến từng ngóc ngách**! Đọc kèm 7 bản format dễ học trong thư mục [Code_da_format_de_doc](./Code_da_format_de_doc)).*

### 2.1. Bản đồ 7 file Python của hệ thống hiện tại & câu xoáy trên từng file

| File gốc (và bản đọc học có chú thích) | Vai trò trong hệ thống | 2 chi tiết kỹ thuật thầy dễ hỏi xoáy nhất |
|---|---|---|
| **1. `Dich_vu/may_chu_web.py`** ([Bản học](./Code_da_format_de_doc/SV2_may_chu_web_DOC_HOC.py)) | Máy chủ Web chỉ đọc (chạy cho cả `source` `18081` & `target` `18082`). Dùng `ThreadingHTTPServer` xử lý đa luồng. | (1) Kiểm tra lỗi theo thứ tự: có `content.fault` → **503** (KT3) → thiếu `index.html` → **503** (KT4) → `/health` → **200** → 4 URL whitelist → **200**, lạ → **404**, `POST` → **405**.<br>(2) Luôn gắn `Cache-Control: no-store` (cấm trình duyệt cache trang cũ khi đổi backend) và `X-MPL-Instance` (`source`/`target`). |
| **2. `Dich_vu/cong_truy_cap.py`** ([Bản học](./Code_da_format_de_doc/SV2_cong_truy_cap_DOC_HOC.py)) | Cổng truy cập ổn định (**Gateway / Reverse Proxy**) ở `18080`. Mô phỏng 1 tên miền duy nhất — **KHÔNG phải ALB**. | (1) Đọc `route.json` **mới nhất trên mỗi request `GET`** → đổi tuyến không cần khởi động lại Gateway.<br>(2) Phân biệt **`503`** (backend còn sống nhưng tự báo lỗi 503 → bắt `HTTPError` truyền nguyên mã 503 ra) vs **`502 Bad Gateway`** (backend chết hẳn / timeout 1s / lỗi đọc `route.json`). |
| **3. `Cong_cu/thao_tac_di_chuyen.py`** ([Bản học](./Code_da_format_de_doc/SV3_thao_tac_di_chuyen_DOC_HOC.py)) | **File xương sống của SV3 Vũ Tiến Đạt!** Gồm 6 hàm (`write_json`, `seed`, `manifest`, `pack`, `unpack`, `route`) + 7 lệnh CLI (`+ compare`, `fault`). | (1) `write_json` ghi `.tmp` rồi `os.replace` (**atomic write**) tránh Gateway đọc file ghi dở gây 502; `manifest` dùng `.as_posix()` đổi `\` → `/` khớp Windows/Linux.<br>(2) `unpack` có **4 chốt bảo vệ**: cấm ghi đè đích (`FileExistsError`), không bung `_manifest.json` ra Web, chống **Zip Slip** (`is_relative_to`), tự kiểm lại SHA-256 sau giải nén! |
| **4. `Cong_cu/so_sanh_du_lieu_http.py`** ([Bản học](./Code_da_format_de_doc/SV3_so_sanh_du_lieu_http_DOC_HOC.py)) | **File thứ 2 của SV3 Vũ Tiến Đạt!** Đối chiếu dữ liệu JSON nhận qua HTTP (`KT1` vs `KT2` và `KT1` vs `KT3`). | Đủ **3 tầng `assert`**: (1) đúng `200` phần tử, (2) đúng `200` mã `id` duy nhất dùng `set` (chống trùng ID), (3) bằng nhau **từng byte thô** (`x == y`) rồi in SHA-256 `59ca45c6...`. |
| **5. `chay_demo.py`** ([Bản học](./Code_da_format_de_doc/SV4_chay_demo_DOC_HOC.py)) | Bộ điều phối tự động chạy đủ 5 ca **KT1 → KT4 → KT5 → KT2 → KT3** cho cả `--engine local` và `--engine docker`. | (1) Docker dùng `python:3.12-slim` + volume chỉ đọc `-v ...:/app:ro` và `-v ...:/data:ro`, nối `127.0.0.1:18081/18082 -> 8080`.<br>(2) KT3 cố tình **giữ lỗi 2 giây** (`hold_end = time.monotonic() + 2`), dùng `monotonic` tính thời lượng (`2,093 s` / cận trên `2,125 s`) và `UTC` ghi log! |
| **6. `Cong_cu/do_gian_doan.py`** ([Bản học](./Code_da_format_de_doc/SV4_do_gian_doan_DOC_HOC.py)) | Công cụ thăm dò `/health` liên tục (`0,1 s`/nhịp) dành riêng cho nhánh **2 VM thủ công**. | Xuất `probes_vm.csv` + `.summary.json` và ghi rõ cảnh báo `"HTTP health recovery only; verify actual data separately"` — `/health 200` thôi chưa đủ, phải so lại dữ liệu! |
| **7. `Cong_cu/kiem_tra_ho_so.py`** ([Bản học](./Code_da_format_de_doc/CHUNG_kiem_tra_ho_so_DOC_HOC.py)) | Công cụ kiểm toàn vẹn bộ hồ sơ bàn giao (`Danh_sach_SHA256.json`). | Xác minh toàn bộ **112 file nộp** khớp kích thước & SHA-256 + xác minh lại bằng chứng KT1–KT5 trong `01_Docker_cua_bao_cao/` → `PASS`. |

### 2.2. Hành trình 1 yêu cầu `GET /data/shipments.json` đi từ đầu tới cuối
1. Trình duyệt gọi `GET http://127.0.0.1:18080/data/shipments.json`.
2. `cong_truy_cap.py` (`18080`) kiểm tra URL có nằm trong **5 đường dẫn cho phép** không (nếu không → `404`), rồi mở `route.json` đọc địa chỉ `backend` (ví dụ `http://127.0.0.1:18082`).
3. `cong_truy_cap.py` (tắt proxy hệ thống bằng `ProxyHandler({})`) gọi tiếp sang `127.0.0.1:18082/data/shipments.json` (nối qua port mapping vào cổng `8080` trong Container `target`).
4. `may_chu_web.py` trong Container `target` kiểm tra: không có `content.fault`, có `index.html` → đọc file từ volume chỉ đọc `/data/content/data/shipments.json` (`27.005 byte`) → trả về `HTTP 200` kèm `X-MPL-Instance: target` và `Cache-Control: no-store`.
5. `cong_truy_cap.py` chuyển nguyên vẹn phản hồi (status code + body + `X-MPL-Instance`) về lại trình duyệt!

---

## MỤC 3: Tự Phản Biện Bài Nhóm — *"Làm Lại Cho Đủ 'Thịt', Em Bổ Sung Đúng 5 Thứ Gì?"*

| Chỗ đang mỏng ("khung xương") | Miếng "thịt" bổ sung chuẩn điểm 9–10 | Công cụ & Bằng chứng đo thực tế |
|---|---|---|
| **1. Hai container chung host + `http.server` Python** | Dựng **2 VM thật** (VirtualBox/VMware) hoặc **1 VM nguồn + 1 AWS EC2 thật**, cài **Nginx** chạy qua **`systemd`**, bật **HTTPS/TLS** (Let's Encrypt) và khóa **Firewall (`UFW` / Security Group)**. | Log `systemctl status nginx`, kiểm thử reboot VM Web tự lên, `curl https://...` thành công, kiểm tra tường lửa chặn cổng `8080`/`3306`. |
| **2. Chưa có bài đo tải (Benchmark)** | Chạy thử tải **3 mức đồng thời** (ví dụ 20 / 100 / 300 kết nối song song) bằng **k6 / wrk / JMeter** trên cùng bộ dữ liệu & điều kiện đo lặp lại được. | Bảng kết quả gồm **RPS (thông lượng)**, **độ trễ trung bình & `p95/p99`**, **tỷ lệ lỗi (%)**, **CPU/RAM/Network** máy chủ và chỉ rõ điểm nghẽn (*bottleneck*). |
| **3. KT5 mới sửa bản nháp manifest trong RAM** | Thử **3 lỗi thực chiến**: (a) sửa 1 byte thật trong `transfer.zip`, (b) ngắt mạng giữa chừng lúc `scp`/`rsync`, (c) ký manifest bằng **HMAC / Chữ ký số** chống tráo đồng bộ. | Log `unpack` báo lỗi thật và chặn cutover; log `rsync --partial` truyền tiếp khi nối lại mạng. |
| **4. Backup `20 GiB` mới nằm trên giấy** | Thiết lập **cron backup tự động** đẩy sang kho tách biệt (VM backup / **Amazon S3**), rồi **xóa dữ liệu thử nghiệm và chạy diễn tập Restore thật**. | Log cron, thời gian khôi phục đo thực tế so với **RTO**, đối chiếu lại cả **SHA-256 nội dung lẫn phân quyền file (`chmod/chown`)**. |
| **5. Chỉ dừng ở 1 VM đơn & Web tĩnh** | Bổ sung phân tích định lượng phương án **tối ưu chi phí (Amazon S3 + CloudFront CDN)** vs **HA (ALB + 2 VM ở 2 AZ + EFS/S3)** và kịch bản chuyển DB có ghi (**Binlog Replication / CDC**). | Sơ đồ mở rộng + bảng so sánh chi phí cùng tiêu chí giữa IaaS 1 VM vs S3+CDN vs HA 2 VM. |

---

## MỤC 4: "Đắp Thịt" Triển Khai Hạ Tầng Thật Trên AWS EC2 / Linux VM (6 Lớp Từ Ngoài Vào Trong)

Nếu thầy hỏi: ***"Đưa cho em 1 tài khoản AWS thật (hoặc 2 VM Ubuntu thật), em dựng Web S1 an toàn từng bước thế nào?"***

1. **Mạng ảo (`VPC` & `Subnet`):** Tạo 1 VPC riêng (`10.0.0.0/16`), chia **Public Subnet** (nối Internet Gateway để đặt Web S1 / ALB) và **Private Subnet** (không có IP công khai, dành sẵn nếu sau này mở rộng Backend/DB nội bộ).
2. **Tường lửa (`Security Group` — mặc định chặn hết, mở tối thiểu):**
   - `443 (HTTPS)` → mở cho `0.0.0.0/0` (khách ngoài Internet).
   - `80 (HTTP)` → mở chỉ để **tự động chuyển hướng (301 Redirect) sang `443`**.
   - `22 (SSH)` → **chỉ mở cho đúng IP tĩnh trụ sở MPL (`<IP_trụ_sở>/32`)**, dùng **SSH Key**, tắt đăng nhập mật khẩu (`PasswordAuthentication no`).
   - Chặn sạch mọi cổng nội bộ (`8080`, `3306` MySQL, `445` SMB).
3. **Web Server thật (`Nginx` + `HTTPS/TLS`):**
   - Dùng **Nginx** thay `http.server` Python (xử lý hàng nghìn kết nối tĩnh cực nhẹ, hỗ trợ nén **Gzip/Brotli**, **HTTP Cache**, và **Rate Limiting** chống spam/DDoS nhẹ).
   - Cài chứng chỉ **TLS/HTTPS** miễn phí bằng **Let's Encrypt (Certbot)** có tự động gia hạn.
4. **Quyền tiến trình & Tự bật khi reboot (`systemd`):**
   - Thư mục Web (`/var/www/mpl`) chỉ cấp quyền **đọc** cho tài khoản dịch vụ `www-data` (`chmod 644` file / `755` thư mục), **cấm chạy Web bằng `root`**.
   - Bật **`systemctl enable nginx`** qua `systemd` để sau khi reboot VM, dịch vụ tự động hoạt động lại.
5. **Chuyển hướng thật qua DNS (`Route 53`) — Mẹo hạ TTL cực ăn điểm:**
   - **Từ 1–2 ngày TRƯỚC giờ chuyển đổi (Cutover)**, chủ động **hạ chỉ số TTL (*Time To Live*)** của bản ghi `A` (trỏ `mpl.vn` về IP) từ `3600 giây` xuống còn **`60 giây`**.
   - Nhờ vậy, khi đổi IP sang Cloud mới (hoặc cần quay lui về IP cũ), người dùng toàn cầu chỉ mất ~1 phút để nhận IP mới thay vì kẹt trong DNS cache cũ cả tiếng đồng hồ!
6. **Sao lưu & Diễn tập phục hồi thật (`Backup & Restore`):**
   - Chạy **cron job** hằng đêm nén `/var/www/mpl` + `/etc/nginx/` đẩy sang kho **Amazon S3** (bật mã hóa + *Versioning*, tách rời ổ đĩa EBS của VM — **không coi Snapshot cùng ổ là bản sao lưu độc lập duy nhất**).
   - Định kỳ **diễn tập Restore** ra máy/thư mục sạch, kiểm tra **cả mã băm SHA-256 lẫn phân quyền file (`chmod/chown`)** — *phục hồi đúng nội dung nhưng sai quyền (ví dụ bị lộ file quản trị hoặc Web không đọc được) vẫn chưa đạt!*

---

## MỤC 5: "Đắp Thịt" Chịu Tải, HA (Sẵn Sàng Cao), 2 Bẫy Tầng-2 & Đo Hiệu Năng

### 5.1. Kiến trúc HA thật & Cách ALB hoạt động
```text
[Khách hàng] ──► [CloudFront CDN (gánh 80–90% tải tĩnh ở biên)]
                         │ (cache miss)
                         ▼
                 [ALB — Application Load Balancer (HTTPS 443)]
                    ├── Target Group + Health Check (GET /health mỗi 10s)
                    ├──► [VM Web 1 — AZ 1]  ◄──┐ Auto Scaling Group
                    └──► [VM Web 2 — AZ 2]  ◄──┘ (tự thêm VM khi CPU > 70%)
```
- **ALB** chia tải vào **Target Group** và định kỳ gọi **Health Check (`/health`)**. Nếu VM 1 ở AZ 1 lỗi 2–3 lần liên tiếp (*Unhealthy*), ALB lập tức loại VM 1 khỏi vòng chia tải và đẩy 100% khách sang VM 2 ở AZ 2; đồng thời **Auto Scaling Group** tự dựng VM mới thay thế VM 1!

### 5.2. 2 BẪY TẦNG-2 CỰC ĐẮT GIÁ (Xoáy ngay vào câu trả lời hôm bảo vệ của anh!)

- **Bẫy 1 (Khi dùng `CDN + Cache`):** *"Lúc trụ sở đẩy 50 vận đơn mới lên Cloud, CDN vẫn giữ bản `shipments.json` cũ trong cache thì khách toàn xem dữ liệu cũ à? Xử lý thế nào?"*
  - **Đáp án 10 điểm:**
    1. Đặt **`Cache-Control: public, max-age=60`** (TTL ngắn 30–60 giây) riêng cho file dữ liệu `shipments.json` để dữ liệu tự làm mới nhanh mà CDN vẫn gánh được hàng chục nghìn lượt xem mỗi phút.
    2. Ngay khi script đẩy bản mới lên xong, gọi tự động lệnh **Cache Invalidation** (xóa cache chủ động trên CloudFront cho đường dẫn `/data/shipments.json`).
    3. Với tài nguyên tĩnh ít đổi (CSS/JS/ảnh) thì gắn số phiên bản vào tên file (`app.v2.js` — *cache busting*) để cache dài hạn mà đổi tên là cập nhật ngay.

- **Bẫy 2 (Khi dùng `2 VM + ALB + 2 AZ`):** *"Có 2 VM ở 2 AZ sau ALB, mỗi lần cập nhật em `scp` từng con à? Lỡ VM 1 xong trước, VM 2 chưa xong thì khách F5 lúc ra đơn mới lúc ra đơn cũ thì sao?"*
  - **Đáp án 10 điểm:** Khi chạy từ 2 VM trở lên sau ALB, phải thiết kế **tầng Web không lưu dữ liệu cục bộ (*Stateless Web Tier*)**:
    1. Đặt thư mục nội dung Web trên **1 kho lưu trữ dùng chung** (như **Amazon EFS** gắn chung cho cả 2 VM, hoặc để Web tĩnh trên **Amazon S3 + CloudFront** đọc từ 1 nguồn duy nhất).
    2. Hoặc triển khai qua **CI/CD kiểu Blue-Green / Rolling**: tạo bản phát hành mới, kéo về kiểm khớp SHA-256 và `/health = 200` trên cụm mới trước rồi ALB mới chuyển lưu lượng sang đồng loạt!

### 5.3. Đo hiệu năng chuẩn & Bài toán nút thắt cổ chai (*Bottleneck*)
- **Đo chuẩn:** Chạy ít nhất **3 mức tải đồng thời** (ví dụ 20 / 100 / 300 kết nối song song) bằng **k6 / wrk / JMeter**; ghi đủ **4 nhóm chỉ số**:
  1. **RPS / Throughput** (số yêu cầu xử lý mỗi giây).
  2. **Latency (`avg`, `p95`, `p99`)**: Phải xem **`p95/p99`** vì trung bình dễ giấu đi 5% khách bị treo nhiều giây!
  3. **Error Rate (%)** (tỷ lệ lỗi 5xx / timeout).
  4. **CPU, RAM, Disk I/O, Network** của máy chủ (và kiểm tra cả máy tạo tải kẻo chính máy tạo tải bị nghẽn trước!).
- **Tăng thêm Web Server (Scale Out) có chữa được mọi lỗi quá tải không?**
  - **KHÔNG!** Chỉ chữa được khi nghẽn ở tầng Web (như S1 tĩnh). Nếu là hệ thống động nghẽn ở **Database** (đầy CPU DB, khóa ghi, cạn *connection pool*), thêm 10 con Web Server chỉ bắn thêm gấp 10 lần truy vấn làm DB sập nhanh hơn → phải chữa bằng **tối ưu truy vấn/index, Redis Cache, Read Replica (tách đọc/ghi) hoặc Message Queue (hàng đợi)**!

---

## MỤC 6: "Đắp Thịt" Chuyên Sâu Phần SV3 (Toàn Vẹn Bảo Mật & Chuyển Dữ Liệu Thực Chiến)

### 6.1. SHA-256 vs HMAC / Chữ ký số (*Digital Signature*)
- **SHA-256 trần** (1 chiều — **mã băm**, không phải mã hóa!): chỉ chống **lỗi vô tình** (đứt mạng, hỏng đĩa, lỗi UTF-8, thiếu file). Nếu kẻ xấu có quyền sửa **cả file dữ liệu LẪN `_manifest.json`** bên trong `transfer.zip` thì SHA-256 trong zip vẫn khớp giả!
- **Giải pháp 2 lớp:**
  - Trong bài hiện tại: **không chỉ tin `_manifest.json` trong zip**, mà đối chiếu chéo `target_manifest.json` với **`source_manifest.json` lưu ở kênh riêng**.
  - Ở doanh nghiệp thật: dùng **HMAC-SHA256** (kèm khóa bí mật chung) hoặc **Chữ ký số (*Digital Signature* — trụ sở ký manifest bằng *Private Key*, Cloud xác minh bằng *Public Key*)** → không có Private Key của trụ sở thì hacker không bao giờ giả mạo được chữ ký!

### 6.2. So sánh 3 công cụ truyền dữ liệu lên Cloud (`scp` vs `rsync` vs `aws s3 sync`)
| Công cụ | Cơ chế | Điểm mạnh & Điểm yếu |
|---|---|---|
| **`scp`** (qua SSH) | Chép thẳng toàn bộ file/thư mục. | Đơn giản cho file nhỏ (`transfer.zip`). **Yếu:** Với `10 GiB` mà rớt mạng giữa chừng là phải gửi lại từ đầu, và mỗi lần cập nhật phải gửi lại cả `10 GiB`! |
| **`rsync`** (qua SSH) | So sánh chênh lệch từng khối (*delta*), chỉ gửi phần thay đổi, hỗ trợ `--partial` nối tiếp khi đứt mạng & `-c` kiểm checksum. | **Chuẩn nhất cho S1 (`10 GiB`) đẩy lên VM IaaS qua SSH** — tiết kiệm 90%+ băng thông và thời gian! |
| **`aws s3 sync`** (qua HTTPS/TLS) | Đồng bộ đa luồng (*multipart*) thẳng lên kho Object Storage Amazon S3 kèm kiểm checksum tự động. | Tối ưu nhất khi dữ liệu cực lớn hoặc dùng kiến trúc **S3 + CloudFront** / nhiều VM cùng kéo dữ liệu về. |

### 6.3. Nếu chuyển CSDL động có ghi liên tục (MySQL S2 `400 GiB`) — Chuyển & Quay lui thế nào?
- **Không dùng `mysqldump` 1 lần** vì khóa ghi để dump + truyền + nạp `400 GiB` sẽ làm ngừng kinh doanh nhiều giờ!
- **Quy trình giảm gián đoạn còn vài phút (*Near-Zero Downtime*):**
  1. **Nhân bản liên tục (*Binlog Replication / CDC / AWS DMS*):** Vừa chép 400 GiB ban đầu lên DB Cloud, vừa bám theo nhật ký **Binary Log** đẩy mọi giao dịch mới theo thời gian thực trong khi 80 nhân viên vẫn làm việc bình thường.
  2. **Cửa sổ Cutover ngắn (đêm khuya):** Khóa ghi (*read-only*) DB cũ 5–10 phút → chờ Replication đuổi kịp giao dịch cuối (`lag = 0`) → đối chiếu số bản ghi & checksum bảng → chuyển ứng dụng sang DB Cloud!
  3. **Quay lui không mất đơn mới (*Reverse Replication*):** Bật **nhân bản ngược từ DB Cloud về lại DB trụ sở** trong vài ngày đầu theo dõi → nếu DB Cloud lỗi phải quay lui về trụ sở, toàn bộ đơn hàng mới ghi ở Cloud đã nằm sẵn ở trụ sở!
- **Blue-Green vs Canary Release:**
  - **Blue-Green:** Chạy song song 2 bản cũ (Blue) và mới (Green), kiểm xong Green thì gạt 100% khách sang Green, giữ Blue để quay lui (giống bài Đề 10).
  - **Canary:** Đưa trước **5% → 20% → 50% → 100%** khách sang bản mới để theo dõi lỗi thực tế trước khi mở hết.

---

## MỤC 7: So Sánh Kiến Trúc Tối Ưu Chi Phí Hơn IaaS (Câu Hỏi Tầm Kiến Trúc Sư!)

Nếu thầy hỏi: ***"Ngoài đời với Web tĩnh chỉ đọc S1 (`10 GiB`, `100 GB` truyền ra/tháng), em có thuê 1 con EC2 hết `3,1 triệu/tháng` không?"***

| Tiêu chí | Phương án IaaS 1 VM (trong báo cáo — phục vụ mục tiêu học phần) | Phương án tối ưu ngoài đời: **Amazon S3 + CloudFront CDN** |
|---|---|---|
| **Chi phí Cloud / tháng** | **`64,75 USD`** (~`1,62 triệu VND`) | Chỉ khoảng **`5 – 12 USD`** (tiết kiệm **~80% tiền Cloud!**) |
| **Nhân công vá OS** | `4 giờ/tháng` (**`400.000 VND`**) | **~0 giờ** (không có OS hay VM phải vá!) |
| **HA & Chịu tải đột biến** | 1 VM = điểm lỗi đơn, dễ quá tải | **Tự có HA nhiều vùng + chịu hàng trăm nghìn RPS** |
| **Khi nào vẫn chọn IaaS?** | Khi cần kiểm soát OS, phần mềm cũ, hoặc phát triển thành Backend động phức tạp. | **Hạn chế:** S3 chỉ chạy được Web tĩnh (HTML/JS/JSON), không chạy được code Backend phía server! |

---

## MỤC 8: Ngân Hàng 16 Câu Hỏi "Thử Lửa Điểm A" & Lộ Trình Quyết Chiến

### 8.1. Lộ trình ôn cực hiệu quả (tối nay 22:30–02:00 + sáng mai)
- **Tối nay (22:30 – 23:30 — 1 tiếng):** Đăng ký form Ca chiều 23/12 trước! Sau đó đọc kỹ **Mục 2** + mở lướt 7 file trong `Code_da_format_de_doc/` để **không còn 1 dòng code nào mù mờ**.
- **Tối nay (23:30 – 01:00 — 1,5 tiếng):** Học thuộc bản chất **Mục 3 → Mục 7** (5 miếng thịt, triển khai EC2/Nginx/TTL, 2 bẫy tầng-2 CDN & 2 VM sau ALB, SHA-256 vs Chữ ký số, `rsync`, Binlog Replication/CDC, S3+CDN).
- **Tối nay (01:00 – 01:45 — 45 phút):** **Thi thử 1-kèm-1 với em** (em đóng vai thầy Nguyễn Xuân Dũng hỏi xoáy gắt 2 vòng liên hoàn, anh trả lời → em chấm sửa từng câu!) → **02:00 đi ngủ đủ giấc!**
- **Sáng mai (dậy sớm – trưa):** Ôn nhanh lại 16 câu dưới đây + làm thêm 1 vòng thi thử tốc độ cao 15 phút → ăn trưa gọn nhẹ rồi vào **Ca chiều 23/12** hốt chữ **`A`**!!

### 8.2. 16 Câu Hỏi "Thử Lửa Điểm A" (Kiểm tra xem mình trả lời trôi chảy được bao nhiêu/16!)

**Cấp 1 — Nền gốc toàn bộ 7 file code (Phải trả lời trong 10 giây):**
1. Khi trình duyệt gọi `GET 127.0.0.1:18080/data/shipments.json`, gói tin đi qua những file nào và tại sao đổi `route.json` không cần khởi động lại `cong_truy_cap.py`?
2. Phân biệt rõ khi nào Gateway trả **`HTTP 503`**, **`HTTP 502`**, **`HTTP 405`** và **`HTTP 404`**?
3. Tại sao `write_json` phải ghi file `.tmp` rồi gọi `os.replace`, và tại sao `manifest` phải gọi `.as_posix()`?
4. Trong `unpack()`, kể đủ **4 lớp bảo vệ** — đặc biệt dòng `dest.is_relative_to(target.resolve())` chống lỗ hổng gì?
5. Tại sao trong `chay_demo.py` thời gian gián đoạn lại quanh `2,093 s`, sao chênh 7ms với hiệu UTC (`2,100 s`), và sao không được gọi là RTO/SLA thật?

**Cấp 2 — Tự phản biện & Triển khai hạ tầng thật:**
6. Bài nhóm em chỉ là "khung xương" — nếu làm lại cho đạt 9–10 điểm, em bổ sung đúng **5 miếng thịt** nào?
7. Lên AWS EC2 / Linux VM thật, em cấu hình **VPC, Subnet, Security Group, Nginx + HTTPS, `systemd` và quyền thư mục** ra sao?
8. Trước khi cutover đổi IP trên **DNS (Route 53)**, cần làm thao tác gì từ 1–2 ngày trước để giảm thời gian gián đoạn (và hỗ trợ quay lui nhanh)? *(→ Hạ **TTL** xuống `60s`!)*
9. Làm sao chứng minh bản **Backup độc lập 20 GiB** thực sự cứu được hệ thống khi xảy ra sự cố? *(→ Diễn tập **Restore** sang nơi sạch, đo RTO và kiểm **cả SHA-256 lẫn quyền file**!)*

**Cấp 3 — Chịu tải, HA & 2 Bẫy Tầng-2:**
10. **ALB** kết hợp **Target Group, Health Check, 2 AZ và Auto Scaling** chống chết hệ thống như thế nào?
11. Dùng **CDN + Cache** cho Web tĩnh S1 — khi trụ sở đẩy 50 vận đơn mới lên, làm sao khách không bị xem dữ liệu cũ trong cache? *(→ TTL ngắn `max-age=60` + **Cache Invalidation** + versioned filename!)*
12. Nâng lên **2 VM ở 2 AZ sau ALB** — làm sao cả 2 VM luôn phục vụ đúng cùng 1 phiên bản dữ liệu khi cập nhật mà không bị lệch bản? *(→ Tách **Stateless**: kho chung **Amazon EFS** / **S3+CloudFront** hoặc CI/CD Blue-Green!)*
13. Đo hiệu năng cần đo những chỉ số nào? Tại sao phải xem **`p95/p99`** thay vì chỉ xem trung bình? Và **tăng thêm Web Server** có giải quyết được mọi lỗi quá tải không?

**Cấp 4 — Chuyên sâu SV3 & Tối ưu kiến trúc tầm điểm A:**
14. **SHA-256** trong bài có chống được hacker sửa đồng bộ cả `shipments.json` lẫn `_manifest.json` trong `transfer.zip` không? Nâng cấp thế nào? *(→ So kênh riêng `source_manifest` + nâng cấp **HMAC / Chữ ký số Private-Public Key**!)*
15. So sánh **`scp` vs `rsync` vs `aws s3 sync`** cho 10 GiB dữ liệu thật; và nếu phải chuyển **MySQL 400 GiB có 80 nhân viên ghi liên tục**, em chuyển và quay lui thế nào để không mất đơn mới? *(→ **Binlog Replication / CDC / AWS DMS** + **Reverse Replication**!)*
16. Với đúng Web tĩnh S1 của MPL, ngoài đời em chọn **EC2 IaaS** hay **Amazon S3 + CloudFront CDN**? So sánh chi phí, công sức vận hành, HA và khi nào vẫn phải dùng IaaS!
