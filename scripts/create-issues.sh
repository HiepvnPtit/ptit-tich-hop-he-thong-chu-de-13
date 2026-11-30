#!/usr/bin/env bash
# Tạo nhãn và issue theo docs/huong-dan/07-phan-cong-lo-trinh.md trên repo GitHub hiện tại.
# Cần GitHub CLI đã đăng nhập (gh auth login). Chạy MỘT lần từ thư mục gốc repo:
#   bash scripts/create-issues.sh
# Windows: chạy trong Git Bash. Sau đó giao (assign) từng issue cho đúng người trên GitHub.
set -euo pipefail

label() { gh label create "$1" --color "$2" --description "$3" --force >/dev/null; }
label "A"       "1f77b4" "Phần của A – Tích hợp & Academic"
label "B"       "2ca02c" "Phần của B – XSD, Schematron & kiểm thử"
label "C"       "d62728" "Phần của C – XSLT, Finance & ký số"
label "ca-nhom" "7f7f7f" "Việc cả nhóm làm cùng"
label "mo-rong" "9467bd" "Phần mở rộng – bỏ được nếu trễ"
label "bao-cao" "8c564b" "Báo cáo, slide, demo"
label "loi"     "e377c2" "Lỗi khi cài đặt hoặc chạy"

issue() {  # issue "<tiêu đề>" "<nhãn,nhãn>" "<nội dung>"
  gh issue create --title "$1" --label "$2" --body "$3" >/dev/null
  echo "  + $1"
}
H="Đặc tả: docs/huong-dan/"

echo "Ngày 1–2 → M0"
issue "[Cả nhóm] Viết tay XML Academic + Finance mẫu, chốt hợp đồng (M0)" "ca-nhom" "Đặt ở docs/xml-mau/. ${H}03-hop-dong-du-lieu.md. Xong khi: cả ba đồng ý, hợp đồng đóng băng."
issue "[A] requirements.txt, CI, nhánh develop mặc định, bảo vệ main và develop" "A" "CI chạy khi push và khi mở PR vào develop/main. Xong khi: CI xanh; main chỉ nhận PR (bắt buộc duyệt + CI); develop chặn force push và xóa nhánh."
issue "[B] contracts/common.xsd" "B" "${H}03-hop-dong-du-lieu.md (Kiểu dùng chung)."
issue "[C] finance_app/tariff.xml + kiểm tra bảng ánh xạ trên XML viết tay" "C" "${H}03-hop-dong-du-lieu.md (Biểu phí, Bảng ánh xạ)."

echo "Ngày 3–5 → M1"
issue "[A] pipeline/xmlkit.py: Rejected + parse_safe(); khung integrate.py chế độ files" "A" "${H}02-kien-truc.md (Giao diện). parse_safe chặn DOCTYPE."
issue "[B] contracts/academic.xsd (2.0) và finance.xsd" "B" "${H}03, 04. Xong khi: XML viết tay qua cả hai XSD."
issue "[C] xslt/academic_to_finance.xsl" "C" "${H}03 (Bảng ánh xạ). Xong khi (M1): phiếu mẫu ra 2 dòng, 4 TC, 2.550.000đ, qua finance.xsd."

echo "Ngày 6–8 → M2"
issue "[B] rules/academic.sch, rules/finance.sch; check_xsd(), check_rules()" "B" "${H}04-rang-buoc-3-tang.md. Mỗi assert có id = mã quy tắc."
issue "[B] tests/make_samples.py (V1–V6, W1, A1, X1–X9, R1–R4) + test_samples.py" "B" "${H}05-bo-mau.md. Tổng tiền kỳ vọng tính tay."
issue "[C] load_rates(), academic_to_finance() có OUT_XSD, OUT_RULES" "C" "${H}02-kien-truc.md."
issue "[A] integrate.py: run_report.csv đối chiếu expected.json" "A" "Xong khi (M2): run_report.csv toàn PASS."

echo "Ngày 9–11 → M3"
issue "[A] academic_app: create_db.py (cấu trúc cũ) + API xuất XML; chế độ api; Finance tắt" "A" "${H}02-kien-truc.md (API, Đường ống)."
issue "[C] finance_accept() + Finance API 201/200/400/409 + trang HTML (invoice_to_html.xsl)" "C" "${H}02-kien-truc.md. Kèm tests/test_services.py."
issue "[B] Duyệt PR của A, C; test biên 24/25 TC, 10/11 môn" "B" "Xong khi (M3): 4 phiếu vào Finance qua HTTP; XML sai bị 400 đúng tầng."

echo "Ngày 12–14 → M4"
issue "[B] Phiên bản 2.1 + academic-v3.xsd, mẫu V7, V8, X10–X12, N1, N2, test_evolution.py" "B" "${H}03, 05."
issue "[A] normalize() + tầng VERSION; tách repository/render; ?version= và --version; CSDL cấu trúc mới" "A" "${H}02, 03."
issue "[C] xslt/academic_v3_to_v2.xsl" "C" "${H}03 (Academic 3.0)."
issue "[A] Thí nghiệm E6, E7a" "A" "${H}06-thi-nghiem.md. Ghi dự đoán trước khi chạy."
issue "[B] Thí nghiệm E3, E5, E7b, E7c" "B" "${H}06-thi-nghiem.md. Ghi dự đoán trước khi chạy."
issue "[C] Thí nghiệm E1, E2" "C" "${H}06-thi-nghiem.md. Ghi dự đoán trước khi chạy."

echo "Ngày 15–16 · mở rộng"
issue "[C] Ký số: signing.py, REQUIRE_SIGNATURE, --sign, thí nghiệm E4" "C,mo-rong" "${H}06-thi-nghiem.md (E4). Định dạng XML trước rồi mới ký."
issue "[A/B] Chạy lại toàn bộ README trên máy chưa từng chạy, sửa README" "A,B" "Ghi vào docs/setup-log.md."

echo "Ngày 17–20 → M5"
issue "[A] Báo cáo chương 1, 3 (cùng C), 7 + khai báo AI" "A,bao-cao" "${H}08-bao-cao-demo-van-dap.md."
issue "[B] Báo cáo chương 4, 6" "B,bao-cao" "${H}08-bao-cao-demo-van-dap.md."
issue "[C] Báo cáo chương 3 (cùng A) + lý thuyết XSLT, XML-DSig" "C,bao-cao" "${H}08-bao-cao-demo-van-dap.md."
issue "[Cả nhóm] Slide + ngày 19 đổi vai, tập demo 2 lần bấm giờ" "ca-nhom,bao-cao" "A giảng XSLT, B giảng pipeline, C giảng XSD/Schematron."
issue "[Cả nhóm] Ngày 20: chạy lại trên máy sạch, chốt commit nộp (M5)" "ca-nhom" "git add -f output/run_report.csv output/experiments.md"
echo "Xong."
