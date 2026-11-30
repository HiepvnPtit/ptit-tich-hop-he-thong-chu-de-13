# tests/ – kiểm thử (B chính)

| Tệp | Nội dung | Người |
|---|---|---|
| `make_samples.py` | Sinh `samples/` và `samples/expected.json` theo `docs/huong-dan/05-bo-mau.md` | B |
| `test_samples.py` | Mỗi mẫu dừng đúng tầng; mẫu hợp lệ đúng tổng tiền tính tay | B |
| `test_services.py` | Hai API qua `fastapi.testclient` (201/200/400/409, chữ ký) | C |
| `test_evolution.py` | E7: đổi CSDL, 2.1 tương thích ngược, 3.0 qua chuẩn hóa | B |

Chạy: `python -m pytest -q`. CI chạy lại toàn bộ ở mỗi lần push.
