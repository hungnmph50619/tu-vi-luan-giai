# PHẦN MỀM LUẬN GIẢI VẬN TRÌNH: TÀI LIỆU THIẾT KẾ (bản 1)

*Lập ngày 17/12/2026. Bản thiết kế chờ duyệt: chưa có mã nguồn, chưa tạo thư mục phần mềm, chưa sửa dữ liệu gốc. Đi kèm báo cáo kiểm kê `Phan_mem_01_Kiem_ke.md`.*

> **Quyết định đã chốt (17/12/2026):** phần mềm **không có AI bên trong**: không gọi dịch vụ AI, không cần tài khoản AI, không tự gửi dữ liệu ra Internet. Thay vào đó, phần mềm có **bộ xuất dữ liệu** để bạn tự mang kết quả sang ChatGPT, Claude, Gemini hoặc mô hình khác khi cần.

---

## 1. Phần mềm này là gì và không là gì

**Là:** một công cụ tính toán và quản lý dữ liệu có căn cứ. Phần mềm:

- lập lá số, lập bàn, lập quẻ theo quy tắc đã ghi nguồn;
- tính các tầng thời gian: đời người, đại vận, năm, tháng, ngày, giờ;
- áp quy tắc để liệt kê yếu tố thuận lợi, bất lợi, kèm căn cứ;
- giải thích thuật ngữ bằng kho nội dung viết sẵn;
- đối chiếu các bộ môn;
- lưu lịch sử dự báo và nhật ký sự kiện thực tế;
- xuất báo cáo dạng DOCX, PDF, Markdown, JSON, Excel.

**Không là:** một chatbot tự phán đoán. Phần mềm không tự viết lời luận mới, không tự suy ra quy tắc, không đưa ra xác suất xảy ra sự kiện. Mọi kết quả huyền học được trình bày là **nội dung tham khảo theo quan niệm truyền thống**.

## 2. Sơ đồ hoạt động

```
                         ┌─────────────────────────────────────┐
   BẠN nhập / chọn  ───▶ │  GIAO DIỆN (cửa sổ trên máy Windows) │
   ngày, giờ, câu hỏi    └───────────────┬─────────────────────┘
                                         │
                         ┌───────────────▼─────────────────────┐
                         │  LỊCH PHÁP CHUNG                     │
                         │  âm dương lịch · can chi · tiết khí  │
                         │  giờ mặt trời thực · múi giờ         │
                         └───────────────┬─────────────────────┘
                                         │ cùng một mốc thời gian
        ┌──────────┬──────────┬──────────┼──────────┬──────────┬──────────┐
        ▼          ▼          ▼          ▼          ▼          ▼          ▼
    ┌───────┐ ┌───────┐ ┌────────┐ ┌─────────┐ ┌───────┐ ┌─────────┐ ┌──────────┐
    │Tử Vi  │ │Bát Tự │ │Kỳ Môn  │ │Kinh Dịch│ │Lục Hào│ │Phong    │ │(sau này) │
    │       │ │       │ │        │ │         │ │       │ │Thủy     │ │Thái Ất,  │
    │       │ │       │ │        │ │         │ │       │ │         │ │Lục Nhâm, │
    │       │ │       │ │        │ │         │ │       │ │         │ │Mai Hoa…  │
    └───┬───┘ └───┬───┘ └───┬────┘ └────┬────┘ └───┬───┘ └────┬────┘ └────┬─────┘
        │ mỗi bộ môn gồm: bộ tính + bảng quy tắc có nguồn + bộ kiểm thử     │
        └──────────┴──────────┴─────┬────┴──────────┴───────────┴──────────┘
                                    │  "PHIẾU NHẬN ĐỊNH" cùng một khuôn
                         ┌──────────▼──────────┐
                         │  BỘ ĐỐI CHIẾU        │  đồng thuận · khác biệt · lý do
                         └──────────┬──────────┘
                                    │
              ┌─────────────────────┼──────────────────────┐
              ▼                     ▼                      ▼
     ┌────────────────┐   ┌──────────────────┐   ┌──────────────────────┐
     │ HIỂN THỊ       │   │ SỔ DỰ BÁO (khóa) │   │ BỘ XUẤT DỮ LIỆU      │
     │ kèm kho giải   │   │ + NHẬT KÝ SỰ KIỆN│   │ DOCX·PDF·MD·JSON·XLSX│
     │ thích thuật ngữ│   │ + ĐÁNH GIÁ       │   │ bản đầy đủ / ẩn danh │
     └────────────────┘   └──────────────────┘   └──────────┬───────────┘
                                                            │ BẠN tự quyết định
                                                            ▼
                                              AI bên ngoài do bạn chọn
                                              (ngoài phần mềm)
```

Mũi tên cuối cùng là **việc của bạn**, không phải của phần mềm. Phần mềm chỉ tạo file trên ổ đĩa.

## 3. Thiết kế để thêm bộ môn mới mà không viết lại

### 3.1 Mỗi bộ môn là một "ngăn kéo" độc lập

Hãy hình dung phần mềm như một tủ có nhiều ngăn kéo. Mỗi bộ môn là một ngăn kéo. Thêm Thái Ất hay Mai Hoa nghĩa là thêm một ngăn kéo mới, không phải đóng lại cả tủ.

Mỗi ngăn kéo có đúng bốn thứ:

| Thành phần | Giải thích dễ hiểu |
|---|---|
| **Tờ khai** | Tên bộ môn, trường phái, phiên bản quy tắc, danh sách nguồn. Tờ khai cũng ghi bộ môn cần dữ liệu gì (ngày sinh, giờ hỏi, kết quả gieo quẻ, hướng nhà) và xem được tầng thời gian nào |
| **Bộ tính** | Nhận đầu vào, trả ra bàn / lá số / quẻ. Chỉ làm toán theo quy tắc, không diễn giải |
| **Bảng quy tắc** | Danh sách dạng "nếu … thì nhận định …", mỗi dòng có mã số, nguồn và nhãn tin cậy. Đây là **dữ liệu**, không phải mã: có thể đọc, sửa, đối chiếu mà không cần lập trình |
| **Bộ kiểm thử** | Các ca đã biết đáp án. Bộ môn chỉ được bật khi qua hết kiểm thử |

Hai trường phái của cùng một bộ môn (ví dụ Kỳ Môn chuyển bàn và phi bàn) là **hai ngăn kéo riêng**, không trộn quy tắc.

### 3.2 Hai loại bộ môn

| Loại | Lập theo | Bộ môn |
|---|---|---|
| **Theo người** | Ngày giờ sinh | Tử Vi, Bát Tự |
| **Theo thời điểm / câu hỏi** | Lúc hỏi hoặc lúc gieo quẻ | Kinh Dịch, Lục Hào, Mai Hoa, Kỳ Môn, Lục Nhâm, Thái Ất |
| **Theo không gian** | Nhà, hướng, năm xây | Phong Thủy |

Khi luận một sự kiện, phần mềm dùng bảng này để gợi ý bộ môn phù hợp **và ghi lý do**. Ví dụ: "câu hỏi cụ thể có thời điểm hỏi → Lục Hào, Kỳ Môn; lá số gốc chỉ cho biết bối cảnh chung của năm". Như vậy tránh được việc lấy một lá số gốc gán cho mọi sự kiện.

### 3.3 "Phiếu nhận định": khuôn chung để đối chiếu

Mọi bộ môn trả kết quả theo **cùng một khuôn**. Nhờ vậy bộ đối chiếu không cần biết từng bộ môn hoạt động thế nào.

| Ô trong phiếu | Ví dụ |
|---|---|
| Bộ môn, trường phái | Tử Vi, Nam phái (hệ Tân Biên) |
| Khung thời gian | Năm 2027 |
| Lĩnh vực | Tiền bạc |
| Chiều | thuận / bất lợi / hai chiều / trung tính |
| Nội dung | câu viết sẵn trong bảng quy tắc |
| Căn cứ | Lưu Kình Dương tại cung Tài Bạch |
| Mã quy tắc, nguồn, nhãn tin cậy | TV-LN-014; sách …; "chưa đối chiếu trang" |
| Độ chắc của phép tính | cao / có ranh giới / thiếu dữ liệu |
| Có kiểm chứng được không | có / không; nếu có, ghi tiêu chí và hạn |

### 3.4 Đối chiếu: không ép các bộ môn nói giống nhau

Bộ đối chiếu xếp các phiếu theo **lĩnh vực × khung thời gian**, rồi hiển thị bốn nhóm:

1. **Cùng chiều:** các bộ môn cùng nghiêng về thuận hoặc bất lợi.
2. **Ngược chiều:** có bộ môn thuận, có bộ môn bất lợi.
3. **Chỉ một bộ môn nói tới.**
4. **Không bộ môn nào đủ dữ liệu.**

Với nhóm ngược chiều, phần mềm ghi **nguyên nhân có thể kiểm tra được**, ví dụ:

- khác tầng thời gian (cả năm hay một ngày);
- khác đầu vào (theo người hay theo câu hỏi);
- một bên thiếu dữ liệu;
- khác trường phái.

Phần mềm **không cộng điểm** các bộ môn thành một con số chung, vì các hệ dựa trên những giả định khác nhau.

## 4. Các tầng thời gian

Đời người (0–85 tuổi) → đại vận (10 năm) → năm → tháng → ngày → giờ → sự kiện.

| Bộ môn | Năm | Tháng | Ngày | Giờ | Sự kiện |
|---|---|---|---|---|---|
| Tử Vi | ● vững | ◐ nguồn yếu | ○ nguồn yếu | ○ nguồn yếu | |
| Bát Tự | ● | ● | ● | ● | |
| Kỳ Môn | ◐ | ◐ | ● | ● | ● |
| Kinh Dịch, Lục Hào | | | | | ● cần gieo quẻ |
| Phong Thủy | ● | ● | | | (theo không gian) |

● có quy tắc rõ · ◐ có quy tắc nhưng ít nguồn · ○ nên coi là tham khảo phụ. Màn hình luôn hiện nhãn này cạnh kết quả.

**Quy ước về giờ:** mọi giờ nhập vào đều là giờ Việt Nam (UTC+7, tính theo lịch sử múi giờ của ngày đó). Phần mềm luôn hiện song song giờ đồng hồ và giờ mặt trời thực, và ghi rõ đang dùng giờ nào theo quy ước của từng bộ môn.

## 5. Bộ xuất dữ liệu (thay cho AI tích hợp)

### 5.1 Cách dùng

Bạn chọn một năm, tháng, ngày, giờ hoặc một câu hỏi rồi bấm **Xuất**. Hộp thoại xuất cho bạn chọn:

- **Định dạng:** DOCX, PDF, Markdown, JSON, Excel (chọn một hoặc nhiều).
- **Bộ môn đưa vào:** chọn từng bộ môn.
- **Mức riêng tư:** đầy đủ hoặc ẩn danh (xem 5.4).
- **Có đưa nhật ký sự kiện thực tế vào không:** mặc định *không*.
- **Kèm hướng dẫn cho AI:** mặc định *có* (xem 5.3).

File được lưu vào thư mục `xuat_ban/` trên máy, kèm tên rõ ràng, ví dụ `2027-03_thang_an-danh.md`.

### 5.2 Nội dung mỗi báo cáo (cố định 7 mục)

| Mục | Nội dung |
|---|---|
| 1. Thời điểm cần luận | Dương lịch, âm lịch, can chi, tiết khí, giờ đồng hồ và giờ mặt trời thực |
| 2. Dữ liệu lá số gốc liên quan | Chỉ phần liên quan (ví dụ: cung tiểu hạn năm đó và các cung tam hợp, xung chiếu), kèm mã băm file gốc để chứng minh dữ liệu không bị đổi |
| 3. Kết quả tính của từng bộ môn | Bàn, lá số, quẻ dạng bảng |
| 4. Yếu tố thuận lợi, bất lợi | Danh sách phiếu nhận định |
| 5. Căn cứ và nguồn | Mã quy tắc, tên sách, nhãn tin cậy |
| 6. Điểm chưa chắc chắn | Dữ liệu thiếu, ranh giới tiết khí, khác biệt trường phái, kết quả đối chiếu |
| 7. Sự kiện thực tế (tùy chọn) | Chỉ khi bạn chọn đưa vào |

Đầu mỗi báo cáo có một dòng: "Nội dung tham khảo theo quan niệm truyền thống, không khẳng định sự kiện chắc chắn xảy ra."

### 5.3 Năm định dạng, mỗi định dạng một việc

| Định dạng | Dành cho | Đặc điểm |
|---|---|---|
| **JSON** | AI đọc chính xác từng con số | Là **bản gốc** của báo cáo; mọi định dạng khác được sinh từ file này. Có số phiên bản khuôn dữ liệu, tên trường tiếng Việt không dấu, kèm bảng giải thích từng trường |
| **Markdown** | Dán thẳng vào khung chat AI | Có sẵn phần **"Hướng dẫn cho AI"** ở đầu (xem dưới). Có thể bấm "Sao chép" |
| **DOCX** | Đọc, sửa, in | Dùng lại bộ xuất Word của sách |
| **PDF** | Lưu trữ | Sinh từ DOCX qua Word |
| **Excel** | Lọc, so sánh, vẽ biểu đồ | Mỗi trang tính một bảng: thời điểm, lá số, phiếu nhận định, nguồn, sự kiện |

**Phần "Hướng dẫn cho AI"** là một đoạn văn cố định, viết sẵn, đặt ở đầu file Markdown và JSON. Nó yêu cầu mô hình AI:

- chỉ dựa trên dữ liệu trong file;
- không an lại sao, không đổi dữ liệu;
- tách quy tắc truyền thống khỏi suy luận riêng;
- không khẳng định chắc chắn các sự kiện như bệnh tật, tai nạn, ly hôn, phá sản;
- trả lời theo đúng 9 mục bạn đã yêu cầu: kết luận ngắn, giải thích dễ hiểu, thuận lợi, bất lợi, lĩnh vực liên quan, căn cứ, đối chiếu, mức độ tin cậy, lời khuyên.

Đoạn hướng dẫn này là văn bản, bạn sửa được trong phần Cài đặt. Vì khuôn chung không phụ thuộc mô hình nào, đổi AI không cần sửa phần mềm.

**Gói xuất:** tùy chọn gộp tất cả định dạng vào một file `.zip`, kèm `muc_luc.txt` liệt kê từng file và mã băm.

### 5.4 Bản ẩn danh

| Thông tin | Bản đầy đủ | Bản ẩn danh |
|---|---|---|
| Tên | có | thay bằng "Đương số" |
| Ngày giờ sinh dương lịch | có | **bỏ**; giữ can chi, âm lịch theo năm/tháng và giới tính (đủ để AI luận) |
| Nơi sinh, nơi ở | có | bỏ; giữ độ lệch giờ mặt trời |
| Sự kiện thực tế | theo lựa chọn | chỉ giữ ngày và lĩnh vực, bỏ tên người, địa danh |
| CCCD, điện thoại, email | **không bao giờ có trong phần mềm** | |

Lưu ý thật thà: lá số và tứ trụ đầy đủ vẫn có thể giúp người khác suy ngược ra ngày sinh. Bản ẩn danh **giảm** chứ không xóa hết khả năng nhận diện. Màn hình xuất sẽ ghi rõ điều này.

## 6. Sổ dự báo và nhật ký sự kiện

Mục đích: sau vài năm, bạn biết được phương pháp nào có giá trị tham khảo tốt hơn.

1. **Mỗi lần luận giải được lưu nguyên trạng:** đầu vào, bộ môn, phiên bản quy tắc, thời điểm, các phiếu nhận định.
2. **Khóa chống sửa:** mỗi bản ghi mang một "dấu vân tay" (mã băm SHA-256), và dấu vân tay đó được tính cả từ bản ghi liền trước. Giống một cuốn sổ đánh số trang: xé hay sửa một trang là các trang sau lộ ra ngay. Muốn sửa thì phải tạo bản ghi mới, bản cũ vẫn còn.
3. **Nhật ký sự kiện:** bạn ghi sự kiện thật gồm ngày xảy ra, lĩnh vực, mô tả và mức độ. Phần mềm tự ghi thêm **ngày bạn ghi**, để biết sự kiện được ghi ngay hay ghi lại sau.
4. **Đánh giá:** bạn nối sự kiện với nhận định đã lưu **trước** ngày xảy ra, rồi chấm "khớp / không khớp / không rõ". Chỉ nhận định có đánh dấu *kiểm chứng được* (có tiêu chí cụ thể và hạn) mới được chấm.
5. **Thống kê theo bộ môn:** luôn hiện **số lượng mẫu**. Khi mẫu còn ít, màn hình ghi "chưa đủ để kết luận". Phần mềm cũng cảnh báo khi một nhận định quá chung chung (đúng với hầu hết mọi người).
6. Sự kiện trước ngày lập sổ được ghi nhưng **không được chấm**.

Bản dự báo 2027–2042 đã có có thể nhập làm bản ghi đầu tiên, giữ đúng ngày lập ban đầu là 17/12/2026 (chờ bạn đồng ý).

## 7. Cấu trúc thư mục (dự kiến, chưa tạo)

```
C:\Users\HUNG\Downloads\tu vi\
├── du_lieu_goc\              ← có sẵn, phần mềm CHỈ ĐỌC, kiểm mã băm mỗi lần mở
├── (các thư mục sách, kiểm toán… giữ nguyên)
└── phan_mem\                 ← thư mục phần mềm mới
    ├── chuong_trinh\
    │   ├── loi\              lịch pháp, hồ sơ, phiếu nhận định, đối chiếu, sổ dự báo
    │   ├── bo_mon\
    │   │   ├── tu_vi\        to_khai.json · tinh.py · quy_tac\ · kiem_thu\
    │   │   ├── bat_tu\
    │   │   ├── kinh_dich\
    │   │   ├── luc_hao\
    │   │   ├── ky_mon\
    │   │   ├── phong_thuy\
    │   │   └── (thai_at, luc_nham, mai_hoa… thêm sau)
    │   ├── kho_giai_thich\   thuật ngữ, câu mẫu dễ hiểu
    │   ├── xuat\             bộ xuất JSON → MD, DOCX, PDF, XLSX; hướng dẫn cho AI
    │   └── giao_dien\
    ├── du_lieu\              cơ sở dữ liệu cá nhân (riêng tư)
    ├── sao_luu\              bản sao tự động, giữ nhiều phiên bản
    ├── xuat_ban\             báo cáo đã xuất
    ├── nguon\                danh mục sách, trang, ảnh chụp đối chiếu (nếu có)
    ├── tai_lieu\             thiết kế, hướng dẫn sử dụng, nhật ký thay đổi
    └── Mo_phan_mem.cmd       bấm đúp để chạy
```

Không có thư mục AI. Không thư mục nào ghi vào `du_lieu_goc\`.

## 8. Cơ sở dữ liệu

Dùng **SQLite**: một file duy nhất trên máy (`du_lieu\tu_vi.db`), không cần cài máy chủ, sao lưu chỉ cần chép file.

| Bảng | Lưu gì |
|---|---|
| `ho_so` | Người, dữ liệu sinh, khoảng sai số giờ, kinh độ nơi sinh, nguồn của dữ liệu sinh |
| `du_lieu_goc` | Đường dẫn và mã băm các file gốc (để phát hiện nếu file gốc bị đổi) |
| `bo_mon` | Bộ môn, trường phái, phiên bản đang dùng |
| `nguon` | Sách, tác giả, bản in, trang, trạng thái đối chiếu |
| `quy_tac` | Mã quy tắc, bộ môn, điều kiện, câu nhận định, nguồn, nhãn tin cậy, phiên bản |
| `lan_luan_giai` | Mỗi lần xem hoặc xuất: thời điểm, loại (năm/tháng/ngày/giờ/sự kiện), đầu vào, phiên bản phần mềm, mã băm, mã băm bản trước |
| `nhan_dinh` | Các phiếu nhận định thuộc một lần luận giải |
| `doi_chieu` | Kết quả đối chiếu giữa các bộ môn |
| `cau_hoi` | Câu hỏi sự kiện, bối cảnh, thời điểm hỏi, kết quả gieo quẻ do bạn nhập |
| `su_kien` | Sự kiện thực tế, ngày xảy ra, ngày ghi |
| `danh_gia` | Nối nhận định với sự kiện, kết quả chấm, ngày chấm |
| `xuat_ban` | Lịch sử xuất file: định dạng, mức riêng tư, mã băm file |

**Sao lưu:** mỗi lần đóng phần mềm, file dữ liệu được chép vào `sao_luu\` theo ngày, giữ 30 bản gần nhất. Có thêm nút "Sao lưu ra ổ ngoài". Việc mã hóa bản sao lưu bằng mật khẩu riêng là tùy chọn, chờ bạn quyết.

## 9. Công nghệ

Giải thích ngắn từng lựa chọn:

| Phần | Chọn | Vì sao |
|---|---|---|
| Bộ tính | **Python** | Máy đã có sẵn; mã kiểm toán Tử Vi đã viết bằng Python nên tái sử dụng được |
| Dữ liệu | **SQLite** | Một file, không cần cài đặt |
| Giao diện | Trang web chạy **nội bộ trong máy** (chỉ địa chỉ 127.0.0.1, máy khác không truy cập được), mở trong một cửa sổ riêng như ứng dụng thường | Vẽ lịch, lá số, bảng đẹp và dễ hơn giao diện Windows truyền thống |
| Xuất Word/PDF | Bộ xuất Word đã có (Node.js) + Microsoft Word | Đã dùng cho sách |
| Xuất Excel | Thư viện Python openpyxl | Phải cài thêm (chờ duyệt khi bắt đầu viết mã) |
| Tiết khí chính xác | Công thức thiên văn tính ngay trên máy | Không cần tải dữ liệu, không cần Internet |

**Không Internet:** phần mềm không có đoạn mã nào gửi dữ liệu ra ngoài. Bộ kiểm thử sẽ có một phép thử kiểm tra điều này.

## 10. Giao diện dự kiến

### 10.1 Mười lăm màn hình

| # | Màn hình | Việc chính |
|---|---|---|
| 1 | Tổng quan cuộc đời | Trục 0–85 tuổi, dải đại vận, bấm vào năm để đi sâu |
| 2 | Hồ sơ | Dữ liệu sinh, khoảng sai số, mã băm dữ liệu gốc |
| 3 | Lá số Tử Vi | Sơ đồ 4×4, bấm vào cung để xem giải thích |
| 4 | Bát Tự | Tứ trụ, thập thần, đại vận; dụng thần theo từng trường phái |
| 5 | Lịch năm | 12 tháng; mỗi tháng có ký hiệu nhỏ theo từng bộ môn |
| 6 | Lịch tháng | Lưới ngày, bấm vào ngày để mở |
| 7 | Tra cứu ngày | Âm dương lịch, can chi, kết quả từng bộ môn |
| 8 | Tra cứu giờ | 12 giờ trong ngày, giờ đồng hồ và giờ mặt trời |
| 9 | Đặt câu hỏi | Nhập câu hỏi, bối cảnh, thời điểm; phần mềm gợi ý bộ môn và nói lý do |
| 10 | Kinh Dịch, Lục Hào | Nhập kết quả gieo, xem quẻ chủ, quẻ biến, hào động |
| 11 | Kỳ Môn | Bàn cửu cung theo giờ đã chọn |
| 12 | Phong Thủy | Nhập hướng nhà và sơ đồ phòng |
| 13 | Lịch sử luận giải | Tìm kiếm theo ngày, bộ môn, lĩnh vực, từ khóa |
| 14 | Nhật ký sự kiện | Ghi sự kiện, nối với dự báo, chấm điểm, thống kê |
| 15 | Xuất báo cáo | Chọn định dạng, bộ môn, mức riêng tư |

### 10.2 Phác thảo màn hình Tra cứu ngày

```
┌─────────────────────────────────────────────────────────────────────────┐
│ ◀ Tháng 3/2027 ▶      [Năm] [Tháng] [Ngày] [Giờ]       [ Xuất báo cáo ]  │
├────────────────────────┬────────────────────────────────────────────────┤
│  T2 T3 T4 T5 T6 T7 CN  │  Thứ Hai 15/03/2027 · 8/2 âm lịch Đinh Mùi     │
│   1  2  3  4  5  6  7  │  Ngày Bính Ngọ · tiết Kinh Trập                │
│   8  9 10 11 12 13 14  │  ───────────────────────────────────────────── │
│ [15]16 17 18 19 20 21  │  KẾT LUẬN NGẮN                                 │
│  22 23 24 25 26 27 28  │  (ghép từ các phiếu nhận định, nêu lý do)      │
│  29 30 31              │                                                │
│                        │  ▸ Tử Vi    ◐ nguồn yếu   2 thuận · 1 bất lợi  │
│  Ký hiệu từng bộ môn:  │  ▸ Bát Tự   ●             1 thuận · 2 bất lợi  │
│  TV ▪  BT ▪  KM ▪      │  ▸ Kỳ Môn   (chưa bật)                         │
│                        │  ───────────────────────────────────────────── │
│                        │  ĐỐI CHIẾU: ngược chiều về Tiền bạc            │
│                        │  Lý do: khác tầng thời gian (năm và ngày)      │
│                        │  ───────────────────────────────────────────── │
│                        │  Độ chắc phép tính: cao · Nguồn: 2 chưa đối    │
│                        │  chiếu trang  [Giải thích thuật ngữ]           │
└────────────────────────┴────────────────────────────────────────────────┘
```

### 10.3 Cách trình bày kết quả

Mỗi kết quả theo đúng 9 mục: kết luận ngắn, giải thích dễ hiểu, thuận lợi, bất lợi, lĩnh vực, căn cứ, đối chiếu, mức độ tin cậy, lời khuyên.

Vì không có AI, nội dung được **ghép từ câu viết sẵn** trong bảng quy tắc và kho giải thích, sau đó điền số liệu. Mỗi câu ghi rõ đến từ quy tắc nào. Thuật ngữ Hán Việt được gạch chân; rê chuột vào thì hiện giải thích.

Như vậy lời văn sẽ **khô và đều hơn** lời AI viết, nhưng mọi câu đều truy được nguồn. Khi cần luận sâu, bạn xuất báo cáo và mang sang AI bên ngoài.

**Hai thang tin cậy, không gộp làm một:**

- **Độ chắc của phép tính:** dữ liệu sinh đủ chưa, có sát ranh giới tiết khí hay giờ không.
- **Mức nguồn của quy tắc:** đã đối chiếu trang, có tên sách, phổ biến chưa rõ nguồn.

Không thang nào là xác suất sự kiện xảy ra.

## 11. Lộ trình (đã điều chỉnh theo quyết định bỏ AI)

Mỗi giai đoạn kết thúc bằng một bản để bạn duyệt. Chỉ sang giai đoạn sau khi bạn đồng ý.

| GĐ | Nội dung | Kết quả để duyệt |
|---|---|---|
| 1–2 | Kiểm kê, thiết kế | **Hai tài liệu này** |
| 3 | Lịch pháp chung, hồ sơ, cơ sở dữ liệu, sổ dự báo có khóa | Bảng đối chiếu lịch nhiều năm; kiểm thử khóa chống sửa |
| 4 | Tử Vi: đọc dữ liệu gốc (chỉ đọc), đại vận, tiểu hạn, lưu niên, 11 dấu hiệu, 4 cơ chế | Kết quả khớp 100% báo cáo kiểm toán |
| 5 | Bát Tự | Khớp Bát Tự Giai đoạn I và các ca đối chứng ngoài |
| 6 | Tra cứu năm, tháng, ngày, giờ, bộ đối chiếu, **bộ xuất 5 định dạng + bản ẩn danh** | Xuất thử một năm, một ngày |
| 7 | Kinh Dịch → Lục Hào → Kỳ Môn → Phong Thủy, từng bộ môn một | Mỗi bộ môn một lần duyệt |
| 8 | Giao diện đủ 15 màn hình, kho giải thích, báo cáo tổng hợp (**không còn bộ diễn giải AI**) | Bản chạy thử |
| 9 | Kiểm thử toàn diện, hướng dẫn sử dụng, đóng gói | Bản dùng lâu dài |
| Sau | Thái Ất, Đại Lục Nhâm, Mai Hoa Dịch Số… | Thêm ngăn kéo, không sửa lõi |

**Bản dùng được đầu tiên (MVP)**, sau giai đoạn 6, gồm:

- hồ sơ và lịch pháp;
- lá số Tử Vi và tổng quan 0–85 tuổi;
- Bát Tự đến lưu nhật, lưu thời;
- lịch năm, tháng, ngày, giờ bấm được;
- đối chiếu Tử Vi và Bát Tự;
- sổ dự báo có khóa và nhật ký sự kiện;
- bộ xuất DOCX, PDF, Markdown, JSON, Excel kèm bản ẩn danh.

## 12. Những gì đã thay đổi so với đề xuất trước

| Trước | Nay | Lý do |
|---|---|---|
| Có "bộ diễn giải bằng AI", tùy chọn tắt mặc định | **Bỏ hẳn.** Không có mã gọi AI | Quyết định của bạn: không chi phí, không phụ thuộc mô hình |
| Lời luận do AI viết | Ghép từ câu viết sẵn có nguồn; luận sâu do bạn mang sang AI ngoài | Mọi câu truy được nguồn |
| Xuất Word/PDF là phụ | **Bộ xuất 5 định dạng** thành chức năng chính, kèm hướng dẫn cho AI và bản ẩn danh | Đường nối duy nhất với AI, do bạn kiểm soát |
| GĐ8 "bộ diễn giải AI" | GĐ8 "giao diện + kho giải thích"; bộ xuất chuyển lên GĐ6 | Để MVP đã xuất được báo cáo |

## 13. Các điểm chờ bạn quyết định

1. **Duyệt** kiến trúc "ngăn kéo", khuôn phiếu nhận định và bộ xuất 5 định dạng.
2. **Tạo thư mục** `C:\Users\HUNG\Downloads\tu vi\phan_mem\`.
3. **Sao chép** `dauhieu.py` và `coche.py` từ thư mục tạm vào dự án (thư mục tạm có thể bị xóa).
4. **Dụng thần Bát Tự:** bạn xác nhận phương án của Giai đoạn I, hay để phần mềm hiển thị song song các trường phái?
5. **Kỳ Môn:** chọn phái khi tới giai đoạn 7.
6. **Mã hóa bản sao lưu** bằng mật khẩu: có hay không?
7. **Nhập bản dự báo 2027–2042** làm bản ghi đầu tiên của sổ dự báo?
8. Bạn có **sách hoặc bản PDF** nào để đối chiếu nguồn không?
