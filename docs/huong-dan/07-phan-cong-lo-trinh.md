# 07. Phân công và lộ trình 20 ngày

Ngày tính từ hôm khởi động (Ngày 1); co giãn theo hạn nộp thật nhưng giữ thứ tự các mốc.
Mỗi mốc đạt thì A mở PR `develop → main` và gắn tag `M0` … `M5` (xem `CONTRIBUTING.md`).
Điền tên thật vào A/B/C.

## Vai trò

| | A – Tích hợp & Academic | B – XSD, Schematron & kiểm thử | C – XSLT, Finance & ký số |
|---|---|---|---|
| Viết | `academic_app/`, `pipeline/integrate.py`, `parse_safe()`, `normalize()`, `requirements.txt`, CI, README | `contracts/*.xsd`, `rules/*.sch`, `check_xsd()`, `check_rules()`, `tests/make_samples.py`, `test_samples.py`, `test_evolution.py`, `experiments/academic.dtd`, `experiments/e7/` | `xslt/*.xsl`, `finance_app/`, `tariff.xml`, `load_rates()`, `academic_to_finance()`, `finance_accept()`, `pipeline/signing.py`, `test_services.py` |
| Thí nghiệm | E6, E7a, Finance tắt | E3, E5, E7b, E7c (chủ trì E7) | E1, E2, E4 |
| Lý thuyết trong báo cáo | XML, element/attribute, well-formed, parser DOM/SAX, kiến trúc | Namespace, XSD, ranh giới XSD, Schematron, DTD/XSD/RELAX NG, phiên bản hợp đồng | XSLT/XPath, validate vs transform, XML-DSig và C14N, XML vs JSON |
| Phải giải thích được phần của | C: vì sao kiểm tra đầu ra; mã 200/409 | A: luồng pipeline, parser chặn XXE, chọn phiên bản | B: `xs:key`/`keyref`; vì sao BR-02 không viết được bằng XSD |
| Vai trò phụ | Quản lý repo, chạy họp | Người duyệt PR mặc định | Máy demo, ảnh dự phòng |

Trong suốt quá trình, mỗi người ghi dần vào `docs/notes/<mình>.md` (sau thành chương 5 báo cáo).

## Lộ trình

### Ngày 1–2 · chốt hợp đồng → mốc M0

- **Cả nhóm:** đọc toàn bộ `docs/huong-dan/`; viết tay XML Academic và XML Finance cho cùng một phiếu
  (lý thuyết 3 TC + thực hành 1 TC), đặt ở `docs/xml-mau/`; đối chiếu với `03-hop-dong-du-lieu.md`.
- **A:** `requirements.txt`; workflow CI chạy `pytest` khi push và khi mở PR vào `develop` hoặc `main` (lúc đầu chưa có test vẫn phải xanh); tạo nhánh `develop`, đặt làm nhánh mặc định; ruleset cho `main` (bắt buộc PR + duyệt + CI) và `develop` (chặn force push, chặn xóa).
- **B:** `contracts/common.xsd`.
- **C:** `finance_app/tariff.xml`; kiểm tra lại bảng ánh xạ trên hai XML viết tay.
- **M0:** cả ba đồng ý hai XML mẫu và bảng ánh xạ; hợp đồng đóng băng.

### Ngày 3–5 · lát cắt đầu tiên → M1

- **B:** `academic.xsd` (bản 2.0), `finance.xsd`.
- **C:** `academic_to_finance.xsl`.
- **A:** `parse_safe()`; khung `pipeline/integrate.py` chế độ `files`.
- **M1:** XML viết tay qua academic.xsd → XSLT → qua finance.xsd; ra 2 dòng, 4 TC, 2.550.000đ.
  Nếu thiếu dòng: kiểm tra namespace và XPath trước khi sửa phép tính.

### Ngày 6–8 · đủ tầng kiểm tra, đủ mẫu → M2

- **B:** `academic.sch` (BR-01…04), `finance.sch` (FR-01…05), `check_xsd()`, `check_rules()`;
  `make_samples.py` sinh V1–V6, W1, A1, X1–X9, R1–R4 (chưa cần phần phiên bản); `test_samples.py`.
- **C:** `load_rates()`, ghép `academic_to_finance()` có OUT_XSD, OUT_RULES.
- **A:** `run_report.csv`, đối chiếu `expected.json`.
- **M2:** `test_samples` xanh; `run_report.csv` toàn PASS.

### Ngày 9–11 · hai dịch vụ thật → M3

- **A:** `create_db.py` (cấu trúc **cũ**: một bảng students có full_name, email), Academic API, chế độ `api`, xử lý Finance tắt.
- **C:** `finance_accept()` (gồm đối chiếu biểu phí), Finance API (201/200/400/409), `invoice_to_html.xsl` và endpoint HTML, `test_services.py`.
- **B:** duyệt PR của A và C; thêm test biên (24 TC qua, 25 bị chặn; 10 môn qua, 11 bị chặn).
- **M3:** 4 phiếu từ CSDL vào Finance qua HTTP; gửi lại cùng nội dung không tạo bản ghi thứ hai;
  XML sai gửi thẳng Finance bị 400 đúng tầng; Finance tắt thì pipeline không sập.

### Ngày 12–14 · tiến hóa hợp đồng + thí nghiệm → M4

- **B:** academic.xsd nhận 2.0 và 2.1 (thêm phone), `academic-v3.xsd`, mẫu V7, V8, X10–X12, N1, N2 (X1 chuyển sang `version_invalid/`), `test_evolution.py`; E3, E5, E7b, E7c.
- **A:** `normalize()` và tầng VERSION; tách Academic thành repository + render (2.0/2.1/3.0, tham số `?version=`, `--version`); chuyển CSDL sang cấu trúc mới; E6, E7a.
- **C:** `academic_v3_to_v2.xsl`; E1, E2.
- **M4:** `output/experiments.md` có E1–E3, E5–E7; CI xanh.

### Ngày 15–16 · ký số (mở rộng, bỏ được nếu trễ)

- **C:** `pipeline/signing.py`, Finance kiểm tra chữ ký khi bật, `--sign`; E4.
- **A, B:** một người không viết phần đó chạy lại toàn bộ README trên máy mình, sửa README.

### Ngày 17–18 · báo cáo

Theo `08-bao-cao-demo-van-dap.md`. Mỗi bảng/hình ghi rõ đầu vào, lệnh chạy, điều nó chứng minh.

### Ngày 19 · đổi vai

A giảng XSLT, B giảng pipeline, C giảng XSD/Schematron. Ghi câu chưa trả lời được vào `docs/van-dap.md`.

### Ngày 20 · nộp → M5

Một người chạy lại trên máy sạch chỉ bằng README. Mã, báo cáo, slide, `output/` cùng một commit.

## Nếu bị trễ

1. Trễ M3 quá 2 ngày: bỏ ký số và E4.
2. Trễ tiếp: bỏ E6, E7c, trang HTML. Giữ phần lõi: các XSD, Schematron, XSLT chính, bộ mẫu, E1–E3, E7a, E7b.
3. Không bao giờ bỏ: buổi đổi vai ngày 19.
