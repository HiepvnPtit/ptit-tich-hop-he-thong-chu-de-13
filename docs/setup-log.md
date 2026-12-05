# Nhật ký cài đặt (mốc M1)

Mỗi người chạy toàn bộ README trên máy mình và điền một mục.

## A

- Máy / hệ điều hành / Python:
- `pytest -q` (từ khi có test): … passed
- E6 (DOM / iterparse): … s, … MB / … s, … MB
- Lỗi gặp và cách sửa:

## B

- 05/12/2026 · Windows x64, Python 3.13.2, lxml 6.2.1. Checkout sẵn có từ `develop@f202ccb`. Đối chiếu remote thấy develop và main. README tại commit này là đặc tả.
- Trong PowerShell ở gốc repo: `python -m venv .venv`, đặt `$env:PYTHONUTF8="1"`, chạy `.\.venv\Scripts\python -m pip install -r requirements.txt`. Mặc định cp1252 làm pip lỗi khi đọc chú thích tiếng Việt.
- Sau khi kích hoạt venv: `python tests/make_samples.py` sinh 28 XML. `python -m pytest -q -rs` cho **42 passed, 30 skipped**. Trong đó 28 ca chuyển đổi và 2 ca so hóa đơn chờ hàm của A/C. Chưa có số liệu CI cho phần mã này.
- Bổ sung ngày 7–9 có AI hỗ trợ: bộ mẫu tăng lên 30. `python -m pytest -q tests/test_samples.py -k sample_contract` đạt 30/30; toàn bộ pytest đạt 50, bỏ qua 32 (30 ca pipeline và 2 ca so hóa đơn). R5 dừng đúng BR-05, X13 dừng ở XSD.
- Lỗi phát hiện trong vòng đầu: Schematron mặc định không lưu validator_xslt; gọi trực tiếp gây TypeError. Chuyển sang assertValid và đọc failed-assert trong error_log. 19 ca lỗi trước đó đã qua.
- `python -m experiments.run_experiments` sinh bảng E3, E5, E7b/c ở `output/experiments.md`. `python -m experiments.e6_local` đo 20.000 phiếu, 13.560.015 byte: DOM 0,285 s / 162,3 MiB; iterparse 0,506 s / 23,7 MiB. Một lượt mỗi cách, tiến trình riêng, bộ nhớ đỉnh toàn tiến trình.
- Chạy hai API, CLI files/api, so hóa đơn C14N và E7a cần mã của A/C. Bằng chứng và ảnh có chú thích nằm trong `docs/bao-cao/B-hop-dong-kiem-thu.docx`.

## C

- Máy / hệ điều hành / Python:
- `pytest -q` (từ khi có test): … passed
- E6 (DOM / iterparse): … s, … MB / … s, … MB
- Chạy hai dịch vụ + chế độ api: được / lỗi
- Lỗi gặp và cách sửa:
