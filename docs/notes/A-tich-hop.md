# Ghi chú giải thích – A (Vương Ngọc Hiệp) – Tích hợp & Academic

Viết dần trong lúc làm, bằng lời của mình. Mỗi mục: làm gì, vì sao thiết kế như vậy,
làm khác đi thì chuyện gì xảy ra (dẫn chứng bằng test hoặc thí nghiệm).

> Dưới mỗi mục là **dàn ý gợi ý** (ý chính + chỗ tìm dẫn chứng). Đọc mã, chạy lại lệnh, rồi viết
> lại thành đoạn văn bằng lời của mình và xóa các dòng gợi ý. Đây là nguồn cho chương 5 báo cáo
> và là thứ phải nói được khi vấn đáp.

## 1. Vai trò trong hệ thống

- A nối hai đầu: Academic (nguồn dữ liệu, cổng 5001) → pipeline → Finance (cổng 5002, của C).
- Ba phần A viết: `academic_app/` (xuất XML), các tầng PARSE/VERSION/NORMALIZE trong
  `pipeline/xmlkit.py`, đường ống `pipeline/integrate.py` (chạy, ghi `run_report.csv`, gửi Finance).
- Câu cần trả lời: vì sao cần một lớp tích hợp ở giữa thay vì Academic gửi thẳng cho Finance?

## 2. Đi qua từng tệp mình viết

- `parse_safe(data)`: tham số parser (`resolve_entities=False`, `load_dtd=False`, `no_network=True`);
  vì sao vẫn **từ chối** mọi DOCTYPE dù đã tắt thực thể. Dẫn chứng: mẫu A1, W1;
  test `test_parse_safe_never_expands_internal_entities` (billion laughs).
- `detect_version` + `SUPPORTED_VERSIONS`: phiên bản = cặp (namespace, schemaVersion). Mẫu X1, N1, N2.
- `normalize`: 2.x giữ nguyên; 3.0 → XSLT của C → kiểm tra lại bằng `academic.xsd`.
  Vì sao lỗi sau chuyển đổi báo tầng **NORMALIZE** chứ không phải XSD? (lỗi của bộ chuyển, không phải bên gửi).
- `validate_academic`: thứ tự PARSE → VERSION → XSD → NORMALIZE → RULES; C dùng lại trong `academic_to_finance`.
- `integrate.py`: chế độ `files` / `api`, các cột `run_report.csv`, mã thoát 1 khi lệch kỳ vọng (CI dùng),
  `SEND_FAILED` khi Finance tắt.
- `academic_app/`: `create_db.py` (5 bảng), `repository.py` (SQL → dữ liệu trung gian),
  `render.py` (2.0/2.1/3.0), `app.py` (tự kiểm tra XML trước khi trả: 200/404/422/500).

## 3. Quyết định thiết kế và lý do

- Tách **repository** và **render**: đổi CSDL không đụng hợp đồng (E7a).
- Academic **tự validate** XML của mình trước khi trả (500 nếu sai) – vì sao bên gửi cũng phải kiểm tra
  dù Finance kiểm tra lại? (liên hệ câu vấn đáp 1, E1).
- Pipeline không dừng khi Finance tắt: ghi `SEND_FAILED`, giữ `output/finance/*.xml`.
  Vì sao **không** làm retry/hàng đợi (ranh giới chủ đề 12, 6, 7 trong `01-de-bai.md`).
- `run_report.csv` có cột `expected_stage` đọc từ `samples/expected.json` – kỳ vọng tính tay, không lấy từ chính mã.

## 4. Lỗi đã gặp và cách sửa

- Gợi ý (điền cái mình thực sự gặp): lỗi mã hóa tiếng Việt trên Windows (`PYTHONUTF8=1`);
  SQLite bị khóa tệp trên Windows khi không đóng kết nối (`contextlib.closing`);
  pytest trả mã 5 khi chưa có test làm CI đỏ (đã xử lý ở bản CI ngày 1).

## 5. Thí nghiệm mình phụ trách (dự đoán trước khi chạy, kết quả, giải thích)

- **E6 – DOM hay iterparse**: tự chạy `python -m experiments.e6_local` trên máy mình, ghi số vào
  `docs/setup-log.md`. Tham khảo lượt chạy của B: 20.000 phiếu, 13,56 MB – DOM 0,285 s / 162,3 MiB;
  iterparse 0,506 s / 23,7 MiB. Giải thích: vì sao DOM nhanh hơn nhưng tốn bộ nhớ gấp ~7 lần;
  vì sao phải `clear()` và xóa anh em phía trước.
- **E7a – đổi CSDL**: `python -m experiments.a_experiments`. Kết quả: XML 2.0 từ CSDL cũ và mới giống
  nhau (C14N) ở cả 4 phiếu; chỉ sửa `create_db.py`, `repository.py`. Kết luận: hợp đồng tách khỏi lưu trữ.
- **Finance tắt**: 8 tài liệu chạy hết, 8 dòng `SEND_FAILED`, 8 XML vẫn giữ.

## 6. Câu hỏi còn chưa chắc

- (Ghi câu hỏi thật của mình khi đọc mã. Gợi ý: C14N bỏ qua những khác biệt nào? Vì sao chữ ký
  phải ký sau khi định dạng XML?)
