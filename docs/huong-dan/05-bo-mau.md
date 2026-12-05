# 05. Bộ mẫu kiểm thử

B viết `tests/make_samples.py` sinh các tệp dưới đây vào `samples/<thư mục>/`, kèm
`samples/expected.json` ghi tầng dừng và tổng tiền mong đợi. **Thư mục = tầng dự kiến chặn tài liệu.**
Mỗi mẫu không hợp lệ chỉ sai **đúng một** điều, để chứng minh đúng một loại ràng buộc.

Tổng tiền dưới đây được tính tay theo biểu phí ở `03`. Test phải so kết quả XSLT với các số này –
không được lấy số từ chính XSLT làm kỳ vọng.

## Hợp lệ – `samples/valid/` (8 tệp)

| Mẫu | Nội dung | Tổng TC | Tổng tiền |
|---|---|---|---|
| V1 | 1 môn lý thuyết 3 TC | 3 | 1.800.000 |
| V2 | Lý thuyết 3 TC + thực hành 1 TC có coreq | 4 | 2.550.000 |
| V3 | 4 môn × 6 TC (biên trên 24) | 24 | 14.400.000 |
| V4 | 10 môn (số môn tối đa): 8 lý thuyết × 2 TC + 2 thực hành × 1 TC | 18 | 11.100.000 |
| V5 | Học kỳ 2026-2: lý thuyết 3 TC + thực hành 1 TC | 4 | 2.640.000 |
| V6 | Tên tiếng Việt, ký tự `&` trong tên môn, email có dấu `+`; 2 môn × 3 TC | 6 | 3.600.000 |
| V7 | Phiên bản 2.1 có phone; như V2 | 4 | 2.550.000 |
| V8 | Phiên bản 3.0 (tách họ/tên); như V1 | 3 | 1.800.000 |

## Không hợp lệ

| Thư mục | Mẫu | Sai ở đâu | Tầng dừng |
|---|---|---|---|
| `not_wellformed/` | W1 | Thẻ không đóng | PARSE |
| `attack/` | A1 | DOCTYPE khai báo thực thể ngoài (XXE) | PARSE |
| `version_invalid/` | X1 | Không có namespace | VERSION |
| | N1 | `schemaVersion="9.0"` | VERSION |
| | N2 | Namespace `.../academic/v4` | VERSION |
| `xsd_invalid/` | X2 | 7 tín chỉ | XSD |
| | X3 | `kind="PRACTICE"` | XSD |
| | X4 | Trùng mã môn | XSD |
| | X5 | `coreq` trỏ tới môn không có trong phiếu | XSD |
| | X6 | Thiếu email | XSD |
| | X7 | 11 môn | XSD |
| | X8 | Họ tên chỉ có khoảng trắng | XSD |
| | X9 | `submittedAt="15/08/2026 09:30"` | XSD |
| | X10 | v3 thiếu givenName | XSD |
| | X11 | Phone `+84912345678` | XSD |
| | X12 | Khai báo namespace v3 nhưng cấu trúc v2 | XSD |
| | X13 | Tên môn gồm 101 ký tự | XSD |
| `rule_invalid/` | R1 | 5 môn × 5 TC = 25 | RULES (BR-01) |
| | R2 | Môn LAB không có coreq | RULES (BR-02) |
| | R3 | coreq trỏ tới một môn LAB | RULES (BR-03) |
| | R4 | Học kỳ 2026-1 nhưng nộp năm 2025 | RULES (BR-04) |
| | R5 | Ba môn LAB cùng trỏ tới một môn THEORY hợp lệ | RULES (BR-05) |

Tổng: 8 hợp lệ, 22 không hợp lệ (đề yêu cầu tối thiểu 5 và 3).

## Cách kiểm chứng

- `tests/test_samples.py`: với mỗi mẫu, chạy `academic_to_finance`; mẫu hợp lệ phải ra đúng tổng TC và
  tổng tiền; mẫu không hợp lệ phải bị `Rejected` với đúng `stage` (và đúng mã quy tắc với R1–R5).
- Thêm một test: đếm có ít nhất 5 mẫu hợp lệ và 3 không hợp lệ.
- `pipeline.integrate files ...` trên toàn bộ thư mục phải cho `run_report.csv` toàn `PASS`.
