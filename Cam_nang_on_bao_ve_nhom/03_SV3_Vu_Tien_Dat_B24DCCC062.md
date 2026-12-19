# 03 — Cẩm Nang Hiểu Sâu & Bảo Vệ Riêng Cho SV3: Vũ Tiến Đạt (B24DCCC062)

> **Đọc kèm bản tổng hợp cả nhóm:** [00_Huong_dan_chung_va_Bo_de_thuc_chien.md](./00_Huong_dan_chung_va_Bo_de_thuc_chien.md) *(bản này đã bao gồm trọn vẹn từ A–Z cho riêng Vũ Tiến Đạt để mở 1 file là đủ!)*

> **Hồ sơ học phần:** Nhập môn Công nghệ nền tảng (`RIPT1304` — mã môn học) — Lớp `RIPT1304-20261-01` — GVHD (Giảng viên hướng dẫn): Nguyễn Xuân Dũng  
> **Đề tài (Đề 10):** Thiết kế giải pháp chuyển đổi hạ tầng máy chủ doanh nghiệp lên Cloud (điện toán đám mây) — tình huống **MPL (Công ty Logistics Minh Phát — doanh nghiệp vận tải giả định)**  
> **Sinh viên:** **Vũ Tiến Đạt** — MSSV (Mã số sinh viên): **B24DCCC062** — Vai trò: **SV3 (Sinh viên số 3 — phụ trách di chuyển dịch vụ và đối chiếu tính toàn vẹn dữ liệu)**

---

## 0. Bảng Giải Nghĩa Toàn Bộ Chữ Viết Tắt (Đọc Trước Để Không Bị "Lú")

Bất cứ lúc nào đọc báo cáo hay nghe thầy hỏi gặp chữ viết tắt lạ, tra ngay 4 bảng này:

### Nhóm 1: Ký hiệu riêng của bài tập lớn Đề 10
| Viết tắt | Nghĩa đầy đủ & giải thích dễ hiểu |
|---|---|
| **MPL** | **Công ty Logistics Minh Phát** (*Minh Phát Logistics*) — tên doanh nghiệp vận tải **giả định** để làm bối cảnh bài tập lớn (có trong mục 3.1 của [Tài liệu tham khảo bối cảnh MPL.docx](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/08%20-%20Tài%20liệu%20tham%20chiếu/Tài%20liệu%20tham%20khảo%20bối%20cảnh%20MPL.docx)). |
| **HN, HP, BN** | 3 kho hàng giả định của MPL tại **Hà Nội, Hải Phòng, Bắc Ninh** (tổng 80 nhân viên). |
| **S1, S2, S3** | 3 dịch vụ (*Service 1, 2, 3*) tại trụ sở MPL: **S1** = Web công khai (chuyển lên Cloud), **S2** = Dữ liệu nghiệp vụ MySQL (giữ tại trụ sở), **S3** = Chia sẻ tập tin nội bộ SMB (giữ tại trụ sở). |
| **SV1 – SV4** | 4 thành viên nhóm: **SV1** Đặng Thái An (khảo sát, chọn Cloud), **SV2** Phạm Minh Đức (dựng đích & Gateway), **SV3** **Vũ Tiến Đạt** (di chuyển & kiểm toàn vẹn dữ liệu), **SV4** Trần Thị Lan Anh (chi phí, kiểm thử & quay lui). |
| **KT1 – KT5** | 5 ca **Kiểm thử** (*Test Case*): **KT1** (chụp mốc nguồn), **KT2** (chuyển sang đích & khớp dữ liệu), **KT3** (gây lỗi đích, quay lui về nguồn & đo giờ), **KT4** (bổ sung: chặn chuyển sang đích rỗng), **KT5** (bổ sung: sửa giả 1 mã băm để chứng minh phát hiện sai lệch). |
| **YC1 – YC4** | 4 **Yêu cầu** bắt buộc trong phiếu giao đề 10 của giảng viên. |
| **CV01 – CV03** | 3 mã **Công việc** cá nhân trong báo cáo cá nhân của từng sinh viên. |
| **MC01 – MC03** | 3 mã **Minh chứng** (file code, log, dữ liệu gốc) đi kèm để chứng minh đã làm thật. |
| **As-Is / To-Be** | **As-Is** = Kiến trúc **hiện trạng** (trước khi chuyển đổi); **To-Be** = Kiến trúc **mục tiêu** (sau khi chuyển đổi). |
| **WMS / OMS** | **Hệ thống quản lý kho** (*Warehouse Management System*) / **Hệ thống quản lý đơn hàng** (*Order Management System*) — phần mềm lõi trong tài liệu tham khảo cũ; nhóm đã **thu gọn** phạm vi demo về 1 trang Web tĩnh chỉ đọc cho đúng đề 10. |
| **Go / No-Go** | Quyết định **Cho phép chạy tiếp (Go)** hay **Dừng ngay không chuyển (No-Go)** khi có sai lệch dữ liệu hoặc đích chưa sẵn sàng. |
| **Cutover / Rollback** | **Cutover** = Thời điểm **bật công tắc chuyển khách** từ máy cũ (nguồn) sang máy mới (đích); **Rollback** = **Quay lui** đổi khách ngược lại về máy cũ khi máy mới gặp lỗi. |
| **Baseline** | **Bản chuẩn gốc** chụp trước khi làm gì (ở đây là `KT1_data.json` và `source_manifest.json`) để lát nữa mang ra so xem dữ liệu có bị sai lệch không. |

### Nhóm 2: Viết tắt về Cloud (Đám mây) & Ảo hóa
| Viết tắt | Nghĩa đầy đủ & giải thích dễ hiểu |
|---|---|
| **On-Premises** | **Tại chỗ / tại trụ sở** — tự mua máy chủ vật lý đặt trong phòng máy công ty. |
| **IaaS** | **Infrastructure as a Service** (*Hạ tầng như một dịch vụ*) — thuê máy ảo trần trên Cloud, mình tự lo hệ điều hành, cài Web, vá lỗi, backup. (Đây là mô hình nhóm chọn). |
| **PaaS** | **Platform as a Service** (*Nền tảng như một dịch vụ*) — nhà cung cấp lo sẵn hệ điều hành/nền tảng, mình chỉ đẩy code/nội dung lên chạy. |
| **SaaS** | **Software as a Service** (*Phần mềm như một dịch vụ*) — phần mềm làm sẵn dùng luôn (như Gmail, Google Drive), không phải quản trị máy chủ. |
| **Rehost / Retain** | 2 chiến lược trong khung **7Rs** của AWS: **Rehost** = "bê nguyên" dịch vụ sang môi trường mới (áp dụng cho Web S1); **Retain** = "giữ nguyên" ở chỗ cũ không chuyển (áp dụng cho S2 và S3). |
| **VM** | **Virtual Machine** (*Máy ảo*) — máy tính ảo chạy bên trong máy tính thật. |
| **vCPU / RAM / OS** | **vCPU** = lõi vi xử lý ảo (*virtual CPU*); **RAM** = bộ nhớ tạm; **OS** (*Operating System*) = hệ điều hành (như Windows, Linux). |
| **HA** | **High Availability** (*Tính sẵn sàng cao*) — có nhiều máy dự phòng để 1 máy chết thì hệ thống vẫn sống. (Bài mình chỉ thiết kế 1 VM, **chưa có HA**). |
| **SLA** | **Service Level Agreement** (*Cam kết chất lượng dịch vụ*) — ví dụ cam kết sống 99,9% thời gian. (Lab chỉ mô phỏng, **không phải SLA thật**). |
| **RTO / RPO** | **RTO** (*Recovery Time Objective* = thời gian gián đoạn tối đa chấp nhận được khi sự cố); **RPO** (*Recovery Point Objective* = lượng dữ liệu tối đa chấp nhận mất tính theo thời gian). |
| **AZ** | **Availability Zone** (*Vùng sẵn sàng độc lập* — trung tâm dữ liệu tách riêng điện/mạng của nhà cung cấp Cloud). |
| **AWS / EC2 / EBS / S3** | **AWS** (*Amazon Web Services* — hãng Cloud Amazon); **EC2** (dịch vụ thuê máy ảo của AWS); **EBS** (ổ đĩa khối gắn vào máy ảo EC2); **Amazon S3** (dịch vụ lưu trữ đối tượng/file tĩnh tách khỏi máy ảo — tránh nhầm với ký hiệu **S3** chia sẻ tập tin nội bộ của MPL!). |
| **ALB / Auto Scaling** | **ALB** (*Application Load Balancer* — bộ cân bằng tải chia lượng truy cập cho nhiều máy ảo Web); **Auto Scaling** (tự động bật thêm máy ảo khi đông khách và tắt bớt khi vắng khách). |
| **CDN / WAF** | **CDN** (*Content Delivery Network* — mạng phân phối nội dung đặt gần người dùng để gánh tải cho Web tĩnh); **WAF** (*Web Application Firewall* — tường lửa lọc truy cập xấu/chống quá tải ở lớp Web). |
| **Scale Up / Scale Out** | **Scale Up** (mở rộng dọc — nâng cấu hình 1 máy ảo to lên); **Scale Out** (mở rộng ngang — thêm nhiều máy ảo chạy song song sau ALB). |
| **On-Demand / Egress** | **On-Demand** (trả tiền thuê máy ảo theo từng giờ sử dụng thực tế, không cam kết dài hạn); **Egress** (lưu lượng truyền dữ liệu từ Cloud ra Internet — chiều này thường bị tính tiền theo GB). |
| **NIST (SP 800-145)** | **Viện Tiêu chuẩn và Công nghệ Quốc gia Mỹ** — nơi ban hành định nghĩa chuẩn mực quốc tế về IaaS/PaaS/SaaS mà báo cáo trích dẫn. |
| **TCO** | **Total Cost of Ownership** (*Tổng chi phí sở hữu*) — cộng toàn bộ tiền mua/thuê + vận hành + nhân sự + bảo trì trong nhiều năm. |

### Nhóm 3: Viết tắt về Mạng, Web & Bảo mật
| Viết tắt | Nghĩa đầy đủ & giải thích dễ hiểu |
|---|---|
| **IP / IPv4** | **Internet Protocol** (*Địa chỉ mạng của máy tính*, giống địa chỉ nhà). `127.0.0.1` là địa chỉ nội bộ (*loopback / localhost*) trỏ về chính máy mình đang ngồi. **Public IPv4** là địa chỉ công khai ngoài Internet. |
| **TCP / Port** | **TCP** (giao thức truyền dữ liệu tin cậy trên mạng); **Port** (*Cổng*, giống số phòng trong tòa nhà: `18080`, `18081`, `18082`, `8080`, `443`, `22`). |
| **HTTP / HTTPS / TLS** | **HTTP** (giao thức truyền tải trang Web không mã hóa — dùng trong lab); **HTTPS** (HTTP có mã hóa an toàn nhờ **TLS** — dùng khi chạy Internet thật ở cổng `443`). |
| **HTTP 200 / 404 / 405 / 502 / 503** | Mã trạng thái phản hồi Web: **200** = Thành công (*OK*); **404** = Không tìm thấy đường dẫn; **405** = Cấm ghi/POST vì Web chỉ đọc (*Method Not Allowed*); **502** = Gateway không gọi được backend (*Bad Gateway*); **503** = Dịch vụ tạm hỏng hoặc chưa sẵn sàng (*Service Unavailable*). |
| **URL** | **Uniform Resource Locator** (*Đường dẫn trang Web*, ví dụ `http://127.0.0.1:18080/health`). |
| **DNS / TTL** | **DNS** (*Domain Name System* — danh bạ đổi tên miền như `mpl.vn` sang địa chỉ IP); **TTL** (*Time To Live* — thời gian máy khách nhớ địa chỉ DNS cũ trước khi hỏi lại). |
| **VPN** | **Virtual Private Network** (*Mạng riêng ảo*) — đường hầm mã hóa để nhân viên ở 3 kho truy cập an toàn vào trụ sở. |
| **SMB** | **Server Message Block** — giao thức chia sẻ ổ đĩa/tập tin nội bộ trong mạng công ty (dịch vụ S3). |
| **SSH / SCP** | **SSH** (*Secure Shell* — điều khiển máy chủ Linux từ xa có mã hóa ở cổng `22`); **SCP** (lệnh chép file giữa 2 máy qua SSH). |
| **DB / CSDL / MySQL** | **DB** (*Database*) = **CSDL** (*Cơ sở dữ liệu*); **MySQL** là phần mềm quản trị CSDL của dịch vụ S2. |
| **API / GET / POST** | **API** (cổng giao tiếp cho máy gọi dữ liệu); **GET** = thao tác **đọc/lấy** dữ liệu; **POST** = thao tác **gửi/ghi** dữ liệu mới (bị chặn 405 trong demo). |
| **DDoS** | Tấn công từ chối dịch vụ phân tán (gửi lượng truy cập khổng lồ làm sập trang Web). |
| **WAN / NAT** | **WAN** (*Wide Area Network* — mạng diện rộng nối các chi nhánh/Internet); **NAT** (cơ chế cho máy ảo đi ra Internet qua máy chủ host). |
| **UTC / NTP** | **UTC** (*Giờ chuẩn quốc tế* — **giờ Việt Nam = UTC + 7 tiếng**); **NTP** (giao thức tự động đồng bộ giờ máy tính qua mạng). |

### Nhóm 4: Viết tắt về Dữ liệu, Code & Kiểm thử (Sát sườn SV3 Vũ Tiến Đạt)
| Viết tắt | Nghĩa đầy đủ & giải thích dễ hiểu |
|---|---|
| **SHA-256** | **Secure Hash Algorithm 256-bit** — thuật toán băm tạo ra **"dấu vân tay" dài 64 ký tự** duy nhất cho mỗi file; đổi 1 dấu chấm là ra chuỗi hoàn toàn khác. |
| **JSON / CSV** | **JSON** (file văn bản lưu dữ liệu cấu trúc dạng `{khóa: giá trị}` như `shipments.json`, `route.json`); **CSV** (file bảng dữ liệu ngăn cách bởi dấu phẩy, mở được bằng Excel như `test_results.csv`). |
| **HTML / JS** | **HTML** (ngôn ngữ tạo giao diện trang Web `index.html`); **JS** (*JavaScript* — đoạn mã chạy trên trình duyệt để gọi `/health` hiện chữ `source` hay `target`). |
| **CLI** | **Command-Line Interface** (*Giao diện dòng lệnh* — chạy lệnh gõ trong cửa sổ PowerShell/Terminal). |
| **UTF-8 / BOM** | **UTF-8** (bảng mã lưu chữ tiếng Việt có dấu không bị lỗi font); **BOM** (*Byte Order Mark* — 3 byte ẩn đầu file mà PowerShell 5.1 hay tự nhét vào làm Python đọc JSON bị lỗi). |
| **POSIX** | Quy chuẩn kiểu Linux/Unix — trong bài dùng `.as_posix()` để đổi dấu đường dẫn `\` của Windows thành `/` của Linux cho đồng nhất. |
| **CDC** | **Change Data Capture** (kỹ thuật ghi nhận và đồng bộ từng thay đổi mới của CSDL theo thời gian thực — dùng để trả lời câu hỏi mở rộng nếu sau này Web có ghi dữ liệu). |
| **ID / PID** | **ID** (*Identifier* — mã định danh duy nhất như `MPL-0001`); **PID** (*Process ID* — mã số của tiến trình đang chạy trong hệ điều hành). |
| **`:ro`** | Viết tắt của **Read-Only** (*Chỉ đọc*) khi gắn thư mục vào Docker container (`-v ...:/data:ro`) để Web không được tự sửa file. |
| **GiB vs GB** | **GiB** (*Gibibyte*, theo cơ số $1024^3$ byte — dùng cho RAM/ổ đĩa máy chủ); **GB** (*Gigabyte*, theo cơ số $1000^3$ byte — thường dùng cho băng thông mạng). |
| **PASS / FAIL** | **PASS** = Ca kiểm thử **Đạt**; **FAIL** = Ca kiểm thử **Không đạt / Phát hiện lỗi**. |

---

## 1. Bản Đồ Thư Mục `CUOIKI` & 2 Lưu Ý Quan Trọng Trước Khi Bảo Vệ

Trong thư mục `c:\Users\LOQ\Documents\CNNT\CUOIKI` hiện có **3 thư mục chính** và **2 file nén `.zip`**. Hiểu rõ bản nào là bản thật để không mở nhầm khi lên bảng:

| Thành phần trong `CUOIKI` | Vai trò thực tế | Trạng thái kiểm chứng |
|---|---|---|
| [Nộp giảng viên - Đề 10 MPL Logistics](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics) | **Bản nộp chính thức (mới nhất)**. Tên file Việt hóa rõ ràng (`chay_demo.py`, `thao_tac_di_chuyen.py`, `cong_truy_cap.py`, `may_chu_web.py`), đã điền đủ lớp `RIPT1304-20261-01`, MSSV Lan Anh `B24DCCC028`, có video trực tiếp 6 phút 56 giây. | **Đã xác nhận — Đã khôi phục đủ 4 file từ `.zip`, `kiem_tra_ho_so.py` báo `PASS` 112/112 file.** |
| [Nộp giảng viên - Đề 10 MPL Logistics.zip](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics.zip) | **File nén nộp bài chính thức** (29,5 MB, 113 mục bên trong). | **Đã xác nhận — Đủ 112/112 file khớp SHA-256 ngay từ đầu.** |
| [Bo_nop_De10_MPL](../Bo_nop_De10_MPL) + `.zip` | **Bản nháp cũ hơn** (tên file tiếng Anh: `demo.py`, `lab.py`, `gateway.py`, `service.py`; MSSV Lan Anh còn ghi tạm `B24DCCC0`). | **Đã xác nhận — `verify_submission.py` báo `PASS` 107 file**, nhưng chỉ để tham khảo, **không mở bản này khi bảo vệ**. |
| [tai_lieu_goc](../tai_lieu_goc) | Phiếu giao đề của giảng viên, mẫu báo cáo cá nhân, tài liệu bối cảnh tham khảo V2. | Tài liệu đầu vào gốc. |

> [!WARNING]
> **2 ĐIỀU NHỎ CẦN BIẾT ĐỂ KHÔNG BỊ BẤT NGỜ KHI THẦY HỎI:**
> 1. **Chữ ký & ngày ký trong file Word/Excel:** Mục 10 của [SV3 - Vũ Tiến Đạt.docx](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/02%20-%20Báo%20cáo%20cá%20nhân/SV3%20-%20Vũ%20Tiến%20Đạt.docx) ghi `Ngày ..... tháng ..... năm 2026`, và [Phiếu đóng góp 4 thành viên.docx](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/07%20-%20Phiếu%20đóng%20góp/Phiếu%20đóng%20góp%204%20thành%20viên.docx) / [Bảng xác nhận đóng góp.xlsx](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/07%20-%20Phiếu%20đóng%20góp/Bảng%20xác%20nhận%20đóng%20góp.xlsx) ghi `Chờ Vũ Tiến Đạt ký xác nhận`. Nếu buổi bảo vệ thầy yêu cầu in ra ký tay thì anh chuẩn bị ký trước.
> 2. **Tên hàm cũ sót lại trong Báo cáo nhóm:** Ở trang 11 mục `5.1.1` của [01 - Báo cáo nhóm đề 10.docx](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/01%20-%20Báo%20cáo%20nhóm%20đề%2010.docx) có ghi chữ `lab.route`. Nếu thầy hỏi "`lab.route` nằm ở đâu?", trả lời bình tĩnh: *"Đó là hàm `route()` trong file `Cong_cu/thao_tac_di_chuyen.py` — tên file cũ ở bản nháp trước khi Việt hóa là `lab.py`."*

---

## 2. Giải Ngố Toàn Bộ Dự Án Từ Con Số 0

### 2.1. Tóm tắt bài toán trong 30 giây

Hãy tưởng tượng **MPL (Công ty Logistics Minh Phát)** là một công ty vận tải giả định (3 kho Hà Nội `HN`, Hải Phòng `HP`, Bắc Ninh `BN`, 80 nhân viên) đang đặt **cả 3 dịch vụ (S1, S2, S3)** trên máy chủ vật lý tại trụ sở (*On-Premises*):

1. **S1 — Web công khai:** Trang tra cứu công khai cho khách hàng ngoài Internet xem (trạng thái vận đơn, file tải xuống). Nó **chỉ đọc** (*read-only*), chỉ lấy **bản trích xuất đã lọc** từ S2 (chỉ có 4 trường: `id` mã vận đơn, `warehouse` kho, `status` trạng thái, `published_at` mốc công bố — **không** có tên khách, địa chỉ, số điện thoại hay thanh toán) và **không kết nối trực tiếp vào MySQL (CSDL nghiệp vụ)**.
2. **S2 — Dữ liệu nghiệp vụ (MySQL + ứng dụng nội bộ):** Chứa dữ liệu nhạy cảm, nhân viên 3 kho truy cập qua VPN (mạng riêng ảo), có giao dịch ghi/sửa liên tục.
3. **S3 — Chia sẻ tập tin nội bộ (SMB — ổ đĩa dùng chung nội bộ):** Chứa chứng từ nội bộ liên kết chặt với S2.

**Vấn đề:** Nếu phòng máy hoặc đường mạng tại trụ sở gặp sự cố, trang Web công khai S1 cũng ngừng hoạt động theo.  
**Quyết định của nhóm:**
- **Chuyển S1 (Web công khai)** lên **Cloud IaaS (thuê máy ảo trần trên đám mây)** theo chiến lược **Rehost (bê nguyên dịch vụ sang môi trường mới, giữ nguyên hành vi HTTP)**.
- **Giữ lại S2 (DB — cơ sở dữ liệu nghiệp vụ) và S3 (SMB — chia sẻ file nội bộ)** tại trụ sở theo chiến lược **Retain (giữ nguyên tại chỗ)** vì đây là dữ liệu nhạy cảm, có ghi liên tục, chuyển lên sẽ phức tạp về bảo mật và đồng bộ ngoài phạm vi bài.
- **Demo thực nghiệm:** Vì đề không bắt buộc thuê Cloud thật, nhóm dựng **2 container Linux riêng biệt** trên cùng máy tính Windows (`source` = giả lập máy chủ trụ sở cũ, `target` = giả lập máy chủ Cloud IaaS mới) và một **cổng truy cập ổn định (Gateway)** để chứng minh 3 ca kiểm thử bắt buộc của đề:
  - **KT1 (Kiểm thử 1):** Nguồn đang chạy ngon lành, lấy chuẩn đối chiếu (*baseline*) gồm **200 vận đơn giả** trong **3 file**, tổng **27.882 byte**.
  - **KT2 (Kiểm thử 2):** Đóng gói dữ liệu (`transfer.zip`), chuyển sang Đích, kiểm tra từng byte và mã băm SHA-256 (dấu vân tay file) khớp 100%, rồi đổi hướng truy cập (*cutover*) sang Đích mà **người dùng không cần đổi địa chỉ URL (đường dẫn Web)**.
  - **KT3 (Kiểm thử 3):** Giả lập Đích gặp lỗi **HTTP 503 (dịch vụ tạm hỏng)**, phát hiện lỗi, tự kiểm tra Nguồn còn sống, **quay lui (*rollback*)** về Nguồn, kiểm tra lại dữ liệu khớp 100% và đo thời gian gián đoạn.
  - Cộng thêm **2 ca bảo vệ phụ**: **KT4 (Kiểm thử 4)** (cấm chuyển hướng sang Đích đang rỗng chưa có file) và **KT5 (Kiểm thử 5)** (cố tình sửa 1 mã băm trên bản sao manifest để chứng minh hệ thống phát hiện được dữ liệu bị sai lệch).

---

### 2.2. Từ điển thuật ngữ nền tảng (Giải thích bằng hình ảnh tòa nhà văn phòng)

| Thuật ngữ kỹ thuật | Hình ảnh đời thực (dễ nhớ, dùng thống nhất) | Áp dụng trong bài Đề 10 |
|---|---|---|
| **Server IP (Địa chỉ mạng máy chủ)** | **Địa chỉ tòa nhà văn phòng** | `127.0.0.1` (chính máy tính đang chạy lab); trong mô hình 2 VM (máy ảo) là `192.168.56.11` (Nguồn) và `.12` (Đích). |
| **Port (Cổng TCP)** | **Số phòng** trong tòa nhà (`22` = bảo vệ/SSH điều khiển từ xa, `443` = phòng HTTPS mã hóa) | `18080` = quầy lễ tân Gateway; `18081` = phòng Web Nguồn; `18082` = phòng Web Đích; `8080` = số phòng nội bộ bên trong mỗi container. |
| **Firewall / Security Group (Tường lửa)** | **Anh bảo vệ ngoài cửa**, chỉ cho khách vào đúng phòng được phép | Trên Cloud thiết kế: chỉ mở cổng `443` (HTTPS) cho Internet và mở `22` (SSH) cho đúng IP quản trị; cấm tuyệt đối Internet chọc vào DB (cơ sở dữ liệu) hoặc SMB (chia sẻ file). |
| **Docker Image (Ảnh đóng gói)** | **Chiếc đĩa game đóng hộp**, cài sẵn mọi thứ bên trong | `python:3.12-slim` — đĩa chứa sẵn Linux gọn nhẹ + Python 3.12. |
| **Docker Container (Bộ chứa chạy ứng dụng)** | **Chiếc máy đang chạy chiếc đĩa đó** | 2 container chạy độc lập: `mpl-...-source` và `mpl-...-target`, mỗi máy có tiến trình và mạng riêng (*namespace* riêng). |
| **Docker Volume (Ổ đĩa gắn vào container)** | **Chiếc ổ USB gắn ngoài**; cắm vào máy khác dữ liệu vẫn còn | `-v .../source:/data:ro` — gắn thư mục chứa 3 file web từ máy chủ Windows vào container ở chế độ **chỉ đọc (`:ro`)**, để bản thân tiến trình web không thể tự sửa/xóa dữ liệu. |
| **Reverse Proxy / Gateway (Cổng truy cập ngược — giống Nginx)** | **Cô lễ tân ở sảnh trước** chạy vào đúng phòng lấy đồ mang ra cho khách, khách không đi lang thang vào trong | File `cong_truy_cap.py` đứng ở cổng `18080`, nhìn tờ giấy `route.json` để quyết định sang phòng `18081` (source) hay `18082` (target) lấy dữ liệu trả về cho trình duyệt. |
| **Manifest (Bảng kiểm kê)** *(ánh xạ bổ sung)* | **Biên bản kiểm kê niêm phong** ghi rõ tên từng món, cân nặng (byte) và dấu vân tay niêm phong | `source_manifest.json` và `target_manifest.json` liệt kê đủ 3 file, số byte từng file và mã SHA-256. |
| **SHA-256 (Mã băm 256-bit)** *(ánh xạ bổ sung)* | **Dấu vân tay toán học duy nhất** dài 64 ký tự của một file | Chỉ cần đổi 1 dấu chấm trong file 27.005 byte, chuỗi SHA-256 sẽ biến đổi hoàn toàn thành chuỗi khác. |
| **Archive (`transfer.zip` — Gói nén)** *(ánh xạ bổ sung)* | **Thùng hàng đóng gói có niêm phong** kèm biên bản `_manifest.json` bên trong | Gói đóng toàn bộ 3 file web để mang từ phòng Nguồn sang phòng Đích. |
| **Health Gate (`/health` — Cổng kiểm tra sức khỏe)** *(ánh xạ bổ sung)* | **Cuộc gọi nội bộ kiểm tra phòng mới đã bật đèn và có hàng chưa** trước khi dẫn khách sang | Hàm `route()` luôn gọi `/health` trước; nếu không nhận được `HTTP 200` + `{"status": "ok"}` thì lập tức từ chối đổi đường dẫn. |

---

### 2.3. Chuyện gì xảy ra từ đầu đến cuối trong 1 lần chạy Demo? (Kể chuyện luồng hệ thống)

Bạn là một khách hàng đứng trước quầy lễ tân ở sảnh tòa nhà `127.0.0.1` phòng `18080` (`cong_truy_cap.py`) và hỏi xin danh sách 200 vận đơn (`GET /data/shipments.json`). Ban đầu, cô lễ tân liếc tờ giấy chỉ đường `route.json` thấy đang ghi phòng `18081` (container `source` — Web nguồn), nên chạy vào phòng đó mang ra bộ hồ sơ 200 vận đơn kèm con dấu đỏ `X-MPL-Instance: source` và mã `HTTP 200` (thành công), đồng thời lập biên bản niêm phong `source_manifest.json` (**KT1 — kiểm thử nguồn**). Trước khi chuyển nhà sang chi nhánh mới ở phòng `18082` (container `target` — Web đích), anh quản trị thử yêu cầu lễ tân đổi tờ giấy `route.json` sang `18082` khi phòng đó còn trống trơn, nhưng cánh cửa lập tức đóng sập: cuộc gọi kiểm tra `/health` nhận về mã `HTTP 503` (dịch vụ chưa sẵn sàng) kèm thông báo `{"error":"content not deployed"}` vì chưa có file `index.html`, nên hệ thống chặn đứng việc chuyển hướng và giữ nguyên tuyến về `18081` (**KT4 — Health Gate / Cổng kiểm tra sức khỏe**). Chỉ sau khi bộ phận vận chuyển đóng gói 3 file vào thùng `transfer.zip`, mang sang phòng `18082` giải nén, đối chiếu từng dấu vân tay SHA-256 khớp tuyệt đối với biên bản nguồn (và còn tự thử sửa giả một dấu vân tay trên bản sao để chắc chắn máy soi phát hiện được lỗi — **KT5**), cuộc gọi `/health` phòng `18082` mới báo `HTTP 200 / ok`; lúc này tờ giấy `route.json` mới được thay nguyên tử sang `18082`, và bạn vẫn đứng nguyên quầy `18080` bấm F5 mà đã nhận hàng có con dấu `X-MPL-Instance: target` với dữ liệu giống hệt từng byte (**KT2 — Cutover / Chuyển hướng**). Ngay sau đó, sự cố bất ngờ ập tới: ai đó đặt tấm biển hỏng `content.fault` trước cửa phòng `18082`, khiến mọi yêu cầu bạn gửi tới quầy `18080` đều bị phòng `18082` trả về mã `HTTP 503` (`{"error":"simulated target failure"}`) suốt khoảng 2 giây giữ lỗi chủ động trong phòng lab. Bộ giám sát lập tức ghi lại mốc lỗi đầu tiên vào `probes.csv`, gọi điện kiểm tra phòng cũ `18081` thấy vẫn sáng đèn (`HTTP 200`), rồi thay tờ giấy `route.json` quay ngược về `18081`; ngay lập tức quầy `18080` lại trả về `HTTP 200` với con dấu `X-MPL-Instance: source` và đủ 200 vận đơn y hệt ban đầu, khép lại chu trình với tổng thời gian gián đoạn quan sát khoảng `2,093` giây trong hồ sơ báo cáo (**KT3 — Rollback / Quay lui**).

---

### 2.4. Sơ đồ tổng quan kiến trúc & chuỗi kiểm thử

```mermaid
flowchart LR
    U["Trình duyệt / Máy khách (Client)"] -->|"Luôn giữ 1 URL 127.0.0.1:18080"| G["Cổng truy cập (Gateway) cong_truy_cap.py :18080"]
    R["Tệp route.json thay nguyên tử"] -.->|"Chỉ định máy phục vụ (backend)"| G
    G -->|"KT1 và KT3 sau quay lui (Rollback)"| S["Container NGUỒN (SOURCE) may_chu_web.py :18081"]
    G -->|"KT2 sau chuyển hướng (Cutover)"| T["Container ĐÍCH (TARGET) may_chu_web.py :18082"]
    S -->|"SV3: đóng gói transfer.zip + kiểm SHA-256"| T
    DB["S2 MySQL nghiệp vụ giữ tại trụ sở"] -.->|"Bản xuất đã lọc 4 trường"| S
    DB --- SMB["S3 Chia sẻ file nội bộ (SMB) giữ tại trụ sở"]
```

```mermaid
flowchart TD
    A["KT1: Nguồn chạy tốt, chụp chuẩn gốc (baseline) KT1_data.json + source_manifest.json"] --> B["KT4: Thử đổi route sang Đích rỗng -> Bị chặn vì /health trả HTTP 503"]
    B --> C["SV3 đóng gói transfer.zip -> giải nén sang Đích -> đối chiếu target_manifest == source_manifest"]
    C --> D["KT5: Sửa 1 mã SHA-256 trên bản sao manifest -> Xác nhận phát hiện sai lệch"]
    D --> E["KT2: Đích khỏe HTTP 200 -> Đổi route.json sang target -> KT2_data == KT1_data"]
    E --> F["KT3: Tạo cờ content.fault ở Đích -> HTTP 503 giữ 2s -> Kiểm nguồn khỏe -> Quay lui về source -> Đo gián đoạn"]
```

---

## 3. Hiểu Nhanh Phần Của 3 Bạn Còn Lại (Để Không Bị Hỏi Chéo)

Thầy có thể hỏi bất kỳ thành viên nào về kiến trúc chung. Dưới đây là "tờ phao trí nhớ" siêu gọn cho 3 vai trò còn lại:

### 3.1. SV1 (Sinh viên 1) — Đặng Thái An (`B24DCCC002`): Khảo sát, Phạm vi & Chọn IaaS
- **Vì sao chọn chuyển S1 (Web công khai) lên IaaS (hạ tầng máy ảo Cloud), giữ S2 (DB — cơ sở dữ liệu nghiệp vụ) và S3 (SMB — chia sẻ file nội bộ) ở trụ sở?**
  - S1 chỉ đọc, không gọi thẳng MySQL, không chứa thông tin cá nhân khách hàng, đóng gói & kiểm hash (mã băm) được, giữ nguyên nguồn cũ để quay lui an toàn.
  - S2 có dữ liệu nhạy cảm + giao dịch ghi liên tục (chuyển lên đòi hỏi đồng bộ phức tạp). S3 gắn chặt chứng từ với S2, không được mở SMB (ổ đĩa nội bộ) ra Internet.
- **So sánh IaaS / PaaS / SaaS theo chuẩn NIST SP 800-145 (Viện Tiêu chuẩn Mỹ):**
  - **IaaS (Hạ tầng như dịch vụ — thuê máy ảo trần):** tự quản OS (hệ điều hành), Web server, bảo mật OS, backup (sao lưu) -> quyền kiểm soát cao nhất, phù hợp học phần để chứng minh cấp phát tài nguyên, quyền OS, chuyển file; **nhược điểm** là tự vận hành vất vả hơn, không tự có HA (tính sẵn sàng cao — 1 VM vẫn là điểm lỗi đơn).
  - **PaaS (Nền tảng như dịch vụ):** nhà cung cấp quản OS, mình chỉ quản code/nội dung -> nhẹ gánh vận hành hơn nhưng phụ thuộc nền tảng nhà cung cấp.
  - **SaaS (Phần mềm như dịch vụ):** phần mềm dùng luôn -> ít quản trị nhất nhưng ít tùy biến, phụ thuộc tính năng sản phẩm.
  - **Mô hình trách nhiệm chung (AWS Shared Responsibility):** Nhà cung cấp lo hạ tầng vật lý/ảo hóa; doanh nghiệp **vẫn phải tự lo** OS (hệ điều hành), bản vá, firewall (tường lửa), dữ liệu, tài khoản, backup (sao lưu).
- **Cấu hình Cloud thiết kế (chưa triển khai thật):** 1 VM (máy ảo) gồm **2 vCPU (lõi ảo), 4 GiB RAM, 80 GiB đĩa** (OS 20 + Nội dung 10 + Log tạm 10 + Dự phòng 40) + **20 GiB backup (sao lưu) độc lập**. Giả định dữ liệu Web 10 GiB, tăng `0,5 GiB/tháng` -> sau 12 tháng = `10 + 12 × 0,5 = 16 GiB`.

### 3.2. SV2 (Sinh viên 2) — Phạm Minh Đức (`B24DCCC071`): Môi trường Đích, Gateway & Health Gate
- **2 file phụ trách:** [may_chu_web.py](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/06_Ma_nguon_va_chay_lai/Dich_vu/may_chu_web.py) và [cong_truy_cap.py](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/06_Ma_nguon_va_chay_lai/Dich_vu/cong_truy_cap.py).
- **Cơ chế cổng & nhận diện:** Gateway (cổng truy cập chung) nghe `127.0.0.1:18080`, Nguồn `18081`, Đích `18082`. Mỗi phản hồi đều gắn header (tiêu đề HTTP) **`X-MPL-Instance`** (`source` hoặc `target`) và `Cache-Control: no-store` (cấm trình duyệt lưu bộ nhớ đệm trang cũ để khi đổi máy chủ là thấy đổi ngay!).
- **Độ an toàn tối thiểu trong lab:** Chỉ cho phép `GET` (đọc) đúng 5 đường dẫn (`/`, `/index.html`, `/health`, `/data/shipments.json`, `/files/readme.txt`), mọi `POST` (ghi) đều trả **HTTP 405 (Cấm ghi — Read Only)**, đường dẫn lạ trả **404 (Không tìm thấy)**.
- **KT4 (Kiểm thử chặn đích rỗng — Health Gate):** Tiến trình/container đang chạy **chưa có nghĩa là dịch vụ sẵn sàng**. Đích rỗng không có `index.html` nên `/health` trả `503`, hàm `route()` từ chối chuyển, log ghi `unhealthy_target_cutover_rejected`.

### 3.3. SV4 (Sinh viên 4) — Trần Thị Lan Anh (`B24DCCC028`): Chi phí, Kiểm thử & Quay lui KT3
- **Bảng dự toán giả định** (lập ngày `16/11/2026`, quy ước `1 USD = 25.000 VND`, trước thuế, **không phải báo giá AWS**):
  - **7 khoản Cloud = 64,75 USD/tháng = 1.618.750 VND:** Compute — thuê máy ảo (730 giờ × 0,05 = 36,50), Đĩa 80 GiB (8,00), Backup 20 GiB (0,60), Truyền ra Internet 100 GB (10,00), Public IPv4 — địa chỉ IP công khai (3,65), DNS — tên miền (1,00), Log & giám sát (5,00).
  - **Cộng vận hành nội bộ:** Nhân sự vận hành Web (4 giờ × 100k = 400.000) + Hệ thống giữ lại S2/S3 (800.000) = **2.818.750 VND/tháng**.
  - **Cộng dự phòng 10% (281.875 VND):** **3.100.625 VND/tháng**.
  - **Chi phí chuyển 1 lần:** **1.200.000 VND** (8 giờ kỹ thuật 800k + chạy song song 300k + truyền dữ liệu 1 lần 100k).
  - **Tổng năm đầu:** `12 × 3.100.625 + 1.200.000 = 38.407.500 VND` — **cao hơn** giữ nguyên nội bộ (`1.950.000 × 12 = 23.400.000 VND`) đúng **15.007.500 VND**. **Tuyệt đối không nói lên Cloud là để tiết kiệm tiền!** Lợi ích là tách Web công khai khỏi phòng máy nghiệp vụ và có quy trình chuyển/quay lui kiểm soát được.
- **KT3 (Kiểm thử quay lui) & Đo gián đoạn:**
  - Dùng đồng hồ **`time.monotonic()`** (đồng hồ đếm tiến liên tục) để đo thời lượng (không bị nhảy giờ khi hệ điều hành chỉnh giờ NTP) và đồng hồ **UTC (giờ chuẩn quốc tế)** để ghi log truy vết (giờ Việt Nam = UTC + 7).
  - **Phân biệt 2 con số:**
    - `observed_outage_seconds` (**2,093 s** — gián đoạn quan sát): từ lúc phát hiện lỗi đầu tiên (`first_failure_utc`) đến lúc đọc thành công dữ liệu sau quay lui (`first_success_after_rollback_utc`).
    - `upper_bound_seconds` (**2,125 s** — cận trên quan sát): từ lần thành công cuối trước khi tiêm lỗi (`last_success_before_fault_utc`) đến lúc khôi phục xong — bao gồm luôn khoảng "mù" ~29ms giữa các nhịp kiểm tra (*probe*) 0,1 giây.
  - Có **2 giây giữ lỗi chủ động** (`intentional_fault_hold_seconds = 2`) để mắt thường nhìn thấy lỗi 503 -> **không phải SLA (cam kết dịch vụ) hay RTO (thời gian khôi phục mục tiêu) thật của Cloud**.

### 3.4. Bảng đối chiếu 4 lần chạy (TUYỆT ĐỐI KHÔNG TRỘN SỐ KHI TRẢ LỜI!)

| Hồ sơ / Video | Run ID (Mã lần chạy) | Môi trường | Gián đoạn quan sát | Cận trên | Ghi chú dùng ở đâu |
|---|---|---|---|---|---|
| [01_Docker_cua_bao_cao](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/05_Minh_chung_kiem_thu/01_Docker_cua_bao_cao/summary.json) | `20261116T163608_953213Z` | 2 container Linux | **2,093 s** | **2,125 s** | **SỐ CHÍNH TRONG BÁO CÁO NHÓM & 4 BÁO CÁO CÁ NHÂN** |
| [01 - Demo trực tiếp KT1-KT3.mp4](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/04%20-%20Video%20demo/01%20-%20Demo%20trực%20tiếp%20KT1-KT3.mp4) | `20261118T173319_517108Z` | 2 container Linux | **2,188 s** | **2,266 s** | Số trên màn hình video quay trực tiếp 6p56s |
| [02_Docker_cua_video_minh_hoa](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/05_Minh_chung_kiem_thu/02_Docker_cua_video_minh_hoa/summary.json) | `20261116T170342_097580Z` | 2 container Linux | **2,140 s** | **2,156 s** | Lần chạy để chụp 6 ảnh demo & clip minh họa |
| [03_Chay_cuc_bo](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/05_Minh_chung_kiem_thu/03_Chay_cuc_bo/summary.json) | `20261116T163440_724371Z` | 2 tiến trình local (cục bộ) | **2,063 s** | **2,094 s** | Chạy không cần Docker để test nhanh |

---

## 4. ĐÀO SÂU PHẦN CỦA VŨ TIẾN ĐẠT (SV3 — B24DCCC062)

### 4.1. Bản đồ công việc, đầu vào, đầu ra & minh chứng của em

```mermaid
flowchart LR
    SV1["SV1 Đặng Thái An: Chốt phạm vi dữ liệu công khai 4 trường"] --> SV3
    SV2["SV2 Phạm Minh Đức: Bàn giao 2 môi trường nguồn/đích và Gateway 18080"] --> SV3["SV3 VŨ TIẾN ĐẠT: CV01 Tạo seed + baseline, CV02 Pack/Unpack + kiểm manifest, CV03 So HTTP byte + KT5"]
    SV3 -->|"Bàn giao transfer.zip, 2 manifest khớp và KT1/KT2 chuẩn gốc"| SV4["SV4 Trần Thị Lan Anh: Chạy KT3 quay lui, so KT3 với KT1, lập bảng kiểm"]
```

- **3 mã công việc (`CV` = Công việc) trong [SV3 - Vũ Tiến Đạt.docx](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/02%20-%20Báo%20cáo%20cá%20nhân/SV3%20-%20Vũ%20Tiến%20Đạt.docx):**
  - **CV01:** Tạo 200 vận đơn giả (`MPL-0001` đến `MPL-0200`) và ghi nhận chuẩn gốc (*baseline*) `source_manifest.json` (3 file, 27.882 byte).
  - **CV02:** Đóng gói (`transfer.zip`), chuyển và giải nén sang thư mục đích mới, kiểm tra an toàn đường dẫn và đối chiếu `target_manifest.json` khớp 100% `source_manifest.json`.
  - **CV03:** Đối chiếu dữ liệu phản hồi HTTP qua Gateway (`KT1_data.json == KT2_data.json == KT3_data.json` từng byte, đủ 200 ID — mã vận đơn duy nhất) và chạy ca âm **KT5** (sửa 1 mã SHA-256 trên bản sao manifest -> xác nhận phát hiện sai lệch).
- **3 mã minh chứng (`MC` = Minh chứng) phải biết vị trí để mở trong 3 giây:**
  - **MC01 (Mã nguồn):** [thao_tac_di_chuyen.py](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/06_Ma_nguon_va_chay_lai/Cong_cu/thao_tac_di_chuyen.py) và [so_sanh_du_lieu_http.py](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/06_Ma_nguon_va_chay_lai/Cong_cu/so_sanh_du_lieu_http.py).
  - **MC02 (Archive — gói nén & Manifest — biên bản kiểm kê):** [transfer.zip](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/05_Minh_chung_kiem_thu/01_Docker_cua_bao_cao/transfer.zip), [source_manifest.json](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/05_Minh_chung_kiem_thu/01_Docker_cua_bao_cao/source_manifest.json), [target_manifest.json](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/05_Minh_chung_kiem_thu/01_Docker_cua_bao_cao/target_manifest.json).
  - **MC03 (Dữ liệu HTTP & ca âm KT5):** [KT1_data.json](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/05_Minh_chung_kiem_thu/01_Docker_cua_bao_cao/KT1_data.json), [KT2_data.json](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/05_Minh_chung_kiem_thu/01_Docker_cua_bao_cao/KT2_data.json), [KT3_data.json](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/05_Minh_chung_kiem_thu/01_Docker_cua_bao_cao/KT3_data.json), [negative_manifest.json](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/05_Minh_chung_kiem_thu/01_Docker_cua_bao_cao/negative_manifest.json).
- **Con số vàng SV3 bắt buộc thuộc nằm lòng:**
  - **3 file nội dung**, tổng **27.882 byte**:
    1. `data/shipments.json`: **27.005 byte** — SHA-256 bắt đầu bằng `59ca45c6...` (chứa **200 vận đơn** từ `MPL-0001` đến `MPL-0200`).
    2. `files/readme.txt`: **75 byte** — SHA-256 bắt đầu bằng `851e08b4...` (3 dòng giới thiệu dữ liệu giả).
    3. `index.html`: **802 byte** — SHA-256 bắt đầu bằng `71cf55f4...` (trang web có đoạn JS — JavaScript gọi `/health` để hiện `Dịch vụ: source | ok` hoặc `target | ok`).
  - Kiểm tra phép cộng: `27.005 + 75 + 802 = 27.882 byte`.
  - Mốc thời gian của SV3 trong run báo cáo (`20261116T163608_953213Z`): KT1 lúc `16:36:11.496 UTC`, KT5 lúc `16:36:11.567 UTC`, KT2 lúc `16:36:11.668 UTC` (cộng 7 tiếng = `23:36` giờ Việt Nam).

---

### 4.2. Mổ xẻ từng dòng code trong `thao_tac_di_chuyen.py` (86 dòng — File xương sống của Vũ Tiến Đạt)

File [thao_tac_di_chuyen.py](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/06_Ma_nguon_va_chay_lai/Cong_cu/thao_tac_di_chuyen.py) chỉ dùng **thư viện chuẩn của Python** (`argparse`, `hashlib`, `json`, `os`, `zipfile`, `pathlib`, `urllib.request`) — không cài thêm bất kỳ gói ngoài nào. Nó gồm **6 hàm lõi** + **bộ lệnh dòng lệnh (`main`)**:

#### Hàm 1: `write_json(path, value)` (Dòng 6–10) — Ghi file nguyên tử (*Atomic Write*)
```python
def write_json(path,value):
    path=Path(path); path.parent.mkdir(parents=True,exist_ok=True)
    tmp=path.with_name(path.name+'.tmp')
    tmp.write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    os.replace(tmp,path)
```
- **Chức năng:** Ghi dữ liệu JSON (dạng văn bản cấu trúc) ra file một cách an toàn.
- **Điểm đắt giá để ghi điểm với thầy:** Không ghi thẳng đè vào `path` mà ghi hết ra file tạm `.tmp` trước, rồi mới gọi `os.replace(tmp, path)` để đổi tên thay thế trong 1 thao tác nguyên tử của OS (hệ điều hành).
- **Tại sao phải làm vậy?** Vì Gateway (`cong_truy_cap.py`) đọc `route.json` liên tục mỗi khi có khách vào. Nếu ghi trực tiếp, đúng lúc mới ghi được nửa file JSON mà Gateway đọc vào sẽ bị lỗi đọc JSON và trả lỗi **HTTP 502 (Bad Gateway — lỗi cổng trung gian)**. Dùng `os.replace` đảm bảo Gateway chỉ thấy bản cũ nguyên vẹn hoặc bản mới nguyên vẹn, không bao giờ thấy bản ghi dở!

#### Hàm 2: `seed(root)` (Dòng 11–26) — Sinh dữ liệu mẫu tất định (*Deterministic*)
```python
def seed(root):
    root=Path(root)
    if root.exists(): raise FileExistsError('Use a fresh root; existing content is never deleted')
    (root/'data').mkdir(parents=True); (root/'files').mkdir()
    rows=[{'id':f'MPL-{i:04d}','warehouse':['HN','HP','BN'][(i-1)%3],
           'status':['RECEIVED','IN_TRANSIT','DELIVERED'][(i-1)%3],
           'published_at':'2026-11-16T00:00:00+00:00'} for i in range(1,201)]
```
- **Chức năng:** Tạo 3 file (`data/shipments.json`, `files/readme.txt`, `index.html`) vào một thư mục hoàn toàn mới.
- **3 chi tiết cực hay dễ bị hỏi:**
  1. `if root.exists(): raise FileExistsError(...)`: **Cấm tuyệt đối ghi đè** thư mục có sẵn để tránh xóa nhầm dữ liệu thật.
  2. `MPL-{i:04d}` chạy `range(1, 201)` tạo đúng 200 mã từ `MPL-0001` đến `MPL-0200` (4 chữ số có số 0 đệm đầu). Phép chia lấy dư `(i-1)%3` luân phiên 3 kho `HN (Hà Nội) / HP (Hải Phòng) / BN (Bắc Ninh)` và 3 trạng thái `RECEIVED (Đã nhận) / IN_TRANSIT (Đang vận chuyển) / DELIVERED (Đã giao)`.
  3. `published_at` cố tình gán cứng `'2026-11-16T00:00:00+00:00'` chứ không dùng `datetime.now()`. Nhờ vậy dữ liệu mang tính **tất định (deterministic)**: ai chạy `seed` ở máy nào, ngày nào cũng ra y hệt 27.882 byte và đúng chuỗi SHA-256 `59ca45c6...`, rất dễ tái hiện và kiểm chứng! (Còn thời gian chạy thực tế của buổi demo được lưu ở trường `timestamp_utc` trong `evidence/`).

#### Hàm 3: `manifest(root)` (Dòng 27–32) — Lập biên bản kiểm kê SHA-256
```python
def manifest(root):
    root=Path(root)
    if not root.is_dir(): raise FileNotFoundError(root)
    files=[{'path':p.relative_to(root).as_posix(),'bytes':p.stat().st_size,
            'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
           for p in sorted(root.rglob('*')) if p.is_file()]
    return {'files':files,'file_count':len(files),'total_bytes':sum(x['bytes'] for x in files)}
```
- **Chức năng:** Quét đệ quy mọi file trong thư mục `root`, sắp xếp theo thứ tự cố định (`sorted`), tính 3 thông số cho mỗi file:
  1. `path`: Đường dẫn **tương đối** chuẩn dấu gạch chéo `/` (`.as_posix()` — chuẩn POSIX của Linux). **Tại sao dùng `.as_posix()`?** Vì Windows dùng `\` (`data\shipments.json`) còn Linux/container dùng `/` (`data/shipments.json`)! Chuẩn hóa về `/` để khi so manifest giữa Windows và Linux không bị báo lệch giả!
  2. `bytes`: Dung lượng chính xác từng byte (`p.stat().st_size`).
  3. `sha256`: Đọc toàn bộ byte gốc (`p.read_bytes()`) rồi băm bằng `hashlib.sha256(...).hexdigest()` thành chuỗi 64 ký tự hệ 16 (*hex*).

#### Hàm 4: `pack(root, archive)` (Dòng 33–39) — Đóng gói `transfer.zip` kèm biên bản
```python
def pack(root,archive):
    archive=Path(archive)
    if archive.exists(): raise FileExistsError(archive)
    m=manifest(root)
    with zipfile.ZipFile(archive,'x',zipfile.ZIP_DEFLATED) as z:
        for f in m['files']: z.write(Path(root)/f['path'],f['path'])
        z.writestr('_manifest.json',json.dumps(m,ensure_ascii=False))
    return m
```
- **Chức năng:** Lập manifest của thư mục nguồn, nén toàn bộ các file vào `transfer.zip` (nén chuẩn `ZIP_DEFLATED`) và **nhét thêm file `_manifest.json`** vào bên trong zip.
- **Chi tiết an toàn:** Mở zip với mode `'x'` (chỉ tạo mới, báo lỗi nếu đã tồn tại) kết hợp `if archive.exists()` -> **không bao giờ âm thầm ghi đè** một file `transfer.zip` cũ đã có sẵn.
- **Lưu ý quan trọng:** File `route.json` nằm ở ngoài thư mục `content/`, nên `pack` **chỉ đóng gói dữ liệu công khai**, không bao giờ gói nhầm cấu hình Gateway đi theo.

#### Hàm 5: `unpack(archive, target)` (Dòng 40–50) — Giải nén an toàn & tự kiểm chứng
```python
def unpack(archive,target):
    target=Path(target)
    if target.exists(): raise FileExistsError('Use a fresh target root')
    with zipfile.ZipFile(archive) as z:
        expected=json.loads(z.read('_manifest.json'))
        for name in z.namelist():
            if name=='_manifest.json': continue
            dest=(target/name).resolve()
            if not dest.is_relative_to(target.resolve()): raise ValueError('Unsafe archive path')
            dest.parent.mkdir(parents=True,exist_ok=True); dest.write_bytes(z.read(name))
    actual=manifest(target)
    if actual!=expected: raise ValueError('Transfer manifest mismatch; do not cut over')
    return actual
```
- **Đây là hàm "ăn điểm" nhất của Vũ Tiến Đạt!** Nó có **4 lớp bảo vệ liên tiếp**:
  1. **Cấm ghi đè đích có sẵn:** `if target.exists(): raise FileExistsError('Use a fresh target root')`.
  2. **Không giải nén file biên bản ra thư mục web:** `if name == '_manifest.json': continue` (để người dùng Internet không thấy file nội bộ `_manifest.json`).
  3. **Chống tấn công Zip Slip (*Path Traversal* — trèo ra ngoài thư mục):** `dest = (target/name).resolve()` rồi kiểm `if not dest.is_relative_to(target.resolve()): raise ValueError('Unsafe archive path')`. Ngăn file zip độc hại chứa tên file kiểu `../../Windows/System32/...` trèo ra ngoài thư mục `target` để ghi đè file hệ thống!
  4. **Tự kiểm toàn vẹn ngay sau giải nén:** Gọi lại `actual = manifest(target)` và so `actual != expected`. Nếu thiếu 1 file, thừa 1 file hay lệch đúng 1 byte thì lập tức ném lỗi `'Transfer manifest mismatch; do not cut over'` — chặn không cho chuyển hướng!

#### Hàm 6: `route(path, backend)` (Dòng 51–56) — Health Gate (Cổng kiểm tra sức khỏe) trước khi đổi route
```python
def route(path,backend):
    opener=build_opener(ProxyHandler({}))
    with opener.open(backend.rstrip('/')+'/health',timeout=2) as r:
        if r.code!=200 or json.load(r)['status']!='ok': raise ValueError('Backend unhealthy')
    write_json(path,{'backend':backend.rstrip('/')})
```
- `ProxyHandler({})`: Tắt HTTP proxy hệ thống để tránh yêu cầu tới `127.0.0.1` bị đẩy qua proxy công ty/VPN gây lỗi oan.
- Bắt buộc gọi `<backend>/health` trong vòng 2 giây. Chỉ khi HTTP là `200` **và** JSON có `status == 'ok'` thì mới gọi `write_json` thay `route.json` nguyên tử.

#### Phần `main()` (Dòng 58–86) — 7 lệnh CLI (dòng lệnh)
Hỗ trợ 7 lệnh con để chạy tay hoặc để `chay_demo.py` gọi: `seed` (tạo dữ liệu mẫu), `manifest` (lập biên bản SHA-256), `pack` (đóng gói zip), `unpack` (giải nén & kiểm), `compare` (so 2 manifest), `route` (đổi hướng có kiểm `/health`), `fault` (bật/tắt lỗi giả lập).
- Lệnh `compare`: đọc 2 file JSON manifest (`--left`, `--right`), so sánh tuyệt đối `if left != right: raise SystemExit('FAIL manifest mismatch')` (vì Python so 2 dictionary lồng nhau sẽ kiểm tra **từng khóa, từng phần tử danh sách, từng đường dẫn, từng số byte và từng chuỗi SHA-256**!).
- Lệnh `fault`: tạo hoặc xóa file cờ `<tên_thư_mục>.fault` (tức `content.fault` nằm **cạnh** thư mục `content/`, không nằm bên trong `content/` để không làm thay đổi manifest của `content/`!).

---

### 4.3. Mổ xẻ từng dòng code trong `so_sanh_du_lieu_http.py` (10 dòng — File thứ 2 của Vũ Tiến Đạt)

File [so_sanh_du_lieu_http.py](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/06_Ma_nguon_va_chay_lai/Cong_cu/so_sanh_du_lieu_http.py):
```python
x=Path(a.left).read_bytes(); y=Path(a.right).read_bytes()
lx=json.loads(x); ly=json.loads(y)
assert len(lx)==len(ly)==200, 'Expected 200 shipments'
assert len({r['id'] for r in lx})==len({r['id'] for r in ly})==200, 'IDs must be unique'
assert x==y, 'FAIL: response bytes differ'
print('PASS: 200 unique IDs; exact bytes and SHA256 match', hashlib.sha256(x).hexdigest())
```
- **Tại sao phải kiểm đủ 3 dòng `assert` (khẳng định bắt buộc) thay vì chỉ 1 dòng?**
  1. `len(lx) == len(ly) == 200`: Đảm bảo không thiếu/thừa bản ghi.
  2. `len({r['id'] for r in lx}) == 200`: Đưa tất cả `id` (mã vận đơn) vào một tập hợp (`set`) để loại trùng — chứng minh 200 vận đơn có **200 mã khác nhau hoàn toàn** (loại trường hợp bị nhân đôi bản ghi cùng mã).
  3. `x == y`: So sánh **từng byte thô** của phản hồi HTTP nhận qua Gateway (chứng minh không chỉ giống về cấu trúc JSON mà không sai lệch dù chỉ 1 khoảng trắng hay ký tự UTF-8), sau đó in ra SHA-256 (`59ca45c66d9e1b4e6532946db72ab42e79412ba4ea0f7012df315fbdece78424`).

---

### 4.4. Hiểu nhanh 2 file dịch vụ liên quan (đặc biệt `cong_truy_cap.py`)

1. **[cong_truy_cap.py](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/06_Ma_nguon_va_chay_lai/Dich_vu/cong_truy_cap.py) (37 dòng — Gateway / Reverse Proxy — Cổng truy cập chung):**
   - Mỗi lần nhận `GET` (yêu cầu đọc), nó mở `route.json` đọc địa chỉ `backend` (máy phục vụ) mới nhất (nên khi đổi `route.json`, không cần khởi động lại Gateway!).
   - Chỉ cho phép 5 đường dẫn cố định (`['/', '/index.html', '/health', '/data/shipments.json', '/files/readme.txt']`); ngoài danh sách này trả **404 (Không tìm thấy)**.
   - Chuyển tiếp yêu cầu tới `backend` với `timeout=1` (chờ tối đa 1 giây), bắt cả trường hợp backend trả lỗi HTTP (`urllib.error.HTTPError` như `503`) để giữ nguyên mã `503` và tiêu đề `X-MPL-Instance` chuyển về cho người dùng.
   - Nếu không kết nối được backend (ví dụ container bị tắt hẳn), khối `except Exception` trả **HTTP 502 (Bad Gateway)** (`{"error":"backend unavailable"}`).
   - Mọi yêu cầu `POST` (gửi/ghi) đều bị chặn bằng **HTTP 405 (Read Only — chỉ đọc)**.
2. **[may_chu_web.py](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/06_Ma_nguon_va_chay_lai/Dich_vu/may_chu_web.py) (46 dòng — Web Server nguồn & đích):**
   - Kiểm tra 2 điều kiện lỗi theo thứ tự ưu tiên trên mọi yêu cầu `GET`:
     1. Nếu thấy file cờ `content.fault` ở thư mục cha -> lập tức trả **HTTP 503** (`simulated target failure` — giả lập đích lỗi), **không xóa dữ liệu**.
     2. Nếu chưa thấy `content/index.html` -> trả **HTTP 503** (`content not deployed` — chưa có nội dung) — đây là cơ chế giúp **KT4** chặn đích rỗng!
   - Nếu cả 2 ổn: `/health` trả `HTTP 200` + `{"status":"ok","instance":...}`; 3 URL dữ liệu đọc từ ổ đĩa và trả kèm header `X-MPL-Instance` + `Cache-Control: no-store`.
3. **Chi tiết hay trong [chay_demo.py](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/06_Ma_nguon_va_chay_lai/chay_demo.py) (dòng 53–57):**
   - Khi chạy `--engine docker`, container gắn thư mục dữ liệu bằng `-v <run/name>:/data:ro` (`:ro` = chỉ đọc). Chính máy host Windows thực hiện giải nén `unpack` vào `run/target/content` và đặt cờ `run/target/content.fault`, còn tiến trình Python bên trong container chỉ có quyền **đọc** qua volume mount đó — vừa đúng nguyên lý tối thiểu hóa quyền (*Least Privilege*), vừa giúp container nhìn thấy dữ liệu mới ngay lập tức mà không cần khởi động lại container!

---

## 5. Kịch Bản Thao Tác Trực Tiếp (Live Demo) Khi Bảo Vệ Phần SV3

> [!TIP]
> Theo rubric (thang điểm) trong [Phiếu giao đề của giảng viên.docx](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/08%20-%20Tài%20liệu%20tham%20chiếu/Phiếu%20giao%20đề%20của%20giảng%20viên.docx), phần **Cá nhân** chiếm **50/100 điểm** (`15đ` sản phẩm có bằng chứng + `15đ` giải thích & thao tác trực tiếp + `20đ` vấn đáp). Thao tác trực tiếp mượt mà là cách ăn chắc `15đ` nhanh nhất!

Mở PowerShell tại thư mục `c:\Users\LOQ\Documents\CNNT\CUOIKI\Nộp giảng viên - Đề 10 MPL Logistics` và thực hiện lần lượt **4 thao tác an toàn** (tuyệt đối không sửa file minh chứng gốc, chỉ thao tác vào thư mục tạm `$env:TEMP\demo_sv3`):

### Thao tác 1: Chứng minh 2 manifest (biên bản kiểm kê) nguồn & đích khớp 100% (KT1 → KT2)
```powershell
python 06_Ma_nguon_va_chay_lai/Cong_cu/thao_tac_di_chuyen.py compare --left "05_Minh_chung_kiem_thu/01_Docker_cua_bao_cao/source_manifest.json" --right "05_Minh_chung_kiem_thu/01_Docker_cua_bao_cao/target_manifest.json"
```
- **Kết quả kỳ vọng:** `PASS exact paths, sizes, and SHA-256 match`
- **Câu nói kèm theo:** *"Lệnh này đối chiếu đồng thời 3 đường dẫn tương đối, tổng 27.882 byte và cả 3 mã SHA-256 giữa nguồn và đích của lần chạy báo cáo."*

### Thao tác 2: Chứng minh dữ liệu HTTP qua Gateway khớp từng byte & đủ 200 ID (mã vận đơn) duy nhất
```powershell
python 06_Ma_nguon_va_chay_lai/Cong_cu/so_sanh_du_lieu_http.py --left "05_Minh_chung_kiem_thu/01_Docker_cua_bao_cao/KT1_data.json" --right "05_Minh_chung_kiem_thu/01_Docker_cua_bao_cao/KT2_data.json"
```
- **Kết quả kỳ vọng:** `PASS: 200 unique IDs; exact bytes and SHA256 match 59ca45c66d9e1b4e6532946db72ab42e79412ba4ea0f7012df315fbdece78424`

### Thao tác 3: Minh họa trực tiếp ca âm KT5 (Đổi 1 đoạn SHA-256 trên bản sao -> hệ thống chặn ngay!)
```powershell
$tmp = Join-Path $env:TEMP "demo_sv3"
New-Item -ItemType Directory -Force -Path $tmp | Out-Null
$bad = Join-Path $tmp "target_manifest_tampered.json"
$raw = [System.IO.File]::ReadAllText((Resolve-Path "05_Minh_chung_kiem_thu/01_Docker_cua_bao_cao/target_manifest.json"))
[System.IO.File]::WriteAllText($bad, $raw.Replace("59ca45c6", "00000000"), (New-Object System.Text.UTF8Encoding($false)))
python 06_Ma_nguon_va_chay_lai/Cong_cu/thao_tac_di_chuyen.py compare --left "05_Minh_chung_kiem_thu/01_Docker_cua_bao_cao/source_manifest.json" --right $bad
```
> [!NOTE]
> Dùng `[System.IO.File]::WriteAllText(..., UTF8Encoding($false))` thay vì `Set-Content -Encoding UTF8` vì PowerShell 5.1 tự chèn ký tự UTF-8 BOM (3 byte ẩn đầu file) làm `json.loads()` báo lỗi trước khi vào bước so hash.
- **Kết quả kỳ vọng:** `FAIL manifest mismatch` (mã thoát khác 0).
- **Câu nói kèm theo:** *"Em không sửa dữ liệu gốc mà chỉ sửa đúng 8 ký tự đầu SHA-256 trên một bản sao; số file vẫn là 3 và số byte vẫn là 27.882, nhưng bộ đối chiếu lập tức báo FAIL để dừng cutover."*

### Thao tác 4: Diễn tập tại chỗ `seed` → `pack` → `unpack` → thử ghi đè đích bị từ chối
```powershell
$demoDir = Join-Path $env:TEMP ("demo_sv3_" + (Get-Date -Format "HHmmss"))
python 06_Ma_nguon_va_chay_lai/Cong_cu/thao_tac_di_chuyen.py seed --root "$demoDir\src"
python 06_Ma_nguon_va_chay_lai/Cong_cu/thao_tac_di_chuyen.py pack --root "$demoDir\src" --archive "$demoDir\transfer.zip"
python 06_Ma_nguon_va_chay_lai/Cong_cu/thao_tac_di_chuyen.py unpack --archive "$demoDir\transfer.zip" --target "$demoDir\dst"
# Thử unpack đè lần nữa vào thư mục dst đã tồn tại -> phải báo lỗi FileExistsError!
python 06_Ma_nguon_va_chay_lai/Cong_cu/thao_tac_di_chuyen.py unpack --archive "$demoDir\transfer.zip" --target "$demoDir\dst"
```
- **Kết quả kỳ vọng:** 3 lệnh đầu thành công (in JSON 3 file, 27.882 byte); lệnh thứ 4 ném `FileExistsError: Use a fresh target root`.

### Nếu thầy yêu cầu chạy nguyên demo tương tác của cả nhóm:
```powershell
cd "c:\Users\LOQ\Documents\CNNT\CUOIKI\Nộp giảng viên - Đề 10 MPL Logistics\06_Ma_nguon_va_chay_lai"
python chay_demo.py --interactive
# Hoặc nếu đã mở Docker Desktop và đã tải sẵn image python:3.12-slim:
python chay_demo.py --engine docker --interactive
```
Mở trình duyệt vào đúng 1 địa chỉ `http://127.0.0.1:18080`, rồi bấm Enter lần lượt qua 3 mốc KT1 (thấy `source`) → KT2 (F5 thấy `target`) → KT3 (F5 thấy quay lại `source`) → Enter cuối để dừng sạch dịch vụ.

---

## 6. Bộ 18 Câu Hỏi Vấn Đáp Sát Sườn & Đáp Án Chuẩn (Ăn Trọn 20 Điểm Vấn Đáp)

### Nhóm A — Câu hỏi xoáy trực tiếp vào phần SV3 Vũ Tiến Đạt

**Câu 1: Em kiểm tra toàn vẹn dữ liệu bằng cách nào? Tại sao không đếm đủ 3 file và 200 dòng là xong?**  
> **Trả lời:** Vì đếm số file hoặc số bản ghi không phát hiện được nội dung bên trong bị thay đổi (ví dụ sai 1 chữ số trong trạng thái vận đơn, lỗi mã hóa UTF-8, hay 2 vận đơn trùng ID — mã vận đơn). Em kiểm tra theo **3 tầng**: (1) So `source_manifest.json` với `target_manifest.json` trên cả **đường dẫn tương đối, số byte và SHA-256 (mã băm dấu vân tay file)**; (2) So **từng byte thô** của dữ liệu HTTP trả về qua Gateway (`KT1_data.json == KT2_data.json == KT3_data.json`); (3) Đọc JSON kiểm tra đúng **200 phần tử và 200 mã ID duy nhất**.

**Câu 2: Trong hàm `unpack`, em đọc `_manifest.json` từ chính file `transfer.zip`. Vậy nếu kẻ tấn công sửa cả file dữ liệu lẫn `_manifest.json` trong file zip thì sao?**  
> **Trả lời (cực ghi điểm vì thẳng thắn & đúng bản chất):** Đúng ạ, bước tự kiểm trong `unpack` chỉ phát hiện lỗi hỏng file hoặc lỗi giải nén so với biên bản đi kèm trong gói. Để chống trường hợp cả file zip bị thay đổi đồng bộ, ở quy trình KT2 hệ thống **không tin mình `_manifest.json` trong zip** mà tạo riêng `target_manifest.json` sau giải nén rồi đem đối chiếu với `source_manifest.json` đã chụp ở phía nguồn từ trước (`assert m1 == m2`), cộng thêm đối chiếu `KT2_data.json` qua HTTP với `KT1_data.json`.

**Câu 3: Trong hàm `unpack` có dòng `dest.is_relative_to(target.resolve())`, dòng này để làm gì?**  
> **Trả lời:** Đó là kiểm tra chống lỗ hổng **Zip Slip (*Path Traversal* — trèo ra ngoài thư mục)**. Nếu một file zip chứa tên đường dẫn độc hại dạng `../../file_he_thong`, hàm `.resolve()` sẽ tính ra đường dẫn thật sau khi chuẩn hóa, và `is_relative_to` sẽ phát hiện nó nằm ngoài thư mục đích `target` rồi lập tức chặn với lỗi `Unsafe archive path`.

**Câu 4: Tại sao `seed` lại gán cứng `published_at` là `2026-11-16T00:00:00+00:00` mà không lấy giờ hiện tại?**  
> **Trả lời:** Em cố tình thiết kế bộ dữ liệu mẫu **tất định (*deterministic*)** để khi bất kỳ ai chạy lại `seed`, bộ dữ liệu luôn tạo ra y hệt 27.882 byte và cùng mã SHA-256 `59ca45c6...`, giúp dễ đối chiếu và tái lập kiểm thử. Còn mốc thời gian thực hiện demo thực tế được ghi riêng ở `timestamp_utc` trong các file log/evidence.

**Câu 5: Ca kiểm thử KT5 có làm hỏng file thật trong `transfer.zip` hay thư mục đích không?**  
> **Trả lời:** Dạ **không** ạ. Trong `chay_demo.py`, KT5 sao chép `target_manifest` trong bộ nhớ (`tampered`), đổi mã SHA-256 của file đầu tiên thành 64 chữ số `0`, rồi kiểm chứng phép so sánh phát hiện ra khác biệt mà **không làm hỏng bản đích hợp lệ** đang dùng cho KT2. Nhóm cũng đã ghi rõ trong mục giới hạn của báo cáo rằng bước nâng cao cần bổ sung ca sửa byte thật trên file/archive hoặc ngắt kết nối giữa chừng khi truyền.

**Câu 6: Tại sao trong `manifest()` lại dùng `.as_posix()`?**  
> **Trả lời:** Vì Windows dùng dấu gạch chéo ngược `\` (`data\shipments.json`) còn Linux/container dùng dấu `/` (`data/shipments.json`). Chuyển về chuẩn POSIX (`/`) giúp manifest sinh ở Windows và manifest sinh ở Linux luôn có đường dẫn giống hệt nhau, tránh báo lệch giả khi so sánh chéo hệ điều hành.

**Câu 7: Tại sao `seed`, `pack` và `unpack` đều từ chối chạy nếu thư mục/file đích đã tồn tại?**  
> **Trả lời:** Theo nguyên tắc an toàn vận hành (*Fail Fast* — dừng ngay khi điều kiện không an toàn, không phá hủy dữ liệu có sẵn). Nếu đích đã có dữ liệu mà ghi đè âm thầm, có thể lẫn file cũ với file mới làm sai lệch manifest hoặc mất dữ liệu đang chạy. Khi muốn thử lại, phải giải nén sang một thư mục sạch mới (`runs/<run_id>` mới) rồi mới trỏ dịch vụ sang.

**Câu 8: SHA-256 giữa nguồn và đích khớp 100% thì đã đủ kết luận hệ thống Web ở đích an toàn và bảo mật chưa?**  
> **Trả lời:** **Chưa ạ!** SHA-256 khớp chỉ chứng minh **tính toàn vẹn nội dung (*Integrity*)** — tức dữ liệu đích giống hệt dữ liệu nguồn. Nó **không** chứng minh phân quyền OS (hệ điều hành), tường lửa, HTTPS/TLS (mã hóa đường truyền), chống DDoS (tấn công quá tải) hay hiệu năng chịu tải.

---

### Nhóm B — Câu hỏi kiến trúc chung & tình huống thay đổi (hay rơi vào phần 20 điểm vấn đáp)

**Câu 9 (Kinh điển hay bị hỏi nhất!): Hiện tại Web chỉ đọc. Nếu công ty yêu cầu thêm tính năng cho khách tạo đơn hàng (ghi dữ liệu mới) trên Web Cloud thì giải pháp của nhóm phải thay đổi những gì?**  
> **Trả lời:** Lúc đó giả định lõi "Web chỉ đọc" bị phá vỡ, phải đánh giá lại toàn bộ từ đầu:
> 1. **Kiến trúc & Mạng (SV1/SV2):** Không thể chỉ xuất file JSON tĩnh một chiều nữa; Web Cloud cần kết nối an toàn (VPN — mạng riêng ảo + TLS — mã hóa đường truyền) về DB (CSDL) nghiệp vụ hoặc phải có tầng ứng dụng + hàng đợi/CSDL riêng trên Cloud.
> 2. **Di chuyển dữ liệu (SV3 — phần của em):** Không thể chỉ `pack/unpack` 1 lần file tĩnh; phải thực hiện **đóng băng ghi (*maintenance window* — khung giờ bảo trì)** hoặc dùng cơ chế **nhân bản dữ liệu liên tục (*DB Replication* / CDC — đồng bộ thay đổi theo thời gian thực)** rồi đồng bộ phần chênh lệch cuối và kiểm nhất quán giao dịch trước khi cutover (chuyển hướng).
> 3. **Quay lui (SV4):** Không thể chỉ đổi `route.json` ngược về nguồn là xong, vì nếu khách đã ghi đơn hàng mới ở Đích trước khi Đích lỗi, quay về Nguồn sẽ làm **mất đơn mới** hoặc lệch dữ liệu -> bắt buộc có kế hoạch đồng bộ ngược / hòa giải dữ liệu trước khi mở lại.

**Câu 10 (Câu hỏi chuẩn bị ghi thẳng trong Phiếu giao đề 10!): Chi phí nào dễ bị bỏ sót nếu chỉ so sánh giá thuê máy chủ (VM)?**  
> **Trả lời:** Trong bài nhóm em, giá thuê Compute (máy ảo) chỉ là **36,50 USD/tháng** (chưa tới 57% tiền Cloud). Nếu chỉ nhìn giá VM sẽ bỏ sót tới **10 nhóm chi phí**: (1) Ổ đĩa khối EBS (8 USD), (2) Backup độc lập (0,6 USD), (3) Băng thông truyền dữ liệu ra Internet (10 USD — rất dễ đội giá nếu tải tăng!), (4) Public IPv4 — địa chỉ IP công khai (3,65 USD), (5) DNS — tên miền (1 USD), (6) Log & giám sát (5 USD), (7) Nhân sự vận hành hằng tháng (400k), (8) Chi phí duy trì hệ thống giữ lại tại trụ sở S2/S3 (800k), (9) Chi phí chuyển đổi 1 lần & chạy song song (1,2 triệu), và (10) Dự phòng 10%, thuế VAT, giấy phép, HA (dự phòng sẵn sàng cao) nếu cần.

**Câu 11: Tại sao nhóm không chuyển luôn MySQL (S2) và chia sẻ file SMB (S3) lên Cloud cho đồng bộ?**  
> **Trả lời:** Không coi "lên Cloud" là chuyển bằng mọi giá. S2 chứa dữ liệu nghiệp vụ nhạy cảm có giao dịch ghi liên tục từ nhân viên 3 kho qua VPN (mạng riêng ảo); S3 chứa chứng từ nội bộ liên kết với S2 và dùng giao thức SMB (chia sẻ ổ đĩa nội bộ) vốn không nên phơi ra Internet. Giữ S2 và S3 tại chỗ (chiến lược **Retain**) giảm rủi ro lộ lọt dữ liệu, tránh thay đổi quy trình nhân viên và tránh bài toán đồng bộ giao dịch phức tạp vượt quá phạm vi thử nghiệm.

**Câu 12: Hai container Docker chạy trên cùng máy Windows của nhóm có chứng minh được hệ thống chịu tải tốt hay có tính sẵn sàng cao (HA) trên Cloud thật không?**  
> **Trả lời:** **Không ạ.** Nhóm ghi rất rõ trong báo cáo và trong `summary.json` (`cloud_deployed: false`, `vm_tested: false`): hai container trên cùng 1 máy host chỉ **mô phỏng sự tách biệt môi trường** (tách riêng tiến trình và mạng) để kiểm chứng **tính đúng của quy trình di chuyển, đối chiếu dữ liệu và quay lui**. Nếu máy host hỏng thì cả nguồn và đích đều tắt; bộ dữ liệu 27.882 byte cũng không đại diện cho tải 80 nhân viên hay 10 GiB dữ liệu thật.

**Câu 13: Khi đích lỗi (KT3), lỡ lúc đó Nguồn cũng bị lỗi theo thì hệ thống xử lý thế nào?**  
> **Trả lời:** Nhờ có **Health Gate (cổng kiểm tra sức khỏe)** trong hàm `route()`, trước khi chuyển `route.json` về nguồn, hệ thống vẫn gọi `source/health`. Nếu nguồn cũng lỗi (không trả `HTTP 200 / ok`), lệnh `route()` sẽ báo lỗi và **không tự động chuyển mù sang nguồn đang chết**. Lúc đó phải giữ trạng thái sự cố, ghi nhận chưa phục hồi và dùng phương án dự phòng là khôi phục từ bản sao lưu độc lập (*backup*).

**Câu 14: Trong `write_json` dùng file `.tmp` rồi `os.replace`, tại sao lại gọi là thao tác nguyên tử (*atomic*)?**  
> **Trả lời:** Vì đổi tên file trong cùng một hệ thống tập tin diễn ra tức thì ở mức quản lý tệp của OS (hệ điều hành). Gateway đọc `route.json` sẽ luôn đọc được toàn bộ nội dung cũ hoặc toàn bộ nội dung mới, không bao giờ đọc trúng file rỗng hay file JSON bị cắt dở giữa chừng khi đang ghi.

---

### Nhóm C — Câu hỏi về số đo, sự khác nhau giữa các lần chạy & việc sử dụng AI

**Câu 15: Gián đoạn 2,093 giây trong báo cáo có phải là RTO (thời gian khôi phục mục tiêu) cam kết nếu triển khai lên Cloud thật không?**  
> **Trả lời:** **Không ạ.** Con số `2,093` giây là kết quả đo trong phòng lab có **2 giây giữ lỗi chủ động** (`intentional_fault_hold_seconds = 2`) để quan sát rõ chuỗi HTTP 503; thời gian thực sự để kiểm nguồn, đổi `route.json` cục bộ và đọc lại dữ liệu chỉ khoảng ~93 mili-giây. Trên Cloud thật còn phụ thuộc thời gian phát hiện sự cố, thời gian lan truyền DNS (TTL — thời gian lưu nhớ tên miền) hoặc bộ cân bằng tải (*Load Balancer*) và quy trình phê duyệt của đội vận hành.

**Câu 16: Tại sao lại cần dùng cả `time.monotonic()` lẫn đồng hồ UTC?**  
> **Trả lời:** Đồng hồ **UTC (giờ chuẩn quốc tế)** để ghi dấu thời gian vào log/minh chứng cho dễ đối chiếu (cộng 7 tiếng ra giờ Việt Nam). Còn khi trừ hai mốc để tính thời lượng gián đoạn (`restored - firstbad`), phải dùng **`time.monotonic()`** (đồng hồ đếm tiến đều) vì nó không bị nhảy giờ hay ra số âm nếu hệ điều hành tự đồng bộ giờ mạng (NTP) đúng lúc đang đo.

**Câu 17: Tại sao trong Báo cáo nhóm ghi gián đoạn `2,093` giây, còn trong Video trực tiếp trên màn hình lại hiện `2,188` giây?**  
> **Trả lời:** Vì đó là **hai lần chạy (`Run ID`) hoàn toàn độc lập ở hai ngày khác nhau** và nhóm tuân thủ nguyên tắc trung thực, không bao giờ trộn số đo giữa các lần chạy:
> - Hồ sơ báo cáo dẫn lần chạy Docker ngày 16/11 (`20261116T163608_953213Z`) -> `2,093` giây (cận trên `2,125` giây).
> - Video demo trực tiếp quay ngày 18/11 (`20261118T173319_517108Z`) -> `2,188` giây (cận trên `2,266` giây).

**Câu 18: Nhóm có dùng AI không? Em tự làm và kiểm soát phần nào?**  
> **Trả lời:** Nhóm công khai minh bạch ở mục 7.2 báo cáo chung và mục 9 báo cáo cá nhân: AI hỗ trợ biên soạn cấu trúc tài liệu và dựng mã nền. Với vai trò SV3, em trực tiếp nắm và chịu trách nhiệm toàn bộ phần **tạo dữ liệu mẫu, đóng gói/giải nén an toàn, lập và đối chiếu manifest SHA-256, đối chiếu byte dữ liệu HTTP và ca kiểm tra sai lệch KT5**, đã tự kiểm tra mã nguồn, đối chiếu từng file minh chứng gốc và có thể thao tác chạy lại trực tiếp ngay lúc này.

---

## 7. Checklist 60 Giây Trước Khi Bước Vào Phòng Bảo Vệ

- [x] Đã khôi phục đủ 4 file từ [Nộp giảng viên - Đề 10 MPL Logistics.zip](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics.zip) và kiểm tra `python 06_Ma_nguon_va_chay_lai/Cong_cu/kiem_tra_ho_so.py` -> **`PASS 112/112`**!
- [ ] Mở sẵn 3 tab trong trình soạn thảo/VS Code: `thao_tac_di_chuyen.py`, `so_sanh_du_lieu_http.py`, và `source_manifest.json`.
- [ ] Mở sẵn 1 cửa sổ PowerShell trỏ đúng thư mục gốc hồ sơ và thử chạy trước 4 lệnh thao tác ở Mục 5.
- [ ] Ghi nhớ 5 con số ruột của SV3 & nhóm: **200 vận đơn** — **3 file** — **27.882 byte** (`27.005 + 75 + 802`) — **3.100.625 VND/tháng** (năm đầu **38.407.500 VND**) — **2,093 giây** (báo cáo) / **2,188 giây** (video trực tiếp).

---

## 8. Bộ Đề Thực Chiến Từ Nhóm Cùng Đề Đã Thi (Thầy Nguyễn Xuân Dũng Hỏi Gần 1 Tiếng!)

> [!IMPORTANT]
> **Phong cách hỏi của thầy (từ review thực tế nhóm vừa thi):**
> - Thầy **hỏi cả nhóm trước** (nhìn thẳng vào sơ đồ `02 - Kiến trúc sau chuyển đổi.png` và bảng chi phí), rồi **xoáy riêng từng cá nhân** theo đúng phần đã làm.
> - **Tuyệt đối không trả lời kiểu "phần chi phí / phần này bạn khác làm"** — vì phần kiến trúc chung và tối ưu hệ thống thầy tính vào điểm hiểu hệ thống của từng người!
> - Thầy **soi rất kỹ các con số giữa các báo cáo / bảng / video** xem có chỗ nào mâu thuẫn không.

### 8.1. 7 câu hỏi nóng hổi thầy VỪA hỏi nhóm cùng đề (Kèm đáp án ăn điểm tuyệt đối)

#### Câu thực chiến 1: "Sao em chọn 2 vCPU (4 GiB RAM, 80 GiB đĩa) mà không phải lớn hơn? Hiện trạng S1 đang là 4 lõi CPU, 8 GiB RAM cơ mà?"
> **Đáp án chuẩn:**
> 1. **Đúng bản chất tải:** Web S1 là **Web tĩnh chỉ đọc** (chỉ trả HTML, file JSON vận đơn đã lọc và tập tin tĩnh — **không chạy CSDL MySQL, không xử lý ghi/tính toán nặng**), nên mức dùng CPU/RAM rất nhẹ.
> 2. **Tránh lãng phí tiền thuê theo giờ (*Right-sizing*):** Máy vật lý 4 CPU / 8 GiB RAM ở trụ sở là phần cứng mua sẵn thường bị dư công suất. Lên Cloud IaaS phải trả tiền theo từng giờ VM (máy ảo) chạy (`730 giờ/tháng`), chọn cấu hình khởi điểm `2 vCPU / 4 GiB RAM` giúp không tốn tiền oan ngay từ đầu.
> 3. **Nguyên tắc Cloud:** Báo cáo mục 2.2 nêu rõ đây là **cấu hình khởi điểm ở mức thiết kế** — khi chạy thật sẽ giám sát CPU/RAM thực tế rồi mới nâng cấp nếu cần, đúng ưu điểm co giãn linh hoạt của Cloud.

#### Câu thực chiến 2: "Ví dụ lượng truy cập (*request*) tăng đột biến thì sao? Web có sập không hay xử lý thế nào?"
> **Đáp án chuẩn (thẳng thắn + có phương án nâng cấp):**
> - **Thừa nhận thẳng giới hạn của thiết kế hiện tại:** Hiện tại thiết kế chỉ có **1 VM duy nhất và chưa có ALB (bộ cân bằng tải) hay tự động mở rộng**, nên nếu lượng truy cập vượt quá sức chịu đựng của `2 vCPU / 4 GiB RAM` thì **phản hồi sẽ chậm dần, nghẽn kết nối hoặc trả lỗi 503/timeout (web bị treo/sập tạm thời)**. Báo cáo mục 2.2 đã ghi rõ *"Một VM là điểm lỗi đơn, chấp nhận trong phạm vi bài."*
> - **4 hướng xử lý khi nâng lên thực tế sản xuất:**
>   1. **Thêm CDN (*Content Delivery Network* — mạng phân phối nội dung, ví dụ CloudFront) + Cache:** Vì S1 là **web tĩnh chỉ đọc**, đẩy nội dung ra CDN sẽ gánh phần lớn lượt truy cập ngay ở biên mạng mà không dồn vào VM — đây là cách hiệu quả và tiết kiệm nhất!
>   2. **Mở rộng dọc (*Scale Up*):** Tăng cấu hình VM lên `4 vCPU / 8 GiB RAM` khi tải nền tăng bền vững.
>   3. **Mở rộng ngang (*Scale Out*) + ALB (bộ cân bằng tải) + Auto Scaling (tự thêm/bớt VM):** Chạy nhiều VM sau một ALB, đông khách tự mở thêm máy, vắng khách tự tắt bớt.
>   4. **Giới hạn tốc độ (*Rate Limiting*) / WAF (tường lửa ứng dụng):** Chặn lưu lượng bất thường hoặc tấn công DDoS (làm ngập truy cập).

#### Câu thực chiến 3: "Ô 'Nguồn Web cũ' trên sơ đồ sau chuyển đổi là như nào kia? Để làm gì, bao giờ tắt?"
> *(Chỉ vào ô góc dưới bên phải trong [02 - Kiến trúc sau chuyển đổi.png](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/03%20-%20Thiết%20kế%20và%20dự%20toán/02%20-%20Kiến%20trúc%20sau%20chuyển%20đổi.png))*
> **Đáp án chuẩn:**
> - **Nó là gì:** Chính là máy chủ Web S1 cũ tại trụ sở trước khi chuyển lên Cloud.
> - **Để làm gì:** Giữ chạy song song trong **giai đoạn theo dõi sau chuyển đổi (kỳ quay lui)** để nếu VM Cloud Đích gặp lỗi (như kịch bản **KT3** trả HTTP 503), ta có thể chuyển hướng truy cập quay về nguồn cũ ngay mà không bị đứt dịch vụ kéo dài.
> - **Tại sao ghi "Đóng thay đổi xuất bản":** Trong kỳ chạy song song phải tạm đóng việc xuất bản dữ liệu mới để đảm bảo dữ liệu trên Nguồn cũ và Đích mới giống hệt nhau — nếu phải quay lui thì khách không bị thấy dữ liệu bị lệch/cũ đi.
> - **Bao giờ tắt:** Chỉ dừng hẳn và thu hồi máy cũ sau khi Cloud mới đã vượt qua giai đoạn theo dõi ổn định (trong dự toán đã tính riêng `300.000 VND` tiền chạy song song ở chi phí chuyển đổi 1 lần).

#### Câu thực chiến 4: "Em có tính chi phí sao cho tối ưu nhất không?"
> **Đáp án chuẩn (2 vế — đã làm gì + tối ưu thêm ra sao):**
> - **Đã tối ưu trong bài:** (1) Chỉ chuyển S1 (Web chỉ đọc), giữ S2/S3 tại trụ sở để tránh tốn tiền thuê DB Cloud và truyền dữ liệu lớn; (2) Chọn cấu hình khởi điểm vừa phải `2 vCPU / 4 GiB` thay vì bê nguyên `4 CPU / 8 GiB`; (3) Tính đủ các khoản ẩn và nói thẳng tổng năm đầu (`38.407.500 VND`) cao hơn giữ nội bộ (`23.400.000 VND`) `15.007.500 VND` — không cố ép con số để kết luận "rẻ hơn".
> - **Nếu triển khai thật, tối ưu thêm bằng 3 cách:**
>   1. Mua gói cam kết 1–3 năm (**Reserved Instances / Savings Plans**) thay vì trả theo giờ *On-Demand* -> giảm khoảng 30–40% tiền Compute.
>   2. Vì S1 là **web tĩnh chỉ đọc**, thực tế doanh nghiệp có thể chuyển sang **Object Storage (như Amazon S3) + CDN** hoặc **PaaS** để bỏ hẳn tiền thuê VM chạy 24/7 (`36,50 USD/tháng`) và giảm nhân công quản trị OS (400k/tháng). *(Nhóm chọn IaaS ở bài này để đáp ứng mục tiêu học phần: quản trị OS, cấp tài nguyên, phân quyền và di chuyển máy chủ).*
>   3. Nén dữ liệu (Gzip/Brotli) và dùng cache để giảm tiền **băng thông truyền ra (`10 USD/tháng`)**; đặt hạn lưu log để tránh đội tiền **Log & giám sát (`5 USD/tháng`)**.

#### Câu thực chiến 5: "EC2 (máy ảo Cloud) kia tính phí như nào?"
> **Đáp án chuẩn:**
> - **Cơ sở:** Nhóm tham khảo **cấu trúc tính phí AWS EC2 On-Demand (trả theo giờ sử dụng)** và **Amazon EBS (ổ đĩa khối)**, nhưng toàn bộ đơn giá trong bảng ngày `16/11/2026` là **đơn giá giả định học tập**, không phải báo giá chính thức của AWS.
> - **Công thức Compute (máy ảo):** 1 tháng chạy 24/7 = **730 giờ** (`365 × 24 / 12`) × `0,05 USD/VM-giờ` = **`36,50 USD/tháng`**.
> - **Điểm quan trọng phải nói thêm:** Thuê EC2 không chỉ trả tiền Compute mà luôn phát sinh thêm các khoản tính riêng trên hóa đơn:
>   - **Ổ đĩa khối EBS:** `80 GiB × 0,10 USD/GiB-tháng = 8,00 USD` (tắt máy vẫn tính tiền đĩa).
>   - **Backup độc lập:** `20 GiB × 0,03 USD/GiB-tháng = 0,60 USD`.
>   - **Public IPv4 (IP công khai):** `730 giờ × 0,005 USD/IP-giờ = 3,65 USD`.
>   - **Data Transfer Out (Truyền dữ liệu ra Internet):** `100 GB × 0,10 USD/GB = 10,00 USD` (chiều vào thường miễn phí, chiều khách tải ra mới mất tiền).
>   - **DNS (`1,00 USD`) + Log/giám sát (`5,00 USD`)** -> Tổng Cloud = **`64,75 USD/tháng`** (`× 25.000 = 1.618.750 VND`).

#### Câu thực chiến 6: "Có ALB (Application Load Balancer — Bộ cân bằng tải) không?"
> **Đáp án chuẩn:**
> - **Dạ KHÔNG ạ.** Báo cáo mục 2.2 (trang 7) ghi rõ: thiết kế chỉ dùng **1 VM duy nhất**, chấp nhận là điểm lỗi đơn, **chưa có Load Balancer (ALB), chưa có nhiều AZ (vùng sẵn sàng) và chưa có cam kết SLA**.
> - Nếu chỉ có 1 VM phía sau thì gắn thêm ALB sẽ tăng chi phí cố định theo giờ mà vẫn chưa tạo ra HA (dự phòng sẵn sàng cao) thực sự.
> - Trong lab demo, file `cong_truy_cap.py` (Gateway — Reverse Proxy) chỉ **mô phỏng đầu truy cập ổn định** để chuyển tuyến giữa nguồn và đích lúc kiểm thử chuyển đổi/quay lui, **không phải ALB chia tải**. Nếu doanh nghiệp cần HA thì mới mở rộng sang **ALB + từ 2 VM ở 2 AZ khác nhau** và lập lại dự toán.

#### Câu thực chiến 7: "Data web (dữ liệu web) có đẩy lên Cloud không? Dùng dịch vụ / cơ chế nào?"
> **Đáp án chuẩn (tách rõ 2 loại dữ liệu để không mắc bẫy):**
> - **CÓ đẩy dữ liệu Web công khai**, nhưng **KHÔNG đẩy dữ liệu nghiệp vụ gốc (MySQL S2) hay ổ chia sẻ nội bộ (SMB S3)**:
>   - Chỉ đẩy **bản trích xuất tĩnh đã lọc sạch thông tin cá nhân khách hàng** (gồm `index.html`, `data/shipments.json` chỉ có 4 trường `id`, `warehouse`, `status`, `published_at`, và `files/readme.txt`).
> - **Dùng dịch vụ / cơ chế nào?**
>   - **Đẩy dữ liệu lên (Publishing):** Theo sơ đồ kiến trúc mục tiêu, đẩy từ trụ sở lên VM IaaS qua **SSH / SCP** (mã hóa, chỉ mở cổng SSH 22 cho IP quản trị). Trong lab, SV3 dùng `thao_tac_di_chuyen.py` đóng gói `transfer.zip` + đối chiếu manifest SHA-256.
>   - **Lưu trữ trên Cloud:** Lưu trên **ổ đĩa khối (Block Storage — ví dụ EBS 80 GiB)** gắn vào VM IaaS (Web chỉ có quyền đọc); bản sao lưu định kỳ đưa sang **kho Backup độc lập 20 GiB** (ví dụ Object Storage như Amazon S3 hoặc snapshot tách khỏi máy vận hành).
>   - **Phục vụ khách truy cập:** Web Server trên VM IaaS mở **HTTPS cổng 443** (lab dùng `may_chu_web.py` qua HTTP trên localhost).

---

### 8.2. Kiểm Toán 6 Chỗ Dễ Bị Thầy Hỏi "Sao Số Ở Đây Khác Số Ở Kia?" (Đã Kiểm Chứng Toàn Bộ Hồ Sơ)

Em đã rà soát chéo toàn bộ **7 file Word, bảng CSV, ảnh sơ đồ và log minh chứng** của nhóm anh: **hồ sơ nhóm mình KHÔNG có lỗi mâu thuẫn nội bộ giữa 4 báo cáo cá nhân và báo cáo nhóm** (cả 5 file đều khớp `27.882 byte`, `3.100.625 VND/tháng`, `38.407.500 VND/năm đầu`, `2,093 s / 2,125 s`, Run ID `20261116T163608_953213Z`). Tuy nhiên, có **6 cặp số khác nhau có chủ đích** mà thầy rất hay hỏi vặn — anh thuộc bảng này là bất khả chiến bại:

| Cặp con số thầy dễ hỏi | Chỗ thấy số A vs Chỗ thấy số B | Giải thích chuẩn (đọc là thuyết phục ngay) |
|---|---|---|
| **1. `4 CPU / 8 GiB / 120 GiB` vs `2 vCPU / 4 GiB / 80 GiB` vs `1 vCPU / 1 GiB / 10 GiB`** | Hiện trạng S1 (Mục 1.2) vs Cloud thiết kế (Mục 2.2) vs Lab 2 VM (Mục 2.2 & Hướng dẫn) | Ba môi trường khác nhau: (1) Máy vật lý cũ có sẵn ở trụ sở bị dư công suất; (2) Cấu hình khởi điểm tối ưu chi phí cho Web tĩnh trên Cloud; (3) Cấu hình nhỏ chỉ để dựng lab 2 VM mô phỏng chạy 27.882 byte. |
| **2. `3.100.625 VND/tháng` (Web tĩnh, 1 VM) vs `65 triệu/tháng` (WMS/OMS, 2 AZ)** | Báo cáo nhóm nộp (`01 - Báo cáo nhóm đề 10.docx`) vs Tài liệu tham khảo bối cảnh (`08 - Tài liệu tham chiếu/Tài liệu tham khảo bối cảnh MPL.docx`) | File ở thư mục `08` là **tài liệu bối cảnh tham khảo ban đầu** (mở rộng quá phạm vi đề 10). Nhóm chỉ kế thừa tên MPL, 3 kho, 80 nhân viên và **thu gọn phạm vi** về 1 Web chỉ đọc để kiểm chứng đủ YC1–YC4 và KT1–KT3 (ghi rõ tại Mục 1.1.1 báo cáo nhóm & Mục 6 báo cáo SV1). |
| **3. `2,093 giây` vs `2,188 giây` vs `2,140 giây` vs `2,063 giây`** | Báo cáo (`01_Docker_cua_bao_cao`) vs Video trực tiếp 6p56s vs Video minh họa (`02_Docker...`) vs Chạy cục bộ (`03_Chay_cuc_bo`) | **4 lần chạy (`Run ID`) khác nhau** ở các thời điểm/chế độ khác nhau. Nhóm giữ nguyên log gốc từng run, tuyệt đối không sửa hay trộn số đo giữa các lần chạy. |
| **4. Hiệu giờ UTC `13.797 - 11.697 = 2,100 s` vs `observed_outage_seconds = 2,093 s`** | Bảng mốc giờ UTC (Mục 6.1.1) vs `rollback_timing.json` | Thời lượng `2,093 s` tính bằng đồng hồ **`time.monotonic()`** (độ phân giải cao, không bị ảnh hưởng NTP), còn mốc UTC chỉ để đánh dấu log theo đồng hồ hệ thống Windows (độ phân giải ~15ms) nên chênh 7 mili-giây là bình thường. |
| **5. `27.882 byte` (~27 KB) vs `10 GiB` (16 GiB/năm) vs `80 GiB` đĩa** | Bộ dữ liệu mẫu chạy lab (Mục 4.3) vs Giả định doanh nghiệp & thiết kế đĩa Cloud (Mục 2.2) | `27.882 byte` chỉ là **dữ liệu mẫu nhỏ** để kiểm tính đúng quy trình di chuyển & hash trong lab. Còn `10 GiB` (+0,5 GiB/tháng) là giả định thiết kế doanh nghiệp để tính kích thước đĩa `80 GiB` (OS 20 + nội dung 10 + log 10 + dự phòng 40) và backup `20 GiB`. |
| **6. `12 × 3.100.625 = 37.207.500 VND` vs Tổng năm đầu `38.407.500 VND`** | Chi phí vận hành 12 tháng vs Tổng năm đầu (Mục 3.1) | Chênh đúng **`1.200.000 VND`** là **chi phí chuyển đổi một lần** (8 giờ kỹ thuật 800k + chạy song song 300k + truyền 1 lần 100k), được tách riêng để không cộng trùng vào 4 giờ vận hành định kỳ hằng tháng. |

