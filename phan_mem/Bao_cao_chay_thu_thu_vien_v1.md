## Thông tin báo cáo

**Báo cáo chạy thử thư viện mã nguồn mở (bản 1)**

- Ngày lập: 17/12/2026.
- Căn cứ: bạn đã duyệt *Báo cáo khảo sát mã nguồn mở bản 1* và cho phép cài thư viện để chạy thử, với cả ngày sinh giả lẫn ngày sinh thật.
- Mục đích: kiểm tra bằng cách chạy thật những điều báo cáo khảo sát mới suy ra từ việc đọc mã.
- Phạm vi: chỉ chạy thử để đo. **Chưa viết phần mềm.** Không sửa dữ liệu gốc. Mã băm của `Tu_vi_du_lieu_goc.json`, `la_so_hien_thi.json` và `Tu_vi_sach_Phan_I.md` không đổi sau khi chạy.

> **Quan trọng:** Báo cáo này đo **độ đúng của phép tính theo quy tắc**: lịch, an sao, lập trụ, lập quẻ. Nó **không** đo khả năng dự đoán sự kiện thực tế.

### Môi trường chạy thử

| Mục | Chi tiết |
|---|---|
| Thư mục cách ly | `phan_mem\thu_nghiem` (môi trường Python riêng `.venv` và thư viện Node riêng `node_modules`, không đụng Python/Node chung của máy) |
| Thư viện Python | lunar-python 1.5.0, tyme4py 1.5.2, najia 2.0.1, iztro-py 0.5.1, lasotuvi (mã GitHub bản ace8379) |
| Thư viện Node | iztro 2.7.1 |
| Nguồn tải | PyPI, npm, GitHub chính thức |
| Mạng | Chỉ dùng mạng để tải thư viện. Khi chạy thử không gửi dữ liệu nào ra ngoài |
| Dung lượng | Khoảng 51 MB (Python) và 8 MB (Node); không đưa lên GitHub |

**Ghi chú về lasotuvi:** lasotuvi kèm danh sách thư viện phụ thuộc từ năm 2018. Một gói trong đó (typed-ast) không còn cài được trên Python mới. Tôi cài lasotuvi **không kèm phụ thuộc**. Phần an sao và lịch không cần các gói đó, nên vẫn chạy bình thường.

**Không cài** ichingshifa và kinqimen (chưa có trong danh sách bạn duyệt).

## 1. Tóm tắt kết quả

1. **Lịch Việt Nam:** thuật toán Hồ Ngọc Đức (bản trong lasotuvi) tính đúng cả 4 năm Tết có ghi trong tài liệu của tác giả. Trong 73.384 ngày từ 1900 đến 2100, có **2.785 ngày (3,8%)** ngày âm lịch Việt Nam khác Trung Quốc, và **9 năm** Tết rơi vào ngày khác nhau.
2. **Không đổi được lịch Trung Quốc sang Việt Nam bằng cách đổi múi giờ.** Chạy thuật toán Hồ Ngọc Đức theo UTC+8 vẫn khác lunar-python ở 214 ngày. Đây là bằng chứng chạy thật cho nhận định trong báo cáo khảo sát.
3. **Tử Vi, lá số thật:** lasotuvi khớp **105/113** vị trí với lá số đã kiểm toán. iztro khớp **84/113**, và thiếu hẳn 19 sao Việt Nam.
4. **lasotuvi có một lỗi lập trình thật:** sao Thai và sao Dưỡng bị đặt đảo chỗ nhau. Lỗi này xảy ra **ở mọi lá số**, không phải khác biệt trường phái.
5. **iztro dùng lịch Trung Quốc:** nếu nhập dương lịch, 37/600 ngày ngẫu nhiên (6,2%) bị hiểu sai ngày âm lịch Việt Nam. Ở các ngày đó, cả 14 chính tinh đều có thể lệch. Nếu nhập âm lịch Việt Nam, iztro **từ chối** một số ngày và **lặng lẽ bỏ** tháng nhuận Việt Nam.
6. **Khi nhập đúng âm lịch Việt Nam**, iztro và lasotuvi khớp **100%** ở Mệnh, Thân, Cục, 14 chính tinh, Lộc Tồn, Kình Dương, Đà La, Xương Khúc, Tả Hữu, Không Kiếp, Thiên Mã, Hóa Lộc, Hóa Quyền. Phần còn khác là do quy tắc trường phái (Khôi Việt, Hỏa Linh, Hóa Khoa và Hóa Kỵ của năm Canh, Nhâm).
7. **Bát Tự:** tứ trụ thật Mậu Dần, Nhâm Tuất, Ất Tỵ, Kỷ Mão đúng ở mọi phút trong giờ Mão. lunar-python và tyme4py khớp **2.855/2.855** phép thử. Lớp đệm giờ Việt Nam là **bắt buộc**: không có nó, cả 720 ca sinh ngay sau giờ giao tiết đều bị sai trụ tháng.
8. **Khởi vận:** thư viện cho ngày 11–20/05/2003 tùy phút sinh. Kết quả này khớp Bát Tự Giai đoạn I trong khoảng 1 ngày.
9. **Phát hiện một sai số nhỏ trong Bát Tự Giai đoạn I:** Lập Đông 1998 là **22:08** giờ Việt Nam, không phải 22:01 như bản đó ghi. Ngày khởi vận chỉ dịch khoảng nửa ngày, nhưng vẫn cần ghi sổ.
10. **Lục Hào:** najia lập đúng cả 4 quẻ chuẩn đem thử (tên quẻ, cung, thế ứng, lục thân, nạp giáp), đúng lục thần và tuần không. Có một lỗi nhỏ khi khởi tạo.
11. **iztro-py** (bản Python) cho kết quả giống hệt iztro (bản JavaScript) ở **677/677** lá số.

## 2. Lịch pháp

| Phép thử | Kết quả |
|---|---|
| Số ngày đã so (31/01/1900 – 31/12/2100) | 73.384 |
| Ngày âm lịch Việt Nam (Hồ Ngọc Đức UTC+7) khác Trung Quốc (lunar-python) | 2.785 ngày (3,8%) |
| Hồ Ngọc Đức chạy theo UTC+8 vẫn khác lunar-python | 214 ngày |
| Năm có Tết Việt Nam khác Trung Quốc | 9 năm: 1903, 1935, 1965, 1968, 1969, 1985, 2007, 2030, 2053 |
| Tết 1985, 2007, 2030, 2053 theo tài liệu Hồ Ngọc Đức | Khớp cả 4 (21/01/1985, 17/02/2007, 02/02/2030, 18/02/2053) |
| Tiết khí rơi vào ngày khác nhau khi đổi từ giờ Bắc Kinh sang giờ Việt Nam | 203 lần trong 201 năm |

**Giải thích dễ hiểu:**
- Ngày mùng 1 âm lịch là ngày có trăng mới. Trăng mới xảy ra vào một thời khắc. Nếu thời khắc đó rơi vào khoảng 23:00–24:00 giờ Bắc Kinh, thì ở Việt Nam đó vẫn là ngày hôm trước. Vì thế mùng 1 có thể lệch một ngày, kéo theo cả tháng và có khi cả năm.
- Tiết khí (như Lập Xuân, Lập Đông) cũng là một thời khắc. Đổi sang giờ Việt Nam chỉ cần trừ đúng 1 giờ, nên không có lỗi. Nhưng 203 lần trong 201 năm, việc trừ 1 giờ làm tiết khí lùi sang ngày hôm trước.

## 3. Tử Vi

### 3.1. Lá số thật so với bản đã kiểm toán

Bản đã kiểm toán có 113 mục: các sao, Mệnh, Thân, Tứ Hóa, Tuần, Triệt.

| Bộ tính | Khớp | Không có sao | Lệch vị trí |
|---|---|---|---|
| lasotuvi | 105/113 | 1 (gọi Quan Phủ là "Quan phù") | 7 |
| iztro (nhập âm lịch Việt Nam) | 84/113 | 19 | 10 |

**Các chỗ lasotuvi khác bản kiểm toán:**

| Sao | Bản kiểm toán | lasotuvi | Nguyên nhân |
|---|---|---|---|
| Thai | Tý | Sửu | **Lỗi mã.** Thứ tự đúng là ... Tuyệt, Thai, Dưỡng, Tràng Sinh. Mã lại đặt Thai lùi 1 cung và Dưỡng lùi 2 cung từ Tràng Sinh, tức đảo hai sao |
| Dưỡng | Sửu | Tý | Cùng lỗi trên |
| Thiên Khôi | Sửu | Mùi | Khác quy tắc: lasotuvi đảo Khôi Việt cho năm Mậu |
| Thiên Việt | Mùi | Sửu | Cùng lý do |
| Thiên Giải | Thìn | Tý | Khác quy tắc an sao |
| Phá Toái | Dậu | Tỵ | lasotuvi an năm Dần, Thân, Tỵ, Hợi ở Tỵ; bản kiểm toán ở Dậu. **Cần sách để xác định** |
| Quan Phủ (vòng Bác Sĩ) | Thìn | ghi tên "Quan phù" ở Thìn | Chỉ khác tên, cùng vị trí |

**Các chỗ iztro khác bản kiểm toán:**

| Sao | Bản kiểm toán | iztro | Nguyên nhân |
|---|---|---|---|
| Linh Tinh | Tý | Ngọ | Phái Trung Quốc an Hỏa Tinh và Linh Tinh cùng chiều |
| Thiên Quý | Mão | Hợi | Khác quy tắc an sao |
| Giải Thần | Thân | Thìn | **Trùng tên, khác sao:** Giải Thần của iztro an theo tháng, không phải sao Giải Thần của Việt Nam |
| Phi Liêm, Đại Hao, Tiểu Hao | 1 cung | 2 cung | iztro có thêm sao cùng tên trong vòng Thái Tuế kiểu Trung Quốc |
| Tuần, Triệt | 2 cung mỗi loại | 1 cung mỗi loại | iztro chỉ ghi một cung |

**19 sao Việt Nam iztro không có:** Quốc Ấn, Trực Phù, Thái Tuế, Thiếu Dương, Đào Hoa, Địa Giải, Thiên Giải, Thiên La, Lưu Hà, Thiếu Âm, Tử Phù, Tuế Phá, Văn Tinh, Thiên Y, Đẩu Quân, Đường Phù, Địa Võng, Kiếp Sát, Phúc Đức.

**Độ sáng (miếu, vượng, đắc, hãm):** lasotuvi khớp 24/25 sao có ghi độ sáng (Thiên Phủ không được ghi). iztro khớp 7/20, vì dùng bảng độ sáng Trung Quốc. Ví dụ: Thiên Lương ở Mùi bản kiểm toán ghi Đắc, iztro ghi Vượng.

### 3.2. Ngày sinh giả

Tổng cộng 697 lá số:
- 1 lá số thật;
- 76 ca biên: Tết Việt Nam khác Trung Quốc, tháng nhuận, quanh Lập Xuân, hai đầu khoảng năm; mỗi ngày thử giờ Tý và giờ Ngọ, nam và nữ;
- 600 ngày ngẫu nhiên từ 1900 đến 2100;
- 20 ca giờ Tý muộn, tính riêng ở mục 3.3.

So lasotuvi với iztro trên 677 lá số (không tính giờ Tý muộn), theo hai cách nhập vào iztro:

| Mục so | Nhập dương lịch (iztro tự đổi theo lịch Trung Quốc) | Nhập âm lịch Việt Nam |
|---|---|---|
| Ngày âm lịch | 65 lệch | 6 lệch (tháng nhuận bị bỏ) |
| Mệnh, Thân | 33 lệch | 0 |
| Cục | 27 lệch | 0 |
| Mỗi chính tinh trong 14 sao | 48 lệch | 0 |
| Lộc Tồn, Kình Dương, Đà La, Thiên Mã | 25 lệch | 0 |
| Văn Xương, Văn Khúc, Địa Không, Địa Kiếp | 0 | 0 |
| Tả Phù, Hữu Bật | 33 lệch | 0 |
| Thiên Khôi, Thiên Việt | 304 lệch | 295 lệch |
| Hỏa Tinh / Linh Tinh | 392 / 386 lệch | 376 / 374 lệch |
| Hóa Lộc / Hóa Quyền | 50 / 46 lệch | 0 / 0 |
| Hóa Khoa / Hóa Kỵ | 171 / 126 lệch | 138 / 87 lệch |

**Đọc bảng này thế nào:**
- **Cột giữa** cho thấy hậu quả của việc dùng lịch Trung Quốc. Riêng 600 ngày ngẫu nhiên, iztro hiểu sai ngày âm lịch Việt Nam ở 37 ngày (6,2%). Ở các ngày đó, Mệnh, Cục và cả 14 chính tinh có thể lệch. Tôi đã kiểm tra: lịch của iztro trùng **100%** với lunar-python, tức là lịch Trung Quốc.
- **Cột phải** cho thấy khi nhập đúng âm lịch Việt Nam, khung lá số của hai bộ tính giống hệt nhau. Phần còn lệch đều có quy luật theo can năm:
  - Khôi Việt chỉ lệch ở các năm Mậu (67), Đinh (68), Canh (106), Nhâm (54); các can khác khớp.
  - Hóa Khoa chỉ lệch ở năm Canh (87) và Nhâm (51); Hóa Kỵ chỉ lệch ở năm Canh (87).
  - Hỏa Tinh và Linh Tinh lệch khoảng 55% do hai phái an theo chiều khác nhau.
- Những chỗ lệch này là **khác quy tắc trường phái**, không phải lỗi tính. Bộ tính nào đúng theo Tân Biên phải xác định bằng sách, không xác định được bằng cách chạy máy.

**Nhập âm lịch Việt Nam vào iztro cũng có vấn đề:**
- 1 ngày (30 tháng Giêng năm 1985 theo lịch Việt Nam) bị iztro **từ chối** là "ngày âm lịch không hợp lệ", vì tháng đó theo lịch Trung Quốc chỉ có 29 ngày.
- Tháng nhuận Việt Nam (nhuận tháng 7 năm 1900, các tháng nhuận năm 1917 và 1938) bị iztro **lặng lẽ đổi thành tháng thường**, không báo lỗi. Đây là loại lỗi nguy hiểm nhất, vì người dùng không biết.

### 3.3. Giờ Tý muộn (23:00–24:00)

iztro coi giờ Tý muộn là **sang ngày hôm sau** (20/20 ca đều cộng 1 ngày âm lịch). lasotuvi không tự cộng: người dùng phải tự nhập ngày. Các sách và các thầy làm khác nhau, nên đây là **quyết định bạn cần chốt** (mục 7).

### 3.4. iztro và iztro-py

iztro-py (bản chuyển sang Python) cho vị trí 14 chính tinh và các phụ tinh chính **giống hệt** iztro ở 677/677 lá số. Các sao nhỏ không so được, vì iztro-py chưa dịch tên chúng.

## 4. Bát Tự

### 4.1. Lá số thật

Giờ sinh là giờ Mão, chưa biết phút. Tôi thử ba thời điểm. Lớp đệm thời gian hoạt động như sau:
- trụ năm và trụ tháng tính theo thời khắc (giờ Việt Nam cộng 1 giờ, tức giờ Bắc Kinh cùng lúc);
- trụ ngày và trụ giờ tính theo giờ địa phương Việt Nam.

| Giờ sinh | Tứ trụ | Khởi vận (lunar-python) | Khởi vận (tyme4py, 4 cách tính) |
|---|---|---|---|
| 05:00 | Mậu Dần, Nhâm Tuất, Ất Tỵ, Kỷ Mão | 4 năm 6 tháng 25 ngày → 20/05/2003 | 15/05 đến 20/05/2003 |
| 05:59 | Như trên | 4 năm 6 tháng 20 ngày → 16/05/2003 | 15/05 đến 16/05/2003 |
| 06:59 | Như trên | 4 năm 6 tháng 15 ngày → 11/05/2003 | 05/05 đến 11/05/2003 |

- Tứ trụ **không đổi** trong cả giờ Mão, nên việc chưa biết phút sinh không ảnh hưởng tứ trụ.
- Bát Tự Giai đoạn I ghi: khởi vận thuận, khoảng 4 năm 6,7–6,8 tháng, tức khoảng 16–21/05/2003 cho 05:00–05:59. Thư viện cho 16–20/05/2003. **Khớp trong khoảng 1 ngày.** Phần chênh nhỏ đến từ cách làm tròn và từ sai số Lập Đông dưới đây.

**Sai số Lập Đông 1998:**
- lunar-python: 07/11/1998 23:08:23 giờ Bắc Kinh, tức **22:08** giờ Việt Nam.
- Một trang tra tiết khí độc lập cũng ghi 23:08:23.
- Bát Tự Giai đoạn I ghi 22:01, lệch 7 phút.
- Ảnh hưởng: theo quy đổi 1 giờ = 5 ngày, 7 phút làm ngày khởi vận muộn hơn khoảng nửa ngày. Không đổi kết luận, nhưng cần ghi sổ.
- Tôi **chưa sửa** tài liệu Giai đoạn I.

### 4.2. Lớp đệm giờ Việt Nam là bắt buộc

Tôi tạo 720 ca sinh **20 phút sau** giờ giao tiết, tính theo giờ Việt Nam: 60 năm ngẫu nhiên × 12 tiết đổi tháng.

| Cách nhập | Số ca sai trụ tháng (có ca sai cả trụ năm) |
|---|---|
| Có lớp đệm | 0/720 |
| Nhập thẳng giờ Việt Nam vào thư viện | **720/720** |

Ví dụ: sinh 04/02/1983 lúc 16:59 giờ Việt Nam, ngay sau Lập Xuân. Đúng phải là năm Quý Hợi, tháng Giáp Dần. Nhập thẳng thì ra năm Nhâm Tuất, tháng Quý Sửu: **sai cả năm lẫn tháng**.

Tính trên mọi giờ sinh, chỉ khoảng 0,14% số người rơi vào khoảng nguy hiểm này. Nhưng với những người đó thì cả lá số sai.

### 4.3. Hai thư viện so với nhau và giờ Tý muộn

- lunar-python và tyme4py cho tứ trụ **giống hệt** nhau ở 2.855/2.855 thời điểm ngẫu nhiên (1901–2099).
- Giờ Tý muộn (ví dụ 23:30 ngày 01/01/2000) có hai cách tính:
  - "phái 1": đổi ngày lúc 23 giờ, trụ ngày ra **Kỷ Mùi**;
  - "phái 2": đổi ngày lúc 0 giờ, trụ ngày ra **Mậu Ngọ**.
  - tyme4py mặc định theo phái 1.
  - Đây cũng là **quyết định bạn cần chốt**, và nên chốt giống quy ước bên Tử Vi.

## 5. Lục Hào (najia)

Các quẻ đem thử là những quẻ chuẩn có trong mọi sách Lục Hào thông dụng.

| Quẻ | Tên quẻ | Cung | Thế, ứng | Lục thân | Nạp giáp |
|---|---|---|---|---|---|
| Thuần Càn | Đúng | Càn | Đúng (hào 6, hào 3) | Đúng | Giáp Tý, Giáp Dần, Giáp Thìn, Nhâm Ngọ, Nhâm Thân, Nhâm Tuất |
| Thuần Khôn | Đúng | Khôn | Đúng (hào 6, hào 3) | Đúng | Ất Mùi, Ất Tỵ, Ất Mão, Quý Sửu, Quý Hợi, Quý Dậu |
| Thiên Phong Cấu | Đúng | Càn | Đúng (hào 1, hào 4) | Đúng | Tân Sửu, Tân Hợi, Tân Dậu, Nhâm Ngọ, Nhâm Thân, Nhâm Tuất |
| Địa Thiên Thái | Đúng | Khôn | Đúng (hào 3, hào 6) | Đúng | Giáp Tý, Giáp Dần, Giáp Thìn, Quý Sửu, Quý Hợi, Quý Dậu |

- Lục thần: ngày Giáp Tuất cho Thanh Long ở hào 1. **Đúng.**
- Tuần không: Thân, Dậu. **Đúng** với tuần Giáp Tuất.
- Quẻ biến: được tính tự động.

**Lưu ý về najia:**
- Gọi `Najia()` không kèm tham số thì chương trình **báo lỗi** ngay. Phải ghi `Najia(verbose=0)`. Đây là lỗi nhỏ trong mã.
- Lời quẻ của najia nằm trong file `pickle`, loại file có thể chứa mã chạy ẩn. Tôi **không gọi** phần lời quẻ, nên file đó không được mở.
- najia lấy trụ tháng theo giờ Bắc Kinh, nên khi dùng cho người Việt cũng phải đi qua lớp đệm thời gian như Bát Tự.
- najia **không có phần luận** (hàm luận quẻ để trống), đúng như báo cáo khảo sát.

## 6. Sổ ghi chênh lệch

| Mã | Nội dung | Bên A | Bên B | Loại | Việc cần làm |
|---|---|---|---|---|---|
| CL-01 | Thai, Dưỡng đảo chỗ | Bản kiểm toán | lasotuvi | Lỗi mã | Không dùng vòng Tràng Sinh của lasotuvi, hoặc sửa trong bản sao riêng có ghi chú |
| CL-02 | Khôi Việt năm Mậu, Đinh, Canh, Nhâm | lasotuvi | iztro | Khác trường phái | Xác định theo trang sách Tân Biên |
| CL-03 | Thiên Giải | Bản kiểm toán (Thìn) | lasotuvi (Tý) | Khác quy tắc | Xác định theo sách |
| CL-04 | Phá Toái năm Dần | Bản kiểm toán (Dậu) | lasotuvi (Tỵ) | Chưa rõ | Xác định theo sách |
| CL-05 | Hỏa Tinh, Linh Tinh | lasotuvi | iztro | Khác trường phái | Giữ cách an của bản kiểm toán |
| CL-06 | Hóa Khoa, Hóa Kỵ năm Canh, Nhâm | lasotuvi | iztro | Khác trường phái | Xác định theo sách (đã nêu trong báo cáo khảo sát) |
| CL-07 | Độ sáng chính tinh | Bản kiểm toán | iztro | Khác trường phái | Dùng bảng độ sáng Việt Nam |
| CL-08 | Ngày âm lịch | Hồ Ngọc Đức | iztro | Khác lịch | Không cho iztro tự đổi dương lịch |
| CL-09 | Tháng nhuận bị bỏ, ngày 30 bị từ chối | Âm lịch Việt Nam | iztro | Lỗi khi dùng cho Việt Nam | Không dùng iztro cho tháng nhuận; nếu dùng thì báo rõ |
| CL-10 | Tuần, Triệt ghi 1 cung | Bản kiểm toán | iztro | Khác cách trình bày | Dùng cách ghi 2 cung |
| CL-11 | Giờ Tý muộn | Phái 1 | Phái 2 | Khác quy ước | Bạn chốt |
| CL-12 | Giờ Lập Đông 1998 | Giai đoạn I (22:01) | lunar-python (22:08) | Sai số trong Giai đoạn I | Bạn duyệt thì ghi chú vào bản mới của Giai đoạn I |
| CL-13 | Thiên Quý | Bản kiểm toán (Mão) | iztro (Hợi) | Khác quy tắc | Giữ bản kiểm toán |
| CL-14 | Giải Thần, Phi Liêm, Đại Hao, Tiểu Hao | Sao Việt Nam | Sao cùng tên của iztro | Trùng tên, khác sao | Đặt mã riêng cho từng sao khi xây phần mềm |
| CL-15 | `Najia()` báo lỗi | najia | — | Lỗi mã nhỏ | Luôn gọi `Najia(verbose=0)` |

## 7. Kết luận và việc cần bạn quyết định

**Kết luận cập nhật** (đều củng cố báo cáo khảo sát):
1. **Lịch:** dùng Hồ Ngọc Đức UTC+7. Đã chứng minh bằng chạy thật.
2. **Tử Vi:** bộ tính đã kiểm toán vẫn là chuẩn.
   - lasotuvi gần nhất với bản kiểm toán (105/113), nhưng có lỗi Thai/Dưỡng và vài quy tắc khác. Chỉ dùng để đối chiếu.
   - iztro chỉ đáng dùng cho phần lưu nguyệt, lưu nhật, lưu thời. Khi dùng, phải nhập âm lịch Việt Nam và chặn tháng nhuận.
3. **Bát Tự:** dùng lunar-python kèm lớp đệm giờ Việt Nam; tyme4py dùng để đối chiếu.
4. **Lục Hào:** dùng phần lập quẻ của najia. Phần luận do bạn hoặc AI bên ngoài đảm nhận, đúng nguyên tắc phần mềm không có AI.

**Việc cần bạn quyết định:**
1. Giờ Tý muộn (23:00–24:00) tính sang ngày hôm sau hay giữ ngày cũ? Áp dụng chung cho Tử Vi và Bát Tự.
2. Có cung cấp được trang sách Tân Biên cho Khôi Việt, Thiên Giải, Phá Toái, Tứ Hóa Canh/Nhâm không, để chốt sổ chênh lệch CL-02, 03, 04, 06?
3. Có cho ghi chú sai số Lập Đông (22:08) vào bản mới của Bát Tự Giai đoạn I không?
4. Có chuyển sang Giai đoạn 3 (kiến trúc và lựa chọn công nghệ) không?

## 8. Tệp và cách chạy lại

Tất cả nằm trong `phan_mem\thu_nghiem`:

| Tệp | Nội dung |
|---|---|
| `t1_lich.py` | So lịch Việt Nam và Trung Quốc 1900–2100, tiết khí |
| `t2_tuvi.py`, `t_iztro_dump.js` | So lasotuvi, iztro, iztro-py và bản kiểm toán |
| `t2b_thongke.py`, `t2c_lich_iztro.py` | Thống kê phụ cho Tử Vi |
| `t3_battu_luchao.py` | Bát Tự, lớp đệm thời gian, Lục Hào |
| `ket_qua\*.json` | Toàn bộ kết quả chi tiết |

Chạy lại bằng lệnh `.venv\Scripts\python t1_lich.py` (tương tự cho t2, t3), gõ trong thư mục `thu_nghiem`. Môi trường `.venv` và `node_modules` không đưa lên GitHub. Cài lại bằng danh sách phiên bản ở mục Thông tin báo cáo.

## Nguồn

- Thuật toán lịch Hồ Ngọc Đức: bản Python trong lasotuvi (`Lich_HND.py`, ghi "(c) 2006 Ho Ngoc Duc").
- Giờ Lập Đông 1998 đối chiếu: https://jieqi.bmcx.com/98_lidong__jieqi/
- Mã nguồn các thư viện: PyPI (lunar-python, tyme4py, najia, iztro-py), npm (iztro), GitHub doanguyen/lasotuvi.
