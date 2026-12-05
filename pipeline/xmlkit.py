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
