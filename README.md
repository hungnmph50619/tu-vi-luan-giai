# Tử Vi — sách luận giải và phần mềm luận giải vận trình

Kho công khai chứa toàn bộ hồ sơ dự án, gồm cả dữ liệu sinh và lá số của đương số (công khai theo quyết định của chủ kho). Nội dung huyền học chỉ để tham khảo, không khẳng định sự kiện chắc chắn xảy ra.

| Thư mục / file | Nội dung |
|---|---|
| `du_lieu_goc/` | Dữ liệu lá số đã kiểm toán (`Tu_vi_du_lieu_goc.json`, `la_so_hien_thi.json`) và bản luận giải gốc. Không sửa. |
| `kiem_toan/` | Hai báo cáo kiểm toán và công cụ kiểm toán bằng Python (`cong_cu/`). |
| `de_cuong/` | Đề cương sách (bản 1, bản 2 hoàn chỉnh) và bản Word. |
| `Tu_vi_sach_Phan_I.md`, `TU_VI_SACH_PHAN_I.docx` | Phần I của sách (chờ duyệt). |
| `cong_cu_word/` | Bộ xuất Markdown → Word (`build_sach.js`, bản 2; bản cũ `build_sach_v1_saoluu.js`). Chạy `npm install` trước khi dùng. |
| `kiem_tra/` | PDF và ảnh kiểm tra bản Word Phần I. |
| `Phan_mem_01_Kiem_ke.md`, `Phan_mem_02_Thiet_ke_v1.md` | Kiểm kê và thiết kế phần mềm luận giải (chưa có mã phần mềm). |
| `phan_mem/` | Báo cáo khảo sát mã nguồn mở (Giai đoạn 1–2). |

Nguyên tắc: phần mềm không tích hợp AI, chạy cục bộ; nội dung huyền học chỉ mang tính tham khảo.


## Khởi động phần mềm (Windows)

Ứng dụng nền tảng 0.1.0 đã được tạo trong `phan_mem/ung_dung/`.

1. Mở Visual Studio hoặc VS Code và clone repository này.
2. Pull nhánh `main` để lấy bản mới nhất.
3. Cài Python 3.10 trở lên.
4. Nhấp đúp `Mo_phan_mem.cmd` ở thư mục gốc.
5. Ứng dụng tự tạo môi trường ảo, cài Flask và mở tại `http://127.0.0.1:8765`.

Hiện có: tổng quan hồ sơ, sơ đồ 12 cung, nhật ký sự kiện SQLite, xuất JSON/Markdown và kiểm tra toàn vẹn dữ liệu gốc. Các phân hệ đại vận/tiểu hạn, Bát Tự, lịch pháp và xuất DOCX/PDF/Excel vẫn đang trong lộ trình, chưa được công bố là hoàn thành.

Dữ liệu cá nhân phát sinh trong `phan_mem/du_lieu/` và `phan_mem/xuat_ban/` không được đưa lên Git.
