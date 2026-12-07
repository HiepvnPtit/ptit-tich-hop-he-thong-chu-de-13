# 06. Thí nghiệm E1–E7

Mỗi thí nghiệm trả lời một câu hỏi bằng **số liệu chạy thật**. Viết vào
`experiments/run_experiments.py`, kết quả ghi ra `output/experiments.md` (bảng Markdown) để đưa
thẳng vào báo cáo. Trước khi chạy, ghi **dự đoán** của mình; sau khi chạy, so với kết quả.

| Thí nghiệm | Câu hỏi | Cách làm | Ghi lại | Người |
|---|---|---|---|---|
| **E1** | Bỏ bước validate thì sao? | Đưa thẳng X4, R1, X2 vào XSLT không qua XSD/Schematron, rồi kiểm tra đầu ra và gửi Finance | Tổng tiền sinh ra; đầu ra có qua finance.xsd/finance.sch không; Finance có nhận không | C |
| **E2** | XSLT có lỗi thì tầng nào bắt? | Cài 4 lỗi vào bản sao XSLT: gõ sai tên thẻ; quên namespace mặc định Finance; nhầm đơn giá LAB chỉ ở dòng chi tiết; nhầm đơn giá LAB ở mọi chỗ | XSLT có báo lỗi không; pipeline chặn ở tầng nào; Finance chặn ở tầng nào | C |
| **E3** | Hợp lệ theo XSD có nghĩa là đúng không? | Chạy R1–R5 qua academic.xsd rồi academic.sch | Kết quả từng tầng, thông báo Schematron | B |
| **E4** | Sửa dữ liệu trên đường truyền thì tầng nào phát hiện? | Lấy hóa đơn V2; (a) chỉ sửa totalAmount; (b) sửa nhất quán 3 TC → 1 TC và mọi con số liên quan; mỗi ca thử khi Finance không/có yêu cầu chữ ký | Tầng chặn trong 6 ô | C |
| **E5** | DTD thua XSD ở đâu? | Viết `experiments/academic.dtd` tốt nhất có thể, chạy X1–X9 qua DTD và XSD | Bảng chặn/lọt theo loại ràng buộc | B |
| **E6** | DOM hay đọc theo luồng? | Sinh tệp lô ~20.000 phiếu; đọc bằng `etree.parse` và bằng `iterparse` + `clear()` | Thời gian, bộ nhớ đỉnh trên máy mình | A |
| **E7a** | CSDL đổi cấu trúc thì hợp đồng có phải đổi không? | Giữ cấu trúc CSDL cũ (một bảng students có full_name, email) trong `experiments/e7/`; đổi CSDL thật sang cấu trúc mới (tách họ/tên, thêm bảng contacts); so XML 2.0 xuất từ hai CSDL bằng C14N | Giống/khác cho từng phiếu; những tệp phải sửa | A |
| **E7b** | Thêm trường không bắt buộc có an toàn không? | Giữ bản academic.xsd 2.0 đóng băng trong `experiments/e7/`; kiểm tra tài liệu 2.0 với XSD mới, tài liệu 2.1 với XSD mới và XSD cũ; so hóa đơn sinh từ 2.0 và 2.1 | Bảng chấp nhận/từ chối; kết luận về thứ tự triển khai | B |
| **E7c** | Thay đổi phá tương thích xử lý thế nào? | Tài liệu 3.0 với academic.xsd và academic-v3.xsd; chạy qua pipeline (chuẩn hóa về 2.1); so hóa đơn với bản 2.1 | Kết quả; chuẩn hóa mất thông tin gì | B (chủ trì), C (XSLT chuẩn hóa) |

Ngoài ra A làm kịch bản **Finance tắt**: chạy pipeline khi Finance không chạy, chứng minh chương trình
không sập, ghi `SEND_FAILED`, XML vẫn được giữ.

## Lưu ý kỹ thuật đã biết trước

- Ký số: **định dạng (pretty print) XML trước rồi mới ký**. Thêm khoảng trắng sau khi ký làm chữ ký sai.
- Ký tự `&` trong dữ liệu phải viết `&amp;`, nếu không tài liệu không well-formed.
- So sánh hai tài liệu XML: so dạng C14N, không so chuỗi thô.
