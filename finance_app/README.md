# finance_app/ – Finance (C)

| Tệp | Việc | Ngày |
|---|---|---|
| `tariff.xml` | Biểu phí theo học kỳ và loại môn | 1–2 |
| `app.py` | `POST /invoice-requests` (201/200/400/409), `GET /invoices/{id}`, `GET /invoices/{id}/html` | 9–11 |

Finance không tin bên gửi: tự chạy finance.xsd, finance.sch và đối chiếu biểu phí trước khi lưu.
Bật kiểm tra chữ ký bằng biến môi trường `REQUIRE_SIGNATURE=1` (ngày 15–16).

## Chạy

```powershell
python -m finance_app.app          # cổng 5002; Swagger: http://127.0.0.1:5002/docs
```

- **CSDL:** không có lệnh tạo riêng. Khi khởi động, dịch vụ tự tạo `finance_app/finance.db` và bảng
  `invoices(request_id, c14n, xml)` (`CREATE TABLE IF NOT EXISTS`, không xóa dữ liệu cũ).
  Đổi vị trí tệp bằng `FINANCE_DB`, đổi cổng bằng `FINANCE_PORT`.
- **Swagger:** `POST /invoice-requests` có sẵn ô dán XML, ví dụ mặc định là `docs/xml-mau/finance-mau.xml`.
- **Nhật ký:** mỗi lần bị chặn, cửa sổ Finance in `Finance chặn ở tầng <PARSE|SIG|XSD|RULES|APP>: <lỗi>`;
  khi nhận, in `Finance 201/200/409 <mã hóa đơn>: <ý nghĩa>`.

## Xem và xóa dữ liệu

```powershell
sqlite3 finance_app\finance.db "SELECT request_id FROM invoices"   # các hóa đơn đã lưu
sqlite3 finance_app\finance.db "DELETE FROM invoices"              # xóa hết, Finance vẫn chạy được
```

Hoặc tắt Finance (Ctrl+C), `Remove-Item finance_app\finance.db`, rồi chạy lại để có CSDL rỗng.
Đừng xóa tệp khi Finance đang chạy: bảng chỉ được tạo lúc khởi động, nên các lần gửi sau sẽ lỗi 500.
