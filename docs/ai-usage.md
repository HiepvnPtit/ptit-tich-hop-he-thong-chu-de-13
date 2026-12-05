# Khai báo sử dụng công cụ AI

Đối chiếu với quy định của học phần trước khi dùng. Ghi mọi lần dùng có ảnh hưởng tới sản phẩm.

| Ngày | Người | Phần | Công cụ | Dùng để làm gì | Đã kiểm tra lại thế nào |
|---|---|---|---|---|---|
| | Cả nhóm | Kế hoạch, đặc tả, phân công trong `docs/huong-dan/` | Claude | Soạn kế hoạch và đặc tả ban đầu | Cả nhóm đọc, chốt ở mốc M0 |
| 2026-11-30 | A | `requirements.txt`, `.github/workflows/ci.yml` | Claude | Soạn danh sách thư viện và workflow CI ngày 1 (xử lý pytest trả mã 5 khi chưa có test) | Đọc từng dòng; xem CI chạy xanh trên tab Actions sau khi push |
| 2026-12-05 | DungLe0102 | XSD, Schematron, bộ mẫu và test nền, E3/E5/E6/E7b-c, ghi chú, báo cáo và slide | Codex, Computer Use | Triển khai từ đặc tả trên nhánh dự án, chụp các mốc và soạn tài liệu. Lượt đầu chỉ bao gồm 28 mẫu nền. | Công cụ chạy pytest và các thí nghiệm cục bộ. Ảnh, lệnh và kết quả trong báo cáo; DungLe0102 cần tự đọc lại, trình bày và nhờ A/C duyệt. |
| 2026-12-05 | A | `parse_safe`, `detect_version`, `normalize`, `validate_academic` trong `pipeline/xmlkit.py`; `pipeline/integrate.py`; `academic_app/`; E7a và kịch bản Finance tắt; `tests/test_integration_a.py`; CI chạy đường ống và thí nghiệm | Claude | Theo yêu cầu của A, AI viết mã các phần trên từ đặc tả `02`, `03`, `06`, `07`. | Chạy pytest cục bộ: 108 đạt, 33 bỏ qua (chờ phần C); 22/22 mẫu không hợp lệ dừng đúng tầng trong `run_report.csv`. A cần tự đọc lại, viết `docs/notes/A-tich-hop.md` bằng lời của mình và nhờ DungLe0102 duyệt PR. |
| 2026-12-05 | DungLe0102 | Phần ngày 7–9 được giao tự làm | Codex, Computer Use | Theo yêu cầu của người dùng, AI đã viết BR-05, giới hạn courseName, mẫu R5/X13, kiểm thử biên, lời giải thích và cập nhật tài liệu. | 30/30 mẫu qua kiểm tra hợp đồng; toàn bộ pytest có 50 đạt và 32 bỏ qua do thiếu pipeline A/C. Ảnh 12–13 lưu đầu ra thực tế. |
