# PHẦN MỀM LUẬN GIẢI VẬN TRÌNH: BÁO CÁO KIỂM KÊ (GIAI ĐOẠN 1)

*Lập ngày 17/12/2026. Chỉ đọc, không sửa bất kỳ file gốc nào. Bản đi kèm tài liệu thiết kế `Phan_mem_02_Thiet_ke_v1.md`.*

---

## 1. Danh mục file đã kiểm tra

### 1.1 Thư mục dự án `C:\Users\HUNG\Downloads\tu vi`

| Nhóm | File | Dung lượng | Nội dung | Dùng cho phần mềm |
|---|---|---|---|---|
| Dữ liệu gốc | `du_lieu_goc/Tu_vi_du_lieu_goc.json` | 3,4 KB | Vị trí toàn bộ sao (đã kiểm toán), Tràng Sinh, thông tin cơ bản | **Dùng ngay**, chỉ đọc |
| Dữ liệu gốc | `du_lieu_goc/la_so_hien_thi.json` | 12,6 KB | Dữ liệu hiển thị 12 cung (độ sáng, Tứ Hóa, Tuần/Triệt, Mệnh/Thân), đã đối chiếu từng cung với file trên | **Dùng ngay** để vẽ lá số |
| Dữ liệu gốc | `du_lieu_goc/Tu_vi_luan_giai_toan_bo.md` | 59 KB | Bản luận giải gốc (bản đã kiểm toán) | Tham khảo, trích căn cứ |
| Kiểm toán | `kiem_toan/Tu_vi_bao_cao_kiem_toan_du_lieu.md`, `..._bo_sung.md` | 28 KB mỗi file | Kết quả kiểm toán, các điểm đã sửa, 11 dấu hiệu và 4 cơ chế | Nguồn quy tắc đã thống nhất |
| Công cụ kiểm toán | `kiem_toan/cong_cu/*.py` (6 file) | 2–10 KB | Bộ tính lá số độc lập (an sao Nam phái + đổi âm dương lịch theo thuật toán Hồ Ngọc Đức), tính hạn, quan hệ cung, so sánh với bản gốc | **Tái sử dụng** sau khi tách thành hàm và viết kiểm thử |
| Đề cương | `de_cuong/*.md`, `*.docx` | | Đề cương sách bản 1, bản 2 hoàn chỉnh | Tham khảo cấu trúc báo cáo |
| Sách | `Tu_vi_sach_Phan_I.md`, `TU_VI_SACH_PHAN_I.docx` | 63 KB / 79 KB | Phần I sách (chờ duyệt) | Kho giải thích thuật ngữ cho người mới (trích có ghi nguồn) |
| Xuất Word | `cong_cu_word/build_sach.js` (bản 2, **chưa chạy thử**), `build_sach_v1_saoluu.js`, `upd.ps1` | | Bộ chuyển Markdown → Word, cập nhật mục lục và xuất PDF qua Word | **Tái sử dụng** cho chức năng xuất DOCX/PDF |
| Kiểm tra | `kiem_tra/*.pdf, *.png` | | Ảnh và PDF kiểm tra bản Word Phần I | Không dùng |

### 1.2 Ngoài thư mục dự án (không di chuyển, không sửa)

| Vị trí | File | Dùng cho phần mềm |
|---|---|---|
| `Documents\Bat_tu_giai_doan_1.md` | Bát Tự Giai đoạn I: tứ trụ, tiết khí, thập thần, vượng suy, dụng thần **sơ bộ**, đại vận | Ca đối chứng để kiểm thử module Bát Tự. Dụng thần **chưa được bạn xác nhận** |
| `Documents\Tu_vi_du_bao_2027_2042.md/.docx` | Dự báo 2027–2042 | Có thể nhập vào sổ dự báo làm bản ghi đầu tiên (xem mục 5) |
| `Documents\Ho_so_ca_nhan.md` | Hồ sơ cá nhân (có CCCD, điện thoại, email) | **Không đưa vào phần mềm.** Phần mềm chỉ cần dữ liệu sinh |
| `Documents\Ho_so_nghien_cuu\01_Tam_ly\` | Kết quả trắc nghiệm tâm lý, giả thuyết niêm phong | Không thuộc phần mềm huyền học. Giữ riêng |
| Scratchpad tạm `kiemtoan\dauhieu.py`, `coche.py` | Đếm 11 dấu hiệu và 4 cơ chế theo năm | **Cần sao vào thư mục dự án** trước khi thư mục tạm bị xóa (đề xuất, chờ duyệt) |

### 1.3 Môi trường máy

- Python 3.11.9 (có Flask, uvicorn, pymupdf).
- Node.js 24 (có thư viện docx).
- Microsoft Word (dùng để cập nhật mục lục và xuất PDF).
- Không cần cài AI, không cần tài khoản AI, không cần Internet để chạy.

---

## 2. Dữ liệu dùng được ngay

1. **Lá số Tử Vi đã kiểm toán**: 12 cung, chính tinh, phụ tinh, Tứ Hóa, Tuần, Triệt, độ sáng, Tràng Sinh. Phần mềm chỉ đọc, không an lại.
2. **Thông tin chung**: dương lịch 25/10/1998, âm lịch 6/9 Mậu Dần, giờ Mão (sau 05:00, phút chưa rõ), nam, Mệnh Mùi, Thân cư Thiên Di (Sửu), Hỏa lục cục, Thành Đầu Thổ.
3. **Kết quả kiểm toán**: 11 dấu hiệu, 4 cơ chế độc lập, danh sách 38 năm cần lưu ý theo cách đếm cơ chế.
4. **Bát Tự Giai đoạn I**: tứ trụ Mậu Dần / Nhâm Tuất / Ất Tỵ / Kỷ Mão, tiết khí, đại vận. Dùng làm **đáp án đối chứng** cho module Bát Tự viết mới.
5. **Kho giải thích**: phần giải thích thuật ngữ trong sách Phần I (đã viết theo lối dễ hiểu).

## 3. Mã nguồn tái sử dụng được

| Mã có sẵn | Tình trạng | Việc cần làm |
|---|---|---|
| Đổi âm dương lịch (thuật toán Hồ Ngọc Đức, trong `Tu_vi_kiemtoan_lap.py`) | Chạy đúng với ngày sinh | Tách thành hàm riêng, kiểm thử với bảng lịch nhiều năm |
| An sao Tử Vi Nam phái (`Tu_vi_kiemtoan_lap.py`) | Khớp lá số gốc sau kiểm toán | Tách thành module; **chỉ dùng để kiểm tra chéo**, không thay dữ liệu gốc |
| Tính hạn, tiểu hạn (`Tu_vi_kiemtoan_han.py`) | Đã dùng trong kiểm toán | Tách hàm, thêm kiểm thử |
| Đếm dấu hiệu, cơ chế (`dauhieu.py`, `coche.py`, ở thư mục tạm) | Đã dùng cho dự báo | Sao vào dự án, tách hàm |
| Bộ xuất Word (`build_sach.js` + `upd.ps1`) | Bản 1 chạy tốt; bản 2 chưa chạy thử | Dùng làm bộ xuất DOCX/PDF |

Lưu ý kỹ thuật: tiết khí trong mã cũ có sai số khoảng 10 phút. Đủ cho ngày sinh (cách ranh giới tháng 13 ngày), **không đủ** cho tra cứu những ngày sát giờ giao tiết. Cần viết lại phần tính vị trí Mặt Trời chính xác hơn (xem mục 6).

## 4. Module cần viết mới

| Module | Nội dung | Ghi chú |
|---|---|---|
| Lịch pháp chung | Âm dương lịch, can chi năm/tháng/ngày/giờ, 24 tiết khí chính xác, giờ mặt trời thực, múi giờ | Nền cho mọi bộ môn |
| Hồ sơ | Dữ liệu sinh, khoảng sai số giờ sinh, nơi sinh (kinh độ) | |
| Tử Vi tầng hạn | Đại vận, tiểu hạn, lưu niên (đã có); lưu nguyệt, lưu nhật, lưu thời (**mới**, nguồn yếu) | |
| Bát Tự | Toàn bộ, kể cả lưu nguyệt, lưu nhật, lưu thời | |
| Kinh Dịch | 64 quẻ, 384 hào, quẻ biến, quẻ hỗ | Văn bản Chu Dịch là cổ văn, dùng được |
| Lục Hào | Nạp giáp, thế ứng, lục thân, lục thần, nguyệt kiến, nhật thần | Cần người dùng tự gieo quẻ |
| Kỳ Môn | Lập bàn theo giờ | Phải chọn phái trước |
| Phong Thủy | Bát Trạch, Huyền Không, Loan Đầu | Cần dữ liệu nhà |
| Đối chiếu | So các bộ môn theo lĩnh vực và thời gian | |
| Sổ dự báo, nhật ký sự kiện | Lưu khóa, đánh giá về sau | |
| Bộ xuất dữ liệu | DOCX, PDF, Markdown, JSON, Excel; bản ẩn danh | Thay cho AI tích hợp |
| Giao diện | 15 màn hình | |

## 5. Dữ liệu cá nhân còn thiếu

| Thiếu | Ảnh hưởng tới | Mức độ |
|---|---|---|
| Phút sinh (chỉ biết "sau 05:00") | Tử Vi và Bát Tự: **không đổi** (vẫn giờ Mão, kể cả hiệu chỉnh giờ mặt trời). Tuổi khởi vận Bát Tự lệch khoảng 5 ngày | Thấp |
| Kinh độ, vĩ độ nơi sinh chính xác (mới có huyện Nho Quan) | Giờ mặt trời thực lệch vài phút | Thấp |
| Nơi ở hiện tại: hướng nhà đo bằng la bàn, năm xây hoặc năm dọn vào, sơ đồ phòng, cảnh quan xung quanh | Phong Thủy | **Bắt buộc** khi làm module này |
| Kết quả gieo quẻ cho từng câu hỏi | Kinh Dịch, Lục Hào, Mai Hoa | Bạn tự nhập mỗi lần hỏi |
| Sự kiện thực tế từ nay về sau | Đánh giá phương pháp | Bạn tự ghi |
| Xác nhận dụng thần Bát Tự | Phần luận Bát Tự | Chờ bạn quyết định, hoặc phần mềm hiển thị song song các trường phái |

Sự kiện **đã xảy ra trong quá khứ** có thể ghi vào nhật ký, nhưng **không được dùng để chấm điểm phương pháp**. Lý do: một nhận định lập ra sau khi đã biết kết quả thì không chứng minh được gì. Nguyên tắc này khớp với nguyên tắc cũ của bạn: không lấy sự kiện đời thực làm bằng chứng xác nhận lá số.

## 6. Quy tắc cần tìm nguồn và kiểm chứng

Tôi không đọc được sách in. Các tên sách dưới đây là **nguồn cần đối chiếu**, chưa phải nguồn đã kiểm. Mỗi quy tắc trong phần mềm mang một trong bốn nhãn: *đã đối chiếu trang sách*, *có tên sách nhưng chưa đối chiếu*, *quy tắc phổ biến chưa rõ nguồn*, *tự suy (cấm dùng)*.

| Bộ môn | Quy tắc cần nguồn | Sách tham khảo cần đối chiếu |
|---|---|---|
| Lịch pháp | Vị trí Mặt Trời và tiết khí chính xác; lịch sử múi giờ Việt Nam (thay đổi nhiều lần trước 1975) | Thuật toán thiên văn của Jean Meeus; bảng lịch Hồ Ngọc Đức; bảng múi giờ quốc tế (tzdb) |
| Tử Vi | An lưu nguyệt (đẩu quân), lưu nhật, lưu thời; vòng sao lưu | *Tử Vi Đẩu Số Tân Biên* (Vân Đằng Thái Thứ Lang) và các sách Nam phái khác |
| Bát Tự | Giờ Tý đêm (giờ Tý muộn tính sang ngày nào); cách tính tuổi khởi vận; các trường phái chọn dụng thần (phù ức, điều hậu, cách cục, thông quan) | *Tử Bình Chân Thuyên*, *Trích Thiên Tủy*, *Cùng Thông Bảo Giám*, *Uyên Hải Tử Bình* |
| Kỳ Môn | Chuyển bàn hay Phi bàn; cách đặt cục (siêu thần tiếp khí hay phương pháp khác) | Các sách Kỳ Môn Độn Giáp thời gia; phải chọn **một** phái |
| Kinh Dịch | Lời quẻ, lời hào, Thoán, Tượng; cách lấy quẻ hỗ | Nguyên văn *Chu Dịch* và bản dịch tiếng Việt đã xuất bản |
| Lục Hào | Nạp giáp, an thế ứng, lục thân, lục thần, tuần không, nguyệt phá | *Tăng San Bốc Dịch*, *Bốc Phệ Chính Tông* |
| Phong Thủy | Cung phi Bát Trạch; tinh bàn Huyền Không theo vận (vận 9: 2024–2043); Loan Đầu | *Bát Trạch Minh Cảnh*, *Thẩm thị Huyền Không Học* |
| Mở rộng sau | Thái Ất, Đại Lục Nhâm, Mai Hoa Dịch Số | *Thái Ất Thần Kinh*, *Lục Nhâm Đại Toàn*, *Mai Hoa Dịch Số* (Thiệu Ung) |

Nếu bạn có bản PDF hoặc ảnh chụp của sách nào, quy tắc tương ứng có thể được nâng lên nhãn "đã đối chiếu trang sách".

Phép kiểm thử lịch pháp **không cần gửi dữ liệu cá nhân ra ngoài**: chỉ đối chiếu những ngày bất kỳ với bảng lịch công khai.
