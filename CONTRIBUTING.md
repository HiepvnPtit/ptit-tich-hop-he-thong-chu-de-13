# Cách làm việc trong repo

## 1. Chuẩn bị máy

- Python 3.10 trở lên, Git, một trình soạn thảo (VS Code).
- Lấy repo về và chuyển sang `develop`:
  ```bash
  git clone https://github.com/HiepvnPtit/ptit-tich-hop-he-thong-chu-de-13.git
  cd ptit-tich-hop-he-thong-chu-de-13
  git checkout develop
  git config user.name "Tên của bạn"        # tên hiện trên commit
  git config user.email "email-github@..."  # email gắn với tài khoản GitHub
  ```
- Tạo môi trường ảo trong thư mục repo:
  ```bash
  python -m venv .venv
  # Windows PowerShell: .venv\Scripts\Activate.ps1     Git Bash / Linux / macOS: source .venv/bin/activate
  ```
- Từ ngày 2, A đưa `requirements.txt` lên; sau đó mọi người chạy `pip install -r requirements.txt`.
- Windows: đặt `PYTHONUTF8=1` để tiếng Việt không lỗi (PowerShell: `$env:PYTHONUTF8="1"`).
- Gặp lỗi gì khi cài thì ghi vào `docs/setup-log.md`.

## 2. Nhánh: `main`, `develop` và nhánh việc

```
nhánh việc (a/..., b/..., c/...) ──PR──► develop ──PR (cuối mỗi mốc)──► main
```

| Nhánh | Dùng để | Ai được đưa thay đổi vào |
|---|---|---|
| `main` | Bản ổn định, đã qua mốc M0–M5; bản nộp bài | **Chỉ qua PR từ `develop`**, cuối mỗi mốc, cả 3 người đồng ý |
| `develop` | Nơi gộp việc hằng ngày; nhánh mặc định của repo | **Mọi thành viên**, qua PR từ nhánh việc |
| `a/...`, `b/...`, `c/...` | Một nhánh cho mỗi issue | Người làm issue đó |

**Làm một việc:**

```bash
git checkout develop && git pull
git checkout -b b/academic-xsd
# ... sửa, commit nhỏ ...
git push -u origin b/academic-xsd
```

Mở PR **vào `develop`** (mặc định đã là `develop`). Điều kiện gộp:

- CI xanh.
- Có **một người khác duyệt** nếu PR chạm vào mã hoặc hợp đồng dữ liệu; PR chỉ sửa `docs/notes/`,
  `docs/setup-log.md`, `docs/van-dap.md` thì tự gộp được.
- Người mở PR tự bấm gộp (Squash and merge) sau khi đủ điều kiện.

**Đẩy thẳng vào `develop`** (không qua nhánh việc) chỉ dùng cho sửa lỗi chính tả trong tài liệu.
Trước khi đẩy luôn `git pull --rebase` để không đè lên việc của người khác.

**Lên `main` (A làm, cuối mỗi mốc):** mở PR `develop → main`, tiêu đề `Mốc M2: ...`, ghi trong mô tả
những gì đã đạt; cả ba duyệt rồi gộp bằng *Create a merge commit* (giữ nguyên lịch sử của `develop`).
Gắn tag cho mốc: `git tag M2 && git push origin M2`.

Commit nhỏ, thông điệp nói rõ làm gì, gợi ý dạng `loại(phạm vi): nội dung`:
`feat(xsd): thêm keyref cho coreq`, `fix(xslt): sai namespace mặc định`, `test(samples): thêm X13`,
`docs(notes): giải thích parse_safe`.

### Thiết lập trên GitHub (A làm một lần, ngày 1)

Vào **Settings** của repo:

1. **Collaborators** → mời B và C (quyền *Write*).
2. **General → Default branch** → chọn `develop`.
3. **General → Pull Requests** → bật *Allow squash merging* và *Allow merge commits*, tắt
   *Allow rebase merging*; bật *Automatically delete head branches* (nhánh việc tự xóa sau khi gộp).
4. **Rules → Rulesets → New branch ruleset**:
   - `main`: *Restrict deletions*, *Block force pushes*, *Require a pull request before merging*
     (1 người duyệt), *Require status checks to pass* – chọn job CI **sau khi** workflow CI đã chạy
     ít nhất một lần (trước đó GitHub chưa có tên job để chọn).
   - `develop`: *Restrict deletions*, *Block force pushes*.
5. Sửa `.github/CODEOWNERS`: bỏ `#` và điền tên GitHub thật của A, B, C.

> Repo **private** trên tài khoản GitHub Free không áp dụng ruleset (GitHub chỉ hiện cảnh báo).
> Khi đó hoặc chuyển repo sang public, hoặc dùng GitHub Education (Pro miễn phí cho sinh viên),
> hoặc cả nhóm tự giữ quy tắc trên.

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
