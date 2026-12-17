# BÁO CÁO KIỂM TOÁN DỮ LIỆU LÁ SỐ TỬ VI

*Lập ngày 17/12/2026. Giai đoạn chuẩn bị, **trước khi** viết cuốn luận giải toàn bộ cuộc đời. Chưa xuất Word theo yêu cầu.*
*Phạm vi: Nam phái Việt Nam, tham chiếu Tử Vi Đẩu Số Tân Biên; dữ liệu sơ đồ lấy từ tuvicac.vn. Đối tượng kiểm toán là bản `Tu_vi_luan_giai_toan_bo.md`.*

---

## 0. Kết luận nhanh

| Hạng mục | Kết quả |
|---|---|
| Đổi lịch âm dương, can chi năm, tháng, ngày, giờ | ✅ Khớp. Tính lại độc lập bằng thuật toán thiên văn |
| Mệnh, Thân, can cung, bản mệnh, Cục | ✅ Khớp |
| 93 sao trong 12 cung (14 chính tinh, 79 phụ tinh) | ✅ Khớp **93/93**, không lệch vị trí nào |
| Tứ Hóa năm Mậu, Tuần, Triệt, vòng Tràng Sinh | ✅ Khớp |
| Đại vận: khởi 6 tuổi, đi thuận | ✅ Khớp |
| Tiểu hạn và 7 sao lưu của 85 năm (1998–2082) | ✅ Khớp **1.020/1.020** ô; Tang Môn, Bạch Hổ lưu đúng quy luật ở cả 85 năm |
| Lưu đại hạn 85 năm | ✅ Tính lại khớp với bảng, **nhưng quy tắc chỉ có 1 điểm đối chứng trên site** (năm 2027). Độ tin cậy trung bình |
| Độ sáng (miếu, vượng, đắc, hãm) 14 chính tinh và sát tinh | ✅ Khớp bảng miếu hãm phổ biến của Nam phái. ⚠️ Chưa đối chiếu với bản in của sách |
| Dữ liệu có thể làm đổi kết quả | **Giờ sinh** (lớn nhất), quy tắc an Hỏa Linh, biến thể Tứ Hóa năm Mậu, hành của Thiên Lương, quy tắc lưu đại hạn |

**Đánh giá chung.** Bộ dữ liệu hiện tại **nhất quán nội bộ và khớp hoàn toàn với một phép tính độc lập theo cùng hệ quy tắc**. Những điểm chưa chắc chắn **không nằm ở phép tính**. Chúng nằm ở **đầu vào** (giờ sinh, ngày sinh trên giấy tờ) và ở **lựa chọn trường phái**. Các điểm đó được liệt kê ở mục 4 và mục 5.

---

## 1. Phương pháp kiểm toán

### 1.1 Nguồn đối chiếu
| Nguồn | Vai trò | Độc lập đến đâu |
|---|---|---|
| **A. tuvicac.vn** | Nguồn gốc của sơ đồ 12 cung, khung đại vận, tiểu hạn và vận hạn năm 2027 | Đây là nguồn đang bị kiểm toán |
| **B. Bộ tính tự viết** (Python, chạy trên máy, không gửi dữ liệu ra ngoài) | Lập lại toàn bộ lá số và vận hạn 85 năm từ ngày giờ sinh, rồi so tự động với bản gốc | **Độc lập về phép tính**: không đọc kết quả của site, chỉ dùng quy tắc an sao. **Không độc lập về trường phái**: dùng cùng hệ quy tắc Nam phái, nên không phát hiện được sai do chọn phái |
| C. Một trang lập lá số khác | Chưa dùng | Muốn dùng phải nhập ngày giờ sinh lên một dịch vụ bên ngoài, nên **cần bạn đồng ý** (xem mục 6) |

### 1.2 Quy tắc bộ tính B đã dùng
| Hạng mục | Quy tắc |
|---|---|
| Đổi lịch | Thuật toán âm lịch Việt Nam của Hồ Ngọc Đức (tính sóc và trung khí theo thiên văn), múi giờ UTC+7 |
| Can chi ngày | Từ số ngày Julius: can = (JD+9) mod 10, chi = (JD+1) mod 12 |
| Mệnh, Thân | Khởi tháng giêng ở Dần, đếm thuận đến tháng sinh. Từ đó đếm nghịch đến giờ sinh được Mệnh, đếm thuận được Thân |
| Cục | Nạp âm của can chi cung Mệnh |
| Tử Vi | Theo ngày sinh và số Cục (công thức thương số và phần bù) |
| Thiên Phủ | Đối xứng với Tử Vi qua trục Dần–Thân |
| Lộc Tồn, Kình, Đà, Khôi Việt, Tứ Hóa, Thiên Quan, Thiên Phúc, Lưu Hà, Văn Tinh, Thiên Trù | Theo can năm |
| Thái Tuế (12 sao), Khốc Hư, Long Phượng, Hồng Hỉ, Đào Hoa, Hoa Cái, Kiếp Sát, Cô Quả, Phá Toái, Thiên Mã | Theo chi năm |
| Xương Khúc, Không Kiếp | Theo giờ |
| Tả Hữu, Thiên Hình, Riêu Y, Thiên Giải, Địa Giải | Theo tháng |
| Tam Thai, Bát Tọa, Ân Quang, Thiên Quý | Theo ngày |
| Hỏa Linh | Theo chi năm và giờ; **dương nam thì Hỏa đi thuận, Linh đi nghịch** |
| Vòng Bác Sĩ, vòng Tràng Sinh | Dương nam đi thuận |
| Tuần | Hai chi trống của tuần Giáp chứa năm sinh |
| Triệt | Theo can năm |
| Đại vận | Bắt đầu ở Mệnh, khởi bằng số Cục, dương nam đi thuận |
| Tiểu hạn | Người tuổi Dần, Ngọ, Tuất khởi ở Thìn; nam đi thuận |
| Lưu đại hạn | Năm 1 ở cung đại hạn; năm 2 ở cung xung chiếu; năm 3 lùi một cung; năm 4 về lại cung xung chiếu; từ năm 5 tiến dần |
| 7 sao lưu | Như sao gốc cùng tên, nhưng tính theo can chi của năm xem |

---

## 2. Bảng dữ liệu gốc dùng xuyên suốt nghiên cứu

### 2.1 Thông tin sinh và các yếu tố nền
| Mục | Giá trị | Trạng thái |
|---|---|---|
| Ngày sinh dương lịch | 25/10/1998 | ✅ **Theo giấy tờ cá nhân** (người dùng đính chính 17/12/2026) |
| Ngày âm lịch | 6/9 năm Mậu Dần, **không phải tháng nhuận** (năm 1998 nhuận tháng 5) | ✅ Tính lại khớp |
| Can chi | Năm Mậu Dần, tháng Nhâm Tuất, ngày Ất Tỵ, giờ Kỷ Mão | ✅ Khớp |
| Giới tính | Nam | ✅ (đầu vào) |
| Âm dương | Dương nam; Mệnh ở cung âm (Mùi): âm dương nghịch lý | ✅ |
| Giờ sinh | Sau 05:00, trong khoảng 05:00–05:59 (gia đình kể lại, thống nhất qua nhiều lần ghi nhận); số phút chưa rõ | ✅ Đủ xác định giờ Mão (xem báo cáo bổ sung, mục 5.1b). Không có giấy tờ |
| Giờ mặt trời thực tại Nho Quan | Đồng hồ cộng khoảng **19 phút** (phương trình thời gian khoảng +16 phút, kinh độ khoảng 105,75°Đ cho thêm khoảng +3 phút) | ✅ Tính lại khớp bản gốc. Tọa độ Nho Quan lấy gần đúng |
| Canh giờ dùng | **Mão** | ✅ Đúng với cả giờ đồng hồ lẫn giờ mặt trời (xem mục 4.1) |
| Mốc 05:30 | Chỉ là giờ nhập phần mềm để chọn giờ Mão | Không phải giờ sinh thật |
| Bản mệnh | Thành Đầu Thổ | ✅ |
| Cục | Hỏa lục cục (cung Mệnh Kỷ Mùi, nạp âm Thiên Thượng Hỏa); Cục sinh Mệnh | ✅ |
| Mệnh / Thân | Mệnh ở Mùi; Thân cư Thiên Di ở Sửu | ✅ |
| Mệnh chủ / Thân chủ | Vũ Khúc / Thiên Lương | Theo site; quy tắc chi năm Dần cho kết quả này |
| Hành Thiên Lương | Mộc (Tử Vi Việt Nam) | ⚠️ Khác phái (xem mục 5) |

### 2.2 Mười hai cung
Toàn bộ 93 sao **giữ nguyên** như bảng ở mục 1 của bản gốc. Bộ tính độc lập ra đúng từng vị trí, nên không chép lại tên phụ tinh ở đây. Bảng dưới gom các yếu tố dùng để luận, gồm sao tại cung, cung xung chiếu, hai cung tam hợp và hai cung giáp. Phần này trước đây phải tra rải rác trong bản gốc.

*Chú thích: M miếu, V vượng, Đ đắc, H hãm. "sát" là các sát tinh trong 6 sao Kình, Đà, Hỏa, Linh, Không, Kiếp.*

| Cung | Tại cung | Xung chiếu | Tam hợp (2 cung) | Giáp hai bên |
|---|---|---|---|---|
| **Mệnh** (Mùi) | Thiên Lương Đ | Thiên Di (Thân): Thiên Cơ Đ · Hóa Kỵ · Triệt | Quan Lộc: Thái Dương H; Tài Bạch: Thái Âm H · Hóa Quyền | Ngọ: Liêm Trinh V, Thiên Tướng V · sát: Kình Dương; Thân: Thất Sát M · sát: Địa Không · Tuần |
| **Phụ Mẫu** (Thân) | Thất Sát M · sát: Địa Không · Tuần | Tật Ách: Tử Vi M, Thiên Phủ M · Hóa Khoa · sát: Địa Kiếp | Nô Bộc: Phá Quân M · sát: Linh Tinh · Triệt; Tử Tức: Tham Lang V · Hóa Lộc · sát: Đà La, Hỏa Tinh | Mùi: Thiên Lương Đ; Dậu: Thiên Đồng H · Tuần |
| **Phúc Đức** (Dậu) | Thiên Đồng H · Tuần | Tài Bạch: Thái Âm H · Hóa Quyền | Thiên Di (Thân): Thiên Cơ Đ · Hóa Kỵ · Triệt; Phu Thê: Cự Môn H | Thân: Thất Sát M · sát: Địa Không · Tuần; Tuất: Vũ Khúc M |
| **Điền Trạch** (Tuất) | Vũ Khúc M | Tử Tức: Tham Lang V · Hóa Lộc · sát: Đà La, Hỏa Tinh | Tật Ách: Tử Vi M, Thiên Phủ M · Hóa Khoa · sát: Địa Kiếp; Huynh Đệ: Liêm Trinh V, Thiên Tướng V · sát: Kình Dương | Dậu: Thiên Đồng H · Tuần; Hợi: Thái Dương H |
| **Quan Lộc** (Hợi) | Thái Dương H | Phu Thê: Cự Môn H | Tài Bạch: Thái Âm H · Hóa Quyền; Mệnh: Thiên Lương Đ | Tuất: Vũ Khúc M; Tý: Phá Quân M · sát: Linh Tinh · Triệt |
| **Nô Bộc** (Tý) | Phá Quân M · sát: Linh Tinh · Triệt | Huynh Đệ: Liêm Trinh V, Thiên Tướng V · sát: Kình Dương | Tử Tức: Tham Lang V · Hóa Lộc · sát: Đà La, Hỏa Tinh; Phụ Mẫu: Thất Sát M · sát: Địa Không · Tuần | Hợi: Thái Dương H; Sửu: Thiên Cơ Đ · Hóa Kỵ · Triệt |
| **Thiên Di (Thân)** (Sửu) | Thiên Cơ Đ · Hóa Kỵ · Triệt | Mệnh: Thiên Lương Đ | Phu Thê: Cự Môn H; Phúc Đức: Thiên Đồng H · Tuần | Tý: Phá Quân M · sát: Linh Tinh · Triệt; Dần: Tử Vi M, Thiên Phủ M · Hóa Khoa · sát: Địa Kiếp |
| **Tật Ách** (Dần) | Tử Vi M, Thiên Phủ M · Hóa Khoa · sát: Địa Kiếp | Phụ Mẫu: Thất Sát M · sát: Địa Không · Tuần | Huynh Đệ: Liêm Trinh V, Thiên Tướng V · sát: Kình Dương; Điền Trạch: Vũ Khúc M | Sửu: Thiên Cơ Đ · Hóa Kỵ · Triệt; Mão: Thái Âm H · Hóa Quyền |
| **Tài Bạch** (Mão) | Thái Âm H · Hóa Quyền | Phúc Đức: Thiên Đồng H · Tuần | Mệnh: Thiên Lương Đ; Quan Lộc: Thái Dương H | Dần: Tử Vi M, Thiên Phủ M · Hóa Khoa · sát: Địa Kiếp; Thìn: Tham Lang V · Hóa Lộc · sát: Đà La, Hỏa Tinh |
| **Tử Tức** (Thìn) | Tham Lang V · Hóa Lộc · sát: Đà La, Hỏa Tinh | Điền Trạch: Vũ Khúc M | Phụ Mẫu: Thất Sát M · sát: Địa Không · Tuần; Nô Bộc: Phá Quân M · sát: Linh Tinh · Triệt | Mão: Thái Âm H · Hóa Quyền; Tỵ: Cự Môn H |
| **Phu Thê** (Tỵ) | Cự Môn H | Quan Lộc: Thái Dương H | Phúc Đức: Thiên Đồng H · Tuần; Thiên Di (Thân): Thiên Cơ Đ · Hóa Kỵ · Triệt | Thìn: Tham Lang V · Hóa Lộc · sát: Đà La, Hỏa Tinh; Ngọ: Liêm Trinh V, Thiên Tướng V · sát: Kình Dương |
| **Huynh Đệ** (Ngọ) | Liêm Trinh V, Thiên Tướng V · sát: Kình Dương | Nô Bộc: Phá Quân M · sát: Linh Tinh · Triệt | Điền Trạch: Vũ Khúc M; Tật Ách: Tử Vi M, Thiên Phủ M · Hóa Khoa · sát: Địa Kiếp | Tỵ: Cự Môn H; Mùi: Thiên Lương Đ |

### 2.3 Chỉ số tổng hợp theo cung (tính tự động)
"Tam phương tứ chính" là bốn cung cần xem cùng lúc: cung đang xét, cung xung chiếu và hai cung tam hợp.

| Cung | Sát tinh trong tam phương tứ chính | Tứ Hóa trong tam phương tứ chính |
|---|---|---|
| Mệnh | **không có** | Quyền, Kỵ (Kỵ bị Triệt) |
| Thiên Di (Thân) | **không có** | Kỵ |
| Quan Lộc | **không có** | Quyền |
| Tài Bạch | **không có** | Quyền |
| Phu Thê | **không có** (nhưng bị Kình, Đà giáp) | Kỵ |
| Phúc Đức | **không có** | Quyền, Kỵ |
| Tật Ách | Kình, Không, Kiếp | Khoa |
| Huynh Đệ | Kình, Linh, Kiếp | Khoa |
| Điền Trạch | Kình, Đà, Hỏa, Kiếp | Lộc, Khoa |
| Tử Tức | Đà, Hỏa, Linh, Không | Lộc |
| Phụ Mẫu | Đà, Hỏa, Linh, Không, Kiếp | Lộc, Khoa |
| Nô Bộc | Kình, Đà, Hỏa, Linh, Không | Lộc |

**Nhận xét cấu trúc.** Sáu sát tinh đều dồn vào **hai bộ tam hợp**: Thân–Tý–Thìn (Sát Phá Tham) và Dần–Ngọ–Tuất (Tử Phủ Vũ Tướng). Bộ tam hợp của Mệnh (Mùi–Hợi–Mão) và bộ của Thân (Sửu–Tỵ–Dậu) đều sạch sát tinh. Hai bộ có sát tinh cũng là hai bộ có Hóa Lộc và Hóa Khoa. Dữ liệu này giải thích vì sao bản gốc luận "Mệnh sạch nhưng các cung kiếm sống tối", và vì sao "vận 36–45 mạnh nhưng có cạnh tranh".

### 2.4 Cách cục: trạng thái đã thống nhất (giữ nguyên)
| Cách | Trạng thái |
|---|---|
| Nhật Nguyệt đều hãm | Thành, dùng |
| Tọa quý hướng quý | Thành, Khôi bị Triệt; dùng kèm ghi chú |
| Long Phượng giáp Mệnh | Thành (cách nhỏ), cùng bị Kình và Không giáp; dùng |
| Tả Hữu giáp Thân | Lực yếu, kèm Linh Kiếp giáp; chỉ nói nhẹ |
| Tham Hỏa (Thìn) | Thành, có Đà, Tang, Khốc; dùng. ⚠️ **Phụ thuộc quy tắc an Hỏa Linh** (mục 5) |
| Sát Phá Tham | Đủ bộ; dùng |
| Cơ Nguyệt Đồng Lương | Chưa đủ; **không dùng** |
| Cự Nhật ở Tỵ, Hợi | Cả hai sao hãm; chỉ dùng nghĩa kém |
| "Kình Không giáp" | Sách không có; **không dùng** |
| Khoa Lộc giáp Tài Bạch | Đã loại theo quyết định của bạn; **không dùng** |
| "Vũ Tham" ở Điền Trạch | Không dùng tên cách |

### 2.5 Dữ liệu vận hạn
- **Bảng vận hạn 85 năm** (mục 7.4 bản gốc) được **giữ nguyên làm dữ liệu chuẩn**. Bộ tính B ra đúng từng ô.
- **Tệp máy đọc được** `Tu_vi_du_lieu_goc.json` (cùng thư mục) chứa vị trí 93 sao, vòng Tràng Sinh và thông tin nền. Tệp này dùng để các bước sau tính tự động, không phải gõ tay lại.

---

## 3. Kiểm tra từng phép tính (trả lời mục 2 của yêu cầu)

| Câu hỏi | Kết quả | Ghi chú |
|---|---|---|
| Các sao đã an đúng chưa? | ✅ 93/93 khớp | Kiểm theo quy tắc Nam phái. Sai do **chọn phái** thì phép kiểm này không phát hiện được (mục 5) |
| Các cung và đại vận đúng chưa? | ✅ Khớp | Hỏa lục cục khởi 6 tuổi, dương nam đi thuận, bắt đầu từ Mệnh |
| Tiểu hạn từng năm đúng chưa? | ✅ Khớp 85/85 năm | Tuổi Dần khởi Thìn, nam đi thuận. Quy tắc phổ biến, ít tranh cãi |
| Sao lưu từng năm đúng chưa? | ✅ Khớp 85/85 năm × 7 sao | Năm 2027 có thêm đối chứng trên site. Các năm khác là quy tắc tất định nên độ tin cậy cao |
| Lưu đại hạn đúng chưa? | ✅ Khớp với bảng | ⚠️ Quy tắc **chỉ có 1 điểm đối chứng** trên site. Các phái tính chiều tiến, lùi khác nhau |
| Nguyệt hạn | ✅ Tháng giêng 2027 ở Thìn, khớp site | Chỉ kiểm được năm 2027 |
| Có quy tắc tự tính chưa kiểm chứng? | Có, xem bảng dưới | |
| Có trộn trường phái không? | Có **một** chỗ, đã được cách ly | Site an Lưu Đẩu Quân theo Toàn Thư. Bản gốc đã ghi rõ và không dùng sao này trong 9 sao lưu Tân Biên |

**Các mục tự tính, chưa có đối chứng bên ngoài**

| # | Mục | Mức tin cậy | Ảnh hưởng nếu sai |
|---|---|---|---|
| 1 | Lưu đại hạn của 84 năm (trừ 2027) | Trung bình | Đổi "chủ đề phụ" của từng năm; **không** đổi đại vận, tiểu hạn, sao lưu |
| 2 | Sao lưu các năm ngoài 2027 | Cao (quy tắc tất định, khớp năm 2027) | Thấp |
| 3 | Độ sáng của Linh Tinh ở Tý (hãm) | Cao (site không hiện, tra bảng Tân Biên) | Thấp |
| 4 | Nguyệt hạn các năm ngoài 2027 | Trung bình | Chỉ ảnh hưởng tầng tháng |
| 5 | Quy ước "Triệt mạnh tiền vận, Tuần mạnh hậu vận, mốc khoảng 30 tuổi" | Quy ước truyền thống, mốc tuổi không thống nhất | Đổi mức nặng nhẹ ở các cung Thân, Dậu, Tý, Sửu theo tuổi |
| 6 | Độ sáng chính tinh | Cao, nhưng mới đối chiếu với bảng phổ biến, chưa đối chiếu bản in của sách | Thấp |

---

## 4. Đánh giá dữ liệu (trả lời mục 3 của yêu cầu)

### 4.1 Giờ sinh: yếu tố quyết định
*Cập nhật: đã đối chiếu các lần ghi nhận. Gia đình xác nhận chắc chắn sinh sau 05:00, nên giờ Mão được xác nhận. Phân tích ranh giới dưới đây chỉ còn giá trị lưu trữ (xem báo cáo bổ sung, mục 5.1b).*

Đây là điểm duy nhất có thể làm **toàn bộ** lá số thay đổi: Mệnh, Thân, 12 cung, Xương Khúc, Không Kiếp, Hỏa Linh, Đẩu Quân.

| Giờ đồng hồ thực tế | Theo quy ước giờ đồng hồ | Theo giờ mặt trời (+19 phút) |
|---|---|---|
| Trước khoảng 04:41 | Dần | Dần |
| 04:41–04:59 | **Dần** | Mão |
| 05:00–06:40 | **Mão** | **Mão** |
| 06:41–06:59 | Mão | **Thìn** |

**Nhận xét.**
- Nếu đúng là "sau 5 giờ, trước 6 giờ" thì giờ Mão **chắc chắn** theo cả hai quy ước. Số phút không cần biết.
- Rủi ro duy nhất là **trí nhớ của gia đình sai**, tức thực tế sinh trước 05:00. Khi đó lá số có thể chuyển sang giờ Dần.
- Nếu là giờ Dần: Mệnh chuyển sang Thân, Thân chuyển sang Tý. Đó là một lá số khác hoàn toàn.

### 4.2 Bốn nhóm dữ liệu
**A. Đã đầy đủ và đã kiểm**
- Can chi năm, tháng, ngày, giờ (với điều kiện giờ Mão đúng)
- Ngày âm lịch
- Bản mệnh, Cục
- Mệnh, Thân, 12 cung, 93 sao
- Tứ Hóa, Tuần, Triệt, Tràng Sinh
- Đại vận
- Tiểu hạn và 7 sao lưu cho 85 năm
- Trạng thái cách cục

**B. Còn thiếu**
- Giấy tờ ghi giờ sinh, ví dụ giấy chứng sinh hoặc hồ sơ nơi sinh.
- Đối chứng lưu đại hạn cho thêm ít nhất 1–2 năm trên site, nhất là một năm thuộc "năm 3" hoặc "năm 4" của đại vận. Năm 2027 chỉ kiểm được bước "năm 5".
- Vận hạn chi tiết từ 86 tuổi trở đi: ngoài phạm vi.
- Hạn tiểu nhi (tuổi 1–5): bản này không dùng phép đó.

**C. Cần xác minh**
- Giờ sinh "sau 05:00" (mục 4.1).
- ~~Ngày sinh thật hay ngày trên giấy tờ~~ → *Đã trả lời: ngày theo giấy tờ cá nhân (xem báo cáo bổ sung, mục 5.1a).*
- Biến thể trường phái ở mục 5.

**D. Có thể làm thay đổi kết quả luận giải** (xếp từ lớn đến nhỏ)

| Mức | Yếu tố | Nếu khác đi thì sao |
|---|---|---|
| Rất lớn | Giờ sinh không phải Mão | Lá số mới hoàn toàn |
| Rất lớn (khả năng thấp, vì đã có giấy tờ) | Ngày sinh thực tế khác ngày trên giấy tờ | Có thể đổi vị trí Tử Vi và 14 chính tinh, đổi Tam Thai, Bát Tọa, Ân Quang, Thiên Quý |
| Vừa | Quy tắc an Hỏa Linh (mục 5) | *(Đã đính chính trong báo cáo bổ sung)* Theo Toàn Thư: Hỏa vẫn ở Thìn, Linh sang Ngọ. **Tham Hỏa giữ nguyên**; Nô Bộc mất Linh, Huynh Đệ thêm Linh. Mệnh và Thân vẫn sạch sát tinh |
| Vừa | Biến thể Hóa Khoa năm Mậu | Nếu Khoa ở Thái Dương: cung Quan Lộc có Khoa, Tật Ách mất Khoa |
| Vừa | Quy tắc lưu đại hạn | Đổi "chủ đề phụ" của nhiều năm |
| Nhỏ | Hành Thiên Lương là Mộc hay Thổ | Mất hoặc giữ dấu hiệu "chính tinh khắc Mệnh" |
| Nhỏ | Mốc tuổi Tuần, Triệt | Đổi mức nặng nhẹ theo tuổi |

---

## 5. Những chỗ các trường phái khác nhau

Bản gốc dùng thống nhất **Nam phái và Tân Biên**. Không có chỗ nào trộn trường phái mà không ghi chú. Dưới đây là các điểm **nếu đổi phái thì kết quả đổi**, để bạn quyết định giữ hay không.

| # | Điểm | Bản này dùng | Phương án khác | Đề xuất |
|---|---|---|---|---|
| 1 | Chiều an Hỏa Linh | Dương nam: Hỏa thuận, Linh nghịch, ra Hỏa ở Thìn, Linh ở Tý (khớp site) | *(Đã đính chính)* Toàn Thư và các phái Trung Hoa: cả hai đi thuận, ra Hỏa ở Thìn, Linh ở Ngọ | Giữ. Ghi chú cách Tham Hỏa phụ thuộc quy tắc này |
| 2 | Hóa Khoa năm Mậu | Hữu Bật (khớp site) | ⚠️ Một số phái dùng Thái Dương. Tôi nhớ có biến thể này nhưng **chưa tra lại được nguồn**, cần xác minh | Giữ. Nếu xác minh được thì ghi chú trong sách |
| 3 | Hành Thiên Lương | Mộc | Thổ (nhiều sách Trung Hoa) | Giữ, đã ghi chú |
| 4 | Lưu đại hạn | Quy tắc Tân Biên (năm 3 lùi, năm 4 về xung chiếu) | Các phái có chiều khác | Giữ, ghi độ tin cậy trung bình |
| 5 | Bộ sao lưu | 9 sao Tân Biên | Toàn Thư có thêm Lưu Đẩu Quân (site có hiện) | Giữ, không dùng Đẩu Quân |
| 6 | Lưu Tứ Hóa | Không dùng (Tân Biên không có) | Nhiều phái hiện đại dùng | Chỉ để ở phụ lục tham khảo |
| 7 | Vị trí Thiên Không | Ngay sau Thái Tuế (Nam phái) | Một số phái đồng nhất Thiên Không với Địa Không | Giữ |
| 8 | Hạn tuổi 1–5 | Không dùng hạn tiểu nhi | Sách có phép riêng | Ghi chú, không luận |

---

## 6. Những thông tin cần bạn cung cấp

Tôi **không tự suy đoán** các mục dưới đây. Bạn trả lời được câu nào thì trả lời câu đó. Câu nào không rõ, cứ ghi "không rõ".

1. **Giờ sinh.** *→ Đã trả lời: mẹ nhớ "khoảng 05:00", không có giấy tờ; áp dụng 05:00–05:59.*
   - Có giấy tờ nào ghi giờ sinh không? Ví dụ giấy chứng sinh, sổ khám thai, hồ sơ trạm y tế hay bệnh viện.
   - Nếu chỉ là lời kể: ai kể? Người đó dựa vào đâu để nói "sau 5 giờ"? Ví dụ xem đồng hồ, nghe đài, trời đã sáng hay chưa.
   - Có khả năng nào là **trước 5 giờ** không?
2. **Ngày sinh.** 25/10/1998 có phải **ngày sinh thật** không, hay chỉ là ngày trên giấy khai sinh? Gia đình có nhớ ngày âm là **mùng 6 tháng 9** không? *→ Đã trả lời: theo giấy tờ cá nhân.*
3. **Trường phái.** Bạn có muốn giữ nguyên các lựa chọn ở mục 5 không? Đề xuất của tôi là giữ cả 8 điểm và ghi chú biến thể. Nếu muốn đổi điểm nào, cho tôi biết.
4. **Đối chứng ngoài** (tùy chọn). Tôi có thể nhập ngày giờ sinh vào **một trang lập lá số khác** để so thêm, và đọc thêm 1–2 năm lưu đại hạn trên tuvicac.vn. Việc này **gửi ngày giờ sinh của bạn lên dịch vụ bên ngoài**, nên tôi chỉ làm nếu bạn đồng ý.

---

## 7. Kế hoạch luận giải chi tiết (giai đoạn sau)

### 7.1 Nguyên tắc
- Chỉ dùng dữ liệu ở mục 2. Mọi nhận định ghi căn cứ: sao nào, ở cung nào, tầng hạn nào.
- Ba nhãn: 📘 truyền thống, 🔹 diễn giải hiện đại, ⚠️ chưa đủ căn cứ.
- **Không khẳng định** kết hôn, sinh con, giàu nghèo, tai nạn, bệnh tật. Chỉ nói xu hướng và lĩnh vực chịu tác động.
- Viết theo yêu cầu "dễ hiểu" trước đó: giải thích thuật ngữ tại chỗ, có ví dụ, có mặt mạnh và mặt yếu, có lời khuyên, có tóm tắt cuối chương.

### 7.2 Phần luận bản mệnh (11 chủ đề)
Mỗi chủ đề xét theo thứ tự cố định:
1. Cung chủ: sao tại cung, độ sáng.
2. Xung chiếu.
3. Tam hợp.
4. Giáp.
5. Tuần, Triệt.
6. Tứ Hóa.
7. Cách cục đã thống nhất.
8. Đối chiếu với Mệnh và Thân.

| Chủ đề | Cung chính | Cung phụ cần xét |
|---|---|---|
| Tính cách, trí tuệ, nội tâm | Mệnh | Thân (Thiên Di), Phúc Đức |
| Học hành, tài năng | Mệnh (Xương Khúc) | Quan Lộc, Thiên Di (Thiên Cơ) |
| Sự nghiệp, lãnh đạo, kinh doanh | Quan Lộc | Mệnh, Tài Bạch, Nô Bộc, Thiên Di |
| Tiền bạc, tích lũy | Tài Bạch | Điền Trạch, Phúc Đức, Quan Lộc |
| Nhà cửa, môi trường sống | Điền Trạch | Thiên Di, Phụ Mẫu |
| Tình yêu, hôn nhân | Phu Thê | Thiên Di (Hồng Loan, Quả Tú), Phúc Đức, Tài Bạch (Đào Hoa) |
| Con cái | Tử Tức | Điền Trạch (xung) |
| Cha mẹ | Phụ Mẫu | Tật Ách (xung) |
| Anh chị em | Huynh Đệ | Nô Bộc (xung) |
| Bạn bè, đối tác, quý nhân, tiểu nhân | Nô Bộc | Khôi Việt, Tả Hữu (quý nhân); Kình, Linh, Phục Binh, Thiên Không (tiểu nhân) |
| Sức khỏe | Tật Ách | Các sao hãm hoặc bị Kỵ, theo liên hệ truyền thống. **Không chẩn đoán** |

### 7.3 Phần vận hạn
1. **Tám đại vận.** Mỗi đại vận xét:
   - cung đại vận và ba cung tam phương;
   - Tuần, Triệt theo tuổi;
   - các lĩnh vực được kích hoạt;
   - yếu tố tăng, yếu tố giảm.
2. **Năm chuyển vận.** Gồm 2003, 2013, 2023, 2033, 2043, 2053, 2063, 2073. Mỗi năm so sánh hai đại vận trước và sau: cái gì mất đi, cái gì xuất hiện.
3. **85 năm, từng năm một.** Mỗi năm gồm:
   - Tầng hạn: đại vận, lưu đại hạn (ghi rõ [QT]), tiểu hạn.
   - Sao gốc tại cung tiểu hạn.
   - 7 sao lưu và cung chúng đóng.
   - Các dấu hiệu theo bảng 7.3 bản gốc.
   - Lĩnh vực bị chạm.
   - Một đoạn văn dễ hiểu.
   - Yếu tố giảm nhẹ (Tuần, Triệt, sao cát cùng cung) và yếu tố tăng nặng (sát lưu chồng sát gốc).
4. **Năm hội tụ.** Lập tiêu chí cố định, công bố trước khi chấm, rồi lọc ra:
   - **năm nhiều dấu hiệu tốt cùng hội**: Lộc Mã không gặp Đà, Song Lộc, Lộc lưu nhập tiểu hạn, tiểu hạn rơi vào cung sáng…;
   - **năm nhiều dấu hiệu bất lợi cùng hội**: Kình hoặc Đà lưu nhập Mệnh hoặc tiểu hạn, sát lưu chồng sát gốc, Thái Tuế nhập Mệnh, Mã gặp Đà…
   - Mỗi năm ghi rõ dấu hiệu nào được tính. Tôi sẽ cho bạn duyệt **cách chấm** trước khi áp vào 85 năm, để tránh chọn tiêu chí sau khi đã thấy kết quả.
5. **Năm 2027:** luận riêng từng lĩnh vực, kèm nguyệt hạn.
6. **Chu kỳ lặp:** nêu rõ những mẫu lặp theo can năm, ví dụ các năm Đinh, Kỷ, Quý đưa Kình lưu vào trục Mệnh–Thiên Di. Như vậy người đọc thấy đó là chu kỳ cố định của lá số, không phải điềm riêng của một năm.

### 7.4 Kiểm soát chất lượng khi viết
- Bảng nào trong sách cũng sinh tự động từ `Tu_vi_du_lieu_goc.json` và bảng 7.4, không gõ tay. Sau khi viết, chạy lại phép so tự động.
- Rà toàn văn để bảo đảm không còn cách cục đã loại, không có mốc tuổi sự kiện, không có câu khẳng định chắc chắn.
- Xuất Word chỉ khi bạn duyệt xong bản nội dung.

### 7.5 Thứ tự các bước
1. Bạn trả lời mục 6.
2. Chốt dữ liệu và trường phái. Nếu giờ hoặc ngày sinh thay đổi thì lập lại lá số bằng bộ tính B rồi đối chiếu lại với site.
3. Bạn duyệt tiêu chí chấm "năm hội tụ".
4. Viết phần bản mệnh.
5. Viết phần đại vận và năm chuyển vận.
6. Viết phần 85 năm.
7. Viết phần năm 2027.
8. Tự kiểm tra, rồi xuất Word.
