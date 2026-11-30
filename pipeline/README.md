# pipeline/ – lõi và đường ống

| Tệp | Nội dung | Người |
|---|---|---|
| `xmlkit.py` | `Rejected`, `parse_safe`, `normalize` (A); `check_xsd`, `check_rules` (B); `load_rates`, `academic_to_finance`, `finance_accept` (C) | A, B, C |
| `integrate.py` | Đường ống: chế độ `files` / `api`, `--version`, `--sign`, `--no-send`, `run_report.csv` | A |
| `signing.py` | Sinh khóa demo, ký, xác minh (mở rộng) | C |

`xmlkit.py` do ba người cùng viết: mỗi người một nhóm hàm, tên và hành vi theo đúng bảng trong
`docs/huong-dan/02-kien-truc.md`. A tạo tệp trước (ngày 3) với `Rejected` để hai người kia thêm hàm vào.
