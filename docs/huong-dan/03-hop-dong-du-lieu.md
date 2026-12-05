# 03. Hợp đồng dữ liệu

Đây là đặc tả, không phải mã. Ngày 1–2 cả nhóm **viết tay** một XML Academic và một XML Finance cho
cùng một phiếu (gợi ý: 1 môn lý thuyết 3 TC + 1 môn thực hành 1 TC có coreq), đối chiếu với tài liệu
này, rồi đóng băng (mốc M0).

## Namespace

| Namespace | Prefix gợi ý | Dùng cho |
|---|---|---|
| `http://university.example/common` | `cm` | Kiểu dùng chung (chỉ kiểu, không có phần tử) |
| `http://university.example/academic` | `ac` | Phiếu đăng ký phiên bản 2.0 và 2.1 |
| `http://university.example/academic/v3` | `ac3` | Phiếu đăng ký phiên bản 3.0 |
| `http://university.example/finance` | (mặc định) | Yêu cầu lập phiếu thu |

## Kiểu dùng chung – `contracts/common.xsd`

| Kiểu | Ràng buộc |
|---|---|
| StudentId | `SV` + 8 chữ số |
| CourseCode | 2–4 chữ in hoa + 3 chữ số (IS301) |
| Semester | `20YY-1`, `-2` hoặc `-3` |
| Email | dạng email thông thường, tối đa 120 ký tự |
| NonEmptyText | chuỗi **không rỗng kể cả sau khi bỏ khoảng trắng**, tối đa 150 ký tự (gợi ý: `xs:token` + `minLength`) |
| CourseName | NonEmptyText nhưng tối đa **100** ký tự (tên môn; Finance chép sang `description`) |
| Credits | số nguyên 1–6 |
| MoneyVND | số nguyên không âm, tối đa 999.999.999 |
| CourseKind | `THEORY` hoặc `LAB` |
| Phone | `0` + 9 chữ số (thêm từ phiên bản 2.1) |

## Academic – phiên bản 2.0 và 2.1 – `contracts/academic.xsd`

Phần tử gốc `registration` với các thuộc tính bắt buộc:

| Thuộc tính | Kiểu |
|---|---|
| `schemaVersion` | `2.0` hoặc `2.1` |
| `registrationId` | `REG-YYYY-NNNN` |
| `semester` | Semester |
| `submittedAt` | `xs:dateTime` |

Nội dung theo đúng thứ tự:

- `student`: `studentId` (StudentId), `fullName` (NonEmptyText), `email` (Email), `phone` (Phone, **không bắt buộc**, có từ 2.1).
- `courses`: 1–10 phần tử `course`. Mỗi `course` có thuộc tính `kind` (bắt buộc) và `coreq`
  (CourseCode, không bắt buộc – môn lý thuyết đi kèm môn thực hành), nội dung `courseCode`, `courseName`, `credits`. `courseName` dùng kiểu CourseName, dài 1–100 ký tự sau chuẩn hóa khoảng trắng (xs:token). Một phiếu có tối đa hai môn LAB (BR-05).
- Khóa: `courseCode` không trùng trong một phiếu. `coreq` phải trỏ tới một `courseCode` có trong cùng phiếu.

## Academic – phiên bản 3.0 – `contracts/academic-v3.xsd`

Thay đổi phá tương thích: `fullName` tách thành `familyName` (họ và tên đệm) + `givenName` (tên), cả hai
bắt buộc. Namespace mới (`.../academic/v3`), `schemaVersion` cố định `3.0`. Mọi thứ khác như 2.1.

## Finance – `contracts/finance.xsd`

Phần tử gốc `invoiceRequest`, thuộc tính: `schemaVersion` = `1.0`, `requestId` = `INV-` + mã phiếu,
`currency` = `VND`.

Nội dung theo thứ tự:

- `payer`: `payerId`, `payerName`, `contactEmail`.
- `billingPeriod` (Semester), `issueDate` (`xs:date`).
- `lineItems`: 1–10 `line`. Mỗi `line` có thuộc tính `lineNo`, `itemCode`, `kind`, `credits`,
  `unitPrice`, `amount` và phần tử con `description`. `lineNo` không trùng.
- `summary`: 1–2 `subtotal` (thuộc tính `kind`, `credits`, `amount`; `kind` không trùng), `totalCredits`, `totalAmount`.
- Cuối cùng, không bắt buộc: một phần tử chữ ký thuộc namespace `http://www.w3.org/2000/09/xmldsig#` (cho phần ký số).

## Bảng ánh xạ Academic → Finance

| Academic | Finance | Cách biến đổi |
|---|---|---|
| `@registrationId` | `@requestId` | Thêm tiền tố `INV-` |
| `student/studentId, fullName, email` | `payer/payerId, payerName, contactEmail` | Đổi tên thẻ |
| `@semester` | `billingPeriod` | Thuộc tính → phần tử |
| `@submittedAt` | `issueDate` | Lấy phần ngày trước chữ `T` |
| `course/courseCode, credits, @kind` | `line/@itemCode, @credits, @kind` | Phần tử → thuộc tính |
| `course/courseName` | `line/description` | Sao chép |
| (thứ tự môn) | `line/@lineNo` | Đánh số từ 1 |
| `@kind` + biểu phí | `line/@unitPrice` | Theo loại môn |
| (tính) | `line/@amount` | credits × unitPrice |
| (tính) | `summary/subtotal[@kind]` | Tổng theo từng loại môn có mặt |
| (tính) | `totalCredits`, `totalAmount` | Tổng tất cả |
| `phone`, `@coreq` | (bỏ) | Finance không cần |

## Biểu phí – `finance_app/tariff.xml` (Finance sở hữu)

| Học kỳ | THEORY (đ/TC) | LAB (đ/TC) |
|---|---|---|
| 2026-1 | 600.000 | 750.000 |
| 2026-2 | 620.000 | 780.000 |

Pipeline đọc biểu phí để truyền tham số cho XSLT; Finance **đối chiếu lại** đơn giá của mọi hóa đơn nhận vào.

## Quy ước element hay attribute

Attribute cho định danh, phân loại, siêu dữ liệu không có cấu trúc con; element cho dữ liệu nghiệp vụ
có thể mở rộng hoặc là văn bản dài. Phía Finance chọn ngược lại cho dòng thu để minh họa XSLT đổi
được cả hai chiều. Mỗi người phải giải thích được quy ước này.
