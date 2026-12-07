# docs/bao-cao/

Bản báo cáo cuối (`.docx` / `.pdf`). Dàn ý và người viết: `docs/huong-dan/08-bao-cao-demo-van-dap.md`.

## Nghiệm thu tích hợp của B · 06/12/2026

**30 ca pipeline và 2 ca đối chiếu hóa đơn C14N đã chạy riêng và đạt 32/32.** Toàn bộ pytest đạt 152 ca, 0 skipped. Hai ca C14N xác nhận hóa đơn từ phiếu 2.0 và 3.0 giống hóa đơn từ phiếu 2.1 sau chuẩn hóa.

| Kết quả | Minh chứng |
| --- | --- |
| 32 lượt chạy riêng, mỗi lượt thu lệnh, node ID và kết quả `PASSED` | [Bảng 32 nhật ký](minh-chung-B/README.md#32-lượt-chạy-riêng) |
| 30/30 mẫu khớp kỳ vọng. 8 mẫu qua toàn bộ pipeline và 22 mẫu dừng ở tầng dự kiến | [run_report.csv](../../output/run_report.csv) |
| E3 kiểm tra 5 ràng buộc Schematron, E5 đối chiếu DTD với XSD và E7b–c kiểm tra tương thích schema | [experiments.md](../../output/experiments.md) |
| Môi trường Windows và lệnh tái lập | [setup-log.md](../setup-log.md) |
| GitHub Actions CI thành công tại `79be142` | [Ảnh CI](minh-chung-B/04-github-actions-ci.png) |

[Báo cáo Word của B](B-hop-dong-kiem-thu.docx) ghi lại các mốc trước lần nghiệm thu này.

### Ảnh tổng hợp

35 ảnh PNG dưới đây được dựng bằng Pillow từ đầu ra lệnh thực tế, với font Consolas.

- [Toàn bộ pytest](minh-chung-B/01-pytest-all-passed.png)
- [Pipeline và CSV của 30 mẫu](minh-chung-B/02-run-report-30-samples.png)
- [Kết quả thí nghiệm](minh-chung-B/03-experiments-result.png)

### 32 lượt chạy riêng

| STT | Node ID | Ảnh PNG | Nhật ký |
| --- | --- | --- | --- |
| 01 | `tests/test_evolution.py::test_same_invoice_after_evolution[2.0]` | [PNG](minh-chung-B/32-ca-tich-hop/tc-01-c14n-2.0.png) | [PASSED](minh-chung-B/32-ca-tich-hop/tc-01-c14n-2.0.txt) |
| 02 | `tests/test_evolution.py::test_same_invoice_after_evolution[3.0]` | [PNG](minh-chung-B/32-ca-tich-hop/tc-02-c14n-3.0.png) | [PASSED](minh-chung-B/32-ca-tich-hop/tc-02-c14n-3.0.txt) |
| 03 | `tests/test_samples.py::test_sample_pipeline[V1]` | [PNG](minh-chung-B/32-ca-tich-hop/tc-03-pipeline-V1.png) | [PASSED](minh-chung-B/32-ca-tich-hop/tc-03-pipeline-V1.txt) |
| 04 | `tests/test_samples.py::test_sample_pipeline[V2]` | [PNG](minh-chung-B/32-ca-tich-hop/tc-04-pipeline-V2.png) | [PASSED](minh-chung-B/32-ca-tich-hop/tc-04-pipeline-V2.txt) |
| 05 | `tests/test_samples.py::test_sample_pipeline[V3]` | [PNG](minh-chung-B/32-ca-tich-hop/tc-05-pipeline-V3.png) | [PASSED](minh-chung-B/32-ca-tich-hop/tc-05-pipeline-V3.txt) |
| 06 | `tests/test_samples.py::test_sample_pipeline[V4]` | [PNG](minh-chung-B/32-ca-tich-hop/tc-06-pipeline-V4.png) | [PASSED](minh-chung-B/32-ca-tich-hop/tc-06-pipeline-V4.txt) |
| 07 | `tests/test_samples.py::test_sample_pipeline[V5]` | [PNG](minh-chung-B/32-ca-tich-hop/tc-07-pipeline-V5.png) | [PASSED](minh-chung-B/32-ca-tich-hop/tc-07-pipeline-V5.txt) |
| 08 | `tests/test_samples.py::test_sample_pipeline[V6]` | [PNG](minh-chung-B/32-ca-tich-hop/tc-08-pipeline-V6.png) | [PASSED](minh-chung-B/32-ca-tich-hop/tc-08-pipeline-V6.txt) |
| 09 | `tests/test_samples.py::test_sample_pipeline[V7]` | [PNG](minh-chung-B/32-ca-tich-hop/tc-09-pipeline-V7.png) | [PASSED](minh-chung-B/32-ca-tich-hop/tc-09-pipeline-V7.txt) |
| 10 | `tests/test_samples.py::test_sample_pipeline[V8]` | [PNG](minh-chung-B/32-ca-tich-hop/tc-10-pipeline-V8.png) | [PASSED](minh-chung-B/32-ca-tich-hop/tc-10-pipeline-V8.txt) |
| 11 | `tests/test_samples.py::test_sample_pipeline[W1]` | [PNG](minh-chung-B/32-ca-tich-hop/tc-11-pipeline-W1.png) | [PASSED](minh-chung-B/32-ca-tich-hop/tc-11-pipeline-W1.txt) |
| 12 | `tests/test_samples.py::test_sample_pipeline[A1]` | [PNG](minh-chung-B/32-ca-tich-hop/tc-12-pipeline-A1.png) | [PASSED](minh-chung-B/32-ca-tich-hop/tc-12-pipeline-A1.txt) |
| 13 | `tests/test_samples.py::test_sample_pipeline[X1]` | [PNG](minh-chung-B/32-ca-tich-hop/tc-13-pipeline-X1.png) | [PASSED](minh-chung-B/32-ca-tich-hop/tc-13-pipeline-X1.txt) |
| 14 | `tests/test_samples.py::test_sample_pipeline[N1]` | [PNG](minh-chung-B/32-ca-tich-hop/tc-14-pipeline-N1.png) | [PASSED](minh-chung-B/32-ca-tich-hop/tc-14-pipeline-N1.txt) |
| 15 | `tests/test_samples.py::test_sample_pipeline[N2]` | [PNG](minh-chung-B/32-ca-tich-hop/tc-15-pipeline-N2.png) | [PASSED](minh-chung-B/32-ca-tich-hop/tc-15-pipeline-N2.txt) |
| 16 | `tests/test_samples.py::test_sample_pipeline[X2]` | [PNG](minh-chung-B/32-ca-tich-hop/tc-16-pipeline-X2.png) | [PASSED](minh-chung-B/32-ca-tich-hop/tc-16-pipeline-X2.txt) |
| 17 | `tests/test_samples.py::test_sample_pipeline[X3]` | [PNG](minh-chung-B/32-ca-tich-hop/tc-17-pipeline-X3.png) | [PASSED](minh-chung-B/32-ca-tich-hop/tc-17-pipeline-X3.txt) |
| 18 | `tests/test_samples.py::test_sample_pipeline[X4]` | [PNG](minh-chung-B/32-ca-tich-hop/tc-18-pipeline-X4.png) | [PASSED](minh-chung-B/32-ca-tich-hop/tc-18-pipeline-X4.txt) |
| 19 | `tests/test_samples.py::test_sample_pipeline[X5]` | [PNG](minh-chung-B/32-ca-tich-hop/tc-19-pipeline-X5.png) | [PASSED](minh-chung-B/32-ca-tich-hop/tc-19-pipeline-X5.txt) |
| 20 | `tests/test_samples.py::test_sample_pipeline[X6]` | [PNG](minh-chung-B/32-ca-tich-hop/tc-20-pipeline-X6.png) | [PASSED](minh-chung-B/32-ca-tich-hop/tc-20-pipeline-X6.txt) |
| 21 | `tests/test_samples.py::test_sample_pipeline[X7]` | [PNG](minh-chung-B/32-ca-tich-hop/tc-21-pipeline-X7.png) | [PASSED](minh-chung-B/32-ca-tich-hop/tc-21-pipeline-X7.txt) |
| 22 | `tests/test_samples.py::test_sample_pipeline[X8]` | [PNG](minh-chung-B/32-ca-tich-hop/tc-22-pipeline-X8.png) | [PASSED](minh-chung-B/32-ca-tich-hop/tc-22-pipeline-X8.txt) |
| 23 | `tests/test_samples.py::test_sample_pipeline[X9]` | [PNG](minh-chung-B/32-ca-tich-hop/tc-23-pipeline-X9.png) | [PASSED](minh-chung-B/32-ca-tich-hop/tc-23-pipeline-X9.txt) |
| 24 | `tests/test_samples.py::test_sample_pipeline[X10]` | [PNG](minh-chung-B/32-ca-tich-hop/tc-24-pipeline-X10.png) | [PASSED](minh-chung-B/32-ca-tich-hop/tc-24-pipeline-X10.txt) |
| 25 | `tests/test_samples.py::test_sample_pipeline[X11]` | [PNG](minh-chung-B/32-ca-tich-hop/tc-25-pipeline-X11.png) | [PASSED](minh-chung-B/32-ca-tich-hop/tc-25-pipeline-X11.txt) |
| 26 | `tests/test_samples.py::test_sample_pipeline[X12]` | [PNG](minh-chung-B/32-ca-tich-hop/tc-26-pipeline-X12.png) | [PASSED](minh-chung-B/32-ca-tich-hop/tc-26-pipeline-X12.txt) |
| 27 | `tests/test_samples.py::test_sample_pipeline[X13]` | [PNG](minh-chung-B/32-ca-tich-hop/tc-27-pipeline-X13.png) | [PASSED](minh-chung-B/32-ca-tich-hop/tc-27-pipeline-X13.txt) |
| 28 | `tests/test_samples.py::test_sample_pipeline[R1]` | [PNG](minh-chung-B/32-ca-tich-hop/tc-28-pipeline-R1.png) | [PASSED](minh-chung-B/32-ca-tich-hop/tc-28-pipeline-R1.txt) |
| 29 | `tests/test_samples.py::test_sample_pipeline[R2]` | [PNG](minh-chung-B/32-ca-tich-hop/tc-29-pipeline-R2.png) | [PASSED](minh-chung-B/32-ca-tich-hop/tc-29-pipeline-R2.txt) |
| 30 | `tests/test_samples.py::test_sample_pipeline[R3]` | [PNG](minh-chung-B/32-ca-tich-hop/tc-30-pipeline-R3.png) | [PASSED](minh-chung-B/32-ca-tich-hop/tc-30-pipeline-R3.txt) |
| 31 | `tests/test_samples.py::test_sample_pipeline[R4]` | [PNG](minh-chung-B/32-ca-tich-hop/tc-31-pipeline-R4.png) | [PASSED](minh-chung-B/32-ca-tich-hop/tc-31-pipeline-R4.txt) |
| 32 | `tests/test_samples.py::test_sample_pipeline[R5]` | [PNG](minh-chung-B/32-ca-tich-hop/tc-32-pipeline-R5.png) | [PASSED](minh-chung-B/32-ca-tich-hop/tc-32-pipeline-R5.txt) |
