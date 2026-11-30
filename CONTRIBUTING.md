# Cách làm việc trong repo

## 1. Chuẩn bị máy

- Python 3.10 trở lên, Git, một trình soạn thảo (VS Code).
- Tạo môi trường ảo trong thư mục repo:
  ```bash
  python -m venv .venv
  # Windows PowerShell: .venv\Scripts\Activate.ps1     Git Bash / Linux / macOS: source .venv/bin/activate
  ```
- Từ ngày 2, A đưa `requirements.txt` lên; sau đó mọi người chạy `pip install -r requirements.txt`.
- Windows: đặt `PYTHONUTF8=1` để tiếng Việt không lỗi (PowerShell: `$env:PYTHONUTF8="1"`).
- Gặp lỗi gì khi cài thì ghi vào `docs/setup-log.md`.

## 2. Nhánh và pull request

- Không đẩy thẳng lên `main`. Mỗi việc (mỗi issue) một nhánh, tên `<chữ cái người>/<việc>`:
  `a/academic-api`, `b/academic-xsd`, `c/xslt-finance`, `docs/bao-cao-chuong-4`.
- Bắt đầu việc mới luôn từ `main` mới nhất: `git checkout main && git pull && git checkout -b b/academic-xsd`.
- Mở pull request vào `main`, điền đủ mẫu PR, nhờ **một người khác** duyệt.
- Chỉ gộp khi đã được duyệt và CI xanh (CI có từ ngày 2).
- Commit nhỏ, thông điệp tiếng Việt nói rõ làm gì: `Thêm xs:keyref cho coreq trong academic.xsd`.

## 3. Quy tắc của nhóm

- **Tự viết mã của mình.** Có thể tra tài liệu, hỏi nhau, hỏi giáo viên. Nếu dùng công cụ AI ở đâu
  thì ghi vào `docs/ai-usage.md` (dùng ở đâu, để làm gì, mình đã kiểm tra lại thế nào) – kể cả
  dùng để giải thích lỗi. Đối chiếu với quy định học phần về AI trước khi dùng.
- **Hợp đồng dữ liệu đóng băng từ mốc M0** (`docs/huong-dan/03-hop-dong-du-lieu.md` và hai XML mẫu
  viết tay). Muốn đổi phải báo cả nhóm và sửa tài liệu đặc tả trong cùng pull request.
- **Giao diện giữa các phần** (tên hàm, tham số, tên tầng lỗi, mã HTTP) theo đúng
  `docs/huong-dan/02-kien-truc.md`, để ba người làm song song vẫn ghép được.
- Mẫu XML trong `samples/` được **sinh** bằng `tests/make_samples.py`, không sửa tay.
- Không đưa lên Git: `*.db`, `keys/`, `output/`, `.venv/` (đã có trong `.gitignore`).
  Khi nộp: `git add -f output/run_report.csv output/experiments.md`.

## 4. Ai phụ trách thư mục nào

| Người | Phụ trách |
|---|---|
| A – Tích hợp & Academic | `academic_app/`, `pipeline/integrate.py`, phần parse an toàn và chọn phiên bản trong `pipeline/xmlkit.py`, `requirements.txt`, `.github/workflows/`, `README.md` |
| B – XSD, Schematron & kiểm thử | `contracts/`, `rules/`, `tests/make_samples.py`, `tests/test_samples.py`, `tests/test_evolution.py`, `samples/`, `experiments/academic.dtd`, `experiments/e7/` |
| C – XSLT, Finance & ký số | `xslt/`, `finance_app/`, `pipeline/signing.py`, phần biến đổi trong `pipeline/xmlkit.py`, `tests/test_services.py` |

Phụ trách nghĩa là: viết phần đó, duyệt mọi PR chạm vào nó, và giải thích được nó khi vấn đáp.
Mỗi người vẫn phải giải thích được một phần của người khác (xem `07-phan-cong-lo-trinh.md`).
