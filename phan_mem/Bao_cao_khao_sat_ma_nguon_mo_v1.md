## Thông tin báo cáo

**Báo cáo khảo sát mã nguồn mở — Giai đoạn 1 và 2 (bản 1)**

- Ngày lập: 17/12/2026.
- Mục đích: chọn thư viện mã nguồn mở cho phần mềm luận giải cá nhân chạy trên Windows, không có AI bên trong.
- Phạm vi: chỉ đọc mã nguồn, tài liệu và giấy phép trên GitHub. **Không cài đặt, không chạy** bất kỳ thư viện nào. Không sửa dữ liệu gốc. Chưa viết phần mềm.
- Thông số GitHub (số sao, người đóng góp, ngày cập nhật) lấy ngày 17/12/2026 và chỉ dùng để tham khảo, không dùng để chấm chất lượng.

> **Quan trọng:** Báo cáo này đánh giá **độ đúng của phép tính theo quy tắc** (an sao, lập quẻ, lập bàn có đúng với quy tắc của trường phái không). Nó **không** đánh giá khả năng dự đoán sự kiện thực tế của bất kỳ bộ môn nào. Hai việc này hoàn toàn khác nhau.

### Ba mức kiểm tra

Mỗi dự án được ghi rõ đã kiểm tra tới mức nào:

| Mức | Ý nghĩa |
|---|---|
| **A** | Đã đọc mã nguồn của các phần chính: quy tắc tính, bộ kiểm thử, thư viện phụ thuộc |
| **B** | Mới đọc phần giới thiệu (README) và giấy phép |
| **C** | Mới thấy qua tìm kiếm, chưa mở |

Ở mức A, tôi đọc mã nguồn chứ chưa chạy. Vì vậy một số kết luận về kết quả an sao là **suy ra từ việc đọc quy tắc trong mã**. Muốn chắc chắn phải chạy thử ở Giai đoạn 4 với ngày sinh giả.

## 1. Tóm tắt kết luận

1. **Lịch âm Việt Nam:** dùng thuật toán Hồ Ngọc Đức theo giờ UTC+7, tự viết lại từ bài mô tả công khai của tác giả. Bộ kiểm toán cũ của bạn đã có sẵn thuật toán này. Không có thư viện Trung Quốc nào dùng thay được, vì chúng cộng cứng giờ Bắc Kinh vào mọi phép tính ngày sóc.
2. **Tử Vi:** giữ bộ tính đã kiểm toán làm chuẩn. **lasotuvi** và **iztro** chỉ nên dùng để đối chiếu. Đọc mã cho thấy cả hai đều **khác** lá số đã kiểm toán ở một số sao. lasotuvi ghi rõ trong mã rằng nó theo sách của cụ Thiên Lương, không phải Tân Biên.
3. **Bát Tự:** **lunar-python / tyme4py** tốt nhất (giấy phép MIT, không phụ thuộc thư viện nào khác, có kiểm thử, cập nhật đều). Nhưng phải bọc thêm một lớp xử lý giờ Việt Nam, không được đưa giờ Việt Nam thẳng vào.
4. **Lục Hào:** **najia** lập quẻ được (lục thân, lục thần, thế ứng, tuần không). Nó **không có phần luận**: hàm luận quẻ để trống.
5. **Kinh Dịch:** ichingshifa có dữ liệu 64 quẻ nhưng cất trong file `pickle`, một dạng file có thể chứa mã chạy ẩn. Nên tự lập bảng 64 quẻ từ văn bản cổ.
6. **Kỳ Môn:** kinqimen có chức năng tốt nhưng **thư mục mã không có file giấy phép**. Chưa dùng được khi chưa làm rõ.
7. **Phong Thủy:** không tìm được thư viện đủ tin cậy. Sẽ phải lập quy tắc thành bảng dữ liệu, có ghi nguồn sách.

## 2. Lịch pháp, can chi, 24 tiết khí

### 2.1 Lịch Việt Nam khác lịch Trung Quốc ở đâu

Theo bài viết của Hồ Ngọc Đức (trang gốc ở Đại học Leipzig hiện báo lỗi 404, tôi đọc qua bản lưu trữ web.archive.org):

- **Ngày sóc** (ngày đầu tháng âm) là ngày chứa thời điểm trăng mới, tính theo giờ địa phương. Việt Nam tính theo kinh tuyến 105° Đông (UTC+7), Trung Quốc theo 120° Đông (UTC+8).
- Ví dụ trong bài: trăng mới lúc 16:24:45 giờ quốc tế (GMT) là 23:24:45 ở Hà Nội, nên **cùng ngày**. Ở Bắc Kinh lại là 00:24:45 **ngày hôm sau**. Tháng âm lịch Trung Quốc vì thế bắt đầu chậm hơn Việt Nam một ngày.
- Lệch một ngày sóc có thể kéo theo lệch tháng nhuận. Năm 1985 là ví dụ rõ nhất.

| Năm | Tết Việt Nam | Tết Trung Quốc | Ghi chú |
|---|---|---|---|
| 1985 | 21/01/1985 | 20/02/1985 | Lệch cả một tháng do khác tháng nhuận |
| 2007 | 17/02/2007 | 18/02/2007 | Lệch một ngày |
| 2030 | 02/02/2030 | 03/02/2030 | Lệch một ngày |
| 2053 | 18/02/2053 | 19/02/2053 | Lệch một ngày |

*Nguồn: Hồ Ngọc Đức, "Computing the Vietnamese lunar calendar", bản lưu trữ web.archive.org.*

**Kết luận:** chỉ sửa UTC+8 thành UTC+7 trong một thư viện Trung Quốc là không đủ. Ba lý do:

- Thư viện Trung Quốc chứa sẵn **bảng hiệu chỉnh lịch sử** theo lịch chính thức của Trung Quốc.
- Quy tắc đặt tháng nhuận được tính trên ngày sóc theo giờ Bắc Kinh.
- Giờ +8 được viết cứng ở nhiều chỗ trong mã.

Lịch âm Việt Nam phải tính bằng thuật toán riêng.

### 2.2 Đánh giá từng nguồn lịch

| Dự án | Mức | Kết quả đọc mã |
|---|---|---|
| **Thuật toán Hồ Ngọc Đức** (bài viết và mã mẫu năm 2006) | A | Chuẩn lịch Việt Nam UTC+7; dùng công thức thiên văn rút gọn của Jean Meeus. Tác giả ghi rõ bản rút gọn kém chính xác hơn chương trình trực tuyến của ông. Đã có sẵn trong bộ kiểm toán của bạn và trong file `Lich_HND.py` của lasotuvi. Trên trang lưu trữ tôi **chưa thấy điều khoản giấy phép**, nên đề xuất tự viết lại từ bài mô tả thuật toán chứ không chép mã |
| **FelixTNG/vn-lunar-calendar** | A | Giấy phép MIT. Viết bằng Rust, có bản JavaScript; muốn dùng từ Python phải cài bộ công cụ Rust. Thuật toán chính là thuật toán Hồ Ngọc Đức (ghi rõ trong phần cảm ơn và trong mã: hằng số `VN_TZ = 7.0`). Có khoảng 12 bài kiểm thử, gồm Tết 2007 khác Trung Quốc và tháng nhuận 2020, 2023, 2025. Dự án mới lập ngày 17/08/2026: 1 người viết, chưa ai gắn sao, chưa phát hành chính thức. **Dùng UTC+7 cho mọi năm 1900–2100**, nên các năm xa trong quá khứ cần kiểm riêng |
| **6tail/lunar-python** | A | Giấy phép MIT. Python thuần, không phụ thuộc thư viện khác. Tính tiết khí và ngày sóc rất chính xác (thuật toán "Thọ Tinh" có hiệu chỉnh ΔT). **Cộng cứng 8 giờ** (`+ ONE_THIRD` ngày) vào mọi thời điểm tiết khí và sóc, tức giờ Bắc Kinh. Âm lịch tính ra là **âm lịch Trung Quốc** |
| **6tail/tyme4py** | A (một phần) | Bản kế nhiệm của lunar-python, cùng tác giả, MIT, cập nhật 15/12/2026. Thiết kế mới hơn, cho phép chọn quy tắc khởi vận. Cùng giả định giờ Bắc Kinh |

### 2.3 Cách dùng đúng thư viện Trung Quốc cho người sinh ở Việt Nam

- **Tiết khí** là một **khoảnh khắc** thiên văn, giống nhau trên toàn cầu. Lấy thời điểm thư viện tính ra rồi trừ đúng 1 giờ là được giờ Việt Nam. Phép đổi này đúng tuyệt đối.
- **Ngày sóc và tháng âm** là **ngày lịch**, phụ thuộc múi giờ. Không đổi được bằng cách trừ giờ. Phải tính bằng thuật toán Việt Nam.
- **Trụ tháng và trụ năm trong Bát Tự** đổi theo tiết khí. Khi nhờ thư viện quyết định, phải đưa vào thời điểm đã quy về giờ Bắc Kinh. Ví dụ: người sinh 05:30 ở Việt Nam thì đưa vào 06:30.
- **Trụ ngày và trụ giờ** theo giờ địa phương. Phải tính bằng giờ Việt Nam, kể cả khi có hiệu chỉnh giờ mặt trời.

Vì vậy phần mềm cần một **lớp đệm thời gian** riêng: mọi thời điểm đi vào thư viện Trung Quốc đều phải đi qua lớp này, và lớp này phải có kiểm thử riêng.

## 3. Tử Vi Đẩu Số

### 3.1 lasotuvi (doanguyen/lasotuvi) — mức A

- **Chức năng:** an sao toàn bộ lá số; đại hạn, tiểu hạn, Đẩu Quân; lịch âm dương theo Hồ Ngọc Đức với `timeZone=7`.
- **Không có:** lưu niên, lưu nguyệt, lưu nhật, lưu thời; độ sáng (miếu, vượng, hãm) chưa kiểm.
- **Trường phái:** mã ghi rõ nhiều chỗ: *"An theo 10 câu của cụ Thiên Lương trong cuốn Số tử vi dưới mắt khoa học"*, *"Theo sách Số tử vi dưới góc nhìn khoa học"*. **Không có căn cứ** để coi lasotuvi là theo Tân Biên.
- **Tác giả tự ghi những điểm còn nghi vấn ngay trong mã:**
  - Thiên Giải đếm có nhảy cung hay không.
  - Cách an Ân Quang, Thiên Quý.
  - Lưu Hà, Thiên Trù: *"Sách cụ Thiên Lương không đề cập đến 2 sao này. Mong mọi người kiểm chứng."*
- **Kiểm thử:** có 3 file, nhưng chỉ thử "tạo được lá số", **không kiểm kết quả an sao** nào.
- **Tình trạng:**
  - 2 người đóng góp; lập năm 2016; cập nhật gần nhất 13/04/2026.
  - Danh sách thư viện phụ thuộc cố định ở phiên bản năm 2018 (pytest 3.5, mypy 0.580); hệ thống kiểm thử tự động Travis CI đã ngừng.
  - Mã dùng phép so sánh `is` với số. Python mới sẽ hiện cảnh báo nhưng vẫn chạy.
- **Giấy phép:** MIT. File `Lich_HND.py` bên trong ghi "(c) 2006 Ho Ngoc Duc". Mã gốc của Hồ Ngọc Đức chưa rõ giấy phép (xem mục 2.2).

### 3.2 iztro (SylarLong/iztro) — mức A

- **Chức năng:**
  - An sao đầy đủ, có độ sáng.
  - Các tầng thời gian: đại hạn, tiểu hạn, lưu niên, lưu nguyệt, lưu nhật, lưu thời, kèm sao lưu.
  - Hỗ trợ nhiều ngôn ngữ, có tiếng Việt.
- **Kỹ thuật:**
  - Viết bằng TypeScript, chạy trên Node.js (máy bạn đã có).
  - 13 người đóng góp; cập nhật ngày 17/12/2026; 26 file kiểm thử; có kiểm thử tự động (CI) và đo độ phủ kiểm thử.
- **Cho tùy chỉnh** qua phần cấu hình:
  - **bảng Tứ Hóa** (`mutagens`);
  - **bảng độ sáng** (`brightness`);
  - ranh giới năm: Tết hoặc Lập Xuân (`yearDivide`);
  - thuật toán: `default` hoặc `zhongzhou` (Trung Châu phái).
- **Trường phái:** phái Trung Quốc (bản thông dụng, kèm tùy chọn Trung Châu phái).
- **Lịch:** dùng thư viện `lunar-lite` và `lunar-typescript` (lịch Trung Quốc). Với ngày âm lịch Việt Nam phải **nhập trực tiếp ngày âm** (hàm lập theo âm lịch), không nhập ngày dương.
- **Giấy phép:** MIT.

### 3.3 Đối chiếu quy tắc với lá số đã kiểm toán

Cách làm: đọc bảng quy tắc trong mã của từng thư viện, áp **bằng tay** vào dữ liệu năm Mậu Dần, tháng 9, ngày 6 âm lịch, giờ Mão, nam. Kết quả được so với `du_lieu_goc/Tu_vi_du_lieu_goc.json`. Không chạy mã.

| Hạng mục | Lá số đã kiểm toán | lasotuvi (theo đọc mã) | iztro (theo đọc mã) |
|---|---|---|---|
| 14 chính tinh (Tử Vi Dần, Thiên Phủ Dần…) | chuẩn | **Khớp** | Cùng công thức, chưa chạy thử |
| Tứ Hóa năm Mậu | Tham Lang Lộc, Thái Âm Quyền, Hữu Bật Khoa, Thiên Cơ Kỵ | **Khớp** | **Khớp** |
| Tứ Hóa năm Canh (không ảnh hưởng lá số này) | không áp dụng | Thái Dương Lộc, Vũ Khúc Quyền, **Thiên Đồng Khoa, Thái Âm Kỵ** | Thái Dương Lộc, Vũ Khúc Quyền, **Thái Âm Khoa, Thiên Đồng Kỵ** |
| Tứ Hóa năm Nhâm (không ảnh hưởng lá số này) | không áp dụng | Khoa ở **Thiên Phủ** | Khoa ở **Tả Phù** |
| Kình Dương, Đà La, Lộc Tồn | Ngọ, Thìn, Tỵ | **Khớp** | Cùng quy tắc |
| Địa Không, Địa Kiếp | Thân, Dần | **Khớp** | Cùng quy tắc |
| Hỏa Tinh, Linh Tinh | Thìn, Tý (Hỏa thuận, Linh nghịch với dương nam) | **Khớp**: chiều đi theo âm dương và giới tính | **Khác**: Hỏa và Linh đều đếm thuận, nên Linh Tinh ở **Ngọ** thay vì Tý |
| Thiên Khôi, Thiên Việt | Khôi Sửu, Việt Mùi | **Khác**: Khôi Mùi, Việt Sửu (bảng trong mã đảo ngược với năm Mậu) | **Khớp** |
| Thiên Giải | Thìn | **Khác**: Tý (đếm có nhảy cung; tác giả tự ghi là còn nghi vấn) | chưa đọc tới |
| Tuần | Thân và Dậu (hai cung) | **Khớp** | **Khác cách làm**: chỉ đặt ở **một** cung, chọn theo âm dương năm |
| Triệt | Tý và Sửu (hai cung) | **Khớp** | **Khác cách làm**: một cung, chọn theo âm dương |
| Vòng Tràng Sinh | Hỏa cục khởi Dần, đi thuận | **Khớp** | Cùng cách khởi theo cục; chưa kiểm chiều đi |
| Vòng Bác Sĩ, vòng Thái Tuế, Long Trì, Phượng Các, Tả Phù, Hữu Bật, Văn Xương, Văn Khúc, Tam Thai, Bát Tọa, Ân Quang, Thiên Quý, Thiên Quan, Thiên Phúc, Lưu Hà, Thiên Trù, Thai Phụ, Phong Cáo, Thiên Hình, Thiên Riêu, Đẩu Quân… | như dữ liệu gốc | **Khớp** (khoảng 60 sao đã áp tay) | Nhiều sao phụ của phái Trung Quốc khác tên hoặc khác bộ; chưa so từng sao |
| Đại hạn | khởi từ cung Mệnh theo số cục, dương nam đi thuận | Cùng nguyên tắc | Cùng nguyên tắc |
| Tiểu hạn | năm Dần khởi Thìn, nam thuận | Cùng nguyên tắc | Có tiểu hạn (小限) theo cách Trung Quốc; chưa so chi tiết |
| Lưu niên, lưu nguyệt, lưu nhật, lưu thời | chưa có trong bộ kiểm toán | **Không có** | **Có**, theo cách Trung Quốc: lưu nguyệt tính từ cung lưu niên lùi theo tháng sinh rồi tiến theo giờ sinh (giống Đẩu Quân); lưu nhật và lưu thời đếm tiếp từ đó |

**Nhận xét:**

1. Cả hai thư viện đều **không thể thay** bộ tính đã kiểm toán.
2. Lasotuvi gần với lá số của bạn hơn nhưng vẫn lệch ở Khôi, Việt và Thiên Giải.
3. iztro lệch ở Linh Tinh và cách đặt Tuần, Triệt. Đây là hai điểm quan trọng trong bản luận giải gốc.
4. Bảng Tứ Hóa năm Canh và Nhâm khác nhau giữa các nguồn. Cần đối chiếu với sách Tân Biên trước khi dùng cho tra cứu các năm Canh, Nhâm (ví dụ lưu niên 2030, 2032).
5. **iztro hữu ích nhất ở chỗ khác:** cấu trúc tính lưu nguyệt, lưu nhật, lưu thời. Đó là phần bộ kiểm toán của bạn chưa có. Tuy nhiên đó là cách tính của phái Trung Quốc. Muốn dùng phải ghi rõ là "theo iztro (phái Trung Quốc)", và không trộn với quy tắc Nam phái.

### 3.4 Các bản iztro viết bằng Python

| Dự án | Mức | Ghi chú |
|---|---|---|
| spyfree/iztro-py | B | MIT; viết lại thuần Python; có tiếng Việt và 12 file kiểm thử, kể cả kiểm tính tương thích với iztro gốc. Người duy trì khác tác giả iztro. Nên thử sau |
| x-haose/py-iztro | B | **Không có file giấy phép.** Chạy iztro bản JavaScript bên trong Python. **Không dùng** |

## 4. Bát Tự

| Dự án | Mức | Đánh giá |
|---|---|---|
| **6tail/lunar-python** | A | MIT, 4 người đóng góp, 23 file kiểm thử, có kiểm thử tự động. Có sẵn: tứ trụ, thập thần, tàng can, nạp âm, thập nhị trường sinh, tuần không, thai nguyên, mệnh cung, đại vận, tiểu vận, lưu niên, lưu nguyệt. **Có hai cách xử lý giờ Tý đêm** (23:00–24:00: tính sang ngày hôm sau hoặc giữ ngày hôm đó) và **hai cách tính tuổi khởi vận** (theo ngày và canh giờ: 3 ngày = 1 năm; hoặc theo số phút). Lưu nhật, lưu thời lấy từ can chi ngày, giờ. **Không có:** cách cục, dụng thần, thần sát theo trụ |
| **6tail/tyme4py** | A (một phần) | Như trên, thiết kế mới hơn. Có 4 cách tính khởi vận ("童限"), kể cả cách của sách "Nguyên Hanh Lợi Trinh" |
| wangsquirrel/divicast | B | MIT, có kiểm thử tự động. Giới thiệu có cách cục, đại vận, lưu niên, thần sát. Chưa đọc mã |
| china-testing/bazi | B | 1.643 sao nhưng **không có file giấy phép**; README có cả "phán đoán theo kinh nghiệm". **Không dùng** |

**Tiết khí và giờ Việt Nam:** xem mục 2.3. Ca đối chứng sẵn có là Bát Tự Giai đoạn I: Mậu Dần, Nhâm Tuất, Ất Tỵ, Kỷ Mão; khởi vận đi thuận; tiết Lập Đông 07/11/1998 lúc 22:01 giờ Việt Nam.

**Dụng thần và cách cục:** chưa thấy thư viện nào trình bày lập luận theo từng trường phái. Phần này phải lập bằng bảng quy tắc có nguồn sách, đúng như nguyên tắc "không tự chọn dụng thần bằng cảm tính".

## 5. Kinh Dịch và Lục Hào

| Dự án | Mức | Đánh giá |
|---|---|---|
| **bopo/najia** (Lục Hào) | A | MIT, 1 tác giả, cập nhật lần cuối **24/08/2023**. Từ 6 hào bạn gieo (tính từ dưới lên) cộng ngày giờ, nó lập được: quẻ chủ, quẻ biến, cung quẻ, nạp giáp, ngũ hành, **lục thân, lục thần, thế ứng, tuần không, phục thần**, và can chi năm, tháng, ngày, giờ để xem nguyệt kiến, nhật thần. **Hàm luận quẻ `predict()` để trống.** README tự ghi đã sửa lỗi lục thần, thế ứng, quẻ quy hồn. Còn một điểm tác giả chưa chắc: lục thân của quẻ biến lấy theo cung của quẻ biến hay của quẻ chủ. Phụ thuộc lunar-python **bản cũ 1.3.2** (lịch Trung Quốc). Lời quẻ cất trong file `pickle` (xem mục 8). Có 15 file kiểm thử |
| **kentang2017/ichingshifa** (Kinh Dịch) | A (một phần) | File giấy phép là MIT, nhưng dòng bản quyền ghi "The Python Packaging Authority" (chép từ khuôn mẫu), nên **tác giả thật chưa được ghi đúng**. Có: gieo quẻ theo phép cỏ thi (đại diễn), lập quẻ theo ngày giờ, phép Kinh Phòng, lời quẻ, lời hào. Dữ liệu 64 quẻ và 4.096 tổ hợp cất trong file `data.pkl`. Phụ thuộc numpy, ephem, lunar_python, cn2an. Phần giao diện web kèm **ứng dụng gọi AI Cerebras** (cần khóa API); phần lõi không gọi AI. Tiết khí cộng cứng +8 giờ. Không có file kiểm thử |
| wangsquirrel/divicast (Lục Hào) | B | MIT; có lập quẻ Lục Hào, xuất dạng JSON chuẩn. Chưa đọc mã |

**Phân biệt lập quẻ và luận quẻ:**

- **Lập quẻ** (nạp giáp, thế ứng, lục thân, lục thần) theo phép Kinh Phòng khá thống nhất giữa các sách. Thư viện làm được phần này.
- **Luận quẻ** (dụng thần, vượng suy theo nguyệt kiến, nhật thần, động biến, xung hợp, không vong) thì khác nhau giữa các sách như *Tăng San Bốc Dịch* và *Bốc Phệ Chính Tông*. **Chưa thư viện nào làm phần này một cách đáng tin.** Phải lập bảng quy tắc riêng cho từng sách.

## 6. Kỳ Môn Độn Giáp

| Dự án | Mức | Đánh giá |
|---|---|---|
| **kentang2017/kinqimen** | A (một phần) | Có thời gia Kỳ Môn (chuyển bàn), khắc gia Kỳ Môn, Kim Hàm Ngọc Kính (nhật gia). Hỗ trợ **hai phép đặt cục: Sách Bổ (拆補) và Trí Nhuận (置閏)**. Có thiên bàn, địa bàn, trực phù, trực sử, bát môn, cửu tinh, bát thần. Phụ thuộc sxtwl (thư viện lịch Trung Quốc viết bằng C++), ephem, kinliuren, streamlit, và **cerebras-cloud-sdk (gọi AI qua mạng)**. Chỉ có 1 file kiểm thử. **Giấy phép:** README ghi MIT nhưng thư mục mã **không có file LICENSE**, GitHub cũng không nhận ra giấy phép |

**Kết luận:** theo quy định của bạn, **chưa dùng** kinqimen cho tới khi giấy phép được làm rõ. Hai cách làm rõ:

- kiểm tra thông tin giấy phép của gói trên PyPI;
- hoặc hỏi trực tiếp tác giả.

Ngoài ra, việc chọn phép Sách Bổ hay Trí Nhuận là quyết định trường phái. Bạn cần chọn trước khi làm module này.

## 7. Phong Thủy

| Dự án | Mức | Đánh giá |
|---|---|---|
| minagawah/mikaboshi | B | MIT, viết bằng Rust. Tác giả **tự tuyên bố ngừng phát triển** và viết rằng khi đó ông "chưa hiểu đúng về lịch Trung Quốc". **Không dùng** |
| lunar-python (phần Cửu Tinh) | B | Có tính cửu tinh theo năm, tháng, ngày; **không lập tinh bàn nhà** |
| Gói "fengshui" trên PyPI | C | Không có mô tả rõ ràng |
| RoxyAPI | C | Dịch vụ trả phí qua mạng. **Loại**, vì trái nguyên tắc chạy trên máy và không gửi dữ liệu ra ngoài |

**Kết luận:** không có thư viện đủ tin cậy cho Bát Trạch, Huyền Không Phi Tinh, Loan Đầu hay phân tích mặt bằng. Phần tính toán của các phép này không nhiều: cung phi, tinh bàn theo vận và hướng, phi tinh theo năm và tháng. Nó có thể lập thành **bảng dữ liệu có ghi nguồn sách** và kiểm bằng các ví dụ in trong sách.

## 8. Rủi ro an toàn và quyền riêng tư phát hiện khi đọc mã

| Rủi ro | Gặp ở đâu | Cách xử lý |
|---|---|---|
| File `pickle`: khi mở có thể chạy mã ẩn bên trong | najia (`guaci.pkl`), ichingshifa (`data.pkl`) | Không nạp file pickle. Lấy lời quẻ từ văn bản (najia có sẵn `tests/data/guaci.txt`) hoặc từ nguyên văn Chu Dịch |
| Gói kèm thư viện gọi AI qua mạng | ichingshifa (`app.py`), kinqimen | Không cài phần giao diện web và gói `cerebras-cloud-sdk`. Chỉ dùng phần lõi, sau khi kiểm |
| Nguồn tải gói không chính thức | `requirements.txt` của najia trỏ tới một kho gương ở Trung Quốc | Chỉ tải từ PyPI chính thức và ghim phiên bản |
| Phụ thuộc rất cũ | lasotuvi (2018), najia (lunar-python 1.3.2) | Không cài theo danh sách cũ; kiểm lại với phiên bản mới |
| Không có giấy phép | kinqimen, china-testing/bazi, py-iztro | Không dùng khi chưa có phép của tác giả |

## 9. Giấy phép: nghĩa vụ theo mục đích sử dụng của bạn

Mục đích hiện tại: phần mềm cá nhân, chạy ngoại tuyến trên máy bạn, không cung cấp dịch vụ cho người khác. Có thể chia sẻ trong tương lai.

| Giấy phép | Dùng cá nhân, ngoại tuyến | Nếu sau này đưa phần mềm cho người khác | Nếu chạy thành trang web cho người khác dùng |
|---|---|---|---|
| **MIT, BSD** | Tự do | Giữ nguyên dòng tên tác giả và nội dung giấy phép | Như cột trước |
| **Apache-2.0** | Tự do | Như MIT; thêm ghi chú nếu có sửa file, giữ file NOTICE nếu có | Như cột trước |
| **LGPL** | Tự do | Được dùng trong phần mềm đóng nếu chỉ gọi thư viện như một bộ phận tách rời; phần sửa trong chính thư viện phải công khai | Không phát sinh thêm nghĩa vụ |
| **GPL** | Tự do, **không có nghĩa vụ** khi chỉ dùng trên máy mình | Phải công bố **toàn bộ mã nguồn** phần mềm theo GPL | GPL không bắt buộc công bố mã khi chỉ chạy trên máy chủ |
| **AGPL** | Tự do, không có nghĩa vụ khi chỉ dùng trên máy mình | Như GPL | **Phải cung cấp mã nguồn** cho người dùng qua mạng |
| **Không có giấy phép** | Về pháp lý **không được phép** sao chép, sửa hay tích hợp | Không được | Không được |

**Đề xuất:**

- Không loại tự động GPL hoặc AGPL. Nếu dùng, ghi lại trong **sổ giấy phép** để sau này biết phần mềm có còn đóng gói đưa người khác tự do được không.
- Hiện chưa có thư viện GPL hay AGPL nào lọt vào danh sách nên dùng.
- Hai dự án AGPL tìm thấy (Horace-Maxwell/horosa-skill, stanGSA/ZhiMing) mới ở mức C.

*Đây là giải thích phổ thông, không phải tư vấn pháp lý.*

## 10. Chiến lược kiểm thử (theo yêu cầu điều chỉnh)

Mỗi phép tính có:

1. **Bộ tính chính:** chỉ một bộ được chọn.
2. **Bộ dữ liệu kiểm thử chuẩn:** các ca có đáp án ghi nguồn, lưu thành file dữ liệu.
3. **Đối chiếu nguồn độc lập** khi tìm được: thư viện khác, bảng in trong sách, bảng lịch công bố.
4. **Sổ sai khác:** mọi chỗ lệch đều được ghi lại kèm nguyên cơ. Ví dụ: "khác trường phái", "khác múi giờ", "lỗi thư viện", "chưa rõ".

Kiểm thử chỉ trả lời câu hỏi "phép tính đúng quy tắc chưa". Nó không chứng minh được bộ môn nào dự đoán đúng.

**Ca biên bắt buộc** (dùng ngày sinh giả, không dùng dữ liệu thật của bạn với thư viện ngoài):

| Nhóm | Ca kiểm |
|---|---|
| Lịch Việt Nam khác Trung Quốc | Tết 1985, 2007, 2030, 2053 (mục 2.1) |
| Tháng nhuận | Các năm có tháng nhuận; ngày đầu và cuối tháng nhuận; tháng 11 và tháng Chạp nhuận |
| Ranh giới tiết khí | Sinh trước và sau giờ giao tiết vài phút, đặc biệt tiết Lập Xuân (đổi trụ năm Bát Tự) |
| Ranh giới giờ địa chi | 04:59 và 05:00 (Dần/Mão); 22:59 và 23:00; 00:59 và 01:00 |
| Giờ Tý đêm | 23:00–23:59: trụ ngày tính sang hôm sau hay giữ hôm đó (hai trường phái) |
| Giờ mặt trời thực | Cùng giờ đồng hồ nhưng khác kinh độ; ngày phương trình thời gian lớn nhất |
| Đổi ngày, tháng, năm | 31/12 sang 1/1; đêm giao thừa; ngày cuối tháng âm 29 hoặc 30 |
| Múi giờ lịch sử Việt Nam | Các năm trước 1975 (cần tìm bảng múi giờ có nguồn) |
| Tử Vi | Toàn bộ 97 vị trí trong lá số đã kiểm toán phải khớp 100%; thêm ca các năm Canh, Nhâm (Tứ Hóa còn tranh cãi) |
| Vận hạn | Tuổi khởi đại hạn theo từng cục; chiều thuận nghịch theo âm dương và giới tính |

## 11. Bảng đánh giá tổng hợp

Ký hiệu kết luận: **Dùng**, **Thử nghiệm** (chỉ để đối chiếu hoặc thử thêm), **Tham khảo** (chỉ đọc để học cách làm), **Không dùng**.

| Dự án | Mức | Chức năng chính | Giấy phép | Độ trưởng thành | Ngoại tuyến | Tích hợp | Hợp trường phái cần dùng | Rủi ro | Kết luận |
|---|---|---|---|---|---|---|---|---|---|
| Thuật toán Hồ Ngọc Đức (tự viết lại) | A | Âm lịch Việt Nam | Bài viết công khai; mã gốc chưa rõ giấy phép | Dùng rộng rãi từ 2006 | Có | Đã có trong bộ kiểm toán | Đúng lịch Việt Nam | Tiết khí kém chính xác (khoảng 10 phút) | **Dùng** cho âm lịch |
| 6tail/lunar-python | A | Lịch, tiết khí, Bát Tự | MIT | Cao | Có | Python, không phụ thuộc gì | Bát Tự: tốt. Âm lịch: lịch Trung Quốc | Giờ Bắc Kinh cố định | **Dùng** cho tiết khí và Bát Tự, qua lớp đệm thời gian |
| 6tail/tyme4py | A (một phần) | Như trên, mới hơn | MIT | Khá (lập 2025) | Có | Python ≥ 3.10 | Như trên | Như trên | **Thử nghiệm**, chọn một trong hai |
| FelixTNG/vn-lunar-calendar | A | Âm lịch Việt Nam, tiết khí | MIT | Thấp (mới, 1 người) | Có | Cần Rust hoặc Node | Lịch Việt Nam | Cùng thuật toán nên không độc lập; UTC+7 cho mọi năm | **Tham khảo**; dùng bộ kiểm thử của nó làm ý tưởng |
| SylarLong/iztro | A | Tử Vi đủ tầng thời gian | MIT | Cao | Có | Node.js; nhập âm lịch Việt Nam trực tiếp | Phái Trung Quốc; lệch Linh Tinh, Tuần, Triệt | Lịch Trung Quốc | **Thử nghiệm**: đối chiếu và tham khảo lưu nguyệt, lưu nhật |
| doanguyen/lasotuvi | A | Tử Vi, lịch Việt Nam | MIT | Thấp (kiểm thử sơ sài) | Có | Python | Theo sách cụ Thiên Lương; lệch Khôi, Việt, Thiên Giải | Phụ thuộc cũ | **Thử nghiệm**: đối chiếu an sao |
| spyfree/iztro-py | B | iztro bằng Python | MIT | Trung bình | Có | Python | Như iztro | Bản viết lại, chưa kiểm | **Thử nghiệm** sau |
| bopo/najia | A | Lập quẻ Lục Hào | MIT | Thấp (ngưng từ 2023) | Có | Python | Nạp giáp Kinh Phòng | pickle; lunar-python cũ; không có phần luận | **Thử nghiệm** cho phần lập quẻ |
| wangsquirrel/divicast | B | Lục Hào, Bát Tự | MIT | Có kiểm thử tự động | Có (theo README) | Python | Chưa rõ | Chưa đọc mã | **Khảo sát tiếp** |
| kentang2017/ichingshifa | A (một phần) | Kinh Dịch, cỏ thi, Kinh Phòng | MIT (ghi sai tên tác giả) | Trung bình | Lõi có; ứng dụng web gọi AI | Python, nhiều phụ thuộc | Trung Quốc | pickle; gói AI | **Tham khảo** |
| kentang2017/kinqimen | A (một phần) | Kỳ Môn: thời gia, khắc gia, nhật gia | **Không có file giấy phép** | Trung bình | Lõi có | sxtwl (C++) | Chuyển bàn; Sách Bổ hoặc Trí Nhuận | Giấy phép; gói AI | **Chưa dùng** cho tới khi rõ giấy phép |
| minagawah/mikaboshi | B | Phong Thủy | MIT | Tác giả đã ngừng | Có | Rust | Chưa rõ | Tác giả tự nhận chưa đúng | **Không dùng** |
| china-testing/bazi | B | Bát Tự | **Không có** | Cao về số sao | Có | Python | Kèm "phán đoán kinh nghiệm" | Giấy phép | **Không dùng** |
| x-haose/py-iztro | B | iztro qua JavaScript | **Không có** | Trung bình | Có | Python + JS | Như iztro | Giấy phép | **Không dùng** |
| Horace-Maxwell/horosa-skill, stanGSA/ZhiMing | C | Tổng hợp mệnh lý | AGPL-3.0 | Chưa xem | Chưa xem | Chưa xem | Chưa xem | Nghĩa vụ AGPL nếu phân phối | Chưa đánh giá |
| learnwithu/mingli-master, Zijian-Ni/tianji, Nhat-Nguyet/…ziwei-bazi | C | Tổng hợp | MIT (theo GitHub) | Chưa xem | Chưa xem | Chưa xem | Chưa xem | Nhiều dự án dạng "kỹ năng cho AI" | Chưa đánh giá |
| sxtwl, ephem, skyfield, minagawah/towngach | C | Lịch, thiên văn | Chưa kiểm trong đợt này | | | | | | Có thể dùng làm nguồn đối chiếu tiết khí độc lập; cần khảo sát |

## 12. Những module chưa tìm được thư viện đủ tin cậy

1. **Âm lịch Việt Nam có độ chính xác cao** cho các năm xa, kèm lịch sử múi giờ Việt Nam. Thuật toán Hồ Ngọc Đức bản rút gọn đủ cho ngày, nhưng tiết khí lệch khoảng 10 phút.
2. **Tử Vi Nam phái theo Tân Biên:**
   - lưu nguyệt, lưu nhật, lưu thời;
   - bảng Tứ Hóa các năm Canh và Nhâm;
   - bảng độ sáng.
3. **Bát Tự:** cách cục, dụng thần, hỷ thần, kỵ thần theo từng trường phái; thần sát theo trụ.
4. **Lục Hào:** toàn bộ phần luận (vượng suy, động biến, xung hợp, dụng thần).
5. **Kinh Dịch:** văn bản lời quẻ, lời hào bằng tiếng Việt có nguồn bản dịch rõ ràng.
6. **Kỳ Môn:** chưa có thư viện có giấy phép rõ ràng.
7. **Phong Thủy:** Bát Trạch, Huyền Không, Loan Đầu, phân tích mặt bằng. Chưa có thư viện nào.
8. **Thái Ất, Đại Lục Nhâm, Mai Hoa:** chưa khảo sát. Tác giả kentang2017 có các dự án kinliuren và taiyi; cần kiểm giấy phép như kinqimen.

## 13. Bảng xếp hạng theo mức độ phù hợp

| Hạng | Dự án | Vai trò đề xuất |
|---|---|---|
| 1 | Bộ tính Tử Vi đã kiểm toán (của bạn) | Chuẩn gốc Tử Vi; không thay |
| 2 | Thuật toán Hồ Ngọc Đức (tự viết lại từ bài mô tả) | Bộ tính chính cho âm lịch Việt Nam |
| 3 | 6tail/lunar-python (hoặc tyme4py) | Bộ tính chính cho tiết khí và Bát Tự, qua lớp đệm thời gian |
| 4 | SylarLong/iztro | Đối chiếu Tử Vi; tham khảo cấu trúc lưu nguyệt, lưu nhật, lưu thời |
| 5 | doanguyen/lasotuvi | Đối chiếu an sao Nam phái (phái Thiên Lương) |
| 6 | bopo/najia | Lập quẻ Lục Hào (bỏ file pickle) |
| 7 | wangsquirrel/divicast | Ứng viên Lục Hào, Bát Tự thứ hai; cần đọc mã |
| 8 | spyfree/iztro-py | Ứng viên chạy iztro bằng Python |
| 9 | FelixTNG/vn-lunar-calendar | Tham khảo bộ kiểm thử lịch Việt Nam |
| 10 | kentang2017/ichingshifa | Tham khảo cách gieo quẻ cỏ thi và Kinh Phòng |
| 11 | kentang2017/kinqimen | Chờ làm rõ giấy phép |
| không xếp | china-testing/bazi, x-haose/py-iztro, mikaboshi | Không dùng |

## 14. Bước tiếp theo đề xuất và các điểm chờ bạn duyệt

1. **Duyệt danh sách "Dùng" và "Thử nghiệm"** ở mục 11.
2. **Cho phép tải mã nguồn** của các dự án Thử nghiệm vào một thư mục cách ly (ví dụ `phan_mem\khao_sat_ma\`) để đọc kỹ hơn và chạy thử với **ngày sinh giả**. Việc này cần cài Node.js package và Python package. Tôi sẽ liệt kê từng gói và phiên bản để bạn duyệt trước khi cài.
3. **Kỳ Môn:** bạn có muốn tôi tra thông tin giấy phép của kinqimen trên PyPI không? Nếu vẫn không rõ, bạn có muốn tự liên hệ tác giả không?
4. **Tứ Hóa năm Canh và Nhâm theo Tân Biên:** nếu có sách, xin cho đối chiếu trang. Nếu không có, phần mềm sẽ hiển thị cả hai phương án và ghi "chưa đối chiếu".
5. Phần khảo sát còn thiếu: các dự án mức C, thư viện thiên văn độc lập (skyfield, ephem), Thái Ất, Lục Nhâm, Mai Hoa.

## Nguồn đã đọc

- https://github.com/SylarLong/iztro (mã trong `src/star/location.ts`, `src/data/heavenlyStems.ts`, `src/astro/config.ts`, `src/astro/FunctionalAstrolabe.ts`)
- https://github.com/doanguyen/lasotuvi (`lasotuvi/App.py`, `AmDuong.py`, `DiaBan.py`, `Lich_HND.py`, `tests/`)
- https://github.com/FelixTNG/vn-lunar-calendar (`crates/vn-lunar-core/src/algorithms.rs`, `lib.rs`, `README.md`)
- https://github.com/6tail/lunar-python (`EightChar.py`, `eightchar/Yun.py`, `util/ShouXingUtil.py`)
- https://github.com/6tail/tyme4py (`eightchar/provider/impl/__init__.py`)
- https://github.com/bopo/najia (`najia/najia.py`, `utils.py`, `README.md`)
- https://github.com/kentang2017/ichingshifa (`src/ichingshifa/ichingshifa.py`, `jieqi.py`, `app.py`)
- https://github.com/kentang2017/kinqimen (`kinqimen.py`, `jieqi.py`, `README.md`, `requirements.txt`)
- https://github.com/spyfree/iztro-py, https://github.com/x-haose/py-iztro, https://github.com/china-testing/bazi, https://github.com/minagawah/mikaboshi, https://github.com/wangsquirrel/divicast (README và giấy phép)
- Hồ Ngọc Đức, "Computing the Vietnamese lunar calendar" và "Thuật toán tính âm lịch", bản lưu trữ: https://web.archive.org/web/2023/http://www.informatik.uni-leipzig.de/~duc/amlich/calrules_en.html
- Dữ liệu GitHub API (giấy phép, số người đóng góp, ngày cập nhật) lấy ngày 17/12/2026.
