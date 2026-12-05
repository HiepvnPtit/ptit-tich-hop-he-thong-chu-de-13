"""Các tầng kiểm tra hợp đồng dùng chung cho Academic và Finance."""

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
        sch.assertValid(tree)
    except etree.DocumentInvalid as exc:
        errors = []
        for entry in exc.error_log:
            failure = etree.fromstring(entry.message.encode("utf-8"))
            message = failure.findtext("{http://purl.oclc.org/dsdl/svrl}text")
            errors.append(f"[{failure.get('id')}] {message.strip()}")
        raise Rejected("RULES", errors) from exc
