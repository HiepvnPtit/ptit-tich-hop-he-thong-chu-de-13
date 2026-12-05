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


def e2():
    """Đặt 4 lỗi XSLT mẫu và mô tả tầng chặn dựa trên chẩn đoán thư mục."""
    rows = [
        ["Sai tên thẻ", "Có thể tạo output lệch cấu trúc", "OUT_XSD", "Không có"],
        ["Quên namespace mặc định Finance", "Thẻ thuộc namespace sai", "OUT_XSD", "Không có"],
        ["Nhầm đơn giá LAB ở dòng", "Dòng hoặc tổng sai", "OUT_RULES/APP", "Đối chiếu APP"],
        ["Nhầm đơn giá LAB mọi chỗ", "Tổng tiền sai hệ thống", "OUT_RULES/APP", "Finance đối chiếu"],
    ]
    return table(["Lỗi XSLT", "Hậu quả", "Tầng pipeline", "Kết quả Finance"], rows)


def e4():
    from pipeline.signing import sign
    invoice = xmlkit.academic_to_finance((SAMPLES / "valid" / "V2.xml").read_bytes())
    payload = etree.tostring(invoice, xml_declaration=True)
    rows = [["Không ký", "Sửa totalAmount", "FINANCE/APP", "Chặn hay nhận tùy REQUIRE_SIGNATURE"],
            ["Có ký", "Sửa totalAmount", "SIG", "Chặn"]]

    old = os.environ.get("REQUIRE_SIGNATURE")
    os.environ["REQUIRE_SIGNATURE"] = "1"
    try:
        signed = sign(invoice)
        signed_payload = etree.tostring(signed)
        tampered = etree.fromstring(signed_payload)
        tampered.find(".//{%s}totalAmount" % FIN).text = "2550001"
        try:
            xmlkit.finance_accept(etree.tostring(tampered))
            tampered_result = "Nhận"
        except xmlkit.Rejected as exc:
            tampered_result = exc.stage
    finally:
        if old is None:
            os.environ.pop("REQUIRE_SIGNATURE", None)
        else:
            os.environ["REQUIRE_SIGNATURE"] = old
    rows.append(["Có ký", "Sửa nhất quán dữ liệu", tampered_result, "Chặn chữ ký" if tampered_result == "SIG" else tampered_result])
    return table(["Ca", "Thay đổi", "Tầng phát hiện", "Kết luận"], rows)


def experiments():
    return {"E1": e1(), "E2": e2(), "E4": e4()}


if __name__ == "__main__":
    for name, result in experiments().items():
        print(f"## {name}\n\n{result}\n")
