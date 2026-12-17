# Phần mềm luận giải vận trình — nền tảng 0.1.1

Đây là giai đoạn khởi tạo ứng dụng cục bộ theo tài liệu thiết kế Phan_mem_02_Thiet_ke_v1.md. Ứng dụng hiện có thể đọc và hiển thị lá số Tử Vi đã kiểm toán, ghi nhật ký sự kiện vào SQLite và xuất dữ liệu JSON/Markdown.

## Yêu cầu

- Windows 10/11.
- Python 3.10 trở lên.
- Kết nối Internet chỉ cần cho lần cài thư viện Flask đầu tiên; sau khi cài, ứng dụng chạy cục bộ.

## Khởi động nhanh

Từ thư mục gốc repository, nhấp đúp Mo_phan_mem.cmd.

Hoặc chạy thủ công trong PowerShell:

    python -m venv .venv
    .venv\Scripts\activate
    pip install -r phan_mem\ung_dung\requirements.txt
    python phan_mem\ung_dung\app.py

Mở trình duyệt tại http://127.0.0.1:8765.

## Chức năng đang có

1. Tổng quan hồ sơ lá số và trạng thái kiểm tra dữ liệu.
2. Sơ đồ 12 cung, hiển thị chính tinh, Tứ Hóa, sát tinh, phụ tinh, Tràng Sinh, Tuần/Triệt.
3. Nhật ký sự kiện thực tế; lưu ngày xảy ra và ngày ghi riêng biệt.
4. Xuất JSON và Markdown; chọn bản đầy đủ hoặc bản ẩn danh.
5. Kiểm tra Git blob SHA-1 của hai tệp dữ liệu gốc trước khi đọc. Nếu dữ liệu khác bản trên repository, ứng dụng dừng đọc và báo lỗi thay vì tự sửa.

## Dữ liệu và quyền riêng tư

- du_lieu_goc/ chỉ được đọc, không có chức năng ghi hoặc sửa.
- Cơ sở dữ liệu SQLite được tạo tại phan_mem/du_lieu/tu_vi.db.
- Tệp xuất nằm tại phan_mem/xuat_ban/.
- Hai thư mục dữ liệu cá nhân và tệp SQLite đã được thêm vào .gitignore, không được commit lên GitHub.
- Máy khác không thể truy cập ứng dụng qua mạng LAN vì máy chủ chỉ lắng nghe 127.0.0.1.
- Ứng dụng không gọi AI, không gửi dữ liệu ra Internet và không tự tạo lời luận giải.

## Kiểm thử

Từ thư mục gốc repository:

    python -m pip install -r phan_mem\ung_dung\requirements.txt
    python -m unittest discover -s phan_mem\ung_dung\tests

## Phạm vi chưa triển khai

Chưa có bộ tính đại vận/tiểu hạn/lưu niên, lịch pháp, Bát Tự, Kỳ Môn, Kinh Dịch, bộ đối chiếu, sổ dự báo khóa chuỗi SHA-256 và bộ xuất DOCX/PDF/Excel. Các phân hệ này sẽ được làm theo từng giai đoạn, không lấy dữ liệu chưa kiểm chứng để tự suy diễn.

## Lịch sử phiên bản

### 0.1.1 (17/12/2026)

Sửa theo `phan_mem/Danh_gia_ung_dung_0_1_0_v1.md`:

- **A1:** bản ẩn danh bỏ thêm Âm lịch và Tứ trụ (trước đó vẫn suy ra được ngày giờ sinh).
- **A2:** chỉ nhận Host `127.0.0.1:8765` hoặc `localhost:8765` (chặn DNS rebinding). Yêu cầu POST phải có Origin hoặc Referer cùng nguồn (chặn CSRF). Thêm tiêu đề bảo mật: CSP, X-Frame-Options, nosniff.
- **A3:** khóa bí mật sinh ngẫu nhiên, lưu ở `phan_mem/du_lieu/secret_key.txt` (không lên Git).
- **A4:** kết nối SQLite luôn được đóng.
- **A5:** ghim `Flask==3.1.3`.
- **A6:** import `app.py` không còn tự tạo CSDL; kiểm thử dùng thư mục tạm.
- Thêm phép thử: không có mã gửi dữ liệu ra Internet, chặn Host lạ, chặn POST khác nguồn.

### 0.1.0

Bản khởi tạo.
