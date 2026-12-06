# Sơ đồ hoạt động hệ thống – file nào làm việc gì

Tài liệu tra cứu nội bộ: đi theo **một phiếu đăng ký** từ CSDL Academic tới hóa đơn trong Finance,
ghi rõ ở mỗi khối **hàm nào, file nào** xử lý. Đúng với `develop` ngày 2026-12-06.

## 1. Sơ đồ tổng thể

```mermaid
flowchart TD
    subgraph ACA["ACADEMIC – cổng 5001 (academic_app/)"]
        DB[("academic.db<br/>5 bảng SQLite<br/><i>create_db.py</i>")]
        REPO["Đọc CSDL → Registration<br/><i>repository.py</i>"]
        REN["Registration → XML 2.0 / 2.1 / 3.0<br/><i>render.py</i>"]
        SELF["Tự kiểm tra trước khi trả<br/>self_check() – <i>app.py</i>"]
        DB --> REPO --> REN --> SELF
    end

    SELF -- "GET /registrations/{id}/xml?version=" --> FETCH
    FILES[/"samples/**/*.xml<br/>(chế độ files)"/] --> PROC

    subgraph PIPE["PIPELINE (pipeline/integrate.py gọi pipeline/xmlkit.py)"]
        FETCH["fetch() – chế độ api"] --> PROC["process()"]
        PROC --> P1["① PARSE – parse_safe()"]
        P1 --> P2["② VERSION – detect_version()"]
        P2 --> P3["③ XSD – check_xsd()<br/>contracts/academic.xsd | academic-v3.xsd<br/>+ common.xsd"]
        P3 --> P4["④ NORMALIZE – normalize()<br/>xslt/academic_v3_to_v2.xsl (chỉ bản 3.0)"]
        P4 --> P5["⑤ RULES – check_rules()<br/>rules/academic.sch (BR-01..05)"]
        P5 --> P6["⑥ XSLT – transform_and_check()<br/>xslt/academic_to_finance.xsl<br/>+ đơn giá từ finance_app/tariff.xml"]
        P6 --> P7["⑦ OUT_XSD – contracts/finance.xsd"]
        P7 --> P8["⑧ OUT_RULES – rules/finance.sch (FR-01..05)"]
        P8 --> P9{"--sign ?"}
        P9 -- có --> SIGN["⑨ SIGN – pipeline/signing.py<br/>sign() bằng keys/"]
        P9 -- không --> OUT
        SIGN --> OUT["Ghi output/finance/&lt;ca&gt;.xml<br/>+ output/run_report.csv"]
    end

    OUT -- "POST /invoice-requests" --> F1

    subgraph FIN["FINANCE – cổng 5002 (finance_app/app.py)"]
        F1["PARSE – parse_safe()"] --> F2{"REQUIRE_SIGNATURE=1 ?"}
        F2 -- có --> F3["SIG – signing.verify()"]
        F2 -- không --> F4
        F3 --> F4["XSD – finance.xsd"]
        F4 --> F5["RULES – finance.sch"]
        F5 --> F6["APP – đối chiếu tariff.xml<br/>(đơn giá, thành tiền)"]
        F6 --> F7[("finance.db – bảng invoices<br/>upsert(): 201 / 200 / 409")]
        F7 --> F8["GET /invoices/{id}/html<br/>xslt/invoice_to_html.xsl"]
    end

    P1 & P2 & P3 & P4 & P5 & P6 & P7 & P8 -. "Rejected(stage, errors)" .-> REP["Dòng lỗi trong run_report.csv<br/>(cột actual_stage)"]
    F1 & F3 & F4 & F5 & F6 -. "400 JSON {stage, errors}" .-> REP
```

> Sơ đồ viết bằng Mermaid: GitHub hiển thị trực tiếp; trong VS Code cần tiện ích xem Mermaid
> (ví dụ "Markdown Preview Mermaid Support").

**Ý tưởng chung:** mọi tầng kiểm tra đều nằm trong `pipeline/xmlkit.py` và đều báo lỗi theo cùng
một cách: ném `Rejected(stage, errors)`. Nơi gọi chỉ cần bắt lỗi đó và ghi `stage`, nên nhìn
`run_report.csv` là biết tài liệu dừng ở tầng nào.

## 2. Từng khối trên đường đi

### 2.1. Academic tạo XML (`academic_app/`)

| Bước | File / hàm | Làm gì |
|---|---|---|
| Tạo CSDL | `create_db.py` | Tạo 5 bảng `students`, `contacts`, `courses`, `registrations`, `registration_courses` và nạp 4 phiếu REG-2026-0001…0004. |
| Đọc CSDL | `repository.py` – `connect()`, `get_registration()` | Mở CSDL **chỉ đọc**, JOIN các bảng, trả về đối tượng `Registration` (dataclass bất biến). Đây là nơi **duy nhất** biết cấu trúc bảng. |
| Sinh XML | `render.py` – `render(registration, version)` | Biến `Registration` thành XML theo bản 2.0 (không `phone`), 2.1 (có `phone`), 3.0 (namespace mới, tách `familyName`/`givenName`). Không biết gì về CSDL. |
| API | `app.py` – `GET /registrations/{id}/xml?version=` | Gọi repository → render → `self_check()` (PARSE, VERSION, XSD, RULES). Trả 200 XML; 404 không có phiếu; 422 `version` sai; 500 nếu XML tự sinh sai hợp đồng. |
| | `app.py` – `GET /registrations` | Danh sách mã phiếu. |

Vì repository và render tách nhau, đổi cấu trúc CSDL chỉ sửa `create_db.py` + `repository.py`
(thí nghiệm E7a, bản cũ ở `experiments/e7/old_layout.sql`, `old_repository.py`).

### 2.2. Đường ống tích hợp (`pipeline/integrate.py`)

| Hàm | Làm gì |
|---|---|
| `main()`, `parse_args()` | Đọc lệnh: `files <thư mục/tệp>` hoặc `api <mã phiếu…>`, các tùy chọn `--version`, `--no-send`, `--sign`, `--output`. Đọc `ACADEMIC_URL`, `FINANCE_URL`. |
| `run_files()` / `collect_files()` | Chế độ **files**: lấy mọi `*.xml` trong thư mục, kỳ vọng lấy từ `samples/expected.json` (`load_expected()`). |
| `run_api()` / `fetch()` | Chế độ **api**: gọi Academic lấy XML; lỗi mạng hay mã ≠ 200 → `FETCH_FAILED`. |
| `process()` | Trái tim đường ống: gọi `transform()` → (ký nếu `--sign`) → ghi `output/finance/<ca>.xml` → `send()`. |
| `transform()` | Gọi `xmlkit.academic_to_finance()` (tầng ①–⑧). |
| `send()` | POST sang Finance. 201/200 → `PASS`; 400 → `FINANCE:<stage>`; 409 → `FINANCE:CONFLICT`; Finance tắt → vẫn `PASS` nhưng ghi `SEND_FAILED`, giữ XML, chạy tiếp tài liệu sau. |
| `write_report()` | Ghi `output/run_report.csv`: `case, expected_stage, actual_stage, match, detail`. |
| Mã thoát | 1 nếu có dòng `match = no` → CI đỏ. |

### 2.3. Các tầng kiểm tra và biến đổi (`pipeline/xmlkit.py`)

| # | Tầng | Câu hỏi tầng trả lời | Hàm | File dữ liệu dùng | Mẫu dừng ở đây |
|---|---|---|---|---|---|
| ① | PARSE | Có đúng cú pháp XML không, có DOCTYPE/thực thể nguy hiểm không? | `parse_safe()` | – | W1 (thẻ không đóng), A1 (DOCTYPE, tấn công thực thể) – **2 mẫu** |
| ② | VERSION | Cặp (namespace, schemaVersion) có được hỗ trợ không? | `detect_version()`, `SUPPORTED_VERSIONS` | – | X1, N1, N2 – **3 mẫu** |
| ③ | XSD | Cấu trúc, kiểu dữ liệu, số lượng, khóa có đúng không? | `check_xsd()`, `load_schema()` | `contracts/academic.xsd` (2.0, 2.1), `academic-v3.xsd` (3.0), dùng chung `common.xsd` | X2–X13 – **12 mẫu** |
| ④ | NORMALIZE | Đưa bản 3.0 về 2.1 có ra tài liệu hợp lệ không? | `normalize()`, `_load_xslt()` | `xslt/academic_v3_to_v2.xsl`, kiểm lại bằng `academic.xsd` | (lỗi ở đây là lỗi của bộ chuyển đổi) |
| ⑤ | RULES | Có đúng quy tắc nghiệp vụ mà XSD không diễn đạt được không? | `check_rules()`, `load_rules()` | `rules/academic.sch`: BR-01 ≤ 24 TC, BR-02 LAB phải có coreq, BR-03 coreq trỏ tới môn THEORY trong phiếu, BR-04 năm nộp khớp học kỳ, BR-05 ≤ 2 LAB | R1–R5 – **5 mẫu** |
| ⑥ | XSLT | Ánh xạ Academic → Finance | `transform_and_check()`, `load_rates()` | `xslt/academic_to_finance.xsl` (tham số `theoryRate`, `labRate`), `finance_app/tariff.xml` | – |
| ⑦ | OUT_XSD | Hóa đơn sinh ra có đúng hợp đồng Finance không? | `check_xsd()` | `contracts/finance.xsd` (+ `signature-slot.xsd` giữ chỗ cho chữ ký) | (chỉ khi XSLT sai – xem E2) |
| ⑧ | OUT_RULES | Các con số trong hóa đơn có khớp nhau không? | `check_rules()` | `rules/finance.sch`: FR-01 tiền dòng = TC × đơn giá, FR-02 số dòng liên tục, FR-03 tổng phụ khớp chi tiết, FR-04 tổng tiền, FR-05 tổng TC | (chỉ khi XSLT sai – xem E2) |
| ⑨ | SIGN | (tùy chọn `--sign`) | `signing.sign()` | khóa trong `keys/` hoặc `SIGNING_KEYS_DIR` | – |

8 mẫu `samples/valid/V1–V8` đi hết các tầng. Tổng: 2 + 3 + 12 + 5 + 8 = **30 mẫu**.

Hàm ghép các tầng:

- `validate_academic(data)` = ① → ② → ③ → ④ → ⑤, trả cây Academic bản 2.x.
- `academic_to_finance(data)` = `validate_academic` → ⑥ → ⑦ → ⑧, trả cây hóa đơn Finance.
- `finance_accept(data)` = phía Finance tự kiểm lại (mục 2.5).

### 2.4. Ký số (`pipeline/signing.py`)

| Hàm | Làm gì |
|---|---|
| `keys_dir()` | Thư mục khóa: `SIGNING_KEYS_DIR` hoặc `keys/` (đã `.gitignore`). |
| `ensure_demo_keys()` | Lần đầu sinh cặp khóa RSA 2048 + chứng chỉ tự ký "Academic demo"; các lần sau dùng lại. |
| `sign(tree)` | Sao chép cây, định dạng, rồi ký XMLDSig kiểu enveloped (rsa-sha256). Không sửa cây của nơi gọi. |
| `verify(tree)` | Finance xác minh bằng **chứng chỉ Academic đã biết trước** (file trong thư mục khóa), không tin chứng chỉ gửi kèm tài liệu. Thiếu chữ ký, sai chữ ký, ký bằng khóa lạ → `Rejected("SIG")`. |

### 2.5. Finance nhận hóa đơn (`finance_app/app.py`)

| Endpoint | Làm gì |
|---|---|
| `POST /invoice-requests` | `xmlkit.finance_accept()`: PARSE → SIG (chỉ khi `REQUIRE_SIGNATURE=1`) → XSD → RULES → APP (đơn giá và thành tiền phải khớp `tariff.xml` của học kỳ). Lỗi → **400** `{stage, errors}`. Qua hết → `upsert()` so dạng chuẩn C14N với bản đã lưu: chưa có → **201**; giống hệt → **200** (gửi lại không tạo bản ghi thứ hai); cùng `requestId` khác nội dung → **409**. |
| `GET /invoices/{id}` | Trả XML hóa đơn đã lưu (404 nếu không có). |
| `GET /invoices/{id}/html` | Biến hóa đơn thành trang HTML bằng `xslt/invoice_to_html.xsl`. |

CSDL: `finance_app/finance.db`, bảng `invoices(request_id, c14n, xml)`.

## 3. Bảng tra cứu theo file

| File | Nhiệm vụ | Phụ trách | Được dùng bởi |
|---|---|---|---|
| `contracts/common.xsd` | Kiểu dùng chung: mã SV, mã môn, học kỳ, email, tên môn ≤ 100 ký tự… | B | academic.xsd, academic-v3.xsd, finance.xsd |
| `contracts/academic.xsd` | Hợp đồng Academic 2.0/2.1, `key`/`keyref` cho coreq | B | xmlkit ③④, Academic `self_check` |
| `contracts/academic-v3.xsd` | Hợp đồng Academic 3.0 (namespace mới) | B | xmlkit ③ |
| `contracts/finance.xsd` | Hợp đồng hóa đơn Finance | B | xmlkit ⑦, Finance XSD |
| `contracts/signature-slot.xsd` | Chỉ giữ chỗ cho phần tử `ds:Signature` | B/C | finance.xsd |
| `rules/academic.sch` | BR-01…BR-05 | B | xmlkit ⑤ |
| `rules/finance.sch` | FR-01…FR-05 | B | xmlkit ⑧, Finance RULES |
| `xslt/academic_to_finance.xsl` | Phiếu đăng ký → hóa đơn | C | xmlkit ⑥ |
| `xslt/academic_v3_to_v2.xsl` | Bản 3.0 → 2.1 | C | xmlkit ④ |
| `xslt/invoice_to_html.xsl` | Hóa đơn → HTML | C | Finance `/html` |
| `finance_app/tariff.xml` | Đơn giá THEORY/LAB theo học kỳ | C | xmlkit ⑥, Finance APP |
| `finance_app/app.py` | Finance API | C | – |
| `pipeline/xmlkit.py` | Mọi tầng kiểm tra/biến đổi | A (①②④, ghép), C (⑥–⑧, Finance), dùng chung (`check_xsd`, `check_rules`) | integrate, cả hai app, test, thí nghiệm |
| `pipeline/signing.py` | Ký và xác minh XMLDSig | C | integrate `--sign`, Finance SIG |
| `pipeline/integrate.py` | Đường ống, báo cáo, gửi Finance | A | CI, người chạy |
| `academic_app/*.py` | Academic API và CSDL | A | integrate chế độ api |
| `samples/`, `samples/expected.json` | 30 mẫu và tầng kỳ vọng tính tay | B | test, integrate, CI |
| `docs/xml-mau/*.xml` | Hai XML viết tay chuẩn của mốc M0 | A (cả nhóm duyệt) | `tests/test_xml_mau.py` |

## 4. Kiểm thử và thí nghiệm

| File | Kiểm tra gì |
|---|---|
| `tests/make_samples.py` | Sinh bộ mẫu và `expected.json` (B). |
| `tests/test_samples.py` | 30 mẫu dừng đúng tầng kỳ vọng; hóa đơn khớp bản tính tay. |
| `tests/test_evolution.py` | Tương thích 2.0/2.1/3.0. |
| `tests/test_finance_contract.py` | finance.xsd và finance.sch với ví dụ `tests/finance-v2-example.xml`. |
| `tests/test_integration_a.py` | parse_safe (kể cả "billion laughs"), phiên bản, normalize, Academic API, đường ống, E7a. |
| `tests/test_services.py` | Finance API 201/200/409/400, HTML, biểu phí cũ, ký số (hợp lệ, bị sửa, khóa lạ). |
| `tests/test_xml_mau.py` | Hai XML mẫu hợp lệ; XSLT sinh đúng bản Finance viết tay (so C14N). |

| Thí nghiệm | File | Ý chính |
|---|---|---|
| E1 | `experiments/c_experiments.py` | Bỏ validate thì phiếu 25 TC vẫn ra hóa đơn và Finance nhận. |
| E2 | `c_experiments.py` | Cài lỗi vào XSLT: XSLT không bao giờ tự báo lỗi; OUT_XSD/OUT_RULES/APP chặn. |
| E3 | `experiments/run_experiments.py` | R1–R5 qua XSD nhưng bị Schematron chặn. |
| E4 | `c_experiments.py` | Sửa dữ liệu trên đường truyền: chỉ chữ ký phát hiện được sửa "nhất quán". |
| E5 | `run_experiments.py` + `experiments/academic.dtd` | DTD so với XSD trên X1–X9. |
| E6 | `experiments/e6_local.py` | DOM so với iterparse trên 20.000 phiếu (chạy riêng). |
| E7a | `experiments/a_experiments.py` + `experiments/e7/` | Đổi CSDL, XML không đổi. |
| E7b–c | `run_experiments.py` + `experiments/e7/academic-2.0.xsd` | Bên nhận cũ/mới với bản 2.0, 2.1, 3.0. |
| Finance tắt | `a_experiments.py` | 8 tài liệu → `SEND_FAILED`, XML vẫn giữ. |

`python -m experiments.run_experiments` gom tất cả (trừ E6) vào `output/experiments.md`.

**CI** (`.github/workflows/ci.yml`): cài thư viện → `pytest` → chạy đường ống với 30 mẫu (đỏ nếu
lệch kỳ vọng) → chạy thí nghiệm → tải `output/` lên làm artifact.

## 5. Lệnh chạy nhanh

```bash
# Chỉ đường ống trên mẫu, không cần dịch vụ
python -m pipeline.integrate files samples --no-send

# Hai dịch vụ thật (2 cửa sổ), rồi đường ống chế độ api
python -m academic_app.app          # cổng 5001
python -m finance_app.app           # cổng 5002
python -m pipeline.integrate api REG-2026-0001 REG-2026-0002 REG-2026-0003 REG-2026-0004
# Có ký số: đặt REQUIRE_SIGNATURE=1 cho Finance, thêm --sign cho đường ống

python -m pytest -q
python -m experiments.run_experiments
```
