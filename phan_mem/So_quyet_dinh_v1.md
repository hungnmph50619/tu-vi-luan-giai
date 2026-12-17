# Sổ quyết định phần mềm – bản 1

*Ghi các quyết định nghiệp vụ người dùng đã chốt. Mỗi quyết định có mã, ngày và nguồn để phần mềm và tài liệu sau tham chiếu.*

| Mã | Ngày | Nội dung | Quyết định | Căn cứ |
|---|---|---|---|---|
| QD-01 | 17/12/2026 | Giờ Tý muộn (23:00–24:00) | **Tính sang ngày hôm sau**, áp dụng chung cho Tử Vi và Bát Tự | Báo cáo chạy thử bản 1, mục 3.3 và 4.3. Cùng cách với iztro và tyme4py mặc định. Với lunar-python phải đặt phái 1 (`setSect(1)`) |
| QD-02 | 17/12/2026 | Khôi Việt, Thiên Giải, Phá Toái, Tứ Hóa năm Canh/Nhâm (CL-02, 03, 04, 06) | **Giữ theo bản đã kiểm toán**. Chưa có trang sách Tân Biên nên ghi nguồn là "theo quan niệm truyền thống" | Báo cáo chạy thử bản 1, mục 6 |
| QD-03 | 17/12/2026 | Giờ Lập Đông 1998 (CL-12) | Tạo bản mới `bat_tu/Bat_tu_giai_doan_1_v2.md`, sửa thành **22:08** giờ Việt Nam. Bản 1 ở `Documents\Bat_tu_giai_doan_1.md` giữ nguyên | lunar-python; jieqi.bmcx.com |
| QD-04 | 17/12/2026 | Bước tiếp theo | **Đọc và đánh giá ứng dụng có sẵn** `phan_mem/ung_dung` trước, rồi mới làm Giai đoạn 3 | Ứng dụng xuất hiện trên GitHub lúc 17:02–17:03, không do Claude viết |

## Hệ quả cho thiết kế

- Bộ tính phải có hàm duy nhất chuẩn hóa giờ Tý muộn, dùng chung cho mọi môn. Kiểm thử bằng 20 ca giờ Tý muộn trong `thu_nghiem/t2_tuvi.py`.
- Các sao trong QD-02 mang nhãn nguồn "theo quan niệm truyền thống" cho tới khi có trang sách.
