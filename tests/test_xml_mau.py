"""Mốc M0: hai XML viết tay trong docs/xml-mau/ là chuẩn để đối chiếu hợp đồng và XSLT."""
from lxml import etree

from pipeline import xmlkit
from tests.make_samples import ROOT

FOLDER = ROOT / "docs" / "xml-mau"


def canonical(element):
    """C14N bỏ khoảng trắng định dạng và chú thích, để so nội dung chứ không so cách xuống dòng."""
    parser = etree.XMLParser(remove_blank_text=True, remove_comments=True)
    reparsed = etree.fromstring(etree.tostring(element), parser)
    return etree.tostring(reparsed, method="c14n")


def test_academic_sample_passes_every_academic_stage():
    tree = xmlkit.validate_academic((FOLDER / "academic-mau.xml").read_bytes())
    assert tree.get("registrationId") == "REG-2026-0001"


def test_finance_sample_is_accepted_by_finance():
    xmlkit.finance_accept((FOLDER / "finance-mau.xml").read_bytes())


def test_xslt_output_equals_hand_written_finance_sample():
    produced = xmlkit.academic_to_finance((FOLDER / "academic-mau.xml").read_bytes())
    expected = xmlkit.parse_safe((FOLDER / "finance-mau.xml").read_bytes())
    assert canonical(produced) == canonical(expected)
