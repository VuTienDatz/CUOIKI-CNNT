# 02 — Cẩm Nang Bảo Vệ Riêng Cho SV2: Phạm Minh Đức (`B24DCCC071`)

> **Vai trò:** **SV2 (Sinh viên 2) — Chuẩn bị môi trường đích, cấu hình Gateway (cổng truy cập), cổng mạng và Health Gate (cổng kiểm tra sức khỏe)**  
> **Báo cáo cá nhân:** [SV2 - Phạm Minh Đức.docx](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/02%20-%20Báo%20cáo%20cá%20nhân/SV2%20-%20Phạm%20Minh%20Đức.docx)  
> **Đọc kèm tài liệu chung cả nhóm:** [00_Huong_dan_chung_va_Bo_de_thuc_chien.md](./00_Huong_dan_chung_va_Bo_de_thuc_chien.md) *(có bảng giải nghĩa toàn bộ chữ viết tắt và 7 câu thầy vừa hỏi nhóm cùng đề!)*

---

## 1. Bản Đồ Công Việc & Minh Chứng Của SV2 (Thuộc Trong 1 Phút)

| Mã | Nội dung chính | Sản phẩm / Minh chứng phải mở được trong 3 giây |
|---|---|---|
| **CV01** | Dựng 2 môi trường Web cô lập với tên định danh riêng (`source` và `target`). | **MC01 & MC02:** [may_chu_web.py](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/06_Ma_nguon_va_chay_lai/Dich_vu/may_chu_web.py), [container_inspect.json](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/05_Minh_chung_kiem_thu/01_Docker_cua_bao_cao/container_inspect.json). |
| **CV02** | Cấu hình Gateway (cổng truy cập ổn định `18080`), cổng dịch vụ (`18081`/`18082`) và cơ chế chuyển hướng bằng `route.json`. | **MC01 & MC03:** [cong_truy_cap.py](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/06_Ma_nguon_va_chay_lai/Dich_vu/cong_truy_cap.py), thư mục [Cau_hinh](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/06_Ma_nguon_va_chay_lai/Cau_hinh), [cutover_route.json](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/05_Minh_chung_kiem_thu/01_Docker_cua_bao_cao/cutover_route.json), [KT2_http.json](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/05_Minh_chung_kiem_thu/01_Docker_cua_bao_cao/KT2_http.json). |
| **CV03** | Kiểm tra sức khỏe đích trước khi chuyển hướng (**Health Gate**) và chặn đích rỗng (**KT4**). | **MC03:** [events.jsonl](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/05_Minh_chung_kiem_thu/01_Docker_cua_bao_cao/events.jsonl) (dòng `unhealthy_target_cutover_rejected`), hàm `route()` trong [thao_tac_di_chuyen.py](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/06_Ma_nguon_va_chay_lai/Cong_cu/thao_tac_di_chuyen.py). |

- **Liên kết với cả nhóm:** Nhận bảng IP/cổng/quyền từ **SV1** -> dựng 2 môi trường nguồn/đích và Gateway `18080` -> bàn giao endpoint cho **SV3** chuyển dữ liệu -> phối hợp **SV4** đổi route lúc diễn tập quay lui **KT3**.
- **Mốc kiểm chứng gắn với SV2 trong run báo cáo (`20261116T163608_953213Z`):** **KT4 từ chối đích rỗng lúc `16:36:11.527 UTC`**; **KT2 chuyển hướng sang `target` (cổng `18082`) đạt lúc `16:36:11.668 UTC`**.

---

## 2. Mổ Xẻ Từng Dòng Code Phần SV2 Phụ Trách

### 2.1. Bảng quy hoạch địa chỉ IP & Cổng (Thuộc lòng cả 2 chế độ!)

| Thành phần | Bản tự động / 2 Container Docker *(đã chạy, có log báo cáo)* | Bản 2 VM thủ công *(hướng dẫn, chưa chạy)* | Vai trò |
|---|---|---|---|
| **Gateway (Cổng truy cập chung)** | `127.0.0.1:18080` | `192.168.56.1:18080` (trên host) | Trình duyệt luôn giữ đúng 1 URL này trong cả KT1–KT3. |
| **SOURCE (Web Nguồn)** | Host `127.0.0.1:18081` → Container `:8080` | `192.168.56.11:8080` | Giả lập máy chủ trụ sở cũ. |
| **TARGET (Web Đích)** | Host `127.0.0.1:18082` → Container `:8080` | `192.168.56.12:8080` | Giả lập máy ảo Cloud IaaS mới. |

> **Nếu cổng `18080–18082` bị phần mềm khác chiếm:** Dùng tham số `--base-port 19080` (sẽ tự đổi thành Gateway `19080`, Nguồn `19081`, Đích `19082`).

---

### 2.2. Mổ xẻ `may_chu_web.py` (46 dòng — Máy chủ Web Nguồn & Đích)
File [may_chu_web.py](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/06_Ma_nguon_va_chay_lai/Dich_vu/may_chu_web.py) dùng `ThreadingHTTPServer` (xử lý đa luồng, thư viện chuẩn Python — chỉ để học tập, **không đưa thẳng lên Internet thật**):

1. **4 tham số khởi chạy:** `--root` (thư mục chứa file Web), `--instance` (tên `source` hoặc `target`), `--host` (`127.0.0.1` khi chạy local, `0.0.0.0` khi chạy trong container/VM để nhận kết nối ngoài loopback), `--port` (`8080` trong container).
2. **Hàm `reply(code, body, kind)` — gắn 2 header cực quan trọng:**
   - `X-MPL-Instance: source` (hoặc `target`): giúp người dùng & kịch bản kiểm thử biết chắc chắn máy nào đang trả dữ liệu mà không cần đổi URL.
   - `Cache-Control: no-store`: **cấm trình duyệt lưu bộ nhớ đệm (cache)** -> để khi đổi `route.json` từ `source` sang `target` rồi bấm F5, trình duyệt lập tức hiện dữ liệu mới chứ không hiện nhầm bản cũ trong cache!
3. **Thứ tự kiểm tra trong `do_GET()` (nhớ đúng thứ tự 4 bước!):**
   - **Bước 1 (Giả lập lỗi KT3):** Kiểm tra file cờ `root.parent / (root.name + '.fault')` (tức `content.fault` nằm **cạnh** thư mục `content/`). Nếu có -> lập tức trả **HTTP 503** `{"error":"simulated target failure"}` và **không xóa dữ liệu**.
   - **Bước 2 (Chặn đích rỗng KT4):** Kiểm tra `if not (root/'index.html').is_file():` -> trả **HTTP 503** `{"error":"content not deployed"}`. Đây là lý do container `target` dù đã bật lên chạy vẫn bị coi là **chưa sẵn sàng** cho đến khi SV3 giải nén dữ liệu xong!
   - **Bước 3 (Kiểm tra sức khỏe):** Nếu `path == '/health'` -> trả **HTTP 200** `{"status":"ok","instance":"..."}`.
   - **Bước 4 (Whitelist đường dẫn — chỉ cho đọc đúng 3 file):** Chỉ map đúng 4 URL (`/`, `/index.html`, `/data/shipments.json`, `/files/readme.txt`). Mọi đường dẫn khác trả **HTTP 404** (tránh đọc trộm file nhạy cảm ngoài thư mục Web).
4. **Chặn ghi:** Hàm `do_POST()` luôn trả **HTTP 405** `{"error":"read only"}` vì Web S1 chỉ đọc.

---

### 2.3. Mổ xẻ `cong_truy_cap.py` (37 dòng — Gateway / Reverse Proxy)
File [cong_truy_cap.py](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/06_Ma_nguon_va_chay_lai/Dich_vu/cong_truy_cap.py) đóng vai trò **cô lễ tân ở sảnh `18080`**:

1. **Đọc `route.json` động trên từng yêu cầu `GET`:**
   ```python
   backend = json.loads(route.read_text(encoding='utf-8'))['backend'].rstrip('/')
   ```
   -> **Ưu điểm lớn:** Mỗi khi đổi tuyến từ `18081` sang `18082` (hoặc quay lui về `18081`), **không cần khởi động lại Gateway**, chuyển hướng diễn ra tức thì!
2. **Tắt proxy hệ thống:** `urllib.request.build_opener(urllib.request.ProxyHandler({}))` để request nội bộ tới `127.0.0.1` không bị proxy công ty/VPN chặn nhầm.
3. **Danh sách trắng (Whitelist) 5 URL:** Chỉ chuyển tiếp `['/', '/index.html', '/health', '/data/shipments.json', '/files/readme.txt']`; đường dẫn lạ trả **404** ngay tại Gateway.
4. **Phân biệt chuẩn mã lỗi HTTP `503` vs `502`:**
   - Nếu backend còn sống nhưng trả lỗi HTTP (ví dụ `target` trả **503** vì `content.fault` hoặc thiếu `index.html`), khối `except urllib.error.HTTPError as e: res = e` vẫn đọc thân phản hồi và chuyển nguyên mã **503** + header `X-MPL-Instance` về cho khách.
   - Nếu backend chết hẳn / sập mạng / timeout quá 1 giây / không đọc được `route.json`, khối `except Exception` trả **HTTP 502 Bad Gateway** (`{"error":"backend unavailable"}`).
5. **Chặn ghi:** `do_POST()` trả **HTTP 405 Read Only**.

---

### 2.4. Mổ xẻ cơ chế Health Gate (`route()`) & Cô lập Docker

- **Hàm `route(path, backend)`** trong [thao_tac_di_chuyen.py](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/06_Ma_nguon_va_chay_lai/Cong_cu/thao_tac_di_chuyen.py) (dòng 51–56 — *lưu ý: trang 11 báo cáo nhóm còn chữ cũ `lab.route`, chính là hàm này!*):
  1. Bắt buộc gọi `backend + '/health'` (`timeout=2`).
  2. Chỉ khi nhận đúng `HTTP 200` **và** JSON có `status == 'ok'` mới gọi `write_json(path, {'backend': ...})`.
  3. `write_json` ghi ra file tạm `.tmp` rồi gọi **`os.replace(tmp, path)`** (thao tác nguyên tử — *atomic write*) để Gateway không bao giờ đọc trúng file `route.json` đang ghi dở gây lỗi **502**.
- **Cách dựng 2 Container Docker trong `chay_demo.py`:**
  - Dùng image `python:3.12-slim` (digest đã khóa trong README: `sha256:5e2bdb1b...`).
  - Lệnh: `docker run --rm --name mpl-...-source -p 127.0.0.1:18081:8080 -v .../Dich_vu:/app:ro -v .../source:/data:ro ...`
  - **2 ý ăn điểm:** (1) Mỗi container có **namespace mạng và tiến trình riêng**; (2) Gắn thư mục code `/app:ro` và dữ liệu `/data:ro` ở chế độ **chỉ đọc (`:ro`)** — tiến trình Web bên trong container không bao giờ tự sửa hay xóa được file (đúng nguyên tắc tối thiểu hóa quyền — *Least Privilege*).

---

## 3. Kịch Bản Thao Tác Trực Tiếp Của SV2 Khi Bảo Vệ

### Thao tác 1: Mở bằng chứng chứng minh 2 container riêng & KT4 chặn đích rỗng
- Mở [container_inspect.json](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/05_Minh_chung_kiem_thu/01_Docker_cua_bao_cao/container_inspect.json): chỉ rõ 2 container riêng (`...-source` gắn `18081->8080` và `...-target` gắn `18082->8080`), mount `:ro`.
- Mở [events.jsonl](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/05_Minh_chung_kiem_thu/01_Docker_cua_bao_cao/events.jsonl) và [cutover_route.json](../Nộp%20giảng%20viên%20-%20Đề%2010%20MPL%20Logistics/05_Minh_chung_kiem_thu/01_Docker_cua_bao_cao/cutover_route.json): chỉ dòng `unhealthy_target_cutover_rejected` (route vẫn giữ `18081`) lúc `16:36:11.527 UTC`, và sau KT2 `cutover_route.json` đổi sang `http://127.0.0.1:18082`.

### Thao tác 2: Trình diễn trực tiếp Health Gate & cùng 1 URL đổi backend (khi chạy `chay_demo.py --interactive`)
```powershell
# Mở ở thư mục 06_Ma_nguon_va_chay_lai:
python chay_demo.py --interactive
# (Hoặc thêm --base-port 19080 nếu thầy muốn thử đổi cổng!)
```
Trong cửa sổ PowerShell thứ 2:
- **Tại mốc KT1 (đích còn rỗng):**
  ```powershell
  curl.exe -i http://127.0.0.1:18080/health   # -> HTTP 200, X-MPL-Instance: source
  curl.exe -i http://127.0.0.1:18082/health   # -> HTTP 503, content not deployed!
  curl.exe -i -X POST http://127.0.0.1:18080/ # -> HTTP 405, read only!
  ```
- **Sau khi nhấn Enter sang mốc KT2 (đích đã nhận dữ liệu):**
  ```powershell
  curl.exe -i http://127.0.0.1:18080/health   # -> Vẫn URL 18080, nhưng X-MPL-Instance đã đổi sang target!
  curl.exe -i http://127.0.0.1:18082/health   # -> HTTP 200, target!
  ```

---

## 4. Bộ Câu Hỏi Vấn Đáp Sát Sườn Xoáy Thẳng Vào SV2

1. **Thầy hỏi: "Tiến trình/container Web Đích đã chạy rồi, sao chưa chuyển người dùng sang luôn được?"**
   - **Trả lời:** Phải phân biệt **3 tầng khác nhau**: (1) Tiến trình/container đang chạy, (2) Dịch vụ khỏe (`/health` trả HTTP 200), và (3) Dữ liệu đã đối chiếu đúng manifest. Ở KT4, container `target` đã chạy nhưng chưa có `index.html`, nên `/health` trả `HTTP 503 (content not deployed)` và Health Gate chặn chuyển hướng để người dùng không gặp trang lỗi.
2. **Thầy hỏi: "`cong_truy_cap.py` (Gateway) có phải là ALB (Application Load Balancer — Bộ cân bằng tải) không?"**
   - **Trả lời:** **Không ạ!** Gateway ở cổng `18080` chỉ là một **Reverse Proxy (cổng truy cập ngược)** đơn giản mô phỏng điểm truy cập ổn định (giống đổi bản ghi DNS hoặc proxy khi chuyển đổi hệ thống) — nó chỉ chuyển 100% lưu lượng sang **1 backend duy nhất** ghi trong `route.json`, không chia tải cho nhiều máy và không tự chuyển dự phòng (failover). Báo cáo mục 2.2 cũng ghi rõ thiết kế 1 VM hiện chưa có ALB.
3. **Thầy hỏi: "Tại sao trong `may_chu_web.py` và `cong_truy_cap.py` lại gắn `Cache-Control: no-store`?"**
   - **Trả lời:** Để cấm trình duyệt lưu bộ nhớ đệm trang Web cũ. Nhờ vậy, khi bấm F5 tại cùng URL `http://127.0.0.1:18080` ngay sau khi đổi `route.json` từ `source` sang `target` (hoặc quay lui), trình duyệt buộc phải gửi request thật sang Gateway và hiển thị đúng `X-MPL-Instance` mới nhất.
4. **Thầy hỏi: "Phân biệt khi nào Gateway trả HTTP `503`, khi nào trả `502`, khi nào trả `405`?"**
   - **Trả lời:**
     - **`503 Service Unavailable`:** Backend (`may_chu_web.py`) vẫn chạy và trả lời được, nhưng tự báo chưa sẵn sàng (chưa có `index.html` ở KT4) hoặc đang lỗi (`content.fault` ở KT3).
     - **`502 Bad Gateway`:** Gateway không kết nối được tới backend (container bị tắt hẳn, sai cổng, quá thời gian chờ 1 giây, hoặc lỗi đọc `route.json`).
     - **`405 Method Not Allowed`:** Máy khách gửi yêu cầu ghi (`POST`) lên Web chỉ đọc nên bị chặn.
5. **Thầy hỏi: "Tại sao khi ghi `route.json` lại phải tạo file `.tmp` rồi dùng `os.replace`?"**
   - **Trả lời:** Vì Gateway đọc `route.json` liên tục mỗi khi có khách vào. Nếu ghi đè trực tiếp, đúng lúc đang ghi dở file mà Gateway đọc vào sẽ lỗi JSON và trả `502`. Ghi ra `.tmp` rồi gọi `os.replace` là thao tác **nguyên tử (atomic)** ở mức hệ điều hành: Gateway chỉ bao giờ đọc thấy bản cũ trọn vẹn hoặc bản mới trọn vẹn.
6. **Thầy hỏi: "Nếu triển khai Cloud IaaS thật thì phần mạng & bảo mật của SV2 phải làm thêm những gì mà lab chưa có?"**
   - **Trả lời:** Thay `http.server` Python bằng Web server chuẩn sản xuất (Nginx/Apache); bật **HTTPS cổng 443 với chứng chỉ TLS**; khóa tường lửa/Security Group chỉ mở `443` cho Internet và chỉ mở **SSH cổng 22** cho đúng IP quản trị dùng SSH key; chạy dịch vụ bằng tài khoản riêng ít đặc quyền; dùng **DNS công cộng** thay `route.json` cục bộ (khi đó phải tính thêm độ trễ lan truyền **TTL** của DNS).
7. **Thầy hỏi: "Bản 2 container Docker của em có chứng minh dự phòng độc lập (HA) nếu máy vật lý hỏng không?"**
   - **Trả lời:** **Không ạ.** Cả hai container cùng nằm trên 1 máy host Windows nên chỉ mô phỏng tách biệt tiến trình & mạng (*namespace*); nếu máy host hỏng thì cả `source` và `target` đều ngừng cùng lúc.
