# 04. Ràng buộc 3 tầng: XSD làm được gì, dừng ở đâu

Đây là phần đề hỏi nhiều nhất. Mỗi ràng buộc phải nằm ở đúng tầng có thể kiểm tra nó, có mẫu minh chứng,
và người phụ trách giải thích được **vì sao** nó thuộc tầng đó.

## Tầng 1 – XSD 1.0 (B viết)

| Ràng buộc | Gợi ý cấu trúc XSD | Mẫu bị chặn |
|---|---|---|
| Phần tử thuộc đúng namespace | `targetNamespace` + `elementFormDefault="qualified"` | X12 |
| Tín chỉ 1–6 | `positiveInteger` + `maxInclusive` | X2 |
| Loại môn chỉ THEORY/LAB | `enumeration` | X3 |
| Không trùng mã môn trong một phiếu | `xs:key` | X4 |
| `coreq` trỏ tới môn có trong cùng phiếu | `xs:keyref` | X5 |
| Đủ và đúng thứ tự studentId, fullName, email | `sequence` | X6 |
| 1–10 môn mỗi phiếu | `minOccurs` / `maxOccurs` | X7 |
| Họ tên không rỗng kể cả toàn khoảng trắng | `xs:token` + `minLength` (vì sao không dùng `xs:string`?) | X8 |
| Thời điểm nộp đúng định dạng | `xs:dateTime` | X9 |
| v3 có đủ familyName và givenName | `sequence` trong academic-v3.xsd | X10 |
| Tên môn dài tối đa 100 ký tự | `maxLength` trên CourseName | X13 |
| Số điện thoại đúng mẫu | `pattern` | X11 |
| Mã SV, mã môn, mã phiếu, học kỳ, email | `pattern` trong common.xsd | – |

## Tầng 2 – trong tài liệu nhưng XSD 1.0 không diễn đạt được → Schematron (B viết)

| Mã | Quy tắc | Câu hỏi phải tự trả lời: vì sao XSD 1.0 không làm được? |
|---|---|---|
| BR-01 | Tổng tín chỉ một phiếu ≤ 24 | |
| BR-02 | Môn LAB bắt buộc có `coreq`; môn THEORY không được có | |
| BR-03 | `coreq` phải trỏ tới môn loại THEORY | (keyref đã kiểm tra môn tồn tại – còn thiếu gì?) |
| BR-05 | Mỗi phiếu có tối đa 2 môn LAB | Đếm course theo giá trị @kind; R5 có 3 môn LAB. |
| BR-04 | Năm của `submittedAt` trùng năm của học kỳ | |
| FR-01 | Mỗi dòng: amount = credits × unitPrice | |
| FR-02 | `lineNo` liên tục từ 1 | |
| FR-03 | Tổng phụ theo loại khớp các dòng | |
| FR-04 | `totalAmount` = tổng amount các dòng | |
| FR-05 | `totalCredits` = tổng credits các dòng | |

BR-* nằm ở `rules/academic.sch`, FR-* ở `rules/finance.sch`. Mỗi `assert` có `id` đúng mã quy tắc.
Tìm hiểu thêm: XSD 1.1 có `xs:assert` – vì sao nhóm không dùng? (lxml chỉ hỗ trợ XSD 1.0.)

## Tầng 3 – cần dữ liệu ngoài tài liệu → mã ứng dụng

| Quy tắc | Dữ liệu cần | Làm hay chỉ nêu |
|---|---|---|
| Đơn giá đúng biểu phí học kỳ | `tariff.xml` | **Làm** (C, trong `finance_accept`) |
| Không lập hai hóa đơn cho một phiếu | CSDL Finance | **Làm** (C, 200/409) |
| Thông điệp đúng do Academic gửi, không bị sửa | chứng chỉ Academic | **Làm** nếu kịp (C, ký số) |
| Tổng tín chỉ cả kỳ ≤ 24 khi có nhiều phiếu | các phiếu khác trong CSDL | Nêu trong báo cáo |
| Đã qua môn tiên quyết; lớp còn chỗ; không trùng lịch; đúng thời gian mở cổng | kết quả học tập, sĩ số, thời khóa biểu, lịch | Nêu trong báo cáo |

**Câu kết luận nhóm phải nói được:** XSD kiểm tra hình dạng; Schematron kiểm tra ý nghĩa bên trong
một tài liệu; ứng dụng kiểm tra những gì cần biết thế giới bên ngoài tài liệu.
