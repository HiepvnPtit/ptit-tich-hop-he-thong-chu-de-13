# 02. Kiến trúc, luồng dữ liệu và giao diện giữa các phần

## Luồng dữ liệu

```
Academic (FastAPI, cổng 5001, SQLite)
  repository: SQL → dữ liệu trung gian      render: dữ liệu → XML theo phiên bản 2.0 / 2.1 / 3.0
  │ GET /registrations/{id}/xml?version=…   (Academic tự validate XML của mình trước khi trả)
  ▼
pipeline (Python)
  PARSE      parser an toàn (chặn DOCTYPE/DTD)
  VERSION    nhận diện (namespace, schemaVersion); phiên bản lạ → từ chối
  XSD        XSD của đúng phiên bản đó
  NORMALIZE  nếu là 3.0: XSLT chuẩn hóa về 2.1, rồi kiểm tra lại bằng academic.xsd
  RULES      academic.sch (Schematron)
  XSLT       academic_to_finance.xsl  (đơn giá đọc từ finance_app/tariff.xml, truyền làm tham số)
  OUT_XSD    finance.xsd   ─┐ bắt lỗi của chính XSLT
  OUT_RULES  finance.sch   ─┘
  [SIGN]     ký số XML (mở rộng)
  │ POST /invoice-requests   (Content-Type: application/xml)
  ▼
Finance (FastAPI, cổng 5002, SQLite)
  PARSE → [SIG] → XSD (finance.xsd) → RULES (finance.sch) → APP (đối chiếu biểu phí, trùng mã) → lưu
  GET /invoices/{id}  → XML        GET /invoices/{id}/html → HTML sinh bằng XSLT thứ hai
```

Bất kỳ tầng nào từ chối: ghi log tên tầng + lỗi, dừng xử lý tài liệu đó.

## Mỗi tầng trả lời một câu hỏi

| Tầng | Câu hỏi | Mẫu minh chứng (xem 05) |
|---|---|---|
| PARSE | Có đúng cú pháp XML và an toàn không? | W1, A1 |
| VERSION | Theo hợp đồng phiên bản nào, có được hỗ trợ không? | X1, N1, N2 |
| XSD | Có đúng hình dạng: cấu trúc, kiểu, khoảng giá trị, khóa? | X2–X13 |
| NORMALIZE | Bộ chuyển phiên bản có sinh ra tài liệu v2 hợp lệ không? | (kiểm tra nội bộ) |
| RULES | Có đúng quy tắc liên quan nhiều phần tử trong cùng tài liệu? | R1–R5 |
| APP | Có khớp dữ liệu nằm ngoài tài liệu (biểu phí, CSDL)? | E2, gửi trùng |
| SIG | Có bị sửa trên đường đi, có đúng do Academic gửi? | E4 |
| OUT_XSD / OUT_RULES | XSLT có sinh ra tài liệu Finance đúng hợp đồng không? | E2 |

## Giao diện giữa các phần (bắt buộc theo đúng tên)

Ba người viết song song, nên các tên dưới đây là **thỏa thuận**, không tự đổi.

### Lỗi dùng chung – `pipeline/xmlkit.py`

- Một ngoại lệ `Rejected` có hai thuộc tính: `stage` (chuỗi, một trong
  `PARSE, VERSION, XSD, NORMALIZE, RULES, APP, SIG, OUT_XSD, OUT_RULES`) và `errors` (danh sách chuỗi).
- Lỗi XSD ghi dạng `"dòng <n>: <thông báo>"`. Lỗi Schematron ghi dạng `"[<mã quy tắc>] <thông báo>"`,
  ví dụ `"[BR-01] ..."`, để test kiểm tra được đúng quy tắc nào chặn.

### Các hàm trong `pipeline/xmlkit.py`

| Hàm | Vào | Ra / lỗi | Người viết |
|---|---|---|---|
| `parse_safe(data)` | bytes | cây XML; `Rejected("PARSE")` nếu không well-formed hoặc có DOCTYPE | A |
| `normalize(tree)` | cây vừa parse | cây Academic v2 hợp lệ; `Rejected("VERSION" / "XSD" / "NORMALIZE")` | A (dùng XSD của B, XSLT của C) |
| `check_xsd(tree, schema)` | cây, XSD đã nạp | không gì; `Rejected("XSD")` | B |
| `check_rules(tree, sch)` | cây, Schematron đã nạp | không gì; `Rejected("RULES")` | B |
| `load_rates(semester)` | chuỗi học kỳ | `{"THEORY": số, "LAB": số}`; `Rejected("APP")` nếu chưa có biểu phí | C |
| `academic_to_finance(data)` | bytes Academic | cây Finance đã qua OUT_XSD, OUT_RULES; `Rejected(...)` | C (ghép các hàm trên) |
| `finance_accept(data)` | bytes Finance | cây đã qua XSD, RULES, APP; `Rejected(...)` | C |

### API

| Dịch vụ | Endpoint | Kết quả |
|---|---|---|
| Academic | `GET /registrations/{id}/xml?version=2.0\|2.1\|3.0` (mặc định 2.1) | 200 XML; 404 không có phiếu; 422 version sai; 500 nếu XML tự sinh sai hợp đồng |
| Finance | `POST /invoice-requests` (body XML) | 201 tạo mới; 200 đã nhận (cùng nội dung); 400 JSON `{"stage", "errors"}`; 409 trùng requestId khác nội dung |
| Finance | `GET /invoices/{id}`, `GET /invoices/{id}/html` | XML đã lưu; trang HTML |

"Cùng nội dung" so bằng giá trị băm của dạng chuẩn hóa C14N, không so chuỗi thô.

### Đường ống – `pipeline/integrate.py`

- `python -m pipeline.integrate files <thư mục>...` – chạy mọi tệp XML trong các thư mục.
- `python -m pipeline.integrate api <mã phiếu>... [--version 3.0]` – lấy XML từ Academic.
- Tùy chọn: `--no-send` (không gọi Finance), `--sign` (ký trước khi gửi).
- Ghi `output/finance/<tên>.xml` cho mỗi tài liệu biến đổi thành công, và `output/run_report.csv`
  với các cột `case, expected_stage, actual_stage, match, detail` (đối chiếu `samples/expected.json`).
- Finance không phản hồi: ghi `SEND_FAILED`, không dừng cả chương trình, giữ lại XML.

## Ai sở hữu tệp nào (về mặt thiết kế)

- **Academic** sở hữu `academic*.xsd`, `academic.sch`: thế nào là một phiếu đăng ký đúng.
- **Finance** sở hữu `finance.xsd`, `finance.sch`, `tariff.xml`: thế nào là một yêu cầu thu tiền chấp
  nhận được và giá bao nhiêu. Finance **không tin bên gửi**: tự kiểm tra lại mọi thứ.
- **Lớp tích hợp** sở hữu các XSLT: phép ánh xạ giữa hai hợp đồng.
- `common.xsd`: thỏa thuận chung, được cả hai bên `xs:import`.
