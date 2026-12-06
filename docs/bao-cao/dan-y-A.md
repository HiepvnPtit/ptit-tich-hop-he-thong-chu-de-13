# Dàn ý các chương A phụ trách (1, 3, 7 và phần lý thuyết ở chương 2)

Dàn ý để **tự viết** thành văn trong bản báo cáo chung. Mỗi ý kèm chỗ lấy dẫn chứng.
Số liệu dưới đây đo ngày 2026-12-06 trên `develop`; chạy lại trước khi đưa vào báo cáo.

## Chương 1. Bài toán (15%)

1. **Bối cảnh**: hai hệ thống của hai đơn vị khác nhau.
   - Academic: quản lý đăng ký học phần, SQLite, xuất phiếu đăng ký dạng XML (cổng 5001).
   - Finance: lập phiếu thu học phí theo biểu phí từng học kỳ (cổng 5002).
2. **Vì sao cần hợp đồng dữ liệu**: hai bên phát triển độc lập, cấu trúc khác nhau
   (Academic để dòng môn là element, Finance để là attribute – `03`, mục "Quy ước element hay attribute");
   cần một thỏa thuận kiểm tra được bằng máy (XSD + Schematron) và một phép ánh xạ (XSLT).
3. **Phạm vi**: một luồng Academic → Finance; 3 phiên bản Academic (2.0, 2.1, 3.0); 30 mẫu kiểm thử.
4. **Ranh giới với chủ đề khác**: bảng trong `docs/huong-dan/01-de-bai.md` ("Không làm sâu phần của
   chủ đề khác") – retry/DLQ (12), hàng đợi (6, 7), canonical model (11), REST (4), SOAP (14).
5. **Câu hỏi bài làm trả lời** (`01`, mục "Đề thật sự chấm gì"): XSD tốt đến đâu, XSD dừng ở đâu,
   kiểm tra hợp lệ khác chuyển đổi thế nào.

## Chương 2. Kiến thức – phần của A

- **XML, element, attribute**: định nghĩa; quy ước chọn element/attribute của nhóm (`03`).
- **Well-formed và valid**: W1 (thẻ không đóng → PARSE) so với X2 (well-formed nhưng 7 TC → XSD).
- **XML parser – DOM và SAX/iterparse**: cách mỗi loại đọc tài liệu; số liệu E6 (chạy lại trên máy mình).
- **Parser an toàn**: XXE và "billion laughs"; vì sao `parse_safe` từ chối DOCTYPE (mẫu A1).

## Chương 3. Thiết kế (15%) – viết cùng C

1. **Kiến trúc**: vẽ lại sơ đồ trong `docs/huong-dan/02-kien-truc.md` (Academic → pipeline 9 tầng → Finance).
2. **Mỗi tầng trả lời một câu hỏi**: bảng tầng – câu hỏi – mẫu minh chứng (`02`).
   Số mẫu dừng ở mỗi tầng: PARSE 2, VERSION 3, XSD 12, RULES 5, hợp lệ 8.
3. **Hợp đồng dữ liệu**: namespace, kiểu dùng chung, cấu trúc Academic/Finance (`03`);
   đưa hai XML viết tay ở `docs/xml-mau/` làm ví dụ (test `tests/test_xml_mau.py` chứng minh XSLT
   sinh đúng bản Finance viết tay).
4. **Bảng ánh xạ Academic → Finance** (`03`) – phần C trình bày XSLT.
5. **Phiên bản hợp đồng**: 2.0 → 2.1 thêm `phone` (tương thích), 3.0 tách họ/tên + namespace mới
   (phá tương thích) → `normalize()` đưa về 2.1. Bằng chứng: gửi lại phiếu 0001 bằng bản 3.0 → Finance 200.
6. **Tách repository / render** và kết quả E7a.

## Chương 7. Kết luận

1. **Kết quả đạt được** (số liệu đo được):
   - pytest: 151 đạt, 1 bỏ qua có chủ đích; `run_report.csv`: 30/30 mẫu khớp kỳ vọng.
   - Hai dịch vụ thật: 4 phiếu → 201 (2.550.000 / 3.600.000 / 1.800.000 / 2.640.000đ);
     gửi lại → 200; khác nội dung → 409; XML sai gửi thẳng → 400 đúng tầng; Finance tắt → `SEND_FAILED`.
   - Thí nghiệm: tóm tắt một câu cho mỗi E1–E7 từ `output/experiments.md`
     (ví dụ E1: bỏ validate thì R1 25 TC vẫn ra hóa đơn 15.000.000đ và Finance nhận;
     E4: sửa nhất quán 3 TC → 1 TC qua mọi quy tắc nghiệp vụ, chỉ chữ ký phát hiện).
2. **Hạn chế**: XSD 1.0 không có `assert` (BR-02, BR-05 phải sang Schematron); khóa ký là khóa demo cục bộ;
   Finance chỉ kiểm tra chữ ký khi bật `REQUIRE_SIGNATURE`; SQLite, một máy.
3. **Hướng phát triển và lý do chưa làm**: retry/hàng đợi, Docker, phân quyền, PKI thật, XSD 1.1
   (theo bảng ranh giới ở `01`).
4. **Khai báo sử dụng công cụ AI**: `08-bao-cao-demo-van-dap.md` liệt kê mục này trong chương 7.
