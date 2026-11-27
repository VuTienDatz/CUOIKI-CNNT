# Chạy lại demo đề 10

Dùng Python 3.10 trở lên và thư viện chuẩn. Windows có thể dùng `py -3` thay `python`. Mở terminal trong thư mục này.

## Hai tiến trình trên một máy

    python chay_demo.py
    python chay_demo.py --interactive

Hai file CMD tương ứng là `CHAY_TU_DONG.cmd` và `CHAY_TUONG_TAC.cmd`. Chế độ tương tác dừng ở từng mốc KT1, KT2, KT3. Dùng cùng địa chỉ `http://127.0.0.1:18080` và nhấn Enter để đi tiếp.

## Hai container Linux

Mở Docker Desktop và chờ Linux Engine sẵn sàng. Chạy các lệnh sau trong thư mục này.

    docker version
    docker pull python:3.12-slim
    python chay_demo.py --engine docker --interactive

Cổng host mặc định là gateway 18080, nguồn 18081, đích 18082. Khi cổng bận, chạy với `--base-port 19080` và mở gateway tại 19080. Có thể dùng `--docker-bin` trỏ tới đường dẫn Docker trên máy.

Hồ sơ báo cáo chạy trên Windows 11, Python host 3.12.14. Thông tin Docker và image nằm trong `docker_version.json` và `container_inspect.json`. Tag `python:3.12-slim` có thể đổi theo thời gian. Trường `Image` là image ID, còn `ImageManifestDescriptor.digest` là digest manifest của kiến trúc trong lần thử.

## Bằng chứng sinh khi chạy

`runs/<run_id>/evidence/` chứa dữ liệu, log, các probe và bảng kết quả của lần chạy mới. Gói chuyển `transfer.zip` nằm ở `runs/<run_id>/`. Sau khi kết thúc, mở `runs/latest.json` để tìm lần gần nhất. Giữ hồ sơ gốc của từng lần chạy khi đối chiếu số đo.

[Hướng dẫn thao tác đầy đủ](<Hướng dẫn dựng và chạy demo.docx>) mô tả cả các lệnh dành cho hai VM. Bản hai VM có biểu mẫu riêng. Cả hai container chia sẻ một host, dữ liệu là giả và dịch vụ Web chỉ đọc.
