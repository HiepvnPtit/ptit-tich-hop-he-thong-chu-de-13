# finance_app/ – Finance (C)

| Tệp | Việc | Ngày |
|---|---|---|
| `tariff.xml` | Biểu phí theo học kỳ và loại môn | 1–2 |
| `app.py` | `POST /invoice-requests` (201/200/400/409), `GET /invoices/{id}`, `GET /invoices/{id}/html` | 9–11 |

Finance không tin bên gửi: tự chạy finance.xsd, finance.sch và đối chiếu biểu phí trước khi lưu.
Bật kiểm tra chữ ký bằng biến môi trường `REQUIRE_SIGNATURE=1` (ngày 15–16).
