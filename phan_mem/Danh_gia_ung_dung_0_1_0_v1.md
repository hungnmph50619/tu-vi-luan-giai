# Đánh giá ứng dụng `phan_mem/ung_dung` bản 0.1.0 – bản 1

*Ngày 17/12/2026. Chỉ đọc mã, **không chạy**, không cài Flask. Ứng dụng đến từ 3 commit trên GitHub lúc 17:02–17:03 (6f56b92, ba6b3f4, a387f56), không do Claude viết.*

## 1. Kết luận ngắn

- **An toàn để chạy trên máy:** mã không gọi mạng, không chạy lệnh hệ thống, không dùng `eval`, không nhúng tài nguyên từ Internet, chỉ nghe 127.0.0.1, tắt chế độ debug.
- **Đúng hướng thiết kế:** Python + SQLite + trang web nội bộ, khớp mục 9 của `Phan_mem_02_Thiet_ke_v1.md`. Có thể dùng làm **khung giao diện** cho Giai đoạn 3.
- **Có 2 lỗi cần sửa trước khi ghi nhật ký thật** (mục 3, lỗi A1 và A2).
- Mới làm khoảng 4/15 màn hình. Chưa có bộ tính nào, chỉ hiển thị lá số đã kiểm toán.

## 2. Đã kiểm tra

| Hạng mục | Kết quả |
|---|---|
| Gửi dữ liệu ra ngoài | Không có. Không import `requests`, `urllib`, `socket`. Template không có liên kết ngoài |
| Dữ liệu gốc | Chỉ đọc. Kiểm tra mã Git blob trước khi đọc. Mã trong `app.py` (`ee45768…`, `ee6ee29…`) **khớp** `git hash-object` hiện tại |
| Chống chèn mã (XSS) | Jinja tự thoát ký tự, không có `\|safe` |
| SQL | Dùng tham số `?`, không ghép chuỗi |
| Nơi lưu dữ liệu riêng | `phan_mem/du_lieu/`, `phan_mem/xuat_ban/`, `*.db` đều có trong `.gitignore` |
| Commit ba6b3f4 "fix hashes" | Diff **rỗng**, không đổi tệp nào. Có thể do sửa lại commit trước. Không ảnh hưởng |

## 3. Lỗi và rủi ro

| Mã | Mức | Vấn đề | Hậu quả | Cách sửa |
|---|---|---|---|---|
| A1 | **Cao** | Bản xuất "ẩn danh" vẫn giữ dòng **Âm lịch** ("6/9 năm Mậu Dần") và **Tứ trụ**. Bộ lọc chỉ bỏ Dương lịch, Giờ sinh, tên, nơi sinh, nơi ở | Suy ra ngay ngày sinh âm lịch và giờ sinh. Tệp kiểm thử còn **yêu cầu** giữ Tứ trụ | Bỏ thêm Âm lịch và Tứ trụ, hoặc thêm mức "ẩn danh chặt". Sửa kiểm thử theo |
| A2 | Trung bình | Không chống giả mạo yêu cầu (CSRF) và không kiểm tra tên máy (Host) | Một trang web độc hại đang mở trong trình duyệt có thể gửi bản ghi giả vào nhật ký. Nếu dùng kỹ thuật DNS rebinding, trang đó có thể **đọc** lá số và nhật ký | Chỉ chấp nhận Host `127.0.0.1:8765` hoặc `localhost:8765`. Với POST, kiểm tra Origin hoặc thêm mã CSRF |
| A3 | Thấp | `SECRET_KEY` cố định trong mã | Chỉ ảnh hưởng thông báo flash. Rủi ro thấp vì chạy nội bộ | Sinh khóa ngẫu nhiên, lưu trong `phan_mem/du_lieu/` |
| A4 | Thấp | `with database()` không đóng kết nối SQLite (khối `with` của sqlite3 chỉ commit) | Rò kết nối theo số lần tải trang | Dùng `contextlib.closing` |
| A5 | Thấp | `requirements.txt` ghi `Flask>=3.0,<4.0`, không ghim bản, không có mã băm | Lần cài sau có thể lấy bản khác | Ghim bản cụ thể và thêm `--require-hashes` |
| A6 | Thấp | `app = create_app()` chạy ngay khi import, nên tạo CSDL thật kể cả khi chạy kiểm thử | Kiểm thử ghi vào thư mục dữ liệu thật | Kiểm thử dùng thư mục tạm |

## 4. So với thiết kế (Phan_mem_02)

| Yêu cầu | Trạng thái |
|---|---|
| Hiển thị lá số Tử Vi | Có (chỉ đọc bản kiểm toán) |
| Nhật ký sự kiện | Có |
| Xuất JSON, MD | Có |
| Xuất DOCX, PDF, Excel | **Chưa** |
| Lịch pháp, Bát Tự, Lục Hào, Kỳ Môn, đại vận, lưu niên | **Chưa** |
| Sổ dự báo khóa chuỗi SHA-256 | **Chưa** (bảng `lan_luan_giai` đã có cột nhưng chưa dùng) |
| Phép thử "không Internet" | **Chưa có** |
| Quyết định QD-01 (giờ Tý muộn sang ngày sau) | Chưa áp dụng, vì chưa có bộ tính |

## 5. Đề xuất

1. Giữ ứng dụng này làm khung giao diện, không viết lại từ đầu.
2. Sửa A1 và A2 trước khi nhập nhật ký thật. Các lỗi A3 đến A6 sửa cùng lúc.
3. Giai đoạn 3: thêm gói `bo_tinh/` (lịch Hồ Ngọc Đức UTC+7, Bát Tự lunar-python có lớp đệm, Lục Hào najia), dùng kết quả kiểm chứng trong `thu_nghiem/` làm bộ kiểm thử.
4. Chạy thử ứng dụng chỉ sau khi bạn đồng ý cài Flask (tải từ PyPI).
