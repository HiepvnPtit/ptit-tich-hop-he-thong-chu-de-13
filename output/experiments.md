## E3

| Mẫu | XSD | Schematron |
| --- | --- | --- |
| R1 | Đạt | [BR-01] Tổng tín chỉ của phiếu vượt 24. |
| R2 | Đạt | [BR-02] LAB cần coreq, THEORY phải bỏ coreq. |
| R3 | Đạt | [BR-03] Môn đi kèm phải thuộc loại THEORY. |
| R4 | Đạt | [BR-04] Năm nộp khác năm học kỳ. |
| R5 | Đạt | [BR-05] Mỗi phiếu được đăng ký tối đa 2 môn LAB. |

## E5

| Mẫu | DTD | XSD v2 trực tiếp |
| --- | --- | --- |
| X1 | Đạt | Chặn |
| X2 | Đạt | Chặn |
| X3 | Chặn | Chặn |
| X4 | Đạt | Chặn |
| X5 | Đạt | Chặn |
| X6 | Chặn | Chặn |
| X7 | Chặn | Chặn |
| X8 | Đạt | Chặn |
| X9 | Đạt | Chặn |

## E7b–c

| Mẫu | Bản | XSD cũ 2.0 | XSD 2.x | XSD 3.0 |
| --- | --- | --- | --- | --- |
| V2 | 2.0 | Đạt | Đạt | Chặn |
| V7 | 2.1 | Chặn | Đạt | Chặn |
| V8 | 3.0 | Chặn | Chặn | Đạt |
| X10 | 3.0 | Chặn | Chặn | Chặn |
| X12 | 3.0 | Chặn | Chặn | Chặn |
| X13 | 2.0 | Đạt | Chặn | Chặn |

## E7a

| Phiếu | XML 2.0 từ CSDL cũ và mới (C14N) |
| --- | --- |
| REG-2026-0001 | Giống |
| REG-2026-0002 | Giống |
| REG-2026-0003 | Giống |
| REG-2026-0004 | Giống |

Tệp phải sửa khi đổi cấu trúc CSDL: `academic_app/create_db.py`, `academic_app/repository.py`. Không đổi: `render.py`, XSD, Schematron, XSLT, Finance.

## Finance tắt

8 tài liệu chạy hết, 8 dòng SEND_FAILED, 8 tệp XML Finance vẫn được giữ.

## E1

| Mẫu | Tổng tiền | Finance XSD | Finance nhận |
| --- | --- | --- | --- |
| X4 | 3600000 | Qua | Nhận |
| R1 | 15000000 | Qua | Nhận |
| X2 | 4200000 | Không | Chặn XSD |

## E2

| Lỗi cài vào XSLT | XSLT báo lỗi | Pipeline (OUT_XSD/OUT_RULES) | Finance nhận bản XSLT sinh ra |
| --- | --- | --- | --- |
| Gõ sai tên thẻ totalAmount | Không | Chặn OUT_XSD | Chặn XSD |
| Quên namespace mặc định Finance | Không | Chặn OUT_XSD | Chặn XSD |
| Nhầm đơn giá LAB chỉ ở dòng chi tiết | Không | Chặn OUT_RULES | Chặn RULES (FR-03) |
| Nhầm đơn giá LAB ở mọi chỗ | Không | Không chặn | Chặn APP |

## E4

| Bản gửi | Sửa trên đường truyền | Finance không yêu cầu chữ ký | Finance yêu cầu chữ ký |
| --- | --- | --- | --- |
| Chưa ký | Không sửa (đối chứng) | Nhận | Chặn SIG |
| Chưa ký | (a) Chỉ sửa totalAmount | Chặn RULES (FR-04) | Chặn SIG |
| Chưa ký | (b) Sửa nhất quán 3 TC → 1 TC | Nhận | Chặn SIG |
| Đã ký | Không sửa (đối chứng) | Nhận | Nhận |
| Đã ký | (a) Chỉ sửa totalAmount | Chặn RULES (FR-04) | Chặn SIG |
| Đã ký | (b) Sửa nhất quán 3 TC → 1 TC | Nhận | Chặn SIG |
