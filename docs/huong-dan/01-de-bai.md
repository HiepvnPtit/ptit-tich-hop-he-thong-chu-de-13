# 01. Đề bài và định hướng

## Đề bài gốc (Chủ đề 13)

- **Kiến thức cần trình bày:** XML, Element, Attribute, Namespace, XML Parser, XSD, XSLT; sự khác biệt
  giữa kiểm tra tính hợp lệ cấu trúc và chuyển đổi định dạng.
- **Bài toán:** ứng dụng mẫu Academic xuất thông tin đăng ký học phần dưới dạng XML. Viết XSD kiểm tra
  cấu trúc, kiểu dữ liệu và các ràng buộc biểu diễn được bằng schema. Viết XSLT chuyển XML hợp lệ từ cấu
  trúc Academic sang cấu trúc XML mà Finance yêu cầu.
- **Sản phẩm:** XML, XSD, XSLT chạy được; ít nhất 5 tài liệu hợp lệ và 3 không hợp lệ; kết quả
  validation và XML sau transformation; nêu rõ quy tắc nghiệp vụ nằm ngoài khả năng kiểm tra của XSD.
- **Yêu cầu chung của học phần:** demo có trao đổi dữ liệu thật giữa các thành phần; ít nhất một tình
  huống lỗi được kiểm thử; dữ liệu giả lập; mô hình nhỏ, chạy lại được; mỗi thành viên hiểu toàn bộ demo.

| Tiêu chí | Trọng số |
|---|---|
| Kiến thức lý thuyết, hiểu nguyên lý, so sánh giải pháp | 20% |
| Phân tích bài toán, kiến trúc, luồng dữ liệu | 15% |
| Demo hoạt động, đúng cơ chế tích hợp | 35% |
| Kiểm thử, minh chứng, chạy lại được | 15% |
| Thuyết trình, vấn đáp, mức hiểu từng người | 15% |

## Đề thật sự chấm gì

Academic chỉ là ứng dụng *mẫu*; Finance chỉ cần là "cấu trúc XML mà Finance yêu cầu". Thứ được chấm là
**XML đóng vai trò hợp đồng dữ liệu giữa hai hệ thống**, qua ba câu hỏi:

1. **XSD tốt đến đâu** – diễn đạt được những loại ràng buộc nào, có chặt không.
2. **XSD dừng ở đâu** – quy tắc nào XSD không kiểm tra được, vì sao, xử lý bằng gì (đề nhắc hai lần).
3. **Kiểm tra hợp lệ khác chuyển đổi** – XSD trả lời "có chấp nhận không", XSLT trả lời "biến thành gì";
   XSLT không phán xét đúng sai.

Nhóm "vượt đề" bằng **chiều sâu của chính 7 khái niệm này**, chứng minh bằng thí nghiệm có số liệu,
không bằng cách thêm hạ tầng.

## Không làm sâu phần của chủ đề khác

| Nếu làm sâu… | …là đang làm chủ đề | Ở đây chỉ làm đến mức |
|---|---|---|
| Retry, dead-letter queue | 12 | Finance tắt thì ghi log, giữ lại XML (1 ca lỗi) |
| Hàng đợi, lưu thông điệp, xử lý lặp | 6, 7 | Finance phân biệt gửi lại cùng nội dung (200) và trùng mã khác nội dung (409) |
| Nhiều định dạng nguồn, Canonical Model, Content Enricher | 11 | Một định dạng nguồn, một định dạng đích |
| Thiết kế REST, mã trạng thái HTTP | 4 | Vài endpoint tối thiểu |
| WSDL/SOAP | 14 | Không dùng |

Không dùng: Docker/Portainer, phân quyền (RBAC/JWT), giao diện web riêng (trang HTML sinh bằng XSLT là đủ).
Nêu chúng trong phần "hướng phát triển" của báo cáo, kèm lý do chưa làm.
