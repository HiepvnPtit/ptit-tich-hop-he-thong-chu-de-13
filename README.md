# Chủ đề 13 – Tích hợp Academic và Finance bằng XML, XSD, XSLT

Repo của nhóm 3 người. Đã có: hợp đồng XSD, Schematron, bộ 30 mẫu, kiểm thử (B); parse an toàn,
nhận diện phiên bản, đường ống `pipeline.integrate`, Academic API, E7a (A); XSLT,
`academic_to_finance()`, Finance API và ký số (C). Lệnh chạy đầy đủ ở mục [Chạy](#chạy) cuối trang.

### Chạy phần B

Từ thư mục gốc, tạo và kích hoạt môi trường ảo theo [CONTRIBUTING.md](CONTRIBUTING.md). Trên Windows PowerShell đặt `$env:PYTHONUTF8="1"` trước khi cài.

```sh
python -m pip install -r requirements.txt
python tests/make_samples.py
python -m pytest -q -rs
python -m experiments.run_experiments
python -m experiments.e6_local
```

Kết quả thí nghiệm ở `output/experiments.md`. Xem lần chạy 32 ca pipeline và C14N trong [báo cáo nghiệm thu](docs/bao-cao/README.md), cùng [bản Word của B](docs/bao-cao/B-hop-dong-kiem-thu.docx), [slide của B](slides/B-hop-dong-kiem-thu.pptx) và [ghi chú luyện demo](docs/notes/B-xsd.md).

## Bắt đầu từ đây

1. Đọc theo thứ tự các tệp trong `docs/huong-dan/`:

   | Tệp | Nội dung |
   |---|---|
   | `01-de-bai.md` | Đề bài gốc, tiêu chí chấm, đề thật sự chấm gì |
   | `02-kien-truc.md` | Kiến trúc, luồng dữ liệu, các tầng kiểm tra, **giao diện giữa các phần** |
   | `03-hop-dong-du-lieu.md` | Đặc tả XML Academic (2.0, 2.1, 3.0), Finance, kiểu dùng chung, bảng ánh xạ, biểu phí |
   | `04-rang-buoc-3-tang.md` | Ràng buộc nào thuộc XSD, Schematron, mã ứng dụng – và vì sao |
   | `05-bo-mau.md` | 30 tài liệu mẫu, tầng dừng và tổng tiền mong đợi |
   | `06-thi-nghiem.md` | Thí nghiệm E1–E7: mỗi cái phải chứng minh điều gì |
   | `07-phan-cong-lo-trinh.md` | Ai làm gì, ngày nào, mốc nghiệm thu M0–M5 |
   | `08-bao-cao-demo-van-dap.md` | Dàn ý báo cáo, kịch bản demo, câu hỏi vấn đáp |

2. Đọc `CONTRIBUTING.md`. Tóm tắt: làm trên nhánh việc → PR vào **`develop`**;
   `main` chỉ nhận bản ổn định từ `develop` ở cuối mỗi mốc.
3. Mỗi thư mục mã (`contracts/`, `xslt/`, `pipeline/`…) có `README.md` mô tả cần viết gì ở đó.
4. Nếu có GitHub CLI: chạy một lần `bash scripts/create-issues.sh` để tạo issue theo bảng phân công.

## Cấu trúc sẽ có khi xong

```
contracts/     XSD: common, academic (2.0/2.1), academic-v3, finance          – B
rules/         Schematron: academic.sch, finance.sch                          – B
xslt/          academic→finance, invoice→HTML, chuẩn hóa v3→v2                – C
academic_app/  CSDL giả lập + API xuất XML                                    – A
finance_app/   API nhận XML, biểu phí tariff.xml                              – C
pipeline/      lõi kiểm tra/biến đổi, đường ống tích hợp, ký số               – A, B, C
tests/         sinh mẫu + kiểm thử tự động                                    – B (chính)
samples/       tài liệu mẫu (sinh bằng tests/make_samples.py)                  – B
experiments/   thí nghiệm E1–E7                                               – mỗi người phần mình
docs/          hướng dẫn, ghi chú từng người, báo cáo, vấn đáp, khai báo AI
slides/        slide thuyết trình
```

## Công nghệ

Python 3.10+, lxml (XSD, XSLT 1.0, Schematron), FastAPI + uvicorn, SQLite, requests, pytest,
signxml (ký số, phần mở rộng), GitHub Actions. Không dùng Docker, hàng đợi, phân quyền
(xem lý do ở `01-de-bai.md`).

## Chạy

```bash
python -m venv .venv && source .venv/bin/activate      # Windows: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
export PYTHONUTF8=1                                     # PowerShell: $env:PYTHONUTF8="1"

python -m pytest -q                                     # toàn bộ test
python -m pipeline.integrate files samples --no-send    # chạy bộ mẫu -> output/run_report.csv
python -m experiments.run_experiments                   # thí nghiệm -> output/experiments.md

# Hai dịch vụ thật (mỗi lệnh một cửa sổ)
python -m academic_app.create_db                        # tạo academic_app/academic.db
python -m academic_app.app                              # Academic, cổng 5001, Swagger /docs
python -m finance_app.app                               # Finance, cổng 5002, tự tạo finance.db
python -m pipeline.integrate api REG-2026-0001 REG-2026-0002 REG-2026-0003 REG-2026-0004
python -m pipeline.integrate api REG-2026-0001 --version 3.0
```

Đổi địa chỉ dịch vụ bằng biến môi trường `ACADEMIC_URL`, `FINANCE_URL`.
