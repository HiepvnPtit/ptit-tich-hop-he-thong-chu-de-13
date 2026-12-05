# Thành viên B (Lê Xuân Dũng) · Hợp đồng XML và kiểm thử

## Ba tầng kiểm tra

| Tầng | Câu hỏi | Cách làm và ví dụ |
|---|---|---|
| XSD 1.0 | Cây XML có đúng hình dạng và kiểu không? | `common.xsd` định nghĩa kiểu dùng lại qua `xs:import`. Mỗi môn có 1–6 tín chỉ. X2 ghi 7 nên bị loại. X8 chỉ chứa khoảng trắng, bị loại sau khi `xs:token` chuẩn hóa và `minLength` kiểm tra độ dài. |
| Schematron | Các giá trị trong cùng phiếu có nhất quán không? | E3: từng môn của R1 đều có 5 tín chỉ, tổng 25 vi phạm BR-01. R2 thiếu coreq cho LAB. R3 trỏ tới LAB. R4 nộp khác năm học kỳ. |
| Ứng dụng | Quyết định cần trạng thái nào ngoài XML? | Một hóa đơn vẫn có thể tính đúng theo đơn giá cũ. Finance cần tra biểu phí theo kỳ. Muốn trả 200 hay 409 khi trùng requestId, Finance cần so nội dung với bản đã lưu. |

## Khóa, tham chiếu và thông báo lỗi

Trong `academic.xsd`, mỗi `registration` xác định một phạm vi khóa. Selector chọn các môn trong phiếu. Field lấy giá trị `courseCode`. X4 trùng mã nên vi phạm `xs:key`. Với `coreq`, `xs:keyref` yêu cầu mã được tham chiếu có mặt trong chính phiếu. X5 trỏ tới IS999 nên bị chặn ở XSD. R3 có môn đích thật nhưng môn đích là LAB. BR-03 tra loại môn đích bằng XPath mới phát hiện được lỗi.

BR-02 đặt hai điều kiện trên cùng phần tử `course`: khi kind là LAB phải có coreq, khi là THEORY phải bỏ thuộc tính này. Trong mô hình hợp đồng hiện tại, khai báo thuộc tính của XSD 1.0 áp dụng chung cho mọi thể hiện của kiểu Course. Schematron chọn theo giá trị kind. XSD 1.1 có `xs:assert` cho dạng điều kiện này; dự án chọn bộ xác thực XSD 1.0 của lxml.

Phía Finance, FR-01 kiểm tra số tiền mỗi dòng, FR-02 kiểm tra thứ tự số dòng. FR-03 đối chiếu tập loại môn và hai tổng phụ (tiền, tín chỉ) cho từng loại. FR-04 và FR-05 đối chiếu hai tổng cuối với chi tiết. `check_xsd` trả danh sách lỗi có số dòng; `check_rules` đọc mã assert trong SVRL để giữ các thông báo BR/FR cho pipeline. Có thể chạy riêng bằng `python -m pytest -q tests/test_finance_contract.py`.

## Hai giới hạn bổ sung của phần B

Trong hợp đồng hiện tại, cả LAB và THEORY đều là phần tử course. maxOccurs giới hạn số lần xuất hiện của course, còn BR-05 cần đếm riêng các phần tử có @kind='LAB'. XSD 1.0 không có phép assert để đếm theo điều kiện này. Schematron dùng count(ac:courses/ac:course[@kind='LAB']) <= 2 trên từng registration.

V4 có đúng hai LAB và qua hai tầng. R5 có ba LAB trỏ tới một môn THEORY, tổng 6 tín chỉ, qua XSD rồi dừng đúng BR-05. X13 có tên môn dài 101 ký tự, dừng tại XSD. Bộ schema hiện hành cho các bản 2.0, 2.1 và 3.0 chấp nhận 100 ký tự sau chuẩn hóa khoảng trắng. Bản 2.0 đóng băng dùng làm đối chứng E7 vẫn giữ hợp đồng cũ.

## Phiên bản và thứ tự triển khai

| Bản gửi | Bộ đọc 2.0 cũ | Bộ đọc 2.x mới | Bộ đọc 3.0 | Lý do |
|---|---|---|---|---|
| V2 · 2.0 | Nhận | Nhận | Chặn | fullName, namespace Academic gốc |
| V7 · 2.1 | Chặn | Nhận | Chặn | Cùng namespace, thêm phone tùy chọn và giá trị phiên bản 2.1 |
| V8 · 3.0 | Chặn | Chặn | Nhận | Namespace v3; tách familyName và givenName |

X13 mang nhãn 2.0 và có tên môn dài 101 ký tự: schema cũ nhận, schema mới từ chối. Trước khi nâng bộ đọc, rà soát các nguồn đang gửi tên môn dài 101–150 ký tự và thống nhất tên hợp lệ với bên sở hữu dữ liệu. Sau khi các nguồn đáp ứng giới hạn mới, nâng bộ đọc rồi mới bật bộ phát 2.1. XSD 2.x dùng một kiểu student với phone tùy chọn cho cả hai nhãn phiên bản. Nếu cần cấm nghiêm phone trên phiếu nhãn 2.0, bộ định tuyến phải chọn schema 2.0 đóng băng hoặc bổ sung một quy tắc được nhóm đồng ý. Với 3.0, phải xác thực trước khi chuẩn hóa, rồi kiểm tra lại kết quả 2.1. Ghép họ đệm và tên thành fullName làm mất ranh giới giữa hai trường. Các test C14N so hóa đơn của cùng một phiếu, tự chạy khi có hàm tích hợp của C.

## Dạy chéo 15 phút và demo

- Phút 0–4: mở V2, chỉ namespace, các trường và phạm vi key. Đối chiếu X4, X5.
- Phút 4–8: chạy `python -m experiments.run_experiments`. Dùng R1, R3 để phân biệt giới hạn trên từng giá trị với quan hệ trong cả phiếu.
- Phút 8–11: đọc E5. DTD bắt được loại môn, trường thiếu và giới hạn số môn đã biểu diễn bằng nhóm tùy chọn. XSD còn bắt được kiểu số, ngày giờ, khóa và nội dung rỗng sau chuẩn hóa.
- Phút 11–15: trình bày bảng E7, yêu cầu người nghe chọn thứ tự nâng hệ thống. Kết thúc bằng ví dụ sai đơn giá mà Finance phải tra bên ngoài.
- Demo bước 4 hiện tại: `python -m pytest -v tests/test_samples.py -k sample_contract`. Khi A/C tích hợp, chạy `python -m pipeline.integrate files samples/valid samples/not_wellformed samples/attack samples/version_invalid samples/xsd_invalid samples/rule_invalid --no-send`, mở `output/run_report.csv` và đối chiếu từng tầng.
- Demo bước 6 hiện tại: đọc V2/V7/V8 trong bảng E7. Khi có đủ hai dịch vụ, gửi cùng mã phiếu hợp lệ qua `python -m pipeline.integrate api <mã-phiếu> --version 2.1` rồi `--version 3.0`. Kiểm tra lần đầu 201, lần sau 200 và C14N giống nhau. Đây là tiêu chí nghiệm thu chờ tích hợp.

## Ba câu đổi vai về pipeline của A

1. **Vì sao phải chặn DOCTYPE ngay lúc đọc?** Hợp đồng nghiệp vụ không cần DTD của bên gửi. Parser phải tắt nạp DTD, tắt phân giải thực thể, tắt mạng và từ chối tài liệu có DOCTYPE. W1 sai cú pháp; A1 chứa khai báo vô tác dụng để kiểm tra chính sách.
2. **Vì sao chọn phiên bản theo cả URI và schemaVersion?** Hai bản 2.x dùng chung URI; 3.0 dùng URI riêng. Kiểm tra cặp giá trị trước XSD giúp báo VERSION rõ ràng cho X1, N1, N2. X12 có cặp hợp lệ nhưng cấu trúc sai nên dừng ở XSD.
3. **Nếu Academic đã qua XSD, vì sao vẫn kiểm tra đầu ra?** XSLT tạo cây Finance mới, có thể sai namespace, thiếu trường hoặc tính sai tổng. Pipeline cần OUT_XSD rồi OUT_RULES trước khi gửi; Finance kiểm tra lại và đối chiếu biểu phí khi nhận.
