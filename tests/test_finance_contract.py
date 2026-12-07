from pathlib import Path

from lxml import etree, isoschematron
import pytest

from pipeline.xmlkit import Rejected, check_rules, check_xsd
from tests.make_samples import FIN, ROOT

SCHEMA = etree.XMLSchema(etree.parse(str(ROOT / "contracts/finance.xsd")))
RULES = isoschematron.Schematron(etree.parse(str(ROOT / "rules/finance.sch")))


@pytest.fixture
def invoice():
    return etree.parse(str(Path(__file__).with_name("finance-v2-example.xml"))).getroot()


def test_invoice(invoice):
    check_xsd(invoice, SCHEMA)
    check_rules(invoice, RULES)


@pytest.mark.parametrize("element,field,value,rule", [
    ("line", "unitPrice", "1", "FR-01"), ("line", "lineNo", "3", "FR-02"),
    ("subtotal", "amount", "1", "FR-03"), ("subtotal", "credits", "1", "FR-03"),
    ("totalAmount", None, "1", "FR-04"), ("totalCredits", None, "1", "FR-05"),
])
def test_finance_rule(invoice, element, field, value, rule):
    node = invoice.find(f".//{{{FIN}}}{element}")
    if field:
        node.set(field, value)
    else:
        node.text = value
    check_xsd(invoice, SCHEMA)
    with pytest.raises(Rejected, match=rule):
        check_rules(invoice, RULES)


def test_missing_subtotal(invoice):
    subtotal = invoice.find(".//{*}subtotal")
    subtotal.getparent().remove(subtotal)
    check_xsd(invoice, SCHEMA)
    with pytest.raises(Rejected, match="FR-03"):
        check_rules(invoice, RULES)


@pytest.mark.parametrize("element,field,value", [("line", "lineNo", "2"), ("subtotal", "kind", "LAB")])
def test_duplicate_key(invoice, element, field, value):
    invoice.find(f".//{{{FIN}}}{element}").set(field, value)
    with pytest.raises(Rejected, match="XSD"):
        check_xsd(invoice, SCHEMA)

def test_signed_invoice_amount(invoice):
    line = invoice.find(".//{*}line")
    line.set("amount", "+" + line.get("amount"))
    check_xsd(invoice, SCHEMA)
    check_rules(invoice, RULES)
    assert line.get("amount").startswith("+")
