# Minh chứng thực hiện của B · 05/12/2026

Ảnh gốc được chụp bằng Computer Use trên máy Windows. Hình 02–09 chụp trang cục bộ hiển thị đầu ra của các lệnh đã chạy. Bản Word đặt chú thích ngay dưới mỗi hình; ảnh 11 ghi lại lần kiểm tra sau khi xuất bản Word.

| Ảnh | Thao tác, kết quả và ý nghĩa |
|---|---|
| [01 · Checkout](01-checkout.png) | Đọc README tại develop@f202ccb; mã của ba thành viên chưa có trong checkout đầu. |
| [02 · Hợp đồng](02-hop-dong.png) | Nạp XSD và Schematron bằng lxml thành công, gồm cả schema 2.0 đóng băng dùng cho E7. |
| [03 · Bộ mẫu](03-bo-mau.png) | Chạy `python tests/make_samples.py`; 28 mẫu chia thành 5 nhóm kỳ vọng. |
| [04 · Lỗi](04-loi-svrl.png) | Lần chạy pytest đầu ghi 19 lỗi vì validator_xslt không được lưu mặc định. |
| [05 · Kiểm thử](05-pytest.png) | Sau khi chuyển sang đọc failed-assert trong lỗi xác thực, 42 test đạt; 30 ca tích hợp chờ A/C. |
| [06 · E3](06-e3.png) | R1–R4 đều qua XSD, sau đó bị chặn lần lượt bởi BR-01 đến BR-04. |
| [07 · E5](07-e5.png) | So X1–X9 trực tiếp; DTD chặn 3 mẫu, XSD chặn 9 mẫu. |
| [08 · E7](08-e7.png) | Đọc các phiếu 2.0, 2.1, 3.0 với ba schema. V7 chỉ qua schema 2.x mới; V8 chỉ qua v3. |
| [09 · E6](09-e6.png) | Cùng 20.000 phiếu; đỉnh bộ nhớ DOM 162,3 MiB, iterparse 23,7 MiB. |
| [10 · Slide](10-slide-e7.png) | Xem trước slide E7 trong bộ PowerPoint của B; bảng trình bày kết quả tương thích. |
| [11 · Báo cáo](11-bao-cao.png) | Kiểm tra bố cục 9 trang sau khi Microsoft Word xuất bản xem thử ở mốc 28 mẫu. |
| [12 · Biên của hai ràng buộc](12-r5-x13.png) | Đọc kết quả validator: 100 ký tự đạt, 101 bị loại; V4 có 2 LAB đạt, R5 có 3 LAB chỉ vi phạm BR-05. |
| [13 · Kiểm thử 30 mẫu](13-kiem-thu-30-mau.png) | Chạy riêng 30 mẫu hợp đồng và toàn bộ pytest: 50 đạt, 32 ca tích hợp chờ A/C. |
