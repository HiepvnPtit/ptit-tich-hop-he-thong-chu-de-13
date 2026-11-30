# contracts/ – XSD (B)

| Tệp | Nội dung | Ngày |
|---|---|---|
| `common.xsd` | Kiểu dùng chung, namespace `.../common` | 1–2 |
| `academic.xsd` | Phiếu đăng ký 2.0 (ngày 3–5), thêm 2.1 + phone (ngày 12–14); `xs:import` common.xsd | 3–5, 12–14 |
| `finance.xsd` | Yêu cầu lập phiếu thu; chừa chỗ cho chữ ký XML-DSig | 3–5 |
| `academic-v3.xsd` | Phiếu đăng ký 3.0, namespace `.../academic/v3` | 12–14 |

Đặc tả: `docs/huong-dan/03-hop-dong-du-lieu.md`, `04-rang-buoc-3-tang.md`.
Tự kiểm tra nhanh không cần Python: `xmllint --noout --schema contracts/academic.xsd <tệp>.xml`.
