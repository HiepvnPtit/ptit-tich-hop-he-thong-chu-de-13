# 08. Báo cáo, demo, vấn đáp

## Dàn ý báo cáo

| Chương | Nội dung | Tiêu chí | Người viết |
|---|---|---|---|
| 1. Bài toán | Hai hệ thống, vì sao cần hợp đồng dữ liệu, phạm vi, ranh giới với chủ đề khác | 15% | A |
| 2. Kiến thức | 7 khái niệm của đề; validate vs transform; so sánh XML/JSON, XSD/DTD/RELAX NG, XSD 1.0/1.1 | 20% | Cả ba theo phần lý thuyết của mình |
| 3. Thiết kế | Kiến trúc, luồng, hợp đồng, bảng ánh xạ, element/attribute, phiên bản hợp đồng | 15% | A, C |
| 4. Ranh giới XSD | Bảng 3 tầng ràng buộc kèm mẫu minh chứng | 20% | B |
| 5. Triển khai | Trích mã quan trọng có giải thích (từ `docs/notes/`) | 35% | Mỗi người phần mình |
| 6. Kiểm thử | Ma trận mẫu, `run_report.csv`, pytest, CI, E1–E7 | 15% | B (chính), A, C |
| 7. Kết luận | Kết quả, hạn chế, hướng phát triển, khai báo AI (`docs/ai-usage.md`) | – | A |

Gợi ý: viết chung trên Google Docs, xong thì commit bản cuối (`.docx`/`.pdf`) vào `docs/bao-cao/`.

## Kịch bản demo 7 phút

1. (30 s) Sơ đồ kiến trúc – A
2. (1 phút) Gọi Academic API, chỉ ra namespace, element/attribute, coreq – A
3. (1 phút) Pipeline chế độ api cho 4 phiếu → Finance 201; mở trang HTML hóa đơn – A
4. (1 phút 30) Pipeline trên toàn bộ mẫu; chỉ một dòng mỗi tầng PARSE, VERSION, XSD, RULES; `run_report.csv` – B
5. (1 phút 30) E1 và E3: "XSLT không phán xét", "hợp lệ chưa chắc đúng" – C, B
6. (1 phút) E7: gửi lại cùng phiếu ở phiên bản 3.0 → Finance trả 200 "đã nhận" – B
7. (30 s) Tắt Finance, chạy lại → SEND_FAILED, XML được giữ – C

## Câu hỏi vấn đáp

Danh sách để luyện ở `docs/van-dap.md`. Mỗi người tự soạn ý trả lời cho câu thuộc phần mình,
và trả lời được ít nhất 3 câu thuộc phần người khác mà không xem tài liệu.
