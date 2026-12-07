"""Các tầng kiểm tra hợp đồng dùng chung cho Academic và Finance."""

from copy import deepcopy

from lxml import etree

class Rejected(ValueError):
    def __init__(self, stage, errors):
        self.stage = stage
        self.errors = list(errors)
        super().__init__(f"{stage}: {'; '.join(self.errors)}")


def check_xsd(tree, schema):
    """schema là một lxml.etree.XMLSchema đã nạp."""
    try:
        schema.assertValid(tree)
    except etree.DocumentInvalid as exc:
        raise Rejected("XSD", [f"dòng {e.line}: {e.message}" for e in exc.error_log]) from exc


def check_rules(tree, sch):
    """ISO Schematron ghi mỗi failed-assert dưới dạng XML trong nhật ký lỗi."""
    try:
        # XPath 1.0 number() rejects the leading plus permitted by xs:integer.
        # Work on a validation copy so signatures and caller-owned XML stay intact.
        root = tree.getroot() if hasattr(tree, "getroot") else tree
        ns = {"a": "http://university.example/academic", "f": "http://university.example/finance"}
        numeric = ("a:courses/a:course/a:credits | f:summary/f:totalCredits | f:summary/f:totalAmount"
                   " | f:lineItems/f:line/@lineNo | f:lineItems/f:line/@unitPrice"
                   " | f:lineItems/f:line/@amount | f:lineItems/f:line/@credits"
                   " | f:summary/f:subtotal/@amount | f:summary/f:subtotal/@credits")
        signed = f"({numeric})[starts-with(normalize-space(.), '+')]"
        if root.xpath(f"boolean({signed})", namespaces=ns):
            root = deepcopy(root)
            for value in root.xpath(signed, namespaces=ns):
                if isinstance(value, etree._Element):
                    value.text = value.text.strip()[1:]
                else:
                    value.getparent().set(value.attrname, value.strip()[1:])
        sch.assertValid(root)
    except etree.DocumentInvalid as exc:
        errors = []
        for entry in exc.error_log:
            failure = etree.fromstring(entry.message.encode("utf-8"))
            message = failure.findtext("{http://purl.oclc.org/dsdl/svrl}text")
            errors.append(f"[{failure.get('id')}] {message.strip()}")
        raise Rejected("RULES", errors) from exc


# ---------------------------------------------------------------------------
# Phần của C: biểu phí, chuyển Academic sang Finance và kiểm tra Finance.
# ---------------------------------------------------------------------------

from functools import lru_cache

@lru_cache(maxsize=None)
def _load_tariff():
    return etree.parse(str(ROOT / "finance_app" / "tariff.xml"))


@lru_cache(maxsize=None)
def _load_c_xslt(relative_path):
    path = ROOT / relative_path
    if not path.exists():
        raise Rejected("OUT_XSD", [f"thiếu XSLT {relative_path}"])
    return etree.XSLT(etree.parse(str(path)))


def load_rates(semester):
    """Đọc đơn giá THEORY/LAB theo học kỳ; thiếu học kỳ hoặc cấu hình là Rejected(APP)."""
    try:
        root = _load_tariff().getroot()
        node = root.xpath(f"./semester[@id=$semester]", semester=semester)
        if not node:
            raise Rejected("APP", [f"không có biểu phí cho học kỳ {semester}"])
        rates = {rate.get("kind"): int(rate.text.strip())
                 for rate in node[0].xpath("./rate")}
        if set(rates) != {"THEORY", "LAB"}:
            raise Rejected("APP", [f"biểu phí học kỳ {semester} thiếu THEORY hoặc LAB"])
        return rates
    except Rejected:
        raise
    except (etree.XMLSyntaxError, OSError, ValueError) as exc:
        raise Rejected("APP", [f"không đọc được biểu phí: {exc}"]) from exc


def transform_and_check(academic, xslt):
    """Cây Academic v2 đã kiểm tra -> Finance element đã qua OUT_XSD và OUT_RULES.

    Tách riêng để E2 chạy được cùng các bước này với một bản XSLT bị cài lỗi.
    """
    rates = load_rates(academic.get("semester"))
    try:
        result = xslt(academic, theoryRate=str(rates["THEORY"]), labRate=str(rates["LAB"]))
    except etree.XSLTApplyError as exc:
        raise Rejected("OUT_XSD", [str(exc)]) from exc
    invoice = result.getroot()
    if invoice is None:
        raise Rejected("OUT_XSD", ["XSLT không sinh ra tài liệu"])
    try:
        check_xsd(invoice, load_schema("contracts/finance.xsd"))
    except Rejected as exc:
        raise Rejected("OUT_XSD", exc.errors) from exc
    try:
        check_rules(invoice, load_rules("rules/finance.sch"))
    except Rejected as exc:
        raise Rejected("OUT_RULES", exc.errors) from exc
    return invoice


def academic_to_finance(data):
    """Academic bytes -> Finance element đã qua OUT_XSD và OUT_RULES."""
    academic = validate_academic(data)
    return transform_and_check(academic, _load_c_xslt("xslt/academic_to_finance.xsl"))


def finance_accept(data):
    """Finance tự xác thực hóa đơn: PARSE -> SIG (nếu bật) -> XSD -> RULES -> APP."""
    tree = parse_safe(data)
    root = _root(tree)

    import os
    if os.environ.get("REQUIRE_SIGNATURE") == "1":
        ds = "{http://www.w3.org/2000/09/xmldsig#}Signature"
        if root.find(ds) is None:
            raise Rejected("SIG", ["thiếu chữ ký XMLDSig"])
        try:
            from pipeline.signing import verify
            verify(tree)
        except Rejected:
            raise
        except Exception as exc:
            raise Rejected("SIG", [str(exc)]) from exc

    try:
        check_xsd(root, load_schema("contracts/finance.xsd"))
    except Rejected as exc:
        raise Rejected("XSD", exc.errors) from exc
    try:
        check_rules(root, load_rules("rules/finance.sch"))
    except Rejected as exc:
        raise Rejected("RULES", exc.errors) from exc

    semester = root.findtext("{%s}billingPeriod" % FIN_NS)
    try:
        tariffs = load_rates(semester)
    except Rejected:
        raise
    ns = {"f": FIN_NS}
    for line in root.xpath("./f:lineItems/f:line", namespaces=ns):
        kind = line.get("kind")
        if kind not in tariffs:
            raise Rejected("APP", [f"loại môn {kind} không có trong biểu phí"])
        if int(line.get("unitPrice")) != tariffs[kind]:
            raise Rejected("APP", [f"đơn giá {kind} không khớp biểu phí học kỳ {semester}"])
        if int(line.get("amount")) != int(line.get("credits")) * tariffs[kind]:
            raise Rejected("APP", [f"thành tiền dòng {line.get('lineNo')} không khớp biểu phí"])
    return root


# ---------------------------------------------------------------------------
# Phần của A: PARSE, VERSION, NORMALIZE và ghép các tầng phía Academic.
# ---------------------------------------------------------------------------

from functools import lru_cache
from pathlib import Path

from lxml import isoschematron

ROOT = Path(__file__).resolve().parents[1]
AC_NS = "http://university.example/academic"
AC3_NS = "http://university.example/academic/v3"
FIN_NS = "http://university.example/finance"

# (namespace, schemaVersion) -> tệp XSD dùng để kiểm tra phiên bản đó.
SUPPORTED_VERSIONS = {
    (AC_NS, "2.0"): "contracts/academic.xsd",
    (AC_NS, "2.1"): "contracts/academic.xsd",
    (AC3_NS, "3.0"): "contracts/academic-v3.xsd",
}
V3_TO_V2_XSL = "xslt/academic_v3_to_v2.xsl"


def _root(tree):
    return tree.getroot() if hasattr(tree, "getroot") else tree


def parse_safe(data):
    """bytes -> phần tử gốc. Không tải DTD, không mở thực thể, không ra mạng; có DOCTYPE là từ chối."""
    if isinstance(data, str):
        raise TypeError("parse_safe nhận bytes, không nhận str (để giữ đúng khai báo encoding)")
    parser = etree.XMLParser(resolve_entities=False, load_dtd=False, no_network=True,
                             dtd_validation=False, huge_tree=False, remove_blank_text=False)
    try:
        root = etree.fromstring(data, parser)
    except etree.XMLSyntaxError as exc:
        errors = [f"dòng {e.line}: {e.message}" for e in exc.error_log] or [str(exc)]
        raise Rejected("PARSE", errors) from exc
    if root.getroottree().docinfo.doctype:
        raise Rejected("PARSE", ["tài liệu có DOCTYPE; hợp đồng không cho phép DTD/thực thể"])
    return root


def detect_version(tree):
    """Trả (namespace, schemaVersion) nếu được hỗ trợ, ngược lại Rejected("VERSION")."""
    root = _root(tree)
    key = (etree.QName(root).namespace, root.get("schemaVersion"))
    if key not in SUPPORTED_VERSIONS:
        namespace = key[0] or "(không có namespace)"
        raise Rejected("VERSION", [f"không hỗ trợ namespace {namespace} với schemaVersion={key[1]}"])
    return key


@lru_cache(maxsize=None)
def load_schema(relative_path):
    return etree.XMLSchema(etree.parse(str(ROOT / relative_path)))


@lru_cache(maxsize=None)
def load_rules(relative_path="rules/academic.sch"):
    return isoschematron.Schematron(etree.parse(str(ROOT / relative_path)))


@lru_cache(maxsize=None)
def _load_xslt(relative_path):
    path = ROOT / relative_path
    if not path.exists():
        raise Rejected("NORMALIZE", [f"chưa có {relative_path} (XSLT chuẩn hóa của C)"])
    return etree.XSLT(etree.parse(str(path)))


def normalize(tree):
    """Cây vừa parse -> cây Academic v2 hợp lệ (VERSION -> XSD -> NORMALIZE).

    Bản 2.0/2.1 giữ nguyên. Bản 3.0 được XSLT của C chuyển về 2.1, rồi kiểm tra lại bằng
    academic.xsd: lỗi lúc này là lỗi của bộ chuyển, nên báo ở tầng NORMALIZE chứ không phải XSD.
    """
    root = _root(tree)
    version = detect_version(root)
    check_xsd(root, load_schema(SUPPORTED_VERSIONS[version]))
    if version[1] != "3.0":
        return root
    try:
        result = _load_xslt(V3_TO_V2_XSL)(root)
    except etree.XSLTApplyError as exc:
        raise Rejected("NORMALIZE", [str(exc)]) from exc
    converted = result.getroot()
    if converted is None:
        raise Rejected("NORMALIZE", ["XSLT chuẩn hóa không sinh ra tài liệu"])
    try:
        detect_version(converted)
        check_xsd(converted, load_schema("contracts/academic.xsd"))
    except Rejected as exc:
        raise Rejected("NORMALIZE", exc.errors) from exc
    return converted


def validate_academic(data):
    """PARSE -> VERSION -> XSD -> NORMALIZE -> RULES. Trả cây Academic v2 sẵn sàng cho XSLT.

    academic_to_finance() của C có thể gọi hàm này rồi chỉ cần làm XSLT, OUT_XSD, OUT_RULES.
    """
    tree = normalize(parse_safe(data))
    check_rules(tree, load_rules())
    return tree
