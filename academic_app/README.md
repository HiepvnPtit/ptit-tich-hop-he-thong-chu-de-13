# academic_app/ – Academic (A)

| Tệp | Việc | Ngày |
|---|---|---|
| `create_db.py` | Tạo SQLite giả lập: 4 sinh viên, 5 học phần (có cột coreq), 4 phiếu | 9–11 (cấu trúc cũ), 12–14 (cấu trúc mới) |
| `repository.py` | SQL → dữ liệu trung gian; nơi duy nhất biết cấu trúc bảng | 12–14 |
| `render.py` | Dữ liệu → XML theo phiên bản 2.0 / 2.1 / 3.0 | 12–14 |
| `app.py` | `GET /registrations`, `GET /registrations/{id}/xml?version=` (200 XML / 404 / 500), tự validate trước khi trả; Swagger: http://127.0.0.1:5001/docs | 9–11 |

Dữ liệu gợi ý (để khớp tổng tiền khi chạy chế độ api): phiếu 0001 = IS301 (3 TC) + IS302 (LAB 1 TC, coreq IS301);
0002 = IS303 + IS304 (3 TC mỗi môn); 0003 = IS301; 0004 = học kỳ 2026-2, IS303 + IS305 (LAB 1 TC, coreq IS303).
Đặc tả API: `docs/huong-dan/02-kien-truc.md`.
