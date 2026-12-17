# BÁT TỰ – TỨ TRỤ: GIAI ĐOẠN I (LẬP VÀ KIỂM TRA DỮ LIỆU) – BẢN 2

*Hồ sơ nghiên cứu vận mệnh toàn diện – Nguyễn Mạnh Hùng. Bản lập ngày 17/12/2026. Chưa luận giải sâu; chờ người dùng xác nhận.*

> **Bản 2 (17/12/2026), sửa so với bản 1:** giờ Lập Đông 1998 sửa từ 22:01 thành **22:08** giờ Việt Nam (23:08:23 giờ Bắc Kinh), theo lunar-python và trang jieqi.bmcx.com. Xem chênh lệch CL-12 trong `phan_mem/Bao_cao_chay_thu_thu_vien_v1.md`. Số ngày đến Lập Đông tăng khoảng 0,005 ngày; ngày khởi vận ước tính **không đổi** sau khi làm tròn. Các phần khác giữ nguyên bản 1.

---

## 0. Quy ước

| Nhãn | Nghĩa |
|---|---|
| **[TV]** | Phép tính thiên văn, lịch pháp (kiểm lại được bằng số liệu) |
| **[QT]** | Quy tắc Tử Bình (Tứ Trụ) áp dụng lên dữ liệu |
| **[PĐ]** | Phán đoán theo trường phái, có thể khác giữa các thầy |

Nguồn phương pháp:
- Jean Meeus, *Astronomical Algorithms* (2nd ed.), chương 7 (ngày Julius), chương 25 (vị trí Mặt Trời), chương 28 (phương trình thời gian).
- *Uyên Hải Tử Bình*, *Tử Bình Chân Thuyên* (cách cục, thập thần), *Trích Thiên Tủy* (vượng suy, phù ức), *Cùng Thông Bảo Giám* (điều hậu).

---

## 1. Dữ liệu sinh

| Mục | Giá trị |
|---|---|
| Họ tên / giới tính | Nguyễn Mạnh Hùng / Nam |
| Ngày sinh | 25/10/1998 (dương lịch) |
| Giờ sinh | **Sau 05:00, trong khoảng 05:00–05:59 UTC+7; số phút chưa xác định** |
| Nơi sinh | Nho Quan, Ninh Bình (khoảng 20,3° Bắc, 105,7–105,8° Đông) |
| Múi giờ | UTC+7, năm 1998 không có giờ mùa hè |

Mốc 05:30 **không** được coi là giờ sinh. Mọi phép tính dưới đây chạy cho cả ba mốc 05:00, 05:30, 05:59.

---

## 2. Phương pháp xác định và kết quả kiểm tra

### 2.1 Tiết khí [TV]
Tháng trong Bát Tự đổi theo **tiết** (kinh độ Mặt Trời bội của 30°, lệch 15°), không theo tháng âm lịch. Kết quả tính (sai số khoảng 10 phút):

| Tiết khí | Kinh độ Mặt Trời | Thời điểm (UTC+7) | Vai trò |
|---|---|---|---|
| Lập Xuân | 315° | 04/02/1998 07:53 | Mốc đổi năm Can Chi |
| Hàn Lộ | 195° | 08/10/1998 18:52 | Bắt đầu tháng Tuất |
| Sương Giáng | 210° | 23/10/1998 21:56 | Trung khí, **không** đổi tháng |
| Lập Đông | 225° | 07/11/1998 22:08 | Bắt đầu tháng Hợi (bản 1 ghi 22:01) |

- Mặt Trời lúc sinh: λ = 211,29° (05:00) đến 211,33° (05:59).
- Thời điểm sinh cách Hàn Lộ **16,4 ngày** và cách Lập Đông **13,7 ngày**, nên không ở gần ranh giới tháng nào.

### 2.2 Trụ năm [QT]
Sinh sau Lập Xuân 04/02/1998, nên năm Can Chi là **Mậu Dần**. Dùng mốc Lập Xuân hay mốc Tết Nguyên Đán (28/01/1998) đều ra Mậu Dần, **không có khác biệt trường phái**.

### 2.3 Trụ tháng [QT]
- Sinh trong khoảng Hàn Lộ đến Lập Đông, nên là tháng **Tuất**.
- Can tháng theo phép "Ngũ Hổ Độn": năm can Mậu thì tháng Dần là Giáp Dần, đếm đến tháng Tuất được **Nhâm Tuất**.
- Tháng âm lịch (tháng 9 Mậu Dần) cũng là Tuất, nên hai cách tính tháng trùng nhau.

### 2.4 Trụ ngày [TV]
- Ngày Julius (JDN) của 25/10/1998 là 2451112. Công thức (JDN + 49) mod 60, với 0 là Giáp Tý, cho kết quả **Ất Tỵ**.
- Đối chứng: cùng công thức cho ngày 01/01/2000 ra Mậu Ngọ, đúng với lịch chuẩn.
- Giờ sinh 05:00–05:59 cách xa mốc đổi ngày (23:00 theo phái "Tý sớm/Tý muộn", hoặc 00:00), nên **không có tranh cãi về ngày**.

### 2.5 Trụ giờ và giờ mặt trời thực [TV] [QT]

| Giờ đồng hồ | Kinh độ 105,70° | Kinh độ 105,80° | Canh giờ |
|---|---|---|---|
| 05:00 | 05:18 | 05:19 | Mão |
| 05:30 | 05:48 | 05:49 | Mão |
| 05:59 | 06:17 | 06:18 | Mão |

- Giờ mặt trời thực = giờ đồng hồ + hiệu chỉnh kinh độ (+2,8 đến +3,2 phút) + phương trình thời gian ngày 25/10 (+15,9 phút).
- Theo **cả giờ đồng hồ lẫn giờ mặt trời thực**, giờ sinh đều nằm trong khoảng 05:00–06:59, tức **giờ Mão**.
- Can giờ theo phép "Ngũ Thử Độn": ngày can Ất thì giờ Tý là Bính Tý, đếm đến giờ Mão được **Kỷ Mão**.
- **Kết luận:** số phút chưa biết **không ảnh hưởng** bốn trụ.

### 2.6 Đối chiếu với lá số Tử Vi gốc
File `Tu_vi_luan_giai_toan_bo.md` ghi năm Mậu Dần, tháng Nhâm Tuất, ngày Ất Tỵ, giờ Kỷ Mão. **Khớp hoàn toàn** với kết quả tính độc lập ở trên.

---

## 3. Tứ Trụ

| | Trụ năm | Trụ tháng | Trụ ngày | Trụ giờ |
|---|---|---|---|---|
| **Thiên can** | Mậu (Thổ +) | Nhâm (Thủy +) | **Ất (Mộc −): Nhật chủ** | Kỷ (Thổ −) |
| **Địa chi** | Dần (Mộc +) | Tuất (Thổ +) | Tỵ (Hỏa −) | Mão (Mộc −) |
| **Thập thần của can** | Chính Tài | Chính Ấn | Nhật chủ | Thiên Tài |
| **Tàng can** (bản khí · trung khí · dư khí) | Giáp · Bính · Mậu | Mậu · Tân · Đinh | Bính · Mậu · Canh | Ất |
| **Thập thần tàng can** | Kiếp Tài · Thương Quan · Chính Tài | Chính Tài · Thất Sát · Thực Thần | Thương Quan · Chính Tài · Chính Quan | Tỷ Kiên |
| **Trường sinh của Ất** tại chi | Đế Vượng | Mộ | Mộc Dục | Lâm Quan (Lộc) |
| **Nạp âm** | Thành Đầu Thổ | Đại Hải Thủy | Phúc Đăng Hỏa | Thành Đầu Thổ |

**Ghi chú tính thập thần [QT]**

Nhật chủ là Ất (Mộc âm). Quan hệ với từng hành:

| Quan hệ với Nhật chủ | Cùng âm dương | Khác âm dương |
|---|---|---|
| Cùng hành Mộc | Tỷ Kiên | Kiếp Tài |
| Ta sinh (Hỏa) | Thực Thần | Thương Quan |
| Ta khắc (Thổ) | Thiên Tài | Chính Tài |
| Khắc ta (Kim) | Thất Sát | Chính Quan |
| Sinh ta (Thủy) | Thiên Ấn | Chính Ấn |

**Nhân nguyên tư lệnh [QT]**
- Theo bảng phổ biến, tháng Tuất chia: Tân 9 ngày, Đinh 3 ngày, Mậu 18 ngày, tính từ Hàn Lộ.
- Sinh ngày thứ 16,4 sau Hàn Lộ, nên **Mậu Thổ tư lệnh**.

**Không vong [QT]**
- Theo trụ ngày (Ất Tỵ, tuần Giáp Thìn): không vong ở **Dần, Mão**. Cả hai gốc Mộc của Nhật chủ (chi năm Dần, chi giờ Mão) đều rơi vào không vong.
- Theo trụ năm (Mậu Dần, tuần Giáp Tuất): không vong ở Thân, Dậu. Không chi nào trong tứ trụ bị ảnh hưởng.

### 3.1 Quan hệ hình, xung, hợp, hại [QT]

| Quan hệ | Các trụ | Ghi chú |
|---|---|---|
| Mậu khắc Nhâm | Can năm và can tháng, đứng kề nhau | **Tài phá Ấn**: Ấn duy nhất bị Tài khắc trực tiếp |
| Dần – Tuất bán tam hợp Hỏa | Chi năm và chi tháng, kề nhau | Thiếu Ngọ, chỉ là bán hợp, khí Hỏa tăng nhẹ |
| Dần – Tỵ hình và hại | Chi năm và chi ngày, cách một trụ | Một phần của Dần Tỵ Thân tam hình (thiếu Thân) |
| Mão – Tuất lục hợp (Hỏa) | Chi giờ và chi tháng, cách một trụ | Hợp cách trụ, lực yếu; phần lớn các phái không cho hóa |
| Xung | — | Không có cặp lục xung nào |

---

## 4. Ngũ hành và vượng suy

### 4.1 Đếm ngũ hành [QT]
Cách đếm này chỉ là một phương pháp ước lượng, không phải quy tắc thống nhất giữa các trường phái:
- Mỗi thiên can (trừ Nhật chủ) tính 1 điểm.
- Mỗi địa chi tính 1 điểm, chia theo tàng can: bản khí 0,6, trung khí 0,3, dư khí 0,1. Mão chỉ có một tàng can nên tính 1,0.
- Chi tháng (lệnh tháng) tính hệ số ×2.

| Hành | Điểm | Thập thần | Phe |
|---|---|---|---|
| Mộc | 1,6 | Tỷ Kiếp | Đồng đảng |
| Thủy | 1,0 | Ấn | Đồng đảng |
| Hỏa | 1,1 | Thực Thương | Dị đảng |
| Thổ | 3,6 | Tài | Dị đảng |
| Kim | 0,7 | Quan Sát | Dị đảng |
| **Tổng** | **8,0** | | Đồng đảng **2,6 (33%)**, dị đảng **5,4 (67%)** |

### 4.2 Bốn tiêu chí "Đắc lệnh, Đắc địa, Đắc sinh, Đắc trợ" [QT]

| Tiêu chí | Kết quả | Căn cứ |
|---|---|---|
| Đắc lệnh | **Không** | Sinh tháng Tuất (Thổ), Mậu tư lệnh. Ất Mộc ở Tuất là Mộ |
| Đắc địa (có gốc) | **Có, gốc mạnh** | Dần (Giáp bản khí, Đế Vượng) và Mão (Lộc) |
| Đắc sinh (Ấn) | **Yếu** | Có một Nhâm Thủy, nhưng không có gốc trong địa chi và bị Mậu, Kỷ khắc |
| Đắc trợ (Tỷ Kiếp lộ can) | **Không** | Không có Giáp hay Ất nào khác lộ ra ở thiên can |

### 4.3 Kết luận vượng suy [PĐ]
**Nhật chủ thiên nhược, thuộc thế "Tài đa thân nhược".** Thân có gốc nên **không phải** tòng cách.

Các ý kiến khác giữa trường phái:
- **Phái coi trọng gốc rễ:** Dần (Đế Vượng) và Mão (Lộc) là hai gốc mạnh, nên có thể xếp là **trung hòa thiên nhược**.
- **Phái coi trọng không vong:** Dần và Mão đều không vong theo trụ ngày nên gốc yếu đi, Nhật chủ càng nhược.
- Không phái phổ biến nào xếp lá số này là thân vượng, vì thất lệnh, Tài nhiều và Ấn bị phá.

### 4.4 Cách cục [QT]
- Chi tháng Tuất có bản khí là Mậu, và **Mậu lộ ra ở can năm**. Theo *Tử Bình Chân Thuyên*, đây là **Chính Tài cách**.
- Thân nhược cầm Tài cách, nên cần Tỷ Kiếp hoặc Ấn để gánh Tài.

---

## 5. Dụng thần, Hỷ thần, Kỵ thần (sơ bộ, chờ xác nhận) [PĐ]

| Phương pháp | Kết quả | Căn cứ |
|---|---|---|
| **Phù ức** (*Trích Thiên Tủy*) | Dụng **Thủy (Ấn)**, Hỷ **Mộc (Tỷ Kiếp)** | Thân nhược, Tài nhiều: Ấn sinh thân, Tỷ Kiếp chia Tài và khắc Thổ để bảo vệ Thủy |
| **Điều hậu** (*Cùng Thông Bảo Giám*) | **Quý Thủy** làm chính, Tân Kim làm phụ | Ất Mộc tháng Tuất (cuối thu, Thổ khô, Mộc héo): cần Thủy nhuận Thổ, dưỡng Mộc. *Cần kiểm chứng nguyên văn sách* |
| **Thông quan** | Có phái cho **Kim** là hỷ có điều kiện | Kim nối Tài sinh Quan, Quan sinh Ấn, hóa giải thế Tài phá Ấn. Nhưng Kim cũng khắc thân nhược, nên chỉ có lợi khi đã có Thủy |

**Tổng hợp sơ bộ:**

| Vai trò | Hành | Thập thần |
|---|---|---|
| Dụng thần | **Thủy** | Chính Ấn, Thiên Ấn |
| Hỷ thần | **Mộc** | Tỷ Kiên, Kiếp Tài |
| Kỵ thần | **Thổ** | Chính Tài, Thiên Tài (làm thân nhược thêm, phá Ấn) |
| Cừu thần | **Hỏa** | Thực Thần, Thương Quan (tiết khí Nhật chủ, sinh Thổ) |
| Nhàn thần, tùy điều kiện | **Kim** | Quan Sát. Phái phù ức coi là bất lợi; phái thông quan coi là có lợi khi gặp Thủy |

Phương pháp phù ức và điều hậu **đồng thuận** chọn Thủy. Điểm còn bất đồng thật sự giữa các phái là **vai trò của Kim**.

---

## 6. Đại vận [QT]

### 6.1 Chiều vận
Năm can Mậu là dương; Nam sinh năm dương thì đại vận **đi thuận**, đếm tiếp từ trụ tháng Nhâm Tuất.

### 6.2 Tuổi khởi vận [TV]
Đi thuận nên đếm từ lúc sinh **đến tiết kế tiếp** (Lập Đông 07/11/1998 22:08). Quy đổi: 3 ngày = 1 năm, 1 ngày = 4 tháng, 1 giờ = 5 ngày.

| Giờ sinh | Số ngày đến Lập Đông | Tuổi khởi vận | Ngày khởi vận ước tính |
|---|---|---|---|
| 05:00 | 13,714 | 4 năm 6,8 tháng | khoảng 21/05/2003 |
| 05:30 | 13,693 | 4 năm 6,8 tháng | khoảng 18/05/2003 |
| 05:59 | 13,673 | 4 năm 6,7 tháng | khoảng 16/05/2003 |

- Số phút chưa biết chỉ làm ngày khởi vận lệch **khoảng 5 ngày**, không đáng kể.
- Sai số của phép tính tiết khí (khoảng 10 phút) làm lệch thêm **dưới 1 ngày**.
- Đối chiếu thư viện (bản 2): lunar-python cho 20/05/2003 (05:00) và 16/05/2003 (05:59); tyme4py cho 05/05–20/05/2003 tùy cách quy đổi. Khớp bảng trên trong khoảng 1 ngày.

**Khác biệt cách quy đổi:**
- Phép 3 ngày = 1 năm ra **khoảng 4 tuổi 7 tháng tuổi thực**.
- Có thầy làm tròn thành "5 tuổi"; có thầy tính theo tuổi mụ thành "khởi vận 6 tuổi".
- Bản này dùng tuổi thực với mốc **khoảng tháng 5/2003**, và đổi vận mỗi 10 năm vào khoảng tháng 5.

### 6.3 Bảng đại vận
Cột "Ngũ hành so với dụng thần" chỉ là **đánh dấu sơ bộ theo ngũ hành, chưa phải lời luận**.

| # | Đại vận | Khoảng thời gian | Tuổi thực | Thập thần của can | Thập thần của chi (bản khí) | Ngũ hành so với dụng thần |
|---|---|---|---|---|---|---|
| 1 | Quý Hợi | 05/2003 – 05/2013 | 4,6 – 14,6 | Thiên Ấn | Chính Ấn (Nhâm) | Thủy / Thủy: dụng, dụng |
| 2 | Giáp Tý | 05/2013 – 05/2023 | 14,6 – 24,6 | Kiếp Tài | Thiên Ấn (Quý) | Mộc / Thủy: hỷ, dụng |
| 3 | Ất Sửu | 05/2023 – 05/2033 | 24,6 – 34,6 | Tỷ Kiên | Thiên Tài (Kỷ) | Mộc / Thổ: hỷ, kỵ |
| 4 | Bính Dần | 05/2033 – 05/2043 | 34,6 – 44,6 | Thương Quan | Kiếp Tài (Giáp) | Hỏa / Mộc: cừu, hỷ |
| 5 | Đinh Mão | 05/2043 – 05/2053 | 44,6 – 54,6 | Thực Thần | Tỷ Kiên (Ất) | Hỏa / Mộc: cừu, hỷ |
| 6 | Mậu Thìn | 05/2053 – 05/2063 | 54,6 – 64,6 | Chính Tài | Chính Tài (Mậu) | Thổ / Thổ: kỵ, kỵ |
| 7 | Kỷ Tỵ | 05/2063 – 05/2073 | 64,6 – 74,6 | Thiên Tài | Thương Quan (Bính) | Thổ / Hỏa: kỵ, cừu |
| 8 | Canh Ngọ | 05/2073 – 05/2083 | 74,6 – 84,6 | Chính Quan | Thực Thần (Đinh) | Kim / Hỏa: tùy phái, cừu |
| 9 | Tân Mùi | 05/2083 – 05/2093 | 84,6 – 94,6 | Thất Sát | Thiên Tài (Kỷ) | Kim / Thổ: tùy phái, kỵ |

Tương tác với tứ trụ cần xét khi luận sâu (chưa luận):
- Hợi: hợp Dần (lục hợp, hóa Mộc), xung Tỵ.
- Tý: hình Mão.
- Sửu: hình Tuất (Sửu Tuất Mùi tam hình).
- Dần: chồng Dần gốc.
- Thìn: xung Tuất.
- Tỵ: chồng Tỵ gốc, hình Dần.
- Ngọ: hợp Dần, Tuất thành đủ tam hợp Hỏa cục.
- Mùi: hình Tuất, hợp Mão thành bán hợp Mộc.

---

## 7. Kiểm toán dữ liệu Giai đoạn I

| # | Hạng mục | Kết quả | Mức chắc chắn |
|---|---|---|---|
| 1 | Trụ năm Mậu Dần | Lập Xuân và Tết đều cho cùng kết quả | Chắc chắn [TV] |
| 2 | Trụ tháng Nhâm Tuất | Cách ranh giới tiết gần nhất 13,7 ngày | Chắc chắn [TV] |
| 3 | Trụ ngày Ất Tỵ | Tính bằng JDN, có đối chứng ngày chuẩn | Chắc chắn [TV] |
| 4 | Trụ giờ Kỷ Mão | Giờ đồng hồ và giờ mặt trời thực đều ra Mão | Chắc chắn [TV] |
| 5 | Khớp với lá số Tử Vi gốc | Cả bốn trụ trùng | Chắc chắn |
| 6 | Tàng can, thập thần, trường sinh, nạp âm | Bảng chuẩn Tử Bình | Chắc chắn [QT] |
| 7 | Vượng suy | Thiên nhược; có phái xếp trung hòa thiên nhược | Phụ thuộc trường phái [PĐ] |
| 8 | Dụng thần | Thủy (phù ức và điều hậu đồng thuận); vai trò Kim còn bất đồng | Phụ thuộc trường phái [PĐ] |
| 9 | Chiều vận, tuổi khởi vận | Thuận; khoảng 4 năm 7 tháng (tháng 5/2003) | Chắc chắn về phép tính; cách làm tròn tùy phái |

**Giới hạn:**
- Tiết khí tính bằng thuật toán sai số thấp (khoảng 0,01°, tức khoảng 10 phút). Kết quả không đổi vì ngày sinh cách các ranh giới nhiều ngày.
- Tọa độ Nho Quan lấy gần đúng theo trung tâm huyện. Lệch 0,1° kinh độ chỉ làm thay đổi 0,4 phút giờ mặt trời.
- Bản này chưa có phần luận giải các phương diện cuộc đời, chưa có bảng lưu niên và chưa phân tích 0–85 tuổi. Các phần này chờ xác nhận.
