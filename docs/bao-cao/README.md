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
