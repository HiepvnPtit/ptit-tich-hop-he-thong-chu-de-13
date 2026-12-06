# Minh chứng thực hiện của B · 05/12/2026

Ảnh gốc được chụp bằng Computer Use trên máy Windows. Hình 02–09 chụp trang cục bộ hiển thị đầu ra của các lệnh đã chạy. Bản Word đặt chú thích ngay dưới mỗi hình; ảnh 11 ghi lại lần kiểm tra sau khi xuất bản Word.

| Ảnh | Thao tác, kết quả và ý nghĩa |
|---|---|
| [01 · Checkout](01-checkout.png) | Đọc README tại develop@f202ccb; mã của ba thành viên chưa có trong checkout đầu. |
| [02 · Hợp đồng](02-hop-dong.png) | Nạp XSD và Schematron bằng lxml thành công, gồm cả schema 2.0 đóng băng dùng cho E7. |
| [03 · Bộ mẫu](03-bo-mau.png) | Chạy `python tests/make_samples.py`; 28 mẫu chia thành 5 nhóm kỳ vọng. |
| [04 · Lỗi](04-loi-svrl.png) | Lần chạy pytest đầu ghi 19 lỗi vì validator_xslt không được lưu mặc định. |
| [05 · Kiểm thử](05-pytest.png) | Sau khi chuyển sang đọc failed-assert trong lỗi xác thực, 42 test đạt; 30 ca tích hợp chờ A/C. |
| [06 · E3](06-e3.png) | R1–R4 đều qua XSD, sau đó bị chặn lần lượt bởi BR-01 đến BR-04. |
| [07 · E5](07-e5.png) | So X1–X9 trực tiếp; DTD chặn 3 mẫu, XSD chặn 9 mẫu. |
| [08 · E7](08-e7.png) | Đọc các phiếu 2.0, 2.1, 3.0 với ba schema. V7 chỉ qua schema 2.x mới; V8 chỉ qua v3. |
| [09 · E6](09-e6.png) | Cùng 20.000 phiếu; đỉnh bộ nhớ DOM 162,3 MiB, iterparse 23,7 MiB. |
| [10 · Slide](10-slide-e7.png) | Xem trước slide E7 trong bộ PowerPoint của B; bảng trình bày kết quả tương thích. |
| [11 · Báo cáo](11-bao-cao.png) | Kiểm tra bố cục 9 trang sau khi Microsoft Word xuất bản xem thử ở mốc 28 mẫu. |
| [12 · Biên của hai ràng buộc](12-r5-x13.png) | Đọc kết quả validator: 100 ký tự đạt, 101 bị loại; V4 có 2 LAB đạt, R5 có 3 LAB chỉ vi phạm BR-05. |
| [13 · Kiểm thử 30 mẫu](13-kiem-thu-30-mau.png) | Chạy riêng 30 mẫu hợp đồng và toàn bộ pytest: 50 đạt, 32 ca tích hợp chờ A/C. |

## Nghiệm thu ngày 06/12/2026

30 ca tích hợp pipeline và 2 ca đối chiếu hóa đơn C14N đã chạy riêng và **đạt 32/32**. Toàn bộ pytest đạt **152 ca, 0 skipped**. Các tệp dưới đây lưu đầu ra pytest trực tiếp của từng lệnh.

- [Báo cáo chạy 30 mẫu](../../../output/run_report.csv) ghi 30/30 dòng có `match=yes`. 8 phiếu hợp lệ qua toàn bộ pipeline. 22 phiếu lỗi bị chặn đúng tầng.
- [Kết quả thí nghiệm](../../../output/experiments.md) chứa các bảng E3, E5 và E7b–c, cùng kết quả A/C.
- [Nhật ký cài đặt](../../setup-log.md) ghi môi trường và các lệnh tái lập.
- CI hoàn tất với trạng thái **Success** trên nhánh `codex/b-minh-chung-32-ca` tại commit `79be142`. [Ảnh Chrome toàn màn hình](04-github-actions-ci.png) · [Lượt GitHub Actions #27](https://github.com/HiepvnPtit/ptit-tich-hop-he-thong-chu-de-13/actions/runs/47671273927).

### Ảnh tổng hợp

35 ảnh PNG dưới đây được dựng bằng Pillow từ đầu ra lệnh thực tế, với font Consolas.

- [Toàn bộ pytest](01-pytest-all-passed.png)
- [Pipeline và CSV của 30 mẫu](02-run-report-30-samples.png)
- [Kết quả thí nghiệm](03-experiments-result.png)

### 32 lượt chạy riêng

| STT | Node ID | Ảnh PNG | Nhật ký |
| --- | --- | --- | --- |
| 01 | `tests/test_evolution.py::test_same_invoice_after_evolution[2.0]` | [PNG](32-ca-tich-hop/tc-01-c14n-2.0.png) | [PASSED](32-ca-tich-hop/tc-01-c14n-2.0.txt) |
| 02 | `tests/test_evolution.py::test_same_invoice_after_evolution[3.0]` | [PNG](32-ca-tich-hop/tc-02-c14n-3.0.png) | [PASSED](32-ca-tich-hop/tc-02-c14n-3.0.txt) |
| 03 | `tests/test_samples.py::test_sample_pipeline[V1]` | [PNG](32-ca-tich-hop/tc-03-pipeline-V1.png) | [PASSED](32-ca-tich-hop/tc-03-pipeline-V1.txt) |
| 04 | `tests/test_samples.py::test_sample_pipeline[V2]` | [PNG](32-ca-tich-hop/tc-04-pipeline-V2.png) | [PASSED](32-ca-tich-hop/tc-04-pipeline-V2.txt) |
| 05 | `tests/test_samples.py::test_sample_pipeline[V3]` | [PNG](32-ca-tich-hop/tc-05-pipeline-V3.png) | [PASSED](32-ca-tich-hop/tc-05-pipeline-V3.txt) |
| 06 | `tests/test_samples.py::test_sample_pipeline[V4]` | [PNG](32-ca-tich-hop/tc-06-pipeline-V4.png) | [PASSED](32-ca-tich-hop/tc-06-pipeline-V4.txt) |
| 07 | `tests/test_samples.py::test_sample_pipeline[V5]` | [PNG](32-ca-tich-hop/tc-07-pipeline-V5.png) | [PASSED](32-ca-tich-hop/tc-07-pipeline-V5.txt) |
| 08 | `tests/test_samples.py::test_sample_pipeline[V6]` | [PNG](32-ca-tich-hop/tc-08-pipeline-V6.png) | [PASSED](32-ca-tich-hop/tc-08-pipeline-V6.txt) |
| 09 | `tests/test_samples.py::test_sample_pipeline[V7]` | [PNG](32-ca-tich-hop/tc-09-pipeline-V7.png) | [PASSED](32-ca-tich-hop/tc-09-pipeline-V7.txt) |
| 10 | `tests/test_samples.py::test_sample_pipeline[V8]` | [PNG](32-ca-tich-hop/tc-10-pipeline-V8.png) | [PASSED](32-ca-tich-hop/tc-10-pipeline-V8.txt) |
| 11 | `tests/test_samples.py::test_sample_pipeline[W1]` | [PNG](32-ca-tich-hop/tc-11-pipeline-W1.png) | [PASSED](32-ca-tich-hop/tc-11-pipeline-W1.txt) |
| 12 | `tests/test_samples.py::test_sample_pipeline[A1]` | [PNG](32-ca-tich-hop/tc-12-pipeline-A1.png) | [PASSED](32-ca-tich-hop/tc-12-pipeline-A1.txt) |
| 13 | `tests/test_samples.py::test_sample_pipeline[X1]` | [PNG](32-ca-tich-hop/tc-13-pipeline-X1.png) | [PASSED](32-ca-tich-hop/tc-13-pipeline-X1.txt) |
| 14 | `tests/test_samples.py::test_sample_pipeline[N1]` | [PNG](32-ca-tich-hop/tc-14-pipeline-N1.png) | [PASSED](32-ca-tich-hop/tc-14-pipeline-N1.txt) |
| 15 | `tests/test_samples.py::test_sample_pipeline[N2]` | [PNG](32-ca-tich-hop/tc-15-pipeline-N2.png) | [PASSED](32-ca-tich-hop/tc-15-pipeline-N2.txt) |
| 16 | `tests/test_samples.py::test_sample_pipeline[X2]` | [PNG](32-ca-tich-hop/tc-16-pipeline-X2.png) | [PASSED](32-ca-tich-hop/tc-16-pipeline-X2.txt) |
| 17 | `tests/test_samples.py::test_sample_pipeline[X3]` | [PNG](32-ca-tich-hop/tc-17-pipeline-X3.png) | [PASSED](32-ca-tich-hop/tc-17-pipeline-X3.txt) |
| 18 | `tests/test_samples.py::test_sample_pipeline[X4]` | [PNG](32-ca-tich-hop/tc-18-pipeline-X4.png) | [PASSED](32-ca-tich-hop/tc-18-pipeline-X4.txt) |
| 19 | `tests/test_samples.py::test_sample_pipeline[X5]` | [PNG](32-ca-tich-hop/tc-19-pipeline-X5.png) | [PASSED](32-ca-tich-hop/tc-19-pipeline-X5.txt) |
| 20 | `tests/test_samples.py::test_sample_pipeline[X6]` | [PNG](32-ca-tich-hop/tc-20-pipeline-X6.png) | [PASSED](32-ca-tich-hop/tc-20-pipeline-X6.txt) |
| 21 | `tests/test_samples.py::test_sample_pipeline[X7]` | [PNG](32-ca-tich-hop/tc-21-pipeline-X7.png) | [PASSED](32-ca-tich-hop/tc-21-pipeline-X7.txt) |
| 22 | `tests/test_samples.py::test_sample_pipeline[X8]` | [PNG](32-ca-tich-hop/tc-22-pipeline-X8.png) | [PASSED](32-ca-tich-hop/tc-22-pipeline-X8.txt) |
| 23 | `tests/test_samples.py::test_sample_pipeline[X9]` | [PNG](32-ca-tich-hop/tc-23-pipeline-X9.png) | [PASSED](32-ca-tich-hop/tc-23-pipeline-X9.txt) |
| 24 | `tests/test_samples.py::test_sample_pipeline[X10]` | [PNG](32-ca-tich-hop/tc-24-pipeline-X10.png) | [PASSED](32-ca-tich-hop/tc-24-pipeline-X10.txt) |
| 25 | `tests/test_samples.py::test_sample_pipeline[X11]` | [PNG](32-ca-tich-hop/tc-25-pipeline-X11.png) | [PASSED](32-ca-tich-hop/tc-25-pipeline-X11.txt) |
| 26 | `tests/test_samples.py::test_sample_pipeline[X12]` | [PNG](32-ca-tich-hop/tc-26-pipeline-X12.png) | [PASSED](32-ca-tich-hop/tc-26-pipeline-X12.txt) |
| 27 | `tests/test_samples.py::test_sample_pipeline[X13]` | [PNG](32-ca-tich-hop/tc-27-pipeline-X13.png) | [PASSED](32-ca-tich-hop/tc-27-pipeline-X13.txt) |
| 28 | `tests/test_samples.py::test_sample_pipeline[R1]` | [PNG](32-ca-tich-hop/tc-28-pipeline-R1.png) | [PASSED](32-ca-tich-hop/tc-28-pipeline-R1.txt) |
| 29 | `tests/test_samples.py::test_sample_pipeline[R2]` | [PNG](32-ca-tich-hop/tc-29-pipeline-R2.png) | [PASSED](32-ca-tich-hop/tc-29-pipeline-R2.txt) |
| 30 | `tests/test_samples.py::test_sample_pipeline[R3]` | [PNG](32-ca-tich-hop/tc-30-pipeline-R3.png) | [PASSED](32-ca-tich-hop/tc-30-pipeline-R3.txt) |
| 31 | `tests/test_samples.py::test_sample_pipeline[R4]` | [PNG](32-ca-tich-hop/tc-31-pipeline-R4.png) | [PASSED](32-ca-tich-hop/tc-31-pipeline-R4.txt) |
| 32 | `tests/test_samples.py::test_sample_pipeline[R5]` | [PNG](32-ca-tich-hop/tc-32-pipeline-R5.png) | [PASSED](32-ca-tich-hop/tc-32-pipeline-R5.txt) |
