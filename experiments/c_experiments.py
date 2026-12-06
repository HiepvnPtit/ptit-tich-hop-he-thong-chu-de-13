"""Thí nghiệm C: E1, E2, E4."""
import os
from pathlib import Path

from lxml import etree

from pipeline import xmlkit

ROOT = Path(__file__).resolve().parents[1]
SAMPLES = ROOT / "samples"
FIN = "http://university.example/finance"


def table(headers, rows):
    return "\n".join("| " + " | ".join(map(str, r)) + " |" for r in [headers, ["---"] * len(headers), *rows])


def e1():
    rows = []
    xslt = etree.XSLT(etree.parse(str(ROOT / "xslt" / "academic_to_finance.xsl")))
    for case in ("X4", "R1", "X2"):
        expected = __import__("json").loads((SAMPLES / "expected.json").read_text())
        data = (SAMPLES / expected[case]["path"]).read_bytes()
        root = xmlkit.parse_safe(data)
        semester = root.get("semester")
        try:
            rates = xmlkit.load_rates(semester)
            invoice = xslt(root, theoryRate=str(rates["THEORY"]), labRate=str(rates["LAB"])).getroot()
            out_xsd = xmlkit.load_schema("contracts/finance.xsd").validate(invoice)
            try:
                xmlkit.finance_accept(etree.tostring(invoice))
                accepted = "Nhận"
            except xmlkit.Rejected as exc:
                accepted = f"Chặn {exc.stage}"
        except xmlkit.Rejected as exc:
            out_xsd = False
            accepted = f"Chặn {exc.stage}"
        total = invoice.findtext(".//{%s}totalAmount" % FIN) if 'invoice' in locals() else "-"
        rows.append([case, total, "Qua" if out_xsd else "Không", accepted])
    return table(["Mẫu", "Tổng tiền", "Finance XSD", "Finance nhận"], rows)


XSLT = ROOT / "xslt" / "academic_to_finance.xsl"

# E2: (tên lỗi, [(chuỗi gốc trong XSLT, chuỗi thay thế), ...]). Mỗi bản sao chỉ cài đúng một lỗi.
XSLT_BUGS = [
    ("Gõ sai tên thẻ totalAmount",
     [("<totalAmount>", "<totalAmout>"), ("</totalAmount>", "</totalAmout>")]),
    ("Quên namespace mặc định Finance",
     [('\n  xmlns="http://university.example/finance"', "")]),
    ("Nhầm đơn giá LAB chỉ ở dòng chi tiết",
     [("""<xsl:when test="@kind='LAB'"><xsl:value-of select="$labRate"/>""",
       """<xsl:when test="@kind='LAB'"><xsl:value-of select="$theoryRate"/>""")]),
    ("Nhầm đơn giá LAB ở mọi chỗ", [("$labRate", "$theoryRate")]),
]


def _finance_verdict(data):
    try:
        xmlkit.finance_accept(data)
        return "Nhận"
    except xmlkit.Rejected as exc:
        if exc.stage == "RULES":  # kèm mã quy tắc, ví dụ "[FR-04] ..." -> FR-04
            return f"Chặn RULES ({exc.errors[0].split(']')[0].lstrip('[')})"
        return f"Chặn {exc.stage}"


def e2():
    """Cài từng lỗi vào bản sao XSLT, chạy V2 (có môn LAB) qua pipeline rồi gửi Finance."""
    source = XSLT.read_text(encoding="utf-8")
    academic = xmlkit.validate_academic((SAMPLES / "valid" / "V2.xml").read_bytes())
    rates = xmlkit.load_rates(academic.get("semester"))
    rows = []
    for name, replacements in XSLT_BUGS:
        buggy = source
        for old, new in replacements:
            assert old in buggy, f"E2: không tìm thấy chỗ cài lỗi '{name}' trong XSLT"
            buggy = buggy.replace(old, new)
        try:
            xslt = etree.XSLT(etree.fromstring(buggy.encode("utf-8")))
            raw = xslt(academic, theoryRate=str(rates["THEORY"]), labRate=str(rates["LAB"]))
            xslt_error = "Không"
        except (etree.XSLTParseError, etree.XSLTApplyError) as exc:
            rows.append([name, f"Có: {exc}", "–", "–"])
            continue
        try:
            invoice = xmlkit.transform_and_check(academic, xslt)
            pipeline = "Không chặn"
            finance = _finance_verdict(etree.tostring(invoice))
        except xmlkit.Rejected as exc:
            pipeline = f"Chặn {exc.stage}"
            finance = _finance_verdict(etree.tostring(raw))  # giả sử pipeline bỏ OUT_*, gửi thẳng
        rows.append([name, xslt_error, pipeline, finance])
    return table(["Lỗi cài vào XSLT", "XSLT báo lỗi", "Pipeline (OUT_XSD/OUT_RULES)",
                  "Finance nhận bản XSLT sinh ra"], rows)


def _tamper_total(root):
    root.find(f".//{{{FIN}}}totalAmount").text = "1550000"


def _tamper_consistent(root):
    """3 TC -> 1 TC ở môn lý thuyết và sửa mọi con số liên quan để vẫn khớp FR-01..05."""
    line = root.find(f".//{{{FIN}}}line[@kind='THEORY']")
    line.set("credits", "1")
    line.set("amount", line.get("unitPrice"))
    sub = root.find(f".//{{{FIN}}}subtotal[@kind='THEORY']")
    sub.set("credits", "1")
    sub.set("amount", line.get("unitPrice"))
    lines = root.findall(f".//{{{FIN}}}line")
    root.find(f".//{{{FIN}}}totalCredits").text = str(sum(int(l.get("credits")) for l in lines))
    root.find(f".//{{{FIN}}}totalAmount").text = str(sum(int(l.get("amount")) for l in lines))


def _accept_with(data, require_signature):
    old = os.environ.get("REQUIRE_SIGNATURE")
    os.environ["REQUIRE_SIGNATURE"] = "1" if require_signature else "0"
    try:
        return _finance_verdict(data)
    finally:
        if old is None:
            os.environ.pop("REQUIRE_SIGNATURE", None)
        else:
            os.environ["REQUIRE_SIGNATURE"] = old


def e4():
    """Sửa hóa đơn V2 trên đường truyền; so Finance khi không/có yêu cầu chữ ký."""
    import tempfile
    from copy import deepcopy

    from pipeline import signing

    invoice = xmlkit.academic_to_finance((SAMPLES / "valid" / "V2.xml").read_bytes())
    cases = [("Không sửa (đối chứng)", None), ("(a) Chỉ sửa totalAmount", _tamper_total),
             ("(b) Sửa nhất quán 3 TC → 1 TC", _tamper_consistent)]
    rows = []
    old_keys = os.environ.get("SIGNING_KEYS_DIR")
    with tempfile.TemporaryDirectory() as keys:
        os.environ["SIGNING_KEYS_DIR"] = keys
        try:
            for signed in (False, True):
                base = signing.sign(invoice) if signed else deepcopy(invoice)
                for name, tamper in cases:
                    doc = deepcopy(base)
                    if tamper:
                        tamper(doc)
                    data = etree.tostring(doc)
                    rows.append(["Đã ký" if signed else "Chưa ký", name,
                                 _accept_with(data, False), _accept_with(data, True)])
        finally:
            if old_keys is None:
                os.environ.pop("SIGNING_KEYS_DIR", None)
            else:
                os.environ["SIGNING_KEYS_DIR"] = old_keys
    return table(["Bản gửi", "Sửa trên đường truyền", "Finance không yêu cầu chữ ký",
                  "Finance yêu cầu chữ ký"], rows)


def experiments():
    return {"E1": e1(), "E2": e2(), "E4": e4()}


if __name__ == "__main__":
    for name, result in experiments().items():
        print(f"## {name}\n\n{result}\n")
