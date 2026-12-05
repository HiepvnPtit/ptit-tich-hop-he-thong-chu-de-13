# Chủ đề 13 — Kế hoạch bài tập lớn: Tích hợp Academic và Finance bằng XML, XSD, XSLT

Tệp này gộp hai tài liệu Word thành một tệp Markdown để xử lý bằng agent. Ngôn ngữ của nội dung: tiếng Việt.

**Nguồn**

- PART 1 — `Ke-hoach-Chu-de-13-ban-3.docx` (Kế hoạch bài tập lớn, bản 3)
- PART 2 — `Ke-hoach-bai-tap-lon-FastAPI-XML_1.docx` (Kế hoạch tích hợp Academic và Finance bằng FastAPI)

**Ghi chú chuyển đổi**

- Mỗi phần bắt đầu bằng một tiêu đề cấp 1 dạng `# PART n — …`; có thể tách tệp tại các dòng này. Tiêu đề bên trong mỗi phần hạ xuống một cấp (Heading 1 của Word thành `##`).
- Mã nguồn, XML và sơ đồ nằm trong khối code (rào bằng ba dấu backtick) và giữ nguyên từng ký tự, kể cả thụt lề. Nhãn ngôn ngữ của khối code được đoán tự động.
- Bảng chuyển thành bảng GFM (dòng đầu là tiêu đề). Ô có nhiều đoạn được nối bằng `<br>`; mục danh sách trong ô có tiền tố `•`.
- Khung nhấn mạnh (callout) chuyển thành khối trích dẫn `>`.
- Đã bỏ mục lục tự động và chân trang (số trang). Hai tệp nguồn không có hình ảnh, chú thích, ghi chú cuối trang hay thay đổi được theo dõi.
- Nội dung không bị sửa; chỉ thay đổi định dạng. Danh sách đánh số được đánh lại từ 1 cho từng danh sách.

---

<!-- BEGIN PART 1: Ke-hoach-Chu-de-13-ban-3.docx -->

# PART 1 — Ke-hoach-Chu-de-13-ban-3.docx

**Chủ đề 13**

## Tích hợp Academic và Finance bằng XML, XSD và XSLT

Kế hoạch bài tập lớn – bản 3 · Nhóm 3 thành viên · Học phần Nhập môn Tích hợp hệ thống

> **Hiện trạng: phần mã đã xong, phần còn lại là hiểu, viết và trình bày.** Bộ mã `chu-de-13-xml-integration.zip` đã chạy lại từ đầu trên một bản sạch (Linux): 46/46 test qua, 28 mẫu dừng đúng tầng dự kiến, 7 thí nghiệm E1–E7 có kết quả. Các con số trong tài liệu lấy từ lần chạy đó (`output/experiments.md`). Kế hoạch này vì vậy không còn là kế hoạch xây dựng: nó là kế hoạch để **cả ba người làm chủ bộ mã**, chạy được trên máy mình, tự sửa được, rồi viết báo cáo, slide và bảo vệ.

## 0. Đề bài gốc

**Mục tiêu và kiến thức cần trình bày:** XML, Element, Attribute, Namespace, XML Parser, XSD, XSLT; sự khác biệt giữa kiểm tra tính hợp lệ cấu trúc và chuyển đổi định dạng.

**Bài toán:** xây dựng ứng dụng mẫu Academic xuất thông tin đăng ký học phần dưới dạng XML. Viết XSD để kiểm tra cấu trúc, kiểu dữ liệu và các ràng buộc có thể biểu diễn bằng schema. Viết XSLT chuyển đổi tài liệu XML hợp lệ từ cấu trúc Academic sang cấu trúc XML mà Finance yêu cầu.

**Sản phẩm:** tệp XML, XSD, XSLT chạy được; ít nhất 5 tài liệu hợp lệ và 3 không hợp lệ; kết quả validation và XML sau transformation; nêu rõ quy tắc nghiệp vụ nằm ngoài khả năng kiểm tra của XSD.

**Yêu cầu chung của học phần:** demo có trao đổi dữ liệu thật giữa các thành phần (không chỉ là giao diện); ít nhất một tình huống lỗi được kiểm thử; dữ liệu giả lập; ưu tiên mô hình nhỏ, chạy lại được, chứng minh đúng nguyên lý; mỗi thành viên hiểu toàn bộ demo.

| Tiêu chí chấm | Trọng số | Phần của kế hoạch này phục vụ |
| --- | --- | --- |
| Kiến thức lý thuyết, hiểu nguyên lý, so sánh giải pháp | 20% | Mục 4 (ranh giới XSD), thí nghiệm E1–E7, mục 11 |
| Phân tích bài toán, kiến trúc, luồng dữ liệu | 15% | Mục 2, 3 |
| Demo hoạt động, đúng cơ chế tích hợp | 35% | Mục 2, 9 (kịch bản demo) |
| Kiểm thử, minh chứng, chạy lại được | 15% | Mục 5, 6, 7.1, pytest, CI, README |
| Thuyết trình, vấn đáp, mức hiểu từng người | 15% | Mục 7 (làm chủ, bài tự sửa), 8 (giảng chéo), 11 |

## 1. Định hướng: làm sâu, không làm rộng

### 1.1 Đề bài thật sự chấm gì

Academic chỉ là ứng dụng mẫu; Finance chỉ cần là "cấu trúc XML mà Finance yêu cầu". Thứ được chấm là **XML đóng vai trò hợp đồng dữ liệu giữa hai hệ thống**, với ba câu hỏi:

1. **XSD tốt đến đâu:** diễn đạt được những loại ràng buộc nào, có chặt không.
2. **XSD dừng ở đâu:** quy tắc nào XSD không kiểm tra được, vì sao, và nhóm xử lý chúng bằng gì. Đề nhắc ý này hai lần.
3. **Kiểm tra hợp lệ khác chuyển đổi định dạng:** XSD trả lời "có chấp nhận tài liệu này không", XSLT trả lời "biến nó thành gì". XSLT không bao giờ phán xét đúng sai.

Vì vậy bản kế hoạch này "vượt đề" theo **chiều sâu của chính bảy khái niệm trong đề**, và chứng minh từng ý bằng thí nghiệm có số liệu, thay vì thêm hạ tầng.

### 1.2 Ranh giới với các chủ đề khác

15 chủ đề của học phần chia nhau các mảng của tích hợp hệ thống. Làm sâu phần thuộc chủ đề khác vừa tốn công vừa dễ bị hỏi "nhóm đang làm đề nào".

| Nếu làm sâu… | …là đang làm chủ đề | Trong đề 13 chỉ làm đến mức |
| --- | --- | --- |
| Retry, Dead-letter queue | 12 | Finance tắt thì ghi log và giữ XML đầu ra (1 ca lỗi) |
| Lưu thông điệp bền vững, hàng đợi, xử lý lặp | 6, 7 | Finance phân biệt gửi lại cùng nội dung (200) và trùng mã khác nội dung (409) |
| Nhiều định dạng đầu vào, Canonical Model, Content Enricher | 11 | Một định dạng nguồn, một định dạng đích |
| Thiết kế REST, mã trạng thái HTTP | 4 | 2 endpoint chính + xem hóa đơn |
| Hợp đồng dịch vụ WSDL/SOAP | 14 | Không dùng |

### 1.3 Đã xong và còn lại

| Hạng mục | Trạng thái | Ghi chú |
| --- | --- | --- |
| Hợp đồng dữ liệu: common, academic (2.0, 2.1), academic-v3, finance XSD | Xong | Mục 3 |
| Schematron academic.sch (BR-01…04), finance.sch (FR-01…05) | Xong | Mục 4 |
| XSLT: sang Finance, sang HTML, chuẩn hóa v3 → v2 | Xong | Mục 3, 6 |
| Academic và Finance (FastAPI), pipeline, ký số | Xong | Mục 2 |
| 28 mẫu, 46 test, thí nghiệm E1–E7, README | Xong | Mục 5, 6 |
| Chạy trên Windows / máy từng thành viên | **Chưa kiểm chứng** | Mốc M1 |
| CI trên GitHub | **Chưa chạy thật** (mới có tệp cấu hình) | Mốc M1 |
| Mỗi người hiểu và tự sửa được phần của mình | **Chưa** | Mục 7, mốc M2–M3 |
| Báo cáo, slide | **Chưa** | Mục 10, mốc M4 |
| Tập demo, ảnh dự phòng, khai báo công cụ AI | **Chưa** | Mục 9, 13, mốc M5 |

### 1.4 Phạm vi: làm và không làm

> **Về công cụ AI:** toàn bộ mã được viết với hỗ trợ của AI. Trước khi dùng, nhóm cần đọc quy định của học phần về việc này và khai báo trung thực trong báo cáo (mục 13). Đề yêu cầu "mỗi thành viên hiểu toàn bộ demo" và vấn đáp chiếm 15%: nộp mã mà không hiểu là rủi ro lớn nhất của bài.

| Công nghệ | Quyết định | Lý do |
| --- | --- | --- |
| Python, lxml, FastAPI, SQLite | Dùng | Gọn, chạy được trên mọi máy |
| Schematron (lxml.isoschematron) | Dùng | Đúng trọng tâm "quy tắc ngoài XSD" |
| pytest + GitHub Actions | Dùng | Rẻ; phục vụ trực tiếp tiêu chí kiểm thử |
| Ký số XML (signxml) | Mở rộng | Đã có; nếu thiếu thời gian thì chỉ trình bày, không bắt buộc demo |
| Docker Compose | Tùy chọn | Chỉ thêm nếu còn thời gian; cách chạy chính vẫn là pip |
| Portainer | Không | Quản lý container, không liên quan XML; thêm một điểm có thể hỏng khi demo |
| Phân quyền (RBAC, JWT, OAuth) | Không | Ngoài phạm vi đề; nêu trong hướng phát triển |
| RabbitMQ, retry, DLQ | Không | Thuộc chủ đề 6, 7, 12 |
| Giao diện web riêng | Không | Đã có trang HTML sinh bằng XSLT – vừa có giao diện vừa đúng chủ đề |

## 2. Kiến trúc và luồng dữ liệu

```
Academic (FastAPI :5001, SQLite)
  repository.py (SQL → dữ liệu) → render.py (dữ liệu → XML 2.0 / 2.1 / 3.0)
  │ GET /registrations/{id}/xml?version=…  (tự validate trước khi trả)
  ▼
pipeline/integrate.py
  PARSE      parser an toàn                    ─┐
  VERSION    (namespace, schemaVersion)         │
  XSD        XSD của đúng phiên bản đó          │ sai → từ chối,
  NORMALIZE  v3 → v2 bằng XSLT (nếu cần)        │ ghi log, dừng
  RULES      academic.sch (Schematron)          │
  XSLT       academic_to_finance.xsl  ← đơn giá │
             đọc từ finance_app/tariff.xml      │
  OUT_XSD    finance.xsd     (bắt lỗi XSLT)     │
  OUT_RULES  finance.sch     (bắt lỗi XSLT)    ─┘
  [SIGN]     ký số XML (tùy chọn)
  │ POST /invoice-requests  (Content-Type: application/xml)
  ▼
Finance (FastAPI :5002, SQLite)
  PARSE → [SIG] → XSD (finance.xsd) → RULES (finance.sch)
        → APP (đối chiếu biểu phí, trùng mã) → lưu
  201 tạo mới · 200 đã nhận (cùng nội dung)
  400 bị một tầng chặn · 409 trùng mã, khác nội dung
  GET /invoices/{id}        → XML
  GET /invoices/{id}/html   → HTML sinh bằng XSLT thứ hai
```

### 2.1 Mỗi tầng trả lời một câu hỏi

| Tầng | Câu hỏi | Công cụ | Mẫu minh chứng |
| --- | --- | --- | --- |
| PARSE | Có phải XML đúng cú pháp và an toàn? | lxml, parser cấu hình an toàn | W1, A1 |
| VERSION | Tài liệu theo phiên bản hợp đồng nào, hệ thống có hỗ trợ không? | Bảng VERSIONS trong xmlkit.py | X1, N1, N2 |
| XSD | Có đúng hình dạng: cấu trúc, kiểu, khoảng giá trị, khóa? | academic.xsd / academic-v3.xsd / finance.xsd | X2–X12 |
| RULES | Có đúng quy tắc liên quan nhiều phần tử trong cùng tài liệu? | Schematron | R1–R4, E2, E4 |
| APP | Có khớp dữ liệu nằm ngoài tài liệu? | Mã Python + CSDL / tariff.xml | E2, trùng requestId |
| SIG | Có bị sửa trên đường đi, có đúng do Academic gửi? | XML-DSig (signxml) | E4 |
| XSLT | Biến tài liệu đã được chấp nhận thành gì? | academic_to_finance.xsl | V1–V8 |

### 2.2 Ai sở hữu tệp nào

- **Academic** sở hữu `academic.xsd`, `academic.sch`: định nghĩa thế nào là một phiếu đăng ký đúng.
- **Finance** sở hữu `finance.xsd`, `finance.sch`, `tariff.xml`: định nghĩa thế nào là một yêu cầu thu tiền chấp nhận được và giá là bao nhiêu.
- **Lớp tích hợp** (pipeline) sở hữu `academic_to_finance.xsl`: phép ánh xạ giữa hai hợp đồng. Khi một bên đổi định dạng, chỉ sửa XSLT và schema của bên đó, không sửa lõi ứng dụng.
- `common.xsd` là thỏa thuận chung (mã sinh viên, mã môn, học kỳ, tiền VND), được cả hai schema `xs:import`.

## 3. Hợp đồng dữ liệu

### 3.1 Namespace

| Namespace | Prefix | Dùng cho |
| --- | --- | --- |
| http://university.example/common | cm | Kiểu dữ liệu dùng chung (chỉ có kiểu, không có phần tử) |
| http://university.example/academic | ac | Tài liệu phiếu đăng ký |
| http://university.example/finance | (mặc định) | Tài liệu yêu cầu lập phiếu thu |

Cả hai tài liệu có `schemaVersion` cố định (`fixed`) trong XSD: tài liệu phiên bản khác bị chặn ngay ở XSD thay vì được xử lý sai.

### 3.2 XML Academic (nguồn) – mẫu V2

```xml
<?xml version="1.0" encoding="UTF-8"?>
<ac:registration xmlns:ac="http://university.example/academic" schemaVersion="2.0" registrationId="REG-2026-0102"
    semester="2026-1" submittedAt="2026-08-15T09:30:00">
  <ac:student>
    <ac:studentId>SV20260001</ac:studentId>
    <ac:fullName>Nguyễn Văn An</ac:fullName>
    <ac:email>an.nv@example.edu.vn</ac:email>
  </ac:student>
  <ac:courses>
    <ac:course kind="THEORY">
      <ac:courseCode>IS301</ac:courseCode>
      <ac:courseName>Tích hợp hệ thống</ac:courseName>
      <ac:credits>3</ac:credits>
    </ac:course>
    <ac:course kind="LAB" coreq="IS301">
      <ac:courseCode>IS302</ac:courseCode>
      <ac:courseName>Thực hành tích hợp hệ thống</ac:courseName>
      <ac:credits>1</ac:credits>
    </ac:course>
  </ac:courses>
</ac:registration>
```

### 3.3 XML Finance (đích) – kết quả XSLT của V2

```xml
<?xml version='1.0' encoding='UTF-8'?>
<invoiceRequest xmlns="http://university.example/finance" schemaVersion="1.0" requestId="INV-REG-2026-0102" currency="VND">
  <payer>
    <payerId>SV20260001</payerId>
    <payerName>Nguyễn Văn An</payerName>
    <contactEmail>an.nv@example.edu.vn</contactEmail>
  </payer>
  <billingPeriod>2026-1</billingPeriod>
  <issueDate>2026-08-15</issueDate>
  <lineItems>
    <line lineNo="1" itemCode="IS301" kind="THEORY" credits="3" unitPrice="600000" amount="1800000">
      <description>Tích hợp hệ thống</description>
    </line>
    <line lineNo="2" itemCode="IS302" kind="LAB" credits="1" unitPrice="750000" amount="750000">
      <description>Thực hành tích hợp hệ thống</description>
    </line>
  </lineItems>
  <summary>
    <subtotal kind="THEORY" credits="3" amount="1800000"/>
    <subtotal kind="LAB" credits="1" amount="750000"/>
    <totalCredits>4</totalCredits>
    <totalAmount>2550000</totalAmount>
  </summary>
</invoiceRequest>
```

### 3.4 Bảng ánh xạ Academic → Finance

| Academic | Finance | Kiểu biến đổi |
| --- | --- | --- |
| registration/@registrationId | invoiceRequest/@requestId | Thêm tiền tố INV- |
| student/studentId, fullName, email | payer/payerId, payerName, contactEmail | Đổi tên thẻ (template riêng) |
| registration/@semester | billingPeriod | Attribute → element |
| registration/@submittedAt | issueDate | Cắt chuỗi: substring-before(…, 'T') |
| course/courseCode, credits, @kind | line/@itemCode, @credits, @kind | Element → attribute |
| course/courseName | line/description | Sao chép |
| (vị trí môn) | line/@lineNo | position() |
| @kind + tariff.xml | line/@unitPrice | Rẽ nhánh xsl:choose theo tham số |
| (tính toán) | line/@amount | credits × unitPrice |
| (tính toán) | summary/subtotal[@kind] | sum() theo loại môn |
| (tính toán) | totalCredits, totalAmount | Cộng các tổng phụ |
| course/@coreq | (bỏ) | Không cần cho Finance – lọc bỏ |

### 3.5 Element hay attribute

Quy ước của nhóm, cần giải thích được khi vấn đáp: **attribute** cho định danh, phân loại và siêu dữ liệu không có cấu trúc con (`registrationId`, `semester`, `kind`, `coreq`); **element** cho dữ liệu nghiệp vụ có thể cần mở rộng hoặc chứa văn bản dài (`fullName`, `courseName`). Phía Finance chọn ngược lại cho dòng thu (giá trị số là attribute) để minh họa XSLT đổi được cả hai chiều.

### 3.6 Các phiên bản hợp đồng Academic

| Phiên bản | Namespace | Khác gì | XSD | Pipeline xử lý |
| --- | --- | --- | --- | --- |
| 2.0 | .../academic | Bản gốc | academic.xsd | Trực tiếp |
| 2.1 | .../academic | Thêm `phone` không bắt buộc | academic.xsd (nhận cả 2.0 và 2.1) | Trực tiếp; XSLT tự bỏ qua phone |
| 3.0 | .../academic/v3 | `fullName` tách thành `familyName` + `givenName` (phá tương thích) | academic-v3.xsd | Chuẩn hóa về 2.1 bằng academic_v3_to_v2.xsl |

Academic xuất phiên bản nào là do tham số `?version=` (mặc định 2.1). Thêm một phiên bản = thêm một dòng vào bảng `VERSIONS` trong `pipeline/xmlkit.py`, một XSD, và nếu phá tương thích thì thêm một XSLT chuẩn hóa. Chi tiết và bằng chứng ở E7.

## 4. XSD làm được gì và dừng ở đâu

Đây là phần đề hỏi nhiều nhất. Mỗi ràng buộc được xếp vào đúng tầng có thể kiểm tra nó, kèm mẫu minh chứng.

### 4.1 Tầng 1 – XSD 1.0 kiểm tra được

| Ràng buộc | Cấu trúc XSD | Mẫu bị chặn |
| --- | --- | --- |
| Mọi phần tử thuộc namespace Academic | targetNamespace + elementFormDefault="qualified" (thiếu hẳn namespace thì bị chặn sớm hơn ở tầng VERSION) | X1, X12 |
| Số tín chỉ 1–6 | xs:positiveInteger + maxInclusive | X2 |
| Loại môn chỉ THEORY/LAB | xs:enumeration | X3 |
| Không trùng mã môn trong một phiếu | xs:key | X4 |
| coreq phải trỏ tới môn có trong cùng phiếu | xs:keyref | X5 |
| Có đủ và đúng thứ tự studentId, fullName, email | xs:sequence | X6 |
| 1–10 môn mỗi phiếu | minOccurs / maxOccurs | X7 |
| Họ tên không rỗng (kể cả chỉ có khoảng trắng) | xs:token + minLength (xs:string thì chấp nhận rỗng) | X8 |
| Thời điểm nộp đúng định dạng | xs:dateTime | X9 |
| Số điện thoại 0 + 9 chữ số (từ 2.1) | xs:pattern | X11 |
| v3 phải có cả familyName và givenName | xs:sequence trong academic-v3.xsd | X10 |
| Mã SV, mã môn, mã phiếu, học kỳ, email | xs:pattern (trong common.xsd) | – |
| Đúng phiên bản hợp đồng | xs:enumeration 2.0 \| 2.1; v3: fixed="3.0" | N1 |

### 4.2 Tầng 2 – trong tài liệu nhưng XSD 1.0 không diễn đạt được → Schematron

| Mã | Quy tắc | Vì sao XSD 1.0 không làm được |
| --- | --- | --- |
| BR-01 | Tổng tín chỉ một phiếu ≤ 24 | Phải cộng giá trị nhiều phần tử rồi so sánh |
| BR-02 | LAB bắt buộc có coreq; THEORY không được có | Ràng buộc đồng xuất hiện: attribute bắt buộc hay không tùy giá trị attribute khác |
| BR-03 | coreq phải trỏ tới môn loại THEORY | keyref chỉ kiểm tra môn tồn tại, không kiểm tra thuộc tính của môn đó |
| BR-04 | Năm nộp phiếu trùng năm của học kỳ | So sánh hai trường với nhau |
| FR-01 | amount = credits × unitPrice | Phép nhân giữa các attribute |
| FR-02 | lineNo liên tục từ 1 | Phụ thuộc vị trí phần tử |
| FR-03 | Tổng phụ theo loại khớp các dòng | Tổng có điều kiện |
| FR-04, FR-05 | totalAmount, totalCredits khớp các dòng | Tổng trên nhiều phần tử |

> XSD 1.1 có `xs:assert` và `xs:alternative` làm được BR-01…BR-04, nhưng lxml/libxml2 chỉ hỗ trợ XSD 1.0. Muốn dùng XSD 1.1 cần Xerces-J hoặc Saxon-EE (bản trả phí). Schematron chạy được trên lxml vì bản thân Schematron được biên dịch thành XSLT – một điểm hay để trình bày.

Ví dụ BR-02 trong `rules/academic.sch`:

```xml
<pattern id="BR-02-coreq-cooccurrence">
  <rule context="ac:course[@kind='LAB']">
    <assert id="BR-02a" test="@coreq">BR-02: môn thực hành <value-of select="ac:courseCode"/>
      phải khai báo môn lý thuyết đi kèm (thuộc tính coreq).</assert>
  </rule>
  <rule context="ac:course[@kind='THEORY']">
    <assert id="BR-02b" test="not(@coreq)">BR-02: môn lý thuyết … không được có coreq.</assert>
  </rule>
</pattern>
```

### 4.3 Tầng 3 – cần dữ liệu ngoài tài liệu → mã ứng dụng

| Quy tắc | Dữ liệu cần | Xử lý |
| --- | --- | --- |
| Đơn giá đúng biểu phí của học kỳ | tariff.xml của Finance | **Đã cài** trong `finance_accept()` (E2) |
| Không lập hai hóa đơn cho một phiếu | CSDL Finance | **Đã cài**: khóa chính + băm nội dung (200/409) |
| Thông điệp đúng do Academic gửi, không bị sửa | Chứng chỉ của Academic | **Đã cài** (mở rộng): chữ ký số (E4) |
| Tổng tín chỉ cả kỳ ≤ 24 khi sinh viên có nhiều phiếu | Các phiếu khác trong CSDL | Nêu trong báo cáo (xs:unique/key chỉ trong một tài liệu) |
| Đã hoàn thành môn tiên quyết | Kết quả học tập | Nêu trong báo cáo |
| Lớp còn chỗ, không trùng lịch | Dữ liệu thời gian thực, thời khóa biểu | Nêu trong báo cáo |
| Đăng ký trong thời gian mở cổng | Lịch đăng ký, ngày hiện tại | Nêu trong báo cáo |

**Câu kết luận để trình bày:** XSD kiểm tra hình dạng; Schematron kiểm tra ý nghĩa bên trong một tài liệu; ứng dụng kiểm tra những gì cần biết thế giới bên ngoài tài liệu. Ba tầng bổ sung cho nhau, không tầng nào thay được tầng nào (E1–E4 chứng minh).

## 5. Bộ mẫu kiểm thử

Sinh bằng `python tests/make_samples.py`. Thư mục chứa mẫu chính là tầng dự kiến chặn nó. Tổng tiền trong `samples/expected.json` được **tính tay độc lập**, không lấy từ chính XSLT.

| Mẫu | Mô tả | Tầng dừng | Kết quả |
| --- | --- | --- | --- |
| V1 | 1 môn lý thuyết 3 TC | OK | 1.800.000 |
| V2 | Lý thuyết + thực hành (coreq) | OK | 2.550.000 |
| V3 | 4 môn × 6 TC = 24 (biên trên) | OK | 14.400.000 |
| V4 | 10 môn (số môn tối đa) | OK | 11.100.000 |
| V5 | Học kỳ 2026-2, biểu phí khác | OK | 2.640.000 |
| V6 | Tiếng Việt, ký tự & trong tên môn, email có + | OK | 3.600.000 |
| V7 | Phiên bản 2.1, có phone | OK | 2.550.000 |
| V8 | Phiên bản 3.0, tách họ/tên | OK | 1.800.000 |
| W1 | Thẻ không đóng | PARSE | Opening and ending tag mismatch |
| A1 | XXE: thực thể đọc /etc/hostname | PARSE | DOCTYPE bị chặn |
| X1 | Thiếu namespace | VERSION | Không xác định được hợp đồng |
| N1, N2 | schemaVersion 9.0; namespace .../v4 | VERSION | Phiên bản không được hỗ trợ |
| X2–X9 | Mỗi tệp vi phạm đúng một loại ràng buộc (mục 4.1) | XSD | Thông báo lỗi kèm số dòng |
| X10–X12 | v3 thiếu givenName; phone sai mẫu; namespace v3 nhưng cấu trúc v2 | XSD | Thông báo lỗi kèm số dòng |
| R1–R4 | 25 TC; LAB thiếu coreq; coreq trỏ tới LAB; nộp sai năm | RULES | BR-01, BR-02a, BR-03, BR-04 |

Tổng cộng **8 hợp lệ và 20 không hợp lệ** (đề yêu cầu tối thiểu 5 và 3). Kết quả thật khi chạy pipeline trên toàn bộ mẫu: **28 ca, 0 lệch so với kỳ vọng**.

## 6. Thí nghiệm chứng minh nguyên lý

> Bài học thật trong lúc làm: lần đầu sinh mẫu V6, tên môn "Đảm bảo & an toàn thông tin" bị viết `&` trần và parser báo không well-formed. Ký tự `&` phải viết thành `&amp;`.

Chạy `python -m experiments.run_experiments` → `output/experiments.md`. Bảng dưới là kết quả chạy thật (thông báo lỗi được rút gọn).

### E1. Bỏ qua kiểm tra đầu vào: XSLT vẫn chạy

Đưa thẳng các mẫu vốn bị chặn vào XSLT, rồi kiểm tra đầu ra và gửi Finance:

| Mẫu | Đầu ra XSLT | Kiểm tra đầu ra | Finance |
| --- | --- | --- | --- |
| X4 – trùng môn IS301 | totalAmount = 3.600.000 | QUA | **NHẬN** (thu IS301 hai lần) |
| R1 – 25 tín chỉ | totalAmount = 15.000.000 | QUA | **NHẬN** |
| X2 – 7 tín chỉ | totalAmount = 4.200.000 | Chặn (finance.xsd: credits > 6) | Chặn |

**Kết luận:** XSLT không phán xét đúng sai. Một số lỗi đầu vào tự lộ ở đầu ra (X2), nhưng có lỗi sinh ra hóa đơn hoàn toàn hợp lệ mà vẫn sai (X4 thu tiền hai lần). Vì vậy phải validate **trước** khi transform – đầu ra hợp lệ không chứng minh đầu vào đúng.

### E2. XSLT có lỗi: tầng nào bắt được

| Lỗi cài vào XSLT | XSLT báo lỗi? | Pipeline (kiểm tra đầu ra) | Finance |
| --- | --- | --- | --- |
| Gõ sai ac:studentID | Không | Chặn ở OUT_XSD (payerId rỗng) | Chặn ở XSD |
| Quên namespace mặc định Finance | Không | Chặn ở OUT_XSD (No matching global declaration) | Chặn ở XSD |
| Nhầm đơn giá LAB ở dòng chi tiết | Không | Chặn ở OUT_RULES (FR-03 tổng phụ lệch) | Chặn ở RULES |
| Nhầm đơn giá LAB ở mọi chỗ (nhất quán) | Không | **QUA** | Chặn ở APP (đơn giá 600.000 ≠ biểu phí 750.000) |

**Kết luận:** kiểm tra đầu ra bằng hợp đồng của Finance bắt được lỗi của chính XSLT. Lỗi nhất quán nội bộ chỉ bị phát hiện khi đối chiếu dữ liệu ngoài (biểu phí) – minh họa vì sao cần tầng 3.

### E3. Hợp lệ theo XSD nhưng sai nghiệp vụ

| Mẫu | academic.xsd | academic.sch |
| --- | --- | --- |
| R1_25_credits | VALID | Chặn – BR-01: tổng tín chỉ 25, vượt 24 |
| R2_lab_without_coreq | VALID | Chặn – BR-02: IS302 phải khai báo coreq |
| R3_coreq_is_lab | VALID | Chặn – BR-03: coreq của IS308 trỏ tới IS302 (không phải lý thuyết) |
| R4_wrong_year | VALID | Chặn – BR-04: học kỳ 2026-1 nộp năm 2025 |

### E4. Sửa dữ liệu trên đường truyền

| Kịch bản | Finance không yêu cầu chữ ký | Finance yêu cầu chữ ký |
| --- | --- | --- |
| Không sửa | QUA | QUA |
| Chỉ sửa totalAmount = 1 | Chặn – FR-04 (tổng không khớp) | Chặn – SIG (digest mismatch) |
| Sửa nhất quán 3 TC → 1 TC, cập nhật mọi con số | **QUA** | Chặn – SIG |

**Kết luận:** Schematron bắt sửa ẩu; sửa nhất quán qua mọi kiểm tra nội dung, chỉ chữ ký số phát hiện. Chữ ký phải đặt **sau** XSLT vì XSLT tạo tài liệu mới – chữ ký trên bản Academic gốc không còn ý nghĩa với bản Finance.

### E5. DTD và XSD trên cùng bộ mẫu X1–X9

> Bẫy gặp khi làm: định dạng lại XML (pretty print) **sau** khi ký làm chữ ký luôn sai, vì canonicalization (C14N) không bỏ qua khoảng trắng giữa các thẻ. Phải định dạng trước, ký sau.

| Mẫu | Loại ràng buộc | DTD | XSD |
| --- | --- | --- | --- |
| X1 | namespace | chặn\* | chặn |
| X2 | khoảng giá trị | **lọt** | chặn |
| X3 | liệt kê | chặn | chặn |
| X4 | khóa (key) | **lọt** | chặn |
| X5 | tham chiếu (keyref) | **lọt** | chặn |
| X6 | phần tử bắt buộc | chặn | chặn |
| X7 | số lần xuất hiện | **lọt** | chặn |
| X8 | chuỗi không rỗng | **lọt** | chặn |
| X9 | kiểu dateTime | **lọt** | chặn |

DTD lọt 6/9 mẫu. \*DTD chặn X1 chỉ vì so khớp nguyên văn tên `ac:registration`; DTD không hiểu namespace, nên một tài liệu đúng namespace nhưng dùng prefix khác cũng bị DTD từ chối sai.

### E6. Parser: DOM và iterparse

Tệp lô 20.000 phiếu (14 MB), đo trên máy chạy thử:

| Cách đọc | Số phiếu | Thời gian | Bộ nhớ đỉnh |
| --- | --- | --- | --- |
| DOM – etree.parse (nạp cả cây) | 20.000 | ≈ 0,3–0,4 s | ≈ 161 MB |
| iterparse + clear() (đọc theo luồng, kiểu SAX) | 20.000 | ≈ 0,25 s | ≈ 41 MB |

DOM tiện truy vấn bằng XPath nhưng tốn bộ nhớ theo kích thước tệp; đọc theo luồng giữ bộ nhớ gần như cố định. Con số sẽ khác trên máy của nhóm – ghi lại số của chính mình.

### E7. Khi CSDL và hợp đồng thay đổi

#### E7a. Đổi cấu trúc CSDL

Cũ: một bảng `students(full_name, email)`. Mới: `students(family_name, given_name)` và bảng mới `contacts(kind, value)`. Chỉ `academic_app/repository.py` và `create_db.py` phải sửa.

| Phiếu | XML 2.0 từ CSDL cũ so với CSDL mới (C14N) | totalAmount |
| --- | --- | --- |
| REG-2026-0001 | Giống hệt | 2.550.000 |
| REG-2026-0002 | Giống hệt | 3.600.000 |
| REG-2026-0003 | Giống hệt | 1.800.000 |
| REG-2026-0004 | Giống hệt | 2.640.000 |

#### E7b. Thêm trường không bắt buộc (2.1)

| Kiểm tra | Kết quả |
| --- | --- |
| 6 mẫu 2.0 cũ với academic.xsd mới | 6/6 chấp nhận |
| Phiếu 2.1 có phone với academic.xsd mới | Chấp nhận |
| Phiếu 2.1 với academic.xsd 2.0 đóng băng (bên nhận chưa nâng cấp) | **Từ chối**: phone is not expected |
| XML Finance từ bản 2.0 và 2.1 của cùng phiếu | Giống hệt (XSLT bỏ qua phone) |

**Kết luận:** thêm trường không bắt buộc tương thích ngược nhưng không tương thích xuôi. Thứ tự triển khai: bên nhận nâng cấp trước, bên gửi bật phiên bản mới sau.

#### E7c. Thay đổi phá tương thích (3.0)

| Kiểm tra | Kết quả |
| --- | --- |
| Phiếu 3.0 với academic.xsd (dòng v2) | **Từ chối** – namespace khác, không thể bị nhầm là v2 |
| Phiếu 3.0 với academic-v3.xsd | Chấp nhận |
| Pipeline: v3 XSD → chuẩn hóa về 2.1 → lõi cũ → Finance | QUA, 2.550.000 |
| XML Finance từ bản 3.0 so với bản 2.1 | Giống hệt; gửi lại qua HTTP thì Finance trả 200 "đã nhận" |
| X10, X12 / N1 | Chặn ở XSD / chặn ở VERSION |

**Kết luận:** phiên bản phá tương thích dùng namespace mới và XSD riêng. Pipeline nhận diện phiên bản, kiểm tra bằng đúng XSD của nó, rồi chuẩn hóa về phiên bản lõi, nên Schematron và XSLT chính không phải viết lại. Cái giá: chiều 3.0 → 2.1 gộp họ và tên làm một. Khi lõi chuyển hẳn sang v3 thì đảo chiều bộ chuyển.

## 7. Phân công: mỗi người làm chủ một mảng

Vì mã đã có, việc của mỗi người không còn là viết mới mà là **làm chủ**: chạy được, giải thích được từng dòng quan trọng, tự sửa được không cần AI, và viết phần báo cáo tương ứng. Mỗi người cũng phải giải thích được một mảng của người khác (dòng cuối).

|  | A – Tích hợp & Academic | B – XSD, Schematron & kiểm thử | C – XSLT, Finance & ký số |
| --- | --- | --- | --- |
| Tệp làm chủ | academic_app/\* (create_db, repository, render, app), pipeline/integrate.py, parse_safe() và normalize() trong xmlkit.py, README, CI | contracts/\*.xsd, rules/\*.sch, tests/make_samples.py, test_samples.py, test_evolution.py, experiments/academic.dtd, experiments/e7/\* | xslt/\*.xsl (cả bộ chuẩn hóa v3), finance_app/\*, tariff.xml, pipeline/signing.py, tests/test_services.py |
| Thí nghiệm trình bày | E6, E7a, kịch bản Finance tắt | E3, E5, E7b, E7c (chủ trì E7) | E1, E2, E4 |
| Lý thuyết trong báo cáo | XML, element/attribute, well-formed, parser DOM/SAX, kiến trúc | Namespace, XSD, ranh giới XSD, Schematron, DTD/XSD/RELAX NG, phiên bản hợp đồng | XSLT/XPath, validate vs transform, XML-DSig và C14N, XML vs JSON |
| Phải giải thích được phần của | C: vì sao kiểm tra đầu ra; mã 200/409 | A: luồng pipeline, parser chặn XXE, chọn phiên bản | B: xs:key/keyref; vì sao BR-02 không viết được bằng XSD |

### 7.1 Bài tự sửa (không dùng AI)

Mỗi người làm các thay đổi dưới đây trên nhánh riêng, tự viết test, mở pull request cho một người khác duyệt. Đây là bằng chứng tốt nhất cho tiêu chí "mức hiểu từng người" và là chất liệu thật để trả lời vấn đáp.

| Người | Thay đổi phải tự làm | Xong khi |
| --- | --- | --- |
| A | 1) Thêm bảng `faculties` và cột `faculty_code` vào `students`, giữ XML xuất ra không đổi.<br>2) Thêm tùy chọn `--out-dir` cho `pipeline/integrate.py`.<br>3) Chạy mẫu A1 với parser mặc định của lxml và giải thích khác biệt với `parse_safe()`. | test_evolution vẫn xanh; có test mới cho `--out-dir` |
| B | 1) Thêm quy tắc BR-05 "tối đa 2 môn LAB mỗi phiếu" vào academic.sch, mẫu R5 và kỳ vọng.<br>2) Thêm ràng buộc `courseName` tối đa 100 ký tự, mẫu X13.<br>3) Giải thích vì sao BR-05 không viết được bằng XSD 1.0. | test_samples xanh với 30 mẫu |
| C | 1) Đổi đơn giá học kỳ 2026-2 trong tariff.xml, cập nhật kỳ vọng V5, chỉ ra Finance từ chối hóa đơn tính theo giá cũ.<br>2) Thêm cột "Mã SV" vào trang HTML hóa đơn.<br>3) Cài một lỗi vào XSLT và dự đoán trước tầng nào sẽ bắt, rồi chạy để kiểm chứng. | test_services xanh; dự đoán ở mục 3 đúng |

## 8. Lộ trình và mốc nghiệm thu

Tính theo ngày kể từ khi bắt đầu dùng bản kế hoạch này; co giãn theo hạn nộp thật của học phần, nhưng giữ thứ tự các mốc.

| Ngày | Việc | Nghiệm thu |
| --- | --- | --- |
| 1–2 | Mỗi người chạy lại toàn bộ README trên máy mình, ghi lại mọi lỗi gặp phải. A đưa mã lên GitHub, bật CI. Cả nhóm đọc quy định học phần về dùng AI. | **M1:** 46 test xanh trên cả 3 máy; CI xanh trên GitHub; mỗi người có số liệu E6 của máy mình. |
| 3–6 | Đọc hiểu phần mình theo mục 7. Mỗi người viết 1–2 trang ghi chú giải thích (sẽ thành chương 5 báo cáo). Ngày 6: buổi giảng chéo, mỗi người giảng phần mình 15 phút, hai người kia hỏi. | **M2:** mỗi người trả lời được các câu mục 11 thuộc phần mình mà không xem tài liệu. |
| 7–9 | Bài tự sửa (mục 7.1) trên nhánh riêng; pull request; duyệt chéo. | **M3:** 3 pull request được gộp, CI xanh, có test mới. |
| 10–13 | Viết báo cáo (mục 10) và slide từ bằng chứng thật: output/experiments.md, run_report.csv, ảnh chụp. | **M4:** báo cáo đủ chương; mỗi bảng/hình ghi rõ đầu vào, lệnh chạy và điều nó chứng minh. |
| 14 | Đổi vai (A giảng XSLT, B giảng pipeline, C giảng XSD/Schematron). Tập demo 2 lần, bấm giờ. Một người chạy lại trên máy sạch chỉ bằng README. Chốt bản nộp. | **M5:** mã, báo cáo, slide, README, output/ cùng một commit; khai báo AI đã có trong báo cáo. |

**Nếu trễ:** bỏ bài tự sửa số 2 và 3 của mỗi người trước; giữ bài số 1, vì đó là bằng chứng hiểu mã. Không bỏ buổi giảng chéo.

## 9. Kịch bản demo 7 phút

1. (30 s) Sơ đồ mục 2: hai hệ thống, các hợp đồng, các tầng kiểm tra. – A
2. (1 phút) `/docs` của Academic, gọi REG-2026-0001 → XML 2.1. Chỉ ra namespace, element/attribute, coreq, phone. – A
3. (1 phút) Pipeline chế độ api cho 4 phiếu → Finance 201; mở `/invoices/INV-REG-2026-0001/html`. – A
4. (1 phút 30) Pipeline chế độ files trên toàn bộ mẫu; chỉ một dòng PARSE, VERSION, XSD, RULES; run_report.csv: 28 ca, 0 lệch. – B
5. (1 phút 30) E1 và E3: "XSLT không phán xét", "hợp lệ chưa chắc đúng". – C, B
6. (1 phút) E7: chạy lại cùng phiếu với `--version 3.0` → Finance trả 200 "đã nhận", vì hóa đơn giống hệt. – B
7. (30 s) Tắt Finance, chạy lại → SEND_FAILED, XML vẫn được giữ. – C

Chuẩn bị sẵn ba cửa sổ terminal, Finance với CSDL mới, và ảnh chụp dự phòng cho từng bước.

## 10. Cấu trúc báo cáo

| Chương | Nội dung | Tiêu chí | Người viết |
| --- | --- | --- | --- |
| 1. Bài toán | Hai hệ thống, vì sao cần hợp đồng dữ liệu, phạm vi và ranh giới với chủ đề khác | 15% | A |
| 2. Kiến thức | 7 khái niệm của đề; validate vs transform; so sánh XML/JSON, XSD/DTD/RELAX NG, XSD 1.0/1.1, XSLT/mã Python | 20% | Cả ba theo mục 7 |
| 3. Thiết kế | Kiến trúc, luồng, hợp đồng, bảng ánh xạ, element/attribute, ai sở hữu tệp nào, phiên bản hợp đồng | 15% | A, C |
| 4. Ranh giới XSD | Mục 4 của tài liệu này, kèm mẫu minh chứng | 20% | B |
| 5. Triển khai | Trích mã quan trọng có giải thích (từ ghi chú của mốc M2), không dán toàn bộ | 35% | Mỗi người phần mình |
| 6. Kiểm thử | Ma trận 28 mẫu, run_report.csv, 46 test, CI, E1–E7, bài tự sửa | 15% | B (chính), A, C |
| 7. Kết luận | Đạt được gì, hạn chế, hướng phát triển; **khai báo công cụ AI** (mục 13) | – | A |

## 11. Câu hỏi vấn đáp nên chuẩn bị

| Câu hỏi | Ý trả lời |
| --- | --- |
| Vì sao không để Finance tự kiểm tra rồi bên gửi khỏi cần validate? | E1: XSLT trên dữ liệu sai vẫn tạo hóa đơn hợp lệ (thu trùng). Lỗi đầu vào phải chặn ở nơi hiểu đầu vào – phía Academic. Finance vẫn kiểm tra lại vì không tin bên gửi. |
| Valid khác well-formed thế nào? | Well-formed: đúng cú pháp (W1). Valid: well-formed và tuân theo schema (X2–X12). A1 là well-formed nhưng bị chặn vì lý do an toàn. |
| Vì sao BR-02 không viết được bằng XSD? | Đó là ràng buộc đồng xuất hiện; XSD 1.0 không cho attribute bắt buộc tùy theo giá trị attribute khác. XSD 1.1 có xs:alternative/xs:assert nhưng lxml không hỗ trợ. |
| keyref đã kiểm tra coreq rồi, sao còn BR-03? | keyref chỉ đảm bảo môn được trỏ tới tồn tại trong phiếu, không biết môn đó là THEORY hay LAB. |
| Schematron chạy trên lxml bằng cách nào? | Schematron được biên dịch thành một XSLT; XSLT đó chạy trên tài liệu và sinh báo cáo SVRL. |
| Vì sao xs:token thay vì xs:string cho họ tên? | xs:string chấp nhận chuỗi rỗng và chuỗi toàn khoảng trắng; xs:token chuẩn hóa khoảng trắng rồi mới áp minLength (X8). |
| Namespace dùng để làm gì trong demo? | Tách từ vựng của hai hệ thống; X1 thiếu namespace bị chặn; E2 quên namespace mặc định trong XSLT thì đầu ra không khớp finance.xsd. |
| Vì sao chữ ký đặt sau XSLT? | XSLT tạo tài liệu mới nên chữ ký trên bản nguồn không áp cho bản đích. Muốn chứng minh nguồn gốc dữ liệu gốc thì phải gửi kèm bản gốc đã ký. |
| Gửi lại cùng phiếu thì sao? | Cùng nội dung (so bằng băm C14N) trả 200, không tạo hóa đơn thứ hai; cùng mã khác nội dung trả 409. |
| Khi nào nên dùng DOM, khi nào đọc theo luồng? | E6: DOM tiện cho XPath/XSLT trên tài liệu vừa phải; tệp lô lớn đọc theo luồng để giữ bộ nhớ ổn định. |
| Vì sao không dùng JSON? | JSON gọn hơn nhưng không có namespace, JSON Schema và công cụ biến đổi chuẩn kém phổ biến hơn trong tích hợp doanh nghiệp; nhóm chọn XML vì đề yêu cầu và vì cần XSD/XSLT. |
| Đơn giá ai quyết định? | Finance (tariff.xml). Pipeline đọc để truyền tham số XSLT, nhưng Finance vẫn đối chiếu lại (E2 dòng cuối). |
| Thêm một trường mới vào phiếu thì sửa những gì? | Không bắt buộc: thêm phần tử minOccurs="0" và một giá trị schemaVersion, sửa render.py; XSLT và Finance giữ nguyên (E7b). Bắt buộc hoặc đổi tên: phiên bản mới (E7c). |
| Vì sao bên nhận phải nâng cấp trước? | XSD 2.0 cũ là schema đóng, từ chối phần tử lạ (E7b). Bên nhận chấp nhận 2.0 và 2.1 trước, rồi bên gửi mới bật 2.1. |
| Vì sao v3 dùng namespace mới? | Để tài liệu v3 không bao giờ bị nhầm là v2, và pipeline chọn đúng XSD chỉ bằng cách nhìn phần tử gốc. |
| CSDL đổi thì XSD có phải đổi không? | Không, nếu hợp đồng không đổi. Chỉ repository.py biết cấu trúc bảng (E7a: 4/4 phiếu ra XML giống hệt). |
| Chuẩn hóa v3 về v2 có mất gì? | Mất ranh giới giữa họ và tên khi gộp thành fullName. Khi lõi chuyển sang v3 thì đảo chiều bộ chuyển. |
| Phần nào do AI viết, nhóm đã kiểm tra lại thế nào? | Trả lời đúng như khai báo ở báo cáo: chạy lại trên máy mình, giảng chéo, bài tự sửa không dùng AI (mục 7.1). |

## 12. Hạn chế và hướng phát triển

- **Hạn mức tín chỉ cả kỳ**, môn tiên quyết, sĩ số, lịch học: cần dữ liệu ngoài tài liệu, mới nêu trong báo cáo.
- **XSD 1.1** (Xerces-J/Saxon-EE) để đưa BR-01…BR-04 vào schema, so sánh với Schematron.
- **Lõi vẫn ở v2:** tài liệu v3 bị chuẩn hóa về v2 và mất ranh giới họ/tên; bước tiếp theo là chuyển lõi sang v3 và viết bộ chuyển v2 → v3.
- **Hàng đợi và thử lại** khi Finance tắt (hiện chỉ giữ XML và ghi log) – thuộc chủ đề 6, 12.
- **Quản lý khóa thật**: chứng chỉ do CA cấp thay cho chứng chỉ tự ký.
- **Xác thực, phân quyền, đóng gói triển khai** (API key, mTLS, Docker, Portainer) – ngoài phạm vi đề.

## 13. Danh sách kiểm tra trước khi nộp

- README chạy được trên máy sạch bởi một người không viết phần đó.
- `python -m pytest -q` xanh (46 test + test của bài tự sửa); CI trên GitHub xanh.
- `output/run_report.csv` mọi dòng PASS; `output/experiments.md` có E1–E7.
- Ít nhất 5 mẫu hợp lệ, 3 không hợp lệ (hiện có 8 và 20).
- Báo cáo có bảng 3 tầng ràng buộc và trả lời rõ "quy tắc nào nằm ngoài XSD, vì sao".
- Mỗi người trả lời được ít nhất 3 câu ở mục 11 thuộc phần **của người khác**.
- Đã đọc quy định học phần về công cụ AI; báo cáo ghi rõ phần nào có hỗ trợ của AI và nhóm đã kiểm tra lại thế nào.
- Không có dữ liệu cá nhân thật; khóa ký là khóa demo, không đưa lên Git.

## Phụ lục A. Lệnh chạy lại

```bash
pip install -r requirements.txt
python tests/make_samples.py                      # 28 mẫu
python academic_app/create_db.py
python -m pipeline.signing                        # chỉ cần nếu dùng ký số
```

```bash
python -m uvicorn academic_app.app:app --port 5001   # cửa sổ 1
python -m uvicorn finance_app.app:app --port 5002    # cửa sổ 2 (REQUIRE_SIGNATURE=1 để bắt buộc ký)
```

```bash
python -m pipeline.integrate files samples/valid samples/not_wellformed samples/xsd_invalid samples/version_invalid samples/rule_invalid samples/attack
python -m pipeline.integrate api REG-2026-0001 REG-2026-0002 REG-2026-0003 REG-2026-0004 REG-9999
python -m pipeline.integrate api REG-2026-0001 --version 3.0
python -m experiments.run_experiments
python -m pytest -q
```

## Phụ lục B. Lỗi thường gặp

| Hiện tượng | Nguyên nhân / cách xử lý |
| --- | --- |
| REJECT VERSION: không hỗ trợ namespace=None | Tài liệu thiếu namespace, hoặc dùng phiên bản không có trong bảng VERSIONS |
| No matching global declaration available for the validation root | Sai namespace so với XSD; trong XSLT thường do quên xmlns mặc định của Finance |
| XSLT chạy nhưng thiếu dòng hoặc giá trị rỗng | XPath thiếu prefix ac: hoặc gõ sai tên thẻ – XSLT không báo lỗi (E2) |
| 422 khi gọi Academic | Tham số version không phải 2.0, 2.1 hoặc 3.0 |
| 422 "JSON decode error" khi thử Finance bằng Postman | Thiếu header Content-Type: application/xml |
| Finance trả 409 khi chạy lại demo | CSDL cũ còn dữ liệu khác nội dung; xóa finance_app/finance.db để làm lại từ đầu |
| Chữ ký luôn sai | Định dạng lại XML sau khi ký; phải định dạng trước, ký sau |
| xmlParseEntityRef: no name | Ký tự & chưa được viết thành &amp; |
| Tiếng Việt lỗi trên Windows | Đặt PYTHONUTF8=1 (PowerShell: $env:PYTHONUTF8="1") |

<!-- END PART 1 -->

---

<!-- BEGIN PART 2: Ke-hoach-bai-tap-lon-FastAPI-XML_1.docx -->

# PART 2 — Ke-hoach-bai-tap-lon-FastAPI-XML_1.docx

### Chủ đề 13. Tích hợp ứng dụng sử dụng XML, XSD và XSLT

**1. Mục tiêu và kiến thức cần trình bày:**  XML, Element, Attribute, Namespace, XML Parser, XSD (XML Schema Definition), XSLT (Extensible Stylesheet Language Transformations); sự khác biệt giữa kiểm tra tính hợp lệ cấu trúc và chuyển đổi định dạng.

**2. Bài toán và yêu cầu thực hiện:**  Xây dựng ứng dụng mẫu Academic xuất thông tin đăng ký học phần dưới dạng XML. Viết XSD để kiểm tra cấu trúc, kiểu dữ liệu và các ràng buộc có thể biểu diễn bằng schema. Viết XSLT chuyển đổi tài liệu XML hợp lệ từ cấu trúc Academic sang cấu trúc XML mà Finance yêu cầu.

**3. Sản phẩm và kết quả cần đạt:**  Nộp tệp XML, XSD và XSLT có thể chạy; chuẩn bị ít nhất năm tài liệu XML hợp lệ và ba tài liệu không hợp lệ; ghi kết quả validation và dữ liệu XML sau transformation. Nêu rõ quy tắc nghiệp vụ nằm ngoài khả năng kiểm tra của XSD nếu có.

## Kế hoạch tích hợp Academic và Finance bằng FastAPI

*Kế hoạch thực hiện bài tập lớn cho nhóm 3 thành viên · Học phần Nhập môn Tích hợp hệ thống*

Nhóm ba thành viên triển khai trong bốn tuần. Phần kế hoạch dưới đây xác định đầu việc, điểm bàn giao và cách nghiệm thu. Các mục kỹ thuật phía sau cung cấp dữ liệu mẫu và mã tham khảo để nhóm triển khai. Các giá trị kỳ vọng cần được đối chiếu với kết quả chạy thực tế.

### Lộ trình triển khai và các lần nghiệm thu

Đọc lộ trình trước khi chia việc. Mục 3 là đặc tả dùng chung. Mục 4, 5 và 6 là hướng dẫn thực hành theo vai trò. Mục 7 đến 10 dùng khi ghép hệ thống và chuẩn bị bảo vệ.

### Ngày 1–2 • Chốt phạm vi và dữ liệu

A vẽ quan hệ sinh viên – phiếu – chi tiết – học phần. B ghi kiểu, bắt buộc, số lần xuất hiện và ví dụ sai cho từng trường. C viết tay XML Finance cho REG-2026-0001. Kết thúc bằng việc cả ba ký nhận cùng một phiên bản hai XML mẫu. Nếu đổi tên trường, người đề xuất phải cập nhật bảng ánh xạ và báo cho cả hai người còn lại.

### Ngày 3–5 • Kiểm tra một lát cắt hoàn chỉnh

A xuất phiếu từ SQLite; B xác nhận XML đó qua XSD và một bản có 7 tín chỉ bị từ chối; C chạy XSLT trên chính phiếu A xuất. Nghiệm thu M1 bằng hai dòng thu, 4 tín chỉ và 2.550.000 đồng. Nếu thiếu dòng, kiểm tra namespace và XPath trước khi sửa phép tính.

### Ngày 6–8 • Bàn giao hai API độc lập

A chạy Academic trên cổng 5001 và giao URL cùng mã phiếu mẫu. C khởi động Finance trên cổng 5002 với CSDL thử riêng. B gọi trực tiếp từng API, lưu status, Content-Type và body; thử mã nguồn không tồn tại, XML đúng và XML hỏng. Người nhận bàn giao phải lặp lại được các thao tác từ README.

### Ngày 9–10 • Ghép hệ thống thật

A ghép GET → parse → XSD → nghiệp vụ → XSLT → POST. B đưa vào một mẫu lỗi tại mỗi tầng. C đối chiếu bản ghi sau POST. M2 đạt khi cùng mã phiếu có mặt trong XML nguồn, log chuyển đổi và mã INV tương ứng trong Finance. Gửi lần hai phải trả 409 và số bản ghi vẫn bằng một.

### Ngày 11–13 • Đối chiếu từng ca

B lập bảng gồm mã ca, điều kiện đầu, đầu vào, bước dự kiến, số tiền kỳ vọng, kết quả thực tế, đường dẫn minh chứng, người xác nhận. C kiểm tra từng dòng học phí trước khi kiểm tra tổng. A chạy lại lỗi bằng đúng đầu vào đã lưu. Mỗi lần sửa phải chạy lại ca từng lỗi và ít nhất một phiếu hợp lệ.

### Ngày 14–15 • Kiểm tra khả năng phục hồi

B dừng Finance, A chạy phiếu và giữ XML đầu ra. C bật lại dịch vụ, gửi lại đúng requestId, rồi kiểm tra số bản ghi. Khi client hết thời gian chờ, kiểm tra CSDL trước khi kết luận giao dịch thất bại. M3 đạt khi một thành viên khác chạy được cả luồng thành công và luồng lỗi trên bản dự án mới.

### Ngày 16–18 • Viết báo cáo từ bằng chứng

A viết kiến trúc và dùng mã phiếu để nối ảnh truy vấn nguồn với log. B giải thích một lỗi parser, một lỗi XSD và một vi phạm nghiệp vụ. C đặt XML nguồn và đích cạnh nhau, tô dấu dòng tiền và ghi phép tính tay. Cả nhóm rà từng hình, ghi rõ đầu vào, thao tác và điều hình đó chứng minh.

### Ngày 19–20 • Duyệt bài và nộp

Ngày 19 đổi vai thuyết trình: A giải thích XPath, B giải thích HTTP 409, C giải thích XSD. Đánh dấu phần chưa trả lời được để người phụ trách hướng dẫn lại. Ngày 20 chạy demo từ dữ liệu giả mới, mở lại các tệp minh chứng và chốt bản nộp. M4 đạt khi bộ mã, báo cáo, slide, README và kết quả thử đều thuộc cùng phiên bản.

### Hợp đồng HTTP và cách kiểm chứng bằng FastAPI

Academic • GET /registrations/{reg_id}/xml. Thành công trả 200, thân phản hồi là byte XML UTF-8 và Content-Type application/xml. Kiểm tra phần tử gốc bằng namespace, đối chiếu số course với số dòng truy vấn. Mã phiếu không tồn tại trả 404.

Finance • POST /invoice-requests. Gửi byte XML với Content-Type application/xml. Khai báo Body(media_type="application/xml") giúp giao diện /docs mô tả đúng đầu vào. Hàm nhận kiểm tra namespace, mã phiếu, người nộp, kỳ và tổng tiền trước khi ghi CSDL. Body trống có thể bị FastAPI trả 422 trước khi vào hàm; kiểm thử tách biệt với XML có nội dung nhưng sai cú pháp, trả 400.

Kiểm tra hợp đồng • Mỗi dịch vụ có /docs và /openapi.json riêng. A đối chiếu khai báo phản hồi XML của GET; C kiểm tra POST hiển thị application/xml và mã thành công 201. B gửi cùng một nội dung qua HTTP và qua chương trình tích hợp để phân biệt lỗi API với lỗi chuyển đổi.

Kiểm tra đồng thời • Trên CSDL thử mới, gửi hai yêu cầu cùng requestId. Kỳ vọng tập mã phản hồi là 201 và 409, truy vấn COUNT(\*) theo mã phải bằng 1. Khóa chính trong CSDL bảo vệ thao tác ghi kể cả khi hai yêu cầu đến sát nhau.

Biên nghiệp vụ • Mẫu 4 môn khác mã × 6 tín chỉ lý thuyết phải qua và có tổng 14.400.000 đồng. Mẫu 5 môn khác mã × 5 tín chỉ phải dừng ở bước nghiệp vụ. Mã mẫu hiện tính trên từng phiếu; nếu một sinh viên có nhiều phiếu trong kỳ, kiểm tra hạn mức cả kỳ cần cộng dữ liệu các phiếu liên quan và xử lý trường hợp cập nhật đăng ký.

Quản lý bằng chứng • Tách dữ liệu chạy lần đầu và chạy lại. Mỗi lượt ghi phiên bản mã nguồn, mã ca, requestId, tổng kỳ vọng, trạng thái nhận và vị trí XML. Khi thử gửi trùng, giữ nguyên CSDL giữa hai lần gửi. Khi thử một giao dịch mới, dùng bản CSDL thử riêng để tránh lẫn với lịch sử demo.

### 1. Tổng quan chủ đề

#### 1.1 Bài toán cần giải

Hai hệ thống độc lập cần trao đổi thông tin: **Academic** (quản lý đăng ký học phần) và **Finance** (quản lý thu học phí). Mỗi hệ thống tổ chức dữ liệu theo cách riêng nên không thể nối trực tiếp với nhau. Giải pháp theo đề bài:

1. Academic xuất thông tin đăng ký học phần của sinh viên ra **XML**.
2. **XSD** kiểm tra tài liệu có đúng cấu trúc, kiểu dữ liệu và các ràng buộc hay không.
3. **XSLT** chuyển tài liệu hợp lệ từ cấu trúc của Academic sang cấu trúc mà Finance yêu cầu (một yêu cầu lập phiếu thu học phí).

XML, XSD và XSLT đóng vai trò “hợp đồng” và “bộ chuyển đổi” giữa hai hệ thống. Khi một bên đổi định dạng, chỉ cần sửa XSD hoặc XSLT mà không phải sửa phần lõi của ứng dụng.

#### 1.2 Kiến thức cần trình bày (phần lý thuyết chiếm 20% điểm)

| Khái niệm | Giải thích ngắn | Thể hiện trong demo |
| --- | --- | --- |
| Element, Attribute | Element là thẻ chứa dữ liệu hoặc thẻ con; attribute là thuộc tính gắn trong thẻ mở, thường dùng cho định danh và siêu dữ liệu | `<ac:course kind="LAB">`: `course` là element, `kind` là attribute |
| Namespace | Gắn tên miền (URI) cho thẻ để tránh trùng tên giữa các hệ thống | Academic: `http://university.example/academic`; Finance: `http://university.example/finance` |
| XML Parser | Chương trình đọc XML, kiểm tra cú pháp và dựng cây dữ liệu (DOM: nạp cả cây; SAX: đọc theo luồng sự kiện) | `lxml` (dựa trên libxml2); XML sai cú pháp bị parser từ chối ngay |
| Well-formed | XML đúng cú pháp: thẻ đóng mở khớp nhau, có đúng một phần tử gốc, thuộc tính có dấu nháy | File `I1_not_wellformed.xml` |
| Valid | XML vừa well-formed vừa tuân theo một schema (ở đây là XSD) | 5 file hợp lệ và các file vi phạm XSD |
| XSD | Ngôn ngữ mô tả cấu trúc, kiểu dữ liệu và ràng buộc của tài liệu XML | `academic.xsd` |
| XSLT | Ngôn ngữ biến đổi một tài liệu XML thành tài liệu XML (hoặc HTML, text) khác, dựa trên XPath | `academic_to_finance.xsl` |

#### 1.3 Phân biệt kiểm tra hợp lệ và chuyển đổi định dạng

Đây là ý mà đề bài yêu cầu nêu rõ, nên cần có một bảng so sánh trong báo cáo:

| Tiêu chí | XSD (kiểm tra hợp lệ) | XSLT (chuyển đổi) |
| --- | --- | --- |
| Câu hỏi trả lời | “Tài liệu này có được chấp nhận không?” | “Làm sao biến tài liệu này thành định dạng khác?” |
| Đầu vào | XML + XSD | XML + stylesheet XSLT |
| Đầu ra | Đúng/sai kèm danh sách lỗi | Một tài liệu mới |
| Có sửa tài liệu gốc không? | Không | Không sửa bản gốc, tạo bản mới |
| Có phán xét đúng/sai không? | Có | Không (XML nào cũng biến đổi được nếu well-formed) |
| Trong demo | Chặn dữ liệu sai trước khi tới Finance | Đổi cấu trúc Academic thành cấu trúc Finance và tính tiền |

Vì vậy thứ tự xử lý luôn là: **well-formed → XSD → (quy tắc nghiệp vụ) → XSLT**.

#### 1.4 So sánh giải pháp (để lấy điểm “so sánh giải pháp”)

- **XML và JSON:** XML có namespace, schema chặt chẽ (XSD) và công cụ biến đổi chuẩn (XSLT), phù hợp tích hợp doanh nghiệp. JSON gọn nhẹ hơn nhưng schema (JSON Schema) và biến đổi chuẩn kém phổ biến hơn.
- **XSD, DTD và RELAX NG:** DTD cũ, không có kiểu dữ liệu và không hỗ trợ namespace tốt. XSD có kiểu dữ liệu phong phú. RELAX NG gọn hơn nhưng ít được hỗ trợ trong hệ thống doanh nghiệp.
- **XSLT và viết mã ánh xạ bằng Python:** XSLT khai báo, tách riêng khỏi chương trình, đổi định dạng không cần biên dịch lại; mã Python linh hoạt hơn cho logic phức tạp nhưng gắn chặt vào ứng dụng.
- **XSD 1.0 và 1.1:** `lxml` chỉ hỗ trợ XSD 1.0 và XSLT 1.0. XSD 1.1 có `xs:assert` (ví dụ kiểm tra tổng tín chỉ), nhưng cần công cụ khác như Saxon. Đây là lý do một số quy tắc nghiệp vụ phải kiểm tra ngoài XSD.

#### 1.5 Kiến trúc và luồng dữ liệu

```
Academic app ──(1) xuất XML──► integrate.py ──(2) well-formed? ──không──► từ chối + ghi log
(FastAPI + SQLite)                (lxml)              │ có
                                       (3) kiểm tra XSD ──sai──► từ chối + ghi log
                                                    │ đúng
                                       (4) quy tắc nghiệp vụ ──sai──► từ chối + ghi log
                                                    │ đúng
                                       (5) biến đổi XSLT → XML của Finance
                                                    │
                                       (6) HTTP POST ──► Finance app (FastAPI + SQLite)
                                                          ├─ 201: lưu phiếu thu
                                                          ├─ 400: dữ liệu sai
                                                          └─ 409: trùng requestId
```

Bước (1) và (6) là trao đổi thông điệp thật giữa các thành phần qua HTTP, đáp ứng yêu cầu “không chỉ là hình ảnh giao diện”. Các tình huống lỗi được kiểm thử: XML không well-formed, vi phạm XSD, vi phạm quy tắc nghiệp vụ, Finance từ chối vì trùng mã (409), Finance ngừng hoạt động, và Academic không tìm thấy phiếu đăng ký (404).

#### 1.6 Sản phẩm phải nộp và trọng số điểm

| Sản phẩm theo đề bài | Nằm ở đâu trong dự án |
| --- | --- |
| (1) Báo cáo: bài toán, kiến thức, kiến trúc, luồng dữ liệu | Thư mục `report/` (mục 8) |
| (2) Mã nguồn, tệp cấu hình, dữ liệu giả lập | `academic_app/`, `finance_app/`, `schema/`, `xslt/`, `samples/`, `integrate.py` |
| (3) Hướng dẫn cài đặt và chạy lại demo | `README.md` |
| (4) Bằng chứng kiểm thử và nhận xét | `output/` (log, XML sau biến đổi) và bảng kết quả trong báo cáo |
| Ít nhất 5 XML hợp lệ, 3 XML không hợp lệ | `samples/valid/`, `samples/invalid/` (làm 5 + 5 cho chắc) |
| Nêu quy tắc nghiệp vụ nằm ngoài khả năng của XSD | Mục 5 (bước B6) và `samples/business_rule/` |

Trọng số chấm điểm: **demo hoạt động 35%**, kiến thức lý thuyết 20%, phân tích và thiết kế 15%, kiểm thử và khả năng chạy lại 15%, thuyết trình và vấn đáp 15% (mỗi thành viên bị hỏi riêng). Demo và lý thuyết chiếm hơn một nửa số điểm nên cần ưu tiên.

### 2. Phân công và lịch làm việc

#### 2.1 Phân công

| Thành viên | Vai trò | Sản phẩm chịu trách nhiệm | Phần báo cáo |
| --- | --- | --- | --- |
| **A** | Tích hợp và Academic | Kho Git và README; CSDL và ứng dụng Academic xuất XML; `integrate.py` (đường ống xử lý); log và các kịch bản lỗi | Bài toán, kiến trúc và luồng dữ liệu, hướng dẫn chạy lại, kết luận |
| **B** | XML, XSD và kiểm thử | Thiết kế cấu trúc XML và namespace; `academic.xsd`; bộ mẫu 5 hợp lệ + 5 không hợp lệ + 1 vi phạm nghiệp vụ; script kiểm tra; danh sách quy tắc ngoài XSD | Lý thuyết XML, namespace, parser, XSD; kế hoạch và kết quả kiểm thử; giới hạn của XSD |
| **C** | XSLT và Finance | Đặc tả định dạng Finance; `academic_to_finance.xsl`; ứng dụng Finance nhận XML và lưu phiếu thu; kiểm tra kết quả biến đổi; làm slide | Lý thuyết XSLT; so sánh XSD và XSLT; bảng ánh xạ; kết quả biến đổi |

#### 2.2 Nguyên tắc làm việc chung

- Cả ba cùng chốt “hợp đồng dữ liệu” ở tuần 1 (mục 3.3) rồi **đóng băng**. Muốn đổi phải báo cả nhóm, vì A, B và C đều phụ thuộc vào đó.
- Mỗi người làm trên một nhánh Git riêng (`feature/a-academic`, `feature/b-xsd`, `feature/c-xslt`), gộp vào `main` bằng pull request và có người còn lại xem qua.
- Họp ngắn 15 phút, 2 lần mỗi tuần: đã làm gì, đang vướng gì, ai đang chờ ai.
- Đề bài yêu cầu **mỗi thành viên hiểu toàn bộ demo**. Vì vậy tuần 3 mỗi người phải chạy lại phần của người khác chỉ bằng README, và tuần 4 mỗi người giải thích phần của người khác cho cả nhóm nghe.
- Chỉ dùng dữ liệu giả lập. Ghi lại ngắn gọn công cụ AI đã dùng (nếu có) trong báo cáo, và chỉ nộp những gì cả nhóm đã tự kiểm tra và giải thích được.

#### 2.3 Lịch 4 tuần (co giãn theo hạn nộp của nhóm)

| Tuần | Cả nhóm | A | B | C | Mốc đạt được |
| --- | --- | --- | --- | --- | --- |
| 1 | Họp khởi động, chốt hợp đồng dữ liệu (mục 3) | Tạo kho Git, cấu trúc thư mục, CSDL Academic | Viết bản nháp XSD đầu tiên | Viết bản nháp XSLT đầu tiên | Hợp đồng dữ liệu được đóng băng |
| 2 | Họp giữa tuần | Ứng dụng Academic xuất XML; `integrate.py` | Hoàn thiện XSD; sinh bộ mẫu; script kiểm tra | Hoàn thiện XSLT; ứng dụng Finance | Từng thành phần chạy độc lập |
| 3 | Chạy thử toàn hệ thống; chéo kiểm tra bằng README | Log, kịch bản lỗi, README | Chạy ma trận kiểm thử, ghi bằng chứng | Kiểm tra số liệu biến đổi, thử bằng Postman | Demo chạy trọn vẹn |
| 4 | Viết báo cáo, làm slide, tập thuyết trình, hỏi đáp chéo | Báo cáo phần A | Báo cáo phần B | Báo cáo phần C, slide | Nộp bài |

### 3. Công việc chung của cả nhóm (tuần 1)

#### 3.1 Cài đặt môi trường

Mỗi người cài: Python 3.10 trở lên, Git, VS Code và Postman. Sau đó cài thư viện:

```bash
pip install lxml fastapi uvicorn requests
```

Nếu dùng Windows và thấy lỗi `UnicodeEncodeError` hoặc tiếng Việt bị hỏng khi in ra, đặt biến môi trường `PYTHONUTF8=1` (trong PowerShell: `$env:PYTHONUTF8="1"`). Không cần VMware hay RabbitMQ cho chủ đề này.

#### 3.2 Cấu trúc thư mục dự án

```
project/
├── academic_app/     create_db.py, app.py
├── finance_app/      app.py
├── schema/           academic.xsd
├── xslt/             academic_to_finance.xsl
├── samples/          valid/  invalid/  business_rule/
├── tests/            make_samples.py, validate_samples.py
├── output/           log chạy thử, XML sau biến đổi (bằng chứng)
├── report/           báo cáo, slide
├── integrate.py
└── README.md
```

Mọi lệnh trong tài liệu đều chạy **từ thư mục gốc `project/`**.

#### 3.3 Hợp đồng dữ liệu

Cả nhóm cùng viết tay hai tài liệu mẫu và một bảng ánh xạ. Đây là việc quan trọng nhất của tuần 1.

**XML của Academic (nguồn):**

```xml
<?xml version="1.0" encoding="UTF-8"?>
<ac:registration xmlns:ac="http://university.example/academic"
                 registrationId="REG-2026-0001" semester="2026-1" submittedAt="2026-08-15T09:30:00">
  <ac:student>
    <ac:studentId>SV20260001</ac:studentId>
    <ac:fullName>Nguyễn Văn An</ac:fullName>
    <ac:email>an.nv@example.edu.vn</ac:email>
  </ac:student>
  <ac:courses>
    <ac:course kind="THEORY">
      <ac:courseCode>IS301</ac:courseCode><ac:courseName>Tích hợp hệ thống</ac:courseName><ac:credits>3</ac:credits>
    </ac:course>
    <ac:course kind="LAB">
      <ac:courseCode>IS302</ac:courseCode><ac:courseName>Thực hành tích hợp hệ thống</ac:courseName><ac:credits>1</ac:credits>
    </ac:course>
  </ac:courses>
</ac:registration>
```

**XML của Finance (đích)** với học phí 600.000 đồng/tín chỉ lý thuyết và 750.000 đồng/tín chỉ thực hành:

```xml
<invoiceRequest xmlns="http://university.example/finance" requestId="INV-REG-2026-0001" currency="VND">
  <payer>
    <payerId>SV20260001</payerId>
    <payerName>Nguyễn Văn An</payerName>
    <contactEmail>an.nv@example.edu.vn</contactEmail>
  </payer>
  <billingPeriod>2026-1</billingPeriod>
  <issueDate>2026-08-15</issueDate>
  <lineItems>
    <line lineNo="1" itemCode="IS301" credits="3" unitPrice="600000" amount="1800000">
      <description>Tích hợp hệ thống</description>
    </line>
    <line lineNo="2" itemCode="IS302" credits="1" unitPrice="750000" amount="750000">
      <description>Thực hành tích hợp hệ thống</description>
    </line>
  </lineItems>
  <totalCredits>4</totalCredits>
  <totalAmount>2550000</totalAmount>
</invoiceRequest>
```

**Bảng ánh xạ Academic → Finance:**

| Academic (nguồn) | Finance (đích) | Quy tắc biến đổi |
| --- | --- | --- |
| `registration/@registrationId` | `invoiceRequest/@requestId` | Thêm tiền tố `INV-` |
| `student/studentId` | `payer/payerId` | Sao chép |
| `student/fullName` | `payer/payerName` | Sao chép |
| `student/email` | `payer/contactEmail` | Sao chép |
| `registration/@semester` | `billingPeriod` | Attribute thành element |
| `registration/@submittedAt` | `issueDate` | Lấy phần ngày, bỏ giờ (trước chữ `T`) |
| `course/courseCode` | `line/@itemCode` | Element thành attribute |
| `course/courseName` | `line/description` | Sao chép |
| `course/credits` | `line/@credits` | Sao chép |
| `course/@kind` | `line/@unitPrice` | `THEORY` thành 600000, `LAB` thành 750000 (tham số XSLT) |
| tính toán | `line/@amount` | `credits × unitPrice` |
| tính toán | `totalCredits`, `totalAmount` | Cộng dồn các dòng |

#### 3.4 Quy ước chung

- Mã hóa **UTF-8** cho mọi tệp (tiếng Việt có dấu phải đi xuyên suốt từ Academic đến Finance).
- Namespace Academic: `http://university.example/academic`, prefix `ac`. Namespace Finance: `http://university.example/finance`.
- Mã sinh viên dạng `SV` + 8 chữ số; mã môn dạng 2–4 chữ in hoa + 3 chữ số; học kỳ dạng `2026-1`; loại môn học chỉ là `THEORY` hoặc `LAB`; số tín chỉ từ 1 đến 6; một phiếu đăng ký có 1 đến 10 môn.
- Giới hạn nghiệp vụ: tổng tín chỉ mỗi kỳ không quá 24 (kiểm tra ngoài XSD).
- Cổng dịch vụ: Academic chạy ở cổng 5001, Finance ở cổng 5002.

### 4. Thành viên A: Tích hợp và ứng dụng Academic

**Mục tiêu:** dựng nguồn dữ liệu (Academic), đường ống tích hợp (`integrate.py`) và bảo đảm cả nhóm chạy lại được demo bằng vài lệnh. A là mắt xích nối công việc của B và C nên cần theo dõi sát tiến độ của hai bạn.

**Đầu ra:** kho Git, `academic_app/create_db.py`, `academic_app/app.py`, `integrate.py`, `README.md`, log chạy thử trong `output/`.

#### Bước A1: Tạo kho Git và khung thư mục (ngày 1–2)

1. Tạo kho riêng tư trên GitHub và mời B, C.
2. Chạy `git clone`, tạo các thư mục ở mục 3.2. Git không lưu thư mục rỗng nên đặt vào mỗi thư mục một tệp `.gitkeep`.
3. Tạo `.gitignore` với hai dòng `__pycache__/` và `*.db` (CSDL tạo lại được bằng script nên không cần đưa lên kho).
4. Tạo ba nhánh `feature/a-academic`, `feature/b-xsd`, `feature/c-xslt` và hướng dẫn B, C cách mở pull request.
5. Tạo khung `README.md` với các mục: mô tả, yêu cầu, cài đặt, cách chạy, kết quả mong đợi. Điền dần trong suốt dự án để cuối kỳ không phải viết dồn.

#### Bước A2: Tạo CSDL Academic với dữ liệu giả (ngày 2–3)

Dùng SQLite để không phải cài máy chủ CSDL (nếu giảng viên muốn dùng MySQL thì chỉ cần đổi phần truy cập dữ liệu). Có bốn bảng: sinh viên, môn học, phiếu đăng ký và chi tiết phiếu đăng ký. Tạo tệp `academic_app/create_db.py`:

```python
import sqlite3, os

DB = os.path.join(os.path.dirname(__file__), "academic.db")
if os.path.exists(DB):
    os.remove(DB)

con = sqlite3.connect(DB)
con.executescript("""
CREATE TABLE students(student_id TEXT PRIMARY KEY, full_name TEXT, email TEXT);
CREATE TABLE courses(course_code TEXT PRIMARY KEY, course_name TEXT, credits INTEGER, kind TEXT);
CREATE TABLE registrations(registration_id TEXT PRIMARY KEY, student_id TEXT, semester TEXT, submitted_at TEXT);
CREATE TABLE registration_items(registration_id TEXT, course_code TEXT);
""")
con.executemany("INSERT INTO students VALUES(?,?,?)", [
    ("SV20260001", "Nguyễn Văn An", "an.nv@example.edu.vn"),
    ("SV20260002", "Trần Thị Bình", "binh.tt@example.edu.vn"),
    ("SV20260003", "Lê Văn Cường", "cuong.lv@example.edu.vn")])
con.executemany("INSERT INTO courses VALUES(?,?,?,?)", [
    ("IS301", "Tích hợp hệ thống", 3, "THEORY"),
    ("IS302", "Thực hành tích hợp hệ thống", 1, "LAB"),
    ("IS303", "Cơ sở dữ liệu nâng cao", 3, "THEORY"),
    ("IS304", "Phân tích thiết kế hệ thống", 3, "THEORY")])
con.executemany("INSERT INTO registrations VALUES(?,?,?,?)", [
    ("REG-2026-0001", "SV20260001", "2026-1", "2026-08-15T09:30:00"),
    ("REG-2026-0002", "SV20260002", "2026-1", "2026-08-15T10:05:00"),
    ("REG-2026-0003", "SV20260003", "2026-1", "2026-08-16T08:00:00")])
con.executemany("INSERT INTO registration_items VALUES(?,?)", [
    ("REG-2026-0001", "IS301"), ("REG-2026-0001", "IS302"),
    ("REG-2026-0002", "IS303"), ("REG-2026-0002", "IS304"),
    ("REG-2026-0003", "IS301")])
con.commit()
con.close()
print("Đã tạo academic.db")
```

Chạy `python academic_app/create_db.py`. Kết quả là tệp `academic_app/academic.db` có 3 sinh viên, 4 môn học và 3 phiếu đăng ký.

#### Bước A3: Viết ứng dụng Academic xuất XML (ngày 3–7)

Tạo `academic_app/app.py`. Hàm `build_registration_xml` đọc CSDL rồi dựng XML bằng `lxml`, còn đường dẫn `/registrations/<mã>/xml` đưa XML ra qua HTTP:

```python
import os, sqlite3
from fastapi import FastAPI, HTTPException, Response
from lxml import etree

AC_NS = "http://university.example/academic"
DB = os.path.join(os.path.dirname(__file__), "academic.db")
app = FastAPI(title="Academic")

def build_registration_xml(reg_id):
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    reg = con.execute("""SELECT r.registration_id, r.semester, r.submitted_at,
                                s.student_id, s.full_name, s.email
                         FROM registrations r JOIN students s ON s.student_id = r.student_id
                         WHERE r.registration_id = ?""", (reg_id,)).fetchone()
    if reg is None:
        con.close()
        return None
    items = con.execute("""SELECT c.course_code, c.course_name, c.credits, c.kind
                           FROM registration_items i JOIN courses c ON c.course_code = i.course_code
                           WHERE i.registration_id = ? ORDER BY c.course_code""", (reg_id,)).fetchall()
    con.close()

    def E(tag):
        return "{%s}%s" % (AC_NS, tag)

    root = etree.Element(E("registration"), nsmap={"ac": AC_NS},
                         registrationId=reg["registration_id"],
                         semester=reg["semester"], submittedAt=reg["submitted_at"])
    st = etree.SubElement(root, E("student"))
    etree.SubElement(st, E("studentId")).text = reg["student_id"]
    etree.SubElement(st, E("fullName")).text = reg["full_name"]
    etree.SubElement(st, E("email")).text = reg["email"]
    courses = etree.SubElement(root, E("courses"))
    for it in items:
        c = etree.SubElement(courses, E("course"), kind=it["kind"])
        etree.SubElement(c, E("courseCode")).text = it["course_code"]
        etree.SubElement(c, E("courseName")).text = it["course_name"]
        etree.SubElement(c, E("credits")).text = str(it["credits"])
    return etree.tostring(root, xml_declaration=True, encoding="UTF-8", pretty_print=True)

@app.get("/registrations/{reg_id}/xml", responses={200: {"content": {"application/xml": {}}}}, response_class=Response)
def export_xml(reg_id: str):
    xml = build_registration_xml(reg_id)
    if xml is None:
        raise HTTPException(404, "Không tìm thấy phiếu đăng ký")
    return Response(xml, media_type="application/xml")
```

Ba điểm cần hiểu để trả lời vấn đáp:

- `nsmap={"ac": AC_NS}` khai báo prefix `ac`. Tên thẻ viết dạng `{namespace}tên` nên mọi phần tử đều thuộc namespace Academic.
- Tham số `registrationId=...` truyền vào `etree.Element` trở thành attribute của thẻ.
- `etree.tostring(..., encoding="UTF-8", xml_declaration=True)` bảo đảm tiếng Việt có dấu và có dòng khai báo XML.

Cách kiểm tra: chạy python -m uvicorn academic_app.app:app --port 5001, rồi mở trình duyệt (hoặc Postman, phương thức GET) tại http://127.0.0.1:5001/registrations/REG-2026-0001/xml. Kết quả phải giống XML mẫu ở mục 3.3 (2 môn học). Mã không tồn tại như REG-9999 phải trả về 404. Ngay khi có kết quả, gửi một bản XML cho B thử với XSD, đừng đợi đến tuần 3.

#### Bước A4: Viết `integrate.py`, đường ống tích hợp (ngày 7–12)

Đây là phần thể hiện cơ chế tích hợp nên điểm demo (35%) phụ thuộc nhiều vào nó. Đặt tệp ở thư mục gốc:

```python
import os, sys, glob, logging, requests
from lxml import etree

AC_NS = "http://university.example/academic"
ACADEMIC_URL = "http://127.0.0.1:5001"
FINANCE_URL = "http://127.0.0.1:5002/invoice-requests"
MAX_CREDITS = 24

logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
log = logging.getLogger("integrate")

os.makedirs("output", exist_ok=True)
xsd = etree.XMLSchema(etree.parse("schema/academic.xsd"))
xslt = etree.XSLT(etree.parse("xslt/academic_to_finance.xsl"))

def business_errors(doc):
    ns = {"ac": AC_NS}
    total = sum(int(c.text) for c in doc.xpath("//ac:course/ac:credits", namespaces=ns))
    return [f"Tổng tín chỉ {total} vượt giới hạn {MAX_CREDITS}"] if total > MAX_CREDITS else []

def process(xml_bytes, label):
    # 1) well-formed
    try:
        doc = etree.fromstring(xml_bytes).getroottree()
    except etree.XMLSyntaxError as e:
        log.error("[%s] REJECT - không well-formed: %s", label, e)
        return "REJECT_WELLFORMED"
    # 2) XSD
    if not xsd.validate(doc):
        for err in xsd.error_log:
            log.error("[%s] REJECT - XSD (dòng %s): %s", label, err.line, err.message)
        return "REJECT_XSD"
    # 3) quy tắc nghiệp vụ ngoài XSD
    errs = business_errors(doc)
    if errs:
        log.error("[%s] REJECT - nghiệp vụ: %s", label, "; ".join(errs))
        return "REJECT_BUSINESS"
    # 4) XSLT: Academic -> Finance
    out = str(xslt(doc)).encode("utf-8")
    with open(f"output/{label}.finance.xml", "wb") as f:
        f.write(out)
    # 5) gửi sang Finance
    try:
        r = requests.post(FINANCE_URL, data=out,
                          headers={"Content-Type": "application/xml"}, timeout=5)
    except requests.exceptions.RequestException as e:
        log.error("[%s] KHÔNG GỬI ĐƯỢC sang Finance (dịch vụ tắt?): %s", label, type(e).__name__)
        return "SEND_FAILED"
    if r.status_code == 201:
        log.info("[%s] OK - Finance nhận: %s", label, r.text.strip())
    else:
        log.error("[%s] Finance TỪ CHỐI (%s): %s", label, r.status_code, r.text.strip())
    return f"SENT_{r.status_code}"

if __name__ == "__main__":
    mode, args = sys.argv[1], sys.argv[2:]
    if mode == "files":          # đọc các tệp XML trong thư mục (bộ mẫu của B)
        for folder in args:
            for path in sorted(glob.glob(folder + "/*.xml")):
                label = os.path.splitext(os.path.basename(path))[0]
                with open(path, "rb") as f:
                    process(f.read(), label)
    elif mode == "api":          # gọi Academic để lấy XML theo mã phiếu
        for reg_id in args:
            try:
                r = requests.get(f"{ACADEMIC_URL}/registrations/{reg_id}/xml", timeout=5)
            except requests.exceptions.RequestException as e:
                log.error("[%s] Không gọi được Academic: %s", reg_id, type(e).__name__)
                continue
            if r.status_code != 200:
                log.error("[%s] Academic trả về %s", reg_id, r.status_code)
                continue
            process(r.content, reg_id)
```

Các quyết định thiết kế cần giải thích được:

- **Kiểm tra trước, gửi sau:** dữ liệu sai bị chặn ngay tại đường ống nên Finance không bao giờ nhận XML lỗi.
- **Thứ tự well-formed, XSD, nghiệp vụ, XSLT:** mỗi bước chỉ chạy khi bước trước đạt. Bước nghiệp vụ nằm sau XSD vì đã biết số tín chỉ là số nguyên từ 1 đến 6 nên mới cộng được.
- **`timeout=5` và `try/except`:** Finance hay Academic ngừng hoạt động thì chương trình ghi log và chạy tiếp các phiếu khác thay vì sập.
- **Ghi XML sau biến đổi vào `output/`:** đây chính là bằng chứng “dữ liệu XML sau transformation” mà đề bài yêu cầu.

#### Bước A5: Dựng các kịch bản lỗi và lưu log (ngày 12–16)

Đề bài yêu cầu ít nhất một tình huống lỗi được kiểm thử. Nên làm đủ sáu kịch bản sau, mỗi kịch bản chụp màn hình hoặc lưu log:

| # | Kịch bản | Cách tạo | Kết quả mong đợi |
| --- | --- | --- | --- |
| 1 | XML không well-formed | `python integrate.py files samples/invalid` (tệp I1) | `REJECT - không well-formed` |
| 2 | Vi phạm XSD | Các tệp I2 đến I5 | `REJECT - XSD (dòng …)` kèm lý do |
| 3 | Vi phạm nghiệp vụ nhưng qua được XSD | `python integrate.py files samples/business_rule` (tệp B1) | `REJECT - nghiệp vụ: Tổng tín chỉ 27 vượt giới hạn 24` |
| 4 | Finance từ chối vì trùng mã | Chạy `python integrate.py api REG-2026-0001` hai lần | Lần hai: `Finance TỪ CHỐI (409)` |
| 5 | Finance ngừng hoạt động | Tắt cửa sổ Finance rồi chạy `files samples/valid` | `KHÔNG GỬI ĐƯỢC sang Finance` |
| 6 | Academic không có phiếu | `python integrate.py api REG-9999` | `Academic trả về 404` |

Lưu log vào tệp bằng `python integrate.py files samples/valid samples/invalid samples/business_rule > output/run_log.txt 2>&1`. Log của `logging` đi ra luồng lỗi nên cần `2>&1`. Trên Windows nên chạy lệnh này trong `cmd` hoặc Git Bash, vì PowerShell 5 có thể ghi tệp ở mã hóa UTF-16.

#### Bước A6: Hoàn thiện README để chạy lại được (ngày 16–20)

README phải đủ để người lạ chạy lại demo. Mẫu trình tự:

```bash
pip install lxml fastapi uvicorn requests
python academic_app/create_db.py
python tests/make_samples.py

# Cửa sổ 1
python -m uvicorn academic_app.app:app --port 5001
# Cửa sổ 2
python -m uvicorn finance_app.app:app --port 5002
# Cửa sổ 3
python integrate.py files samples/valid samples/invalid samples/business_rule
python integrate.py api REG-2026-0001 REG-2026-0002 REG-2026-0003
```

Ghi rõ trong README: (1) chạy mọi lệnh từ thư mục gốc; (2) muốn chạy lại từ đầu thì xóa `finance_app/finance.db`, nếu không các phiếu đã gửi sẽ bị từ chối với mã 409; (3) kết quả mong đợi, gồm tổng tiền từng phiếu: V1 = 1.800.000; V2 = 2.550.000; V3 = 12.000.000; V4 = 5.100.000; V5 = 1.800.000; ba phiếu từ CSDL lần lượt 2.550.000, 3.600.000 và 1.800.000 đồng.

#### Bước A7: Phối hợp, báo cáo và chuẩn bị vấn đáp

**Phối hợp:** giao XML xuất từ Academic cho B ở cuối tuần 1; nhận XSD của B và XSLT của C vào đúng chỗ `schema/` và `xslt/` rồi chạy thử hằng ngày trong tuần 2 để phát hiện sớm sai lệch với hợp đồng dữ liệu.

**Phần báo cáo của A:** (1) giới thiệu bài toán và phạm vi; (2) kiến trúc tổng thể kèm sơ đồ mục 1.5; (3) luồng dữ liệu từng bước, có trích XML mẫu ở mỗi bước; (4) hướng dẫn cài đặt và chạy lại; (5) kết luận, hạn chế (chưa có hàng đợi, chưa thử lại khi Finance ngừng hoạt động) và hướng phát triển (thông điệp bất đồng bộ qua RabbitMQ, ký số, đối chiếu CSDL).

**Câu hỏi vấn đáp A nên chuẩn bị:**

- Vì sao kiểm tra XSD trước khi gửi sang Finance mà không để Finance tự kiểm tra?
- Nếu Finance ngừng hoạt động thì phiếu đã bị mất chưa? (Hiện chỉ ghi log. Thực tế cần hàng đợi và cơ chế thử lại.)
- Vì sao Finance trả mã 409 khi trùng `requestId`? (Chống gửi lặp: gửi lại cùng một phiếu không tạo hai hóa đơn.)
- Vì sao dùng HTTP POST với `Content-Type: application/xml`?

**Danh sách hoàn thành của A:**

- Kho Git có đủ ba nhánh và README chạy lại được trên máy sạch.
- Academic xuất XML đúng với hợp đồng dữ liệu, tiếng Việt không lỗi.
- `integrate.py` chạy được ở cả hai chế độ `files` và `api`.
- Đủ sáu kịch bản lỗi có log hoặc ảnh chụp làm bằng chứng.
- Phần báo cáo của A đã viết xong và đã giải thích được phần của B và C.

### 5. Thành viên B: XML, XSD và kiểm thử

**Mục tiêu:** thiết kế cấu trúc XML, viết XSD, tạo bộ mẫu, chạy kiểm thử và chỉ rõ giới hạn của XSD. B cũng là người giữ chất lượng của cả demo, vì phần kiểm thử và minh chứng chiếm 15% điểm.

**Đầu ra:** `schema/academic.xsd`, `tests/make_samples.py`, `tests/validate_samples.py`, bộ mẫu trong `samples/`, bảng kết quả kiểm thử, danh sách quy tắc nghiệp vụ ngoài XSD.

#### Bước B1: Thiết kế cấu trúc XML (tuần 1, cùng A và C)

1. Liệt kê dữ liệu cần xuất: sinh viên (mã, họ tên, email), phiếu đăng ký (mã phiếu, học kỳ, thời điểm nộp), danh sách môn (mã môn, tên môn, số tín chỉ, loại môn).
2. Chọn element hay attribute cho từng trường. Quy ước đơn giản: thông tin định danh và siêu dữ liệu của cả phiếu (mã phiếu, học kỳ, thời điểm nộp) và phân loại (loại môn) dùng attribute; dữ liệu nghiệp vụ (họ tên, email, tên môn, số tín chỉ) dùng element. Giải thích được lựa chọn này trong báo cáo sẽ ghi điểm.
3. Chọn namespace `http://university.example/academic` với prefix `ac`.
4. Vẽ cây cấu trúc: `registration` gồm `student` và `courses`, trong `courses` có nhiều `course`. Mẫu đầy đủ ở mục 3.3.
5. Cả nhóm xem lại và đóng băng.

#### Bước B2: Viết XSD (bản nháp tuần 1, hoàn thiện tuần 2)

Cách làm theo thứ tự: (1) viết trước các `simpleType`, mỗi ràng buộc một kiểu có tên; (2) viết `complexType` cho `student` và `course`; (3) viết phần tử gốc `registration` cùng attribute và ràng buộc `unique`; (4) thử XSD sau mỗi bước với một tệp mẫu để lỗi được phát hiện sớm. Tạo `schema/academic.xsd`:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<xs:schema xmlns:xs="http://www.w3.org/2001/XMLSchema"
           xmlns:ac="http://university.example/academic"
           targetNamespace="http://university.example/academic"
           elementFormDefault="qualified">

  <!-- Kiểu đơn giản: kiểu dữ liệu + ràng buộc giá trị -->
  <xs:simpleType name="StudentIdType">
    <xs:restriction base="xs:string">
      <xs:pattern value="SV[0-9]{8}"/>
    </xs:restriction>
  </xs:simpleType>

  <xs:simpleType name="CourseCodeType">
    <xs:restriction base="xs:string">
      <xs:pattern value="[A-Z]{2,4}[0-9]{3}"/>
    </xs:restriction>
  </xs:simpleType>

  <xs:simpleType name="CreditsType">
    <xs:restriction base="xs:integer">
      <xs:minInclusive value="1"/>
      <xs:maxInclusive value="6"/>
    </xs:restriction>
  </xs:simpleType>

  <xs:simpleType name="CourseKindType">
    <xs:restriction base="xs:string">
      <xs:enumeration value="THEORY"/>
      <xs:enumeration value="LAB"/>
    </xs:restriction>
  </xs:simpleType>

  <xs:simpleType name="SemesterType">
    <xs:restriction base="xs:string">
      <xs:pattern value="[0-9]{4}-[12]"/>
    </xs:restriction>
  </xs:simpleType>

  <xs:simpleType name="EmailType">
    <xs:restriction base="xs:string">
      <xs:pattern value="[^@ ]+@[^@ ]+[.][^@ ]+"/>
    </xs:restriction>
  </xs:simpleType>

  <!-- Kiểu phức hợp: cấu trúc và thứ tự các thẻ con -->
  <xs:complexType name="StudentType">
    <xs:sequence>
      <xs:element name="studentId" type="ac:StudentIdType"/>
      <xs:element name="fullName"  type="xs:string"/>
      <xs:element name="email"     type="ac:EmailType"/>
    </xs:sequence>
  </xs:complexType>

  <xs:complexType name="CourseType">
    <xs:sequence>
      <xs:element name="courseCode" type="ac:CourseCodeType"/>
      <xs:element name="courseName" type="xs:string"/>
      <xs:element name="credits"    type="ac:CreditsType"/>
    </xs:sequence>
    <xs:attribute name="kind" type="ac:CourseKindType" use="required"/>
  </xs:complexType>

  <!-- Phần tử gốc -->
  <xs:element name="registration">
    <xs:complexType>
      <xs:sequence>
        <xs:element name="student" type="ac:StudentType"/>
        <xs:element name="courses">
          <xs:complexType>
            <xs:sequence>
              <xs:element name="course" type="ac:CourseType" minOccurs="1" maxOccurs="10"/>
            </xs:sequence>
          </xs:complexType>
        </xs:element>
      </xs:sequence>
      <xs:attribute name="registrationId" type="xs:string" use="required"/>
      <xs:attribute name="semester" type="ac:SemesterType" use="required"/>
      <xs:attribute name="submittedAt" type="xs:dateTime" use="required"/>
    </xs:complexType>

    <!-- Không trùng mã môn trong cùng một phiếu (chỉ kiểm tra trong một tài liệu) -->
    <xs:unique name="uniqueCourse">
      <xs:selector xpath="ac:courses/ac:course"/>
      <xs:field xpath="ac:courseCode"/>
    </xs:unique>
  </xs:element>
</xs:schema>
```

Bảng đối chiếu ràng buộc và cách biểu diễn (đưa vào báo cáo):

| Ràng buộc | Cách biểu diễn trong XSD |
| --- | --- |
| Mã sinh viên gồm `SV` và 8 chữ số | `xs:pattern` |
| Số tín chỉ là số nguyên từ 1 đến 6 | `xs:integer` kèm `minInclusive`, `maxInclusive` |
| Loại môn chỉ là `THEORY` hoặc `LAB` | `xs:enumeration` |
| Thời điểm nộp đúng định dạng ngày giờ | `xs:dateTime` |
| Mỗi phiếu có từ 1 đến 10 môn | `minOccurs`, `maxOccurs` |
| Thứ tự thẻ cố định, bắt buộc có email | `xs:sequence` |
| Không trùng mã môn trong một phiếu | `xs:unique` |
| Attribute bắt buộc | `use="required"` |

Lỗi hay gặp nhất là namespace: vì có `targetNamespace` và `elementFormDefault="qualified"`, mọi phần tử trong tài liệu XML phải thuộc namespace Academic (có prefix `ac:`). Nếu quên, trình kiểm tra báo `No matching global declaration available for the validation root`.

#### Bước B3: Kiểm tra XSD bằng công cụ độc lập

Cách 1, dùng `xmllint` (có sẵn trên Linux và macOS; trên Windows cài libxml2 hoặc dùng cách 2):

```bash
xmllint --noout --schema schema/academic.xsd samples/valid/V2_theory_lab.xml
```

Kết quả đúng là dòng `... validates`. Cách 2, dùng Python, tạo `tests/validate_samples.py` để kiểm tra cả bộ mẫu một lượt:

```python
import glob
from lxml import etree

xsd = etree.XMLSchema(etree.parse("schema/academic.xsd"))
for f in sorted(glob.glob("samples/*/*.xml")):
    try:
        doc = etree.parse(f)
    except etree.XMLSyntaxError as e:
        print(f"NOT WELL-FORMED  {f}: {e}")
        continue
    if xsd.validate(doc):
        print(f"VALID            {f}")
    else:
        print(f"INVALID          {f}")
        for err in xsd.error_log:
            print(f"    dòng {err.line}: {err.message[:110]}")
```

Kết quả đúng: năm tệp trong `valid/` đều `VALID`; `I1` là `NOT WELL-FORMED`; `I2` đến `I5` là `INVALID` kèm lý do; riêng `B1` trong `business_rule/` cũng là **`VALID`**. Việc `B1` qua XSD là chủ ý: đó là minh chứng cho giới hạn của XSD (bước B6).

#### Bước B4: Tạo bộ mẫu kiểm thử

Đề bài cần ít nhất 5 tài liệu hợp lệ và 3 không hợp lệ. Nhóm làm 5 hợp lệ, 5 không hợp lệ và 1 tài liệu vi phạm nghiệp vụ. Thay vì gõ tay, tạo `tests/make_samples.py` để sinh ra và có thể tái tạo bất cứ lúc nào:

```python
import os

TEMPLATE = """<?xml version="1.0" encoding="UTF-8"?>
<ac:registration xmlns:ac="http://university.example/academic"
                 registrationId="{rid}" semester="2026-1" submittedAt="2026-08-15T09:30:00">
  <ac:student>
    <ac:studentId>{sid}</ac:studentId>
    <ac:fullName>{name}</ac:fullName>
    {email}
  </ac:student>
  <ac:courses>
{courses}
  </ac:courses>
</ac:registration>
"""
COURSE = """    <ac:course kind="{k}">
      <ac:courseCode>{c}</ac:courseCode><ac:courseName>{n}</ac:courseName><ac:credits>{cr}</ac:credits>
    </ac:course>"""

def reg(rid, sid="SV20260001", name="Nguyễn Văn An", email="an.nv@example.edu.vn",
        courses=(("IS301", "Tích hợp hệ thống", 3, "THEORY"),), with_email=True):
    em = "<ac:email>%s</ac:email>" % email if with_email else ""
    cs = "\n".join(COURSE.format(c=c, n=n, cr=cr, k=k) for c, n, cr, k in courses)
    return TEMPLATE.format(rid=rid, sid=sid, name=name, email=em, courses=cs)

def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)

ten  = [("IS%d" % (400 + i), "Môn học %d" % i, 2, "THEORY") for i in range(10)]   # 20 tín chỉ
nine = [("IS%d" % (500 + i), "Môn học %d" % i, 3, "THEORY") for i in range(9)]    # 27 tín chỉ

# --- 5 tài liệu hợp lệ ---
write("samples/valid/V1_one_course.xml", reg("REG-V1"))
write("samples/valid/V2_theory_lab.xml", reg("REG-V2", courses=(
    ("IS301", "Tích hợp hệ thống", 3, "THEORY"), ("IS302", "Thực hành tích hợp hệ thống", 1, "LAB"))))
write("samples/valid/V3_ten_courses.xml", reg("REG-V3", courses=ten))
write("samples/valid/V4_credit_bounds.xml", reg("REG-V4", courses=(
    ("IS301", "Môn 1 tín chỉ", 1, "THEORY"), ("IS303", "Môn 6 tín chỉ", 6, "LAB"))))
write("samples/valid/V5_diacritics.xml", reg("REG-V5", sid="SV20260005",
    name="Nguyễn Thị Hương", email="huong.nt@example.edu.vn"))

# --- 5 tài liệu KHÔNG hợp lệ ---
write("samples/invalid/I1_not_wellformed.xml", reg("REG-I1").replace("</ac:student>", ""))
write("samples/invalid/I2_bad_studentid.xml", reg("REG-I2", sid="20260001"))
write("samples/invalid/I3_bad_credits_kind.xml", reg("REG-I3", courses=(("IS301", "X", 9, "SEMINAR"),)))
write("samples/invalid/I4_missing_email.xml", reg("REG-I4", with_email=False))
write("samples/invalid/I5_duplicate_course.xml", reg("REG-I5", courses=(
    ("IS301", "A", 3, "THEORY"), ("IS301", "A", 3, "THEORY"))))

# --- Hợp lệ theo XSD nhưng vi phạm quy tắc nghiệp vụ (27 > 24 tín chỉ) ---
write("samples/business_rule/B1_over_credit_limit.xml", reg("REG-B1", courses=nine))
print("Đã tạo bộ mẫu")
```

Chạy `python tests/make_samples.py`. Mười một tài liệu và kết quả mong đợi:

| Mã | Nội dung | Kiểm tra điều gì | Kết quả với XSD | Kết quả cả đường ống |
| --- | --- | --- | --- | --- |
| V1 | 1 môn lý thuyết | Số môn tối thiểu | Hợp lệ | Finance nhận, tổng 1.800.000 |
| V2 | 1 môn lý thuyết + 1 môn thực hành | Cả hai nhánh tính giá của XSLT | Hợp lệ | Tổng 2.550.000 |
| V3 | 10 môn, mỗi môn 2 tín chỉ | Biên `maxOccurs` | Hợp lệ | Tổng 12.000.000 |
| V4 | Môn 1 tín chỉ và môn 6 tín chỉ (thực hành) | Biên của khoảng 1 đến 6 | Hợp lệ | Tổng 5.100.000 |
| V5 | Họ tên có dấu tiếng Việt | UTF-8 xuyên suốt | Hợp lệ | Tổng 1.800.000, tên giữ nguyên dấu |
| I1 | Thiếu thẻ đóng `</ac:student>` | Well-formed | Không well-formed | Bị từ chối từ bước 1 |
| I2 | Mã sinh viên `20260001` thiếu `SV` | `xs:pattern` | Không hợp lệ | Bị từ chối ở XSD |
| I3 | 9 tín chỉ và loại `SEMINAR` | Khoảng giá trị và `enumeration` (2 lỗi) | Không hợp lệ | Bị từ chối ở XSD |
| I4 | Thiếu `email` | Cấu trúc, thẻ bắt buộc | Không hợp lệ | Bị từ chối ở XSD |
| I5 | Mã môn `IS301` lặp hai lần | `xs:unique` | Không hợp lệ | Bị từ chối ở XSD |
| B1 | 9 môn, mỗi môn 3 tín chỉ, tổng 27 | Quy tắc ngoài XSD | **Hợp lệ** | Bị từ chối ở bước nghiệp vụ |

#### Bước B5: Chạy ma trận kiểm thử và ghi bằng chứng (tuần 3)

1. Chạy `python tests/validate_samples.py` và lưu kết quả (trong `cmd`: `python tests/validate_samples.py > output/validation_result.txt`).
2. Phối hợp với A chạy cả đường ống (`integrate.py`) trên cùng bộ mẫu, lưu `output/run_log.txt` và các tệp `output/*.finance.xml`.
3. Điền bảng kết quả cho báo cáo với các cột: Mã, Kết quả mong đợi, Kết quả thực tế, Đạt hay không, Bằng chứng (tên tệp log hoặc ảnh chụp). Mỗi dòng phải trỏ tới một bằng chứng cụ thể.
4. Viết nhận xét: XSD bắt được loại lỗi nào, thông báo lỗi có đủ rõ để người dùng sửa không, lỗi nào dừng ở bước nào.
5. Thử nghiệm đáng đưa vào báo cáo: sửa XSD, đổi `maxInclusive` của tín chỉ từ 6 xuống 4, chạy lại để thấy V4 chuyển từ hợp lệ sang không hợp lệ mà không phải sửa dòng mã Python nào. Điều đó chứng minh XSD là hợp đồng có thể điều chỉnh độc lập với ứng dụng. Nhớ trả XSD về giá trị cũ.

#### Bước B6: Quy tắc nghiệp vụ nằm ngoài khả năng của XSD

Đề bài yêu cầu nêu rõ nhóm quy tắc này. Đưa bảng sau vào báo cáo:

| Quy tắc nghiệp vụ | Vì sao XSD không kiểm tra được | Xử lý trong demo |
| --- | --- | --- |
| Tổng tín chỉ mỗi kỳ không quá 24 | XSD 1.0 không cộng giá trị của nhiều phần tử rồi so sánh. XSD 1.1 có `xs:assert` nhưng `lxml` không hỗ trợ | **Đã cài đặt** trong `business_errors()` của `integrate.py`; minh chứng bằng tệp B1 |
| Đã hoàn thành môn tiên quyết | Cần dữ liệu học tập của sinh viên, nằm ngoài tài liệu | Chỉ nêu trong báo cáo |
| Lớp học còn chỗ | Cần số liệu thời gian thực từ hệ thống | Chỉ nêu trong báo cáo |
| Không trùng lịch học | Cần thời khóa biểu của các môn | Chỉ nêu trong báo cáo |
| Sinh viên và môn học có thật trong CSDL | `xs:keyref` chỉ đối chiếu trong cùng một tài liệu, không tra được CSDL ngoài | Chỉ nêu (Academic chỉ xuất từ CSDL nên vẫn được bảo đảm một phần) |
| Đăng ký trong thời gian mở đăng ký | XSD không biết ngày hôm nay; chỉ đặt được khoảng cố định | Chỉ nêu trong báo cáo |

Bài học để trình bày: XSD kiểm tra **hình dạng** của dữ liệu (cấu trúc, kiểu, khoảng giá trị, tính duy nhất trong một tài liệu), còn **ý nghĩa nghiệp vụ** cần mã ứng dụng hoặc ngôn ngữ ràng buộc khác. Hai lớp kiểm tra bổ sung cho nhau.

#### Bước B7: Báo cáo, vấn đáp và danh sách hoàn thành

**Phần báo cáo của B:** (1) XML, element và attribute, namespace, parser (DOM và SAX); (2) well-formed và valid; (3) XSD: kiểu dữ liệu, facet, `sequence`, `unique`; (4) thiết kế XSD của nhóm kèm bảng ràng buộc ở bước B2; (5) kế hoạch kiểm thử và bảng kết quả 11 tài liệu; (6) giới hạn của XSD và các quy tắc nghiệp vụ ngoài XSD.

**Câu hỏi vấn đáp B nên chuẩn bị:**

- Well-formed khác valid ở điểm nào? Cho ví dụ từ bộ mẫu.
- Vì sao cần `elementFormDefault="qualified"`? Quên namespace thì lỗi gì?
- Vì sao chọn `kind` là attribute còn `credits` là element?
- Tệp B1 hợp lệ với XSD nhưng vẫn bị từ chối, vì sao? Nếu muốn XSD tự kiểm tra thì cần gì?
- `xs:unique` khác `xs:key` và `xs:keyref` thế nào?

**Danh sách hoàn thành của B:**

- XSD chạy được với cả `xmllint` (hoặc `lxml`) và qua `integrate.py`.
- Có đủ 5 tài liệu hợp lệ và ít nhất 3 tài liệu không hợp lệ (nhóm làm 5), cộng 1 tài liệu vi phạm nghiệp vụ.
- Bảng kết quả kiểm thử đầy đủ, mỗi dòng có bằng chứng.
- Bảng quy tắc ngoài XSD đã viết xong.
- Phần báo cáo của B đã viết xong và B giải thích được XSLT và đường ống tích hợp.

### 6. Thành viên C: XSLT và ứng dụng Finance

**Mục tiêu:** đặc tả định dạng mà Finance yêu cầu, viết XSLT chuyển XML Academic sang XML Finance, dựng ứng dụng Finance nhận và lưu dữ liệu, kiểm tra tính đúng của phép biến đổi. C cũng tổng hợp slide thuyết trình.

**Đầu ra:** `xslt/academic_to_finance.xsl`, `finance_app/app.py`, bảng ánh xạ, kết quả biến đổi trong `output/`, bộ slide.

#### Bước C1: Đặc tả định dạng Finance (tuần 1, cùng A và B)

1. Xác định Finance cần gì để lập phiếu thu: người nộp (mã, tên, email), kỳ thu, ngày lập, danh sách khoản thu (mã môn, mô tả, số tín chỉ, đơn giá, thành tiền), tổng tín chỉ và tổng tiền.
2. Quyết định quy ước: Finance dùng namespace riêng `http://university.example/finance`; tiền tệ VND, số nguyên (đồng); `unitPrice` và `amount` là attribute của `line`.
3. Viết tay một XML Finance mẫu và bảng ánh xạ (đã có ở mục 3.3). Hai thứ này là đầu bài cho XSLT.
4. (Tùy chọn, để tăng điểm) viết thêm `schema/finance.xsd` mô tả cấu trúc đích. Dùng ở bước C6 để chứng minh XSLT luôn sinh ra XML đúng định dạng Finance.

#### Bước C2: Học nhanh XSLT qua ví dụ (tuần 1)

Đọc XSLT bên dưới theo các ý sau trước khi viết:

- Stylesheet bản thân là một tài liệu XML. `xsl:template match="/ac:registration"` nghĩa là “khi gặp phần tử gốc `registration` của Academic thì tạo ra kết quả này”.
- **XPath** chỉ đường đến dữ liệu: `ac:student/ac:studentId` đi từ `registration` xuống `student` rồi `studentId`; `@semester` lấy attribute.
- `xsl:value-of select="..."` lấy giá trị; dấu ngoặc nhọn trong attribute, như `requestId="INV-{@registrationId}"`, nhúng biểu thức vào thẻ kết quả.
- `xsl:for-each` lặp qua từng `course`; `position()` cho số thứ tự dòng.
- `xsl:choose` và `xsl:when` rẽ nhánh theo loại môn để chọn đơn giá.
- `xsl:param` đặt đơn giá thành tham số để đổi bảng giá mà không sửa logic.
- Namespace: `xmlns="http://university.example/finance"` làm namespace mặc định cho thẻ kết quả; `exclude-result-prefixes="ac"` ngăn khai báo `ac` thừa xuất hiện trong kết quả.
- XSLT 1.0 không cộng được một biểu thức tính toán trên nhiều nút (ví dụ tổng của tín chỉ nhân đơn giá, mà đơn giá lại phụ thuộc loại môn). Cách xử lý là template đệ quy `sumAmount`. Nếu chỉ dùng một đơn giá duy nhất thì có thể thay bằng `sum(tín chỉ) * đơn giá`.

#### Bước C3: Viết XSLT (bản nháp tuần 1, hoàn thiện tuần 2)

Tạo `xslt/academic_to_finance.xsl`:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<xsl:stylesheet version="1.0"
    xmlns:xsl="http://www.w3.org/1999/XSL/Transform"
    xmlns:ac="http://university.example/academic"
    xmlns="http://university.example/finance"
    exclude-result-prefixes="ac">

  <xsl:output method="xml" indent="yes" encoding="UTF-8"/>

  <!-- Đơn giá mỗi tín chỉ (VND); có thể ghi đè khi chạy -->
  <xsl:param name="theoryRate" select="600000"/>
  <xsl:param name="labRate"    select="750000"/>

  <xsl:template match="/ac:registration">
    <invoiceRequest requestId="INV-{@registrationId}" currency="VND">
      <payer>
        <payerId><xsl:value-of select="ac:student/ac:studentId"/></payerId>
        <payerName><xsl:value-of select="ac:student/ac:fullName"/></payerName>
        <contactEmail><xsl:value-of select="ac:student/ac:email"/></contactEmail>
      </payer>
      <billingPeriod><xsl:value-of select="@semester"/></billingPeriod>
      <issueDate><xsl:value-of select="substring-before(@submittedAt,'T')"/></issueDate>
      <lineItems>
        <xsl:for-each select="ac:courses/ac:course">
          <xsl:variable name="rate">
            <xsl:choose>
              <xsl:when test="@kind='LAB'"><xsl:value-of select="$labRate"/></xsl:when>
              <xsl:otherwise><xsl:value-of select="$theoryRate"/></xsl:otherwise>
            </xsl:choose>
          </xsl:variable>
          <line lineNo="{position()}" itemCode="{ac:courseCode}"
                credits="{ac:credits}" unitPrice="{$rate}"
                amount="{ac:credits * $rate}">
            <description><xsl:value-of select="ac:courseName"/></description>
          </line>
        </xsl:for-each>
      </lineItems>
      <totalCredits><xsl:value-of select="sum(ac:courses/ac:course/ac:credits)"/></totalCredits>
      <totalAmount>
        <xsl:call-template name="sumAmount">
          <xsl:with-param name="nodes" select="ac:courses/ac:course"/>
        </xsl:call-template>
      </totalAmount>
    </invoiceRequest>
  </xsl:template>

  <!-- XSLT 1.0: cộng dồn (tín chỉ x đơn giá) bằng template đệ quy -->
  <xsl:template name="sumAmount">
    <xsl:param name="nodes"/>
    <xsl:param name="acc" select="0"/>
    <xsl:choose>
      <xsl:when test="not($nodes)"><xsl:value-of select="$acc"/></xsl:when>
      <xsl:otherwise>
        <xsl:variable name="r">
          <xsl:choose>
            <xsl:when test="$nodes[1]/@kind='LAB'"><xsl:value-of select="$labRate"/></xsl:when>
            <xsl:otherwise><xsl:value-of select="$theoryRate"/></xsl:otherwise>
          </xsl:choose>
        </xsl:variable>
        <xsl:call-template name="sumAmount">
          <xsl:with-param name="nodes" select="$nodes[position() &gt; 1]"/>
          <xsl:with-param name="acc" select="$acc + $nodes[1]/ac:credits * $r"/>
        </xsl:call-template>
      </xsl:otherwise>
    </xsl:choose>
  </xsl:template>
</xsl:stylesheet>
```

XSLT này thể hiện đủ các kiểu biến đổi mà báo cáo cần nêu: đổi tên thẻ (`studentId` thành `payerId`), đổi attribute thành element (`@semester` thành `billingPeriod`) và ngược lại (`courseCode` thành `@itemCode`), cắt chuỗi (`issueDate`), rẽ nhánh theo điều kiện (đơn giá), tính toán (`amount`, `totalAmount`) và lặp.

#### Bước C4: Thử XSLT độc lập, chưa cần ứng dụng (tuần 2)

Không phải chờ A. Tự thử bằng tệp mẫu của B hoặc XML ở mục 3.3:

```bash
python -c "from lxml import etree; x = etree.XSLT(etree.parse('xslt/academic_to_finance.xsl')); print(x(etree.parse('samples/valid/V2_theory_lab.xml')))"
```

Kết quả đúng là XML Finance có `totalCredits` bằng 4 và `totalAmount` bằng 2550000. Trên Linux cũng có thể dùng `xsltproc xslt/academic_to_finance.xsl samples/valid/V2_theory_lab.xml`.

Thử ghi đè đơn giá để chứng minh tham số hoạt động: gọi `x(doc, labRate="800000")` thì `totalAmount` của V2 thành 2600000 (3 × 600000 + 1 × 800000). Lưu ý với `lxml`, giá trị tham số được hiểu là biểu thức XPath, nên một chuỗi ký tự phải bọc bằng `etree.XSLT.strparam("...")`.

#### Bước C5: Viết ứng dụng Finance nhận XML (tuần 2)

Finance nhận thông điệp qua HTTP, đọc bằng parser, kiểm tra tối thiểu và lưu vào CSDL riêng của mình. Tạo `finance_app/app.py`:

```python
import os, sqlite3
from fastapi import FastAPI, Body, HTTPException
from contextlib import asynccontextmanager
from lxml import etree

NS = {"f": "http://university.example/finance"}
DB = os.path.join(os.path.dirname(__file__), "finance.db")


def init_db():
    con = sqlite3.connect(DB)
    con.execute("""CREATE TABLE IF NOT EXISTS invoices(
        request_id TEXT PRIMARY KEY, payer_id TEXT, period TEXT, total INTEGER)""")
    con.commit()
    con.close()


@asynccontextmanager
async def lifespan(app):
    init_db()
    yield

app = FastAPI(title="Finance", lifespan=lifespan)

@app.post("/invoice-requests", status_code=201)
def receive(payload: bytes = Body(media_type="application/xml")):
    try:
        root = etree.fromstring(payload)
        if root.tag != "{%s}invoiceRequest" % NS["f"]:
            raise ValueError("Sai phần tử gốc hoặc namespace")
        req_id = root.get("requestId")
        payer = root.findtext("f:payer/f:payerId", namespaces=NS)
        period = root.findtext("f:billingPeriod", namespaces=NS)
        total = int(root.findtext("f:totalAmount", namespaces=NS) or 0)
        if not all((req_id, payer, period)) or total <= 0:
            raise ValueError("Thiếu trường bắt buộc hoặc tổng tiền sai")
    except (etree.XMLSyntaxError, ValueError) as error:
        raise HTTPException(400, str(error)) from error
    con = sqlite3.connect(DB)
    try:
        with con:
            con.execute("INSERT INTO invoices VALUES(?,?,?,?)",
                        (req_id, payer, period, total))
    except sqlite3.IntegrityError as error:
        raise HTTPException(409, "Trùng requestId") from error
    finally:
        con.close()
    return {"status": "created", "requestId": req_id, "total": total}
```

Ba mã trả về cần giải thích: **201** (đã tạo phiếu), **400** (dữ liệu sai: XML hỏng hoặc thiếu trường), **409** (trùng `requestId`, tức phiếu này đã được nhận, tránh lập hai hóa đơn cho một phiếu đăng ký).

**Kiểm tra bằng Postman** (cũng là bằng chứng “trao đổi thông điệp thật”):

1. Chạy python -m uvicorn finance_app.app:app --port 5002.
2. Trong Postman tạo yêu cầu POST tới `http://127.0.0.1:5002/invoice-requests`.
3. Tab Body chọn `raw`, kiểu `XML`, dán nội dung một tệp `output/*.finance.xml` (hoặc XML Finance ở mục 3.3). Tab Headers đặt `Content-Type: application/xml`.
4. Gửi lần một: mong đợi `201 Created`. Gửi lại lần hai: mong đợi `409`. Sửa XML thành sai cú pháp rồi gửi: mong đợi `400`.
5. Chụp ảnh từng kết quả. Xem dữ liệu đã lưu: `python -c "import sqlite3; print(sqlite3.connect('finance_app/finance.db').execute('select * from invoices').fetchall())"`.

#### Bước C6: Kiểm tra kết quả biến đổi (tuần 3)

Trên các tệp `output/*.finance.xml` do đường ống tạo ra, kiểm tra từng điểm sau và ghi vào báo cáo:

| Điểm kiểm tra | Cách thực hiện | Giá trị mong đợi |
| --- | --- | --- |
| Tổng tiền đúng | Tính tay tổng tín chỉ × đơn giá rồi so với `totalAmount` | V1 1.800.000; V2 2.550.000; V3 12.000.000; V4 5.100.000; V5 1.800.000 |
| Đúng đơn giá theo loại môn | Xem `unitPrice` từng dòng | `THEORY` là 600000, `LAB` là 750000 |
| Namespace đích đúng | Xem thẻ gốc | `xmlns="http://university.example/finance"`, không còn `ac:` |
| Tiếng Việt còn nguyên dấu | Mở `V5_diacritics.finance.xml` | `Nguyễn Thị Hương` |
| Chuyển kiểu thời gian | Xem `issueDate` | `2026-08-15`, không còn phần giờ |
| Mã phiếu | Xem `requestId` | Có tiền tố `INV-` |

**Mở rộng (tùy chọn, tăng điểm):** nếu đã viết `finance.xsd` ở bước C1, thêm vào `process()` của `integrate.py`, ngay sau bước XSLT, đoạn `fin_xsd = etree.XMLSchema(etree.parse("schema/finance.xsd"))` rồi `fin_xsd.validate(xslt(doc))`. Khi đó XML đầu ra cũng được xác thực, và nhóm có thể nói rõ: XSD kiểm tra đầu vào (Academic) lẫn đầu ra (Finance), còn XSLT lo phần chuyển đổi ở giữa.

#### Bước C7: Slide, báo cáo, vấn đáp và danh sách hoàn thành

**Bộ slide gợi ý (10 đến 12 trang):** (1) tên đề tài và phân công; (2) bài toán; (3) XML và namespace; (4) so sánh XSD và XSLT; (5) kiến trúc và luồng dữ liệu; (6) XSD của nhóm; (7) XSLT của nhóm; (8) demo trực tiếp; (9) kiểm thử và bảng kết quả; (10) giới hạn của XSD và quy tắc ngoài XSD; (11) kết luận và hướng phát triển; (12) hỏi đáp.

**Phần báo cáo của C:** (1) XSLT: template, XPath và các lệnh chính; (2) so sánh XSD và XSLT, mở rộng bảng ở mục 1.3; (3) bảng ánh xạ Academic sang Finance; (4) giải thích từng đoạn XSLT; (5) kết quả biến đổi, đặt đầu vào cạnh đầu ra; (6) hạn chế của XSLT 1.0 và hướng nâng cấp lên XSLT 2.0 hoặc 3.0 với Saxon.

**Câu hỏi vấn đáp C nên chuẩn bị:**

- Vì sao XSLT không thay được XSD? Chuyện gì xảy ra nếu đưa XML sai cho XSLT? (Nó vẫn biến đổi nếu well-formed, vì XSLT không phán xét đúng sai.)
- Nếu Finance đổi tên thẻ hay đổi định dạng ngày thì sửa ở đâu? (Chỉ sửa XSLT, không sửa Academic.)
- `exclude-result-prefixes` để làm gì? Vì sao kết quả có namespace Finance mà không có `ac:`?
- Vì sao cần template đệ quy `sumAmount`? Hạn chế nào của XSLT 1.0 gây ra điều đó?
- Có thể thay XSLT bằng đoạn mã Python không? Ưu và nhược điểm?

**Danh sách hoàn thành của C:**

- XSLT chạy độc lập và qua `integrate.py`, ra đúng số tiền của cả năm tài liệu hợp lệ.
- Finance trả đủ ba mã 201, 400 và 409, có ảnh chụp Postman.
- Bảng kiểm tra kết quả biến đổi đã điền xong.
- Bộ slide hoàn chỉnh; phần báo cáo của C đã viết xong.
- C giải thích được XSD và đường ống tích hợp của A.

### 7. Tích hợp, kiểm thử chung và chuẩn bị demo (tuần 3)

#### 7.1 Chạy thử chéo trên máy sạch

Mỗi người clone kho Git vào một thư mục mới (tốt nhất là máy khác hoặc môi trường ảo mới) và chỉ làm theo README. Ghi lại mọi chỗ bị vướng rồi sửa README, không sửa bằng lời nhắn riêng. Đề bài chấm “khả năng chạy lại” (15%), nên đây là bước không được bỏ.

#### 7.2 Kịch bản demo 5 đến 7 phút

1. **A (khoảng 1 phút):** nêu bài toán, chiếu sơ đồ ở mục 1.5. Trước giờ demo xóa `finance_app/finance.db` để chạy từ trạng thái sạch.
2. **A:** mở ba cửa sổ (Academic, Finance, terminal). Chạy `python integrate.py api REG-2026-0001 REG-2026-0002 REG-2026-0003`. Cho xem Finance nhận được ba phiếu và truy vấn bảng `invoices`.
3. **C:** mở XML Academic và XML Finance cạnh nhau (`output/REG-2026-0001.finance.xml`), chỉ ra từng ánh xạ trong bảng mục 3.3. Gọi XSLT với `labRate` khác để cho thấy đơn giá là tham số.
4. **B:** chạy `python integrate.py files samples/invalid samples/business_rule`. Giải thích lần lượt từng loại lỗi (không well-formed, `pattern`, khoảng giá trị và `enumeration`, thiếu thẻ, `unique`) và vì sao B1 qua XSD nhưng vẫn bị chặn.
5. **C:** dùng Postman gửi lại phiếu đã gửi để cho thấy `409`.
6. **A:** tắt cửa sổ Finance, chạy lại một phiếu để cho thấy hệ thống ghi log thay vì sập.

Chuẩn bị sẵn một video quay màn hình toàn bộ kịch bản làm phương án dự phòng, và chạy thử cả kịch bản ít nhất một lần trước ngày bảo vệ.

#### 7.3 Các lỗi thường gặp

| Triệu chứng | Nguyên nhân thường gặp | Cách xử lý |
| --- | --- | --- |
| `No matching global declaration available for the validation root` | XML thiếu namespace Academic, hoặc `targetNamespace` trong XSD sai | Kiểm tra `xmlns:ac` trong XML và `targetNamespace` trong XSD phải trùng nhau từng ký tự |
| `Element ... This element is not expected` | Thứ tự thẻ khác thứ tự trong `xs:sequence` | Sắp lại thẻ đúng thứ tự khai báo |
| `Connection refused` khi chạy `integrate.py` | Chưa bật Academic hoặc Finance | Bật hai ứng dụng trước, mỗi ứng dụng một cửa sổ |
| `Address already in use` | Cổng 5001 hoặc 5002 đang bị tiến trình cũ chiếm | Tắt cửa sổ cũ hoặc đổi cổng ở cả ứng dụng và `integrate.py` |
| Finance trả 409 khi chạy lại | `requestId` đã có trong CSDL Finance | Xóa `finance_app/finance.db` rồi chạy lại |
| `UnicodeEncodeError` hoặc tiếng Việt thành ký tự lạ | Console hoặc tệp không dùng UTF-8 | Đặt `PYTHONUTF8=1`, lưu mọi tệp mã nguồn ở UTF-8 |
| Kết quả XSLT thừa `xmlns:ac` hoặc sai namespace | Thiếu `xmlns` mặc định hoặc `exclude-result-prefixes` | Kiểm tra phần đầu `xsl:stylesheet` |
| XSLT cho giá trị rỗng | Thiếu prefix `ac:` ở một bước XPath | Mọi bước đi vào dữ liệu Academic đều cần `ac:` |

### 8. Cấu trúc báo cáo đề xuất

Báo cáo cần bám theo tiêu chí chấm để mỗi phần đều có chỗ ghi điểm:

| Chương | Nội dung | Tiêu chí liên quan | Phụ trách |
| --- | --- | --- | --- |
| 1. Giới thiệu | Bài toán, phạm vi, công cụ | Phân tích bài toán | A |
| 2. Cơ sở lý thuyết | XML, namespace, parser, well-formed và valid; XSD; XSLT; so sánh XSD và XSLT; so sánh giải pháp (XML và JSON, XSLT và mã Python) | Kiến thức lý thuyết (20%) | B (XML, XSD), C (XSLT, so sánh) |
| 3. Phân tích và thiết kế | Kiến trúc, luồng dữ liệu, hợp đồng dữ liệu, bảng ánh xạ | Thiết kế kiến trúc và luồng dữ liệu (15%) | A, có B và C góp ý |
| 4. Triển khai | Academic, XSD, XSLT, Finance, đường ống tích hợp, trích mã quan trọng | Demo hoạt động (35%) | A, B, C mỗi người phần của mình |
| 5. Kiểm thử | Kịch bản, bảng kết quả 11 tài liệu, sáu kịch bản lỗi, bằng chứng, nhận xét | Kiểm thử và minh chứng (15%) | B, có A |
| 6. Quy tắc nghiệp vụ ngoài XSD | Bảng ở bước B6 | Hiểu nguyên lý | B |
| 7. Hướng dẫn cài đặt và chạy lại | Các lệnh, kết quả mong đợi | Khả năng chạy lại | A |
| 8. Kết luận | Kết quả, hạn chế, hướng phát triển, công cụ AI đã dùng | Tổng hợp | Cả nhóm |
| Phụ lục | Mã nguồn chính, log | Minh chứng | Cả nhóm |

### 9. Thuyết trình và vấn đáp

Điểm thuyết trình và vấn đáp (15%) gắn với từng thành viên, và kết quả cả nhóm còn được điều chỉnh theo khả năng giải thích của mỗi người. Vì vậy:

- **Phân bổ lời nói:** A mở đầu và demo đường ống; B trình bày XSD và kiểm thử; C trình bày XSLT, Finance và kết luận. Mỗi người nói tương đương nhau.
- **Luyện hỏi đáp chéo:** trong tuần 4, mỗi người đặt câu hỏi cho hai người còn lại về phần của người khác. Ai trả lời lúng túng thì phần đó được giải thích lại cho đến khi cả ba đều nắm.
- **Nhớ vài con số mẫu:** V2 cho tổng 2.550.000 (3 × 600.000 + 1 × 750.000), B1 có 27 tín chỉ so với giới hạn 24, mỗi phiếu có từ 1 đến 10 môn.

Các câu hỏi chung cả ba nên trả lời được:

- Mô tả đường đi của dữ liệu từ lúc Academic xuất XML đến lúc Finance lưu phiếu.
- Namespace để làm gì? Nếu hai hệ thống cùng có thẻ `student` thì xử lý thế nào?
- XSD khác XSLT ở đâu? Có thể dùng cái này thay cái kia không?
- Vì sao không gửi thẳng XML của Academic cho Finance?
- Nếu có thêm hệ thống thứ ba (ví dụ Thư viện) cần định dạng khác thì làm gì? (Viết thêm một XSLT, không sửa Academic.)
- So với JSON thì XML trong bài toán này có lợi và bất lợi gì?
- Điểm yếu của mô hình nối từng cặp hệ thống bằng XSLT? (Số bộ chuyển đổi tăng nhanh khi có nhiều hệ thống; khi đó nên xét bus tích hợp hoặc hàng đợi thông điệp.)
- Nếu Finance ngừng hoạt động thì dữ liệu có bị mất không?

### 10. Danh sách kiểm tra trước khi nộp

**Theo bốn sản phẩm của đề bài:**

- Báo cáo có bài toán, kiến thức, kiến trúc, luồng dữ liệu (theo mục 8).
- Mã nguồn, XSD, XSLT, tệp cấu hình và dữ liệu giả lập đều có trong kho.
- README hướng dẫn cài đặt và chạy lại, đã thử trên máy sạch.
- Bằng chứng kiểm thử và nhận xét: log validation, XML sau biến đổi, ảnh Postman.

**Theo yêu cầu cụ thể của chủ đề 13:**

- Có tệp XML, XSD và XSLT chạy được.
- Có ít nhất 5 XML hợp lệ và 3 XML không hợp lệ (nhóm làm 5 và 5, cộng 1 tài liệu vi phạm nghiệp vụ).
- Ghi kết quả validation và dữ liệu XML sau transformation.
- Nêu rõ quy tắc nghiệp vụ nằm ngoài khả năng kiểm tra của XSD.
- Có hoạt động trao đổi dữ liệu thật giữa các thành phần (HTTP giữa Academic, đường ống và Finance), không chỉ ảnh giao diện.
- Có ít nhất một tình huống lỗi được kiểm thử (nhóm làm sáu).

**Theo quy định chung:**

- Chỉ dùng dữ liệu giả lập, không có dữ liệu cá nhân thật.
- Nêu ngắn gọn các công cụ AI đã dùng (nếu có); nhóm đã tự kiểm tra và giải thích được mã nộp.
- Slide hoàn chỉnh; cả ba thành viên hiểu toàn bộ demo.

#### Ba việc đầu tiên trong 48 giờ

- **A:** tạo kho Git, cấu trúc thư mục và nhánh; chạy `create_db.py` để có CSDL giả.
- **B:** chép XSD ở bước B2, chạy thử với XML mẫu ở mục 3.3 và với `I2` (sai mã sinh viên) để thấy một tệp hợp lệ và một tệp không hợp lệ.
- **C:** chép XSLT ở bước C3, chạy thử với XML mẫu ở mục 3.3 và so `totalAmount` với con số 2550000.

Sau đó cả nhóm họp 15 phút để xác nhận hợp đồng dữ liệu (mục 3.3) và đóng băng.

<!-- END PART 2 -->
