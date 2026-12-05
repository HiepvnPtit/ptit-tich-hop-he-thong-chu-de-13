import json

from lxml import etree, isoschematron
import pytest

from pipeline import xmlkit
from tests.make_samples import AC, FIN, ROOT, generate, registration

SAMPLES = ROOT / "samples"
EXPECTED = json.loads((SAMPLES / "expected.json").read_text(encoding="utf-8"))


def load_schema(name):
    return etree.XMLSchema(etree.parse(str(ROOT / "contracts" / name)))


V2 = load_schema("academic.xsd")
V3 = load_schema("academic-v3.xsd")
RULES = isoschematron.Schematron(etree.parse(str(ROOT / "rules/academic.sch")))


def test_reproducible_samples(tmp_path):
    generate(tmp_path)
    valid = sum(row["stage"] == "PASS" for row in EXPECTED.values())
    assert valid == 8 and len(EXPECTED) == 30
    for file in [*SAMPLES.rglob("*.xml"), SAMPLES / "expected.json"]:
        assert file.read_bytes().replace(b"\r\n", b"\n") == (
            tmp_path / file.relative_to(SAMPLES)).read_bytes().replace(b"\r\n", b"\n")


@pytest.mark.parametrize("version,schema", [("2.0", V2), ("2.1", V2), ("3.0", V3)])
@pytest.mark.parametrize("length", [100, 101])
def test_course_name_limit(version, schema, length):
    tree = registration(version=version)
    tree.find(".//{*}courseName").text = "Đ" * length
    assert schema.validate(tree) == (length == 100)


@pytest.mark.parametrize("case", EXPECTED)
def test_sample_contract(case):
    row = EXPECTED[case]
    data = (SAMPLES / row["path"]).read_bytes()
    parser = etree.XMLParser(resolve_entities=False, load_dtd=False, no_network=True)
    if case == "W1":
        with pytest.raises(etree.XMLSyntaxError):
            etree.fromstring(data, parser)
        return
    tree = etree.fromstring(data, parser)
    if case == "A1":
        assert tree.getroottree().docinfo.doctype
        return
    version = (etree.QName(tree).namespace, tree.get("schemaVersion"))
    schemas = {(AC, "2.0"): V2, (AC, "2.1"): V2, (AC + "/v3", "3.0"): V3}
    if row["stage"] == "VERSION":
        assert version not in schemas
        return
    schema = schemas[version]
    if row["stage"] == "XSD":
        with pytest.raises(xmlkit.Rejected) as caught:
            xmlkit.check_xsd(tree, schema)
        assert caught.value.stage == "XSD"
        assert caught.value.errors[0].startswith("dòng ")
        return
    xmlkit.check_xsd(tree, schema)
    if row["stage"] == "RULES":
        with pytest.raises(xmlkit.Rejected) as caught:
            xmlkit.check_rules(tree, RULES)
        assert caught.value.stage == "RULES"
        assert [msg.split()[0] for msg in caught.value.errors] == [f"[{row['rule']}]"]
        return
    if schema is V2:
        xmlkit.check_rules(tree, RULES)
    assert sum(int(node.text) for node in tree.findall(".//{*}credits")) == row["totalCredits"]


@pytest.mark.skipif(not hasattr(xmlkit, "academic_to_finance"), reason="Chờ hàm academic_to_finance của C và bộ chuẩn hóa của A")
@pytest.mark.parametrize("case", EXPECTED)
def test_sample_pipeline(case):
    row = EXPECTED[case]
    data = (SAMPLES / row["path"]).read_bytes()
    if row["stage"] == "PASS":
        invoice = xmlkit.academic_to_finance(data)
        for key in ("totalCredits", "totalAmount"):
            assert int(invoice.findtext(f".//{{{FIN}}}{key}")) == row[key]
    else:
        with pytest.raises(xmlkit.Rejected) as caught:
            xmlkit.academic_to_finance(data)
        assert caught.value.stage == row["stage"]
        if "rule" in row:
            assert any(f"[{row['rule']}]" in message for message in caught.value.errors)

def test_signed_credits_and_extended_year():
    tree = registration()
    tree.find(".//{*}credits").text = "+3"
    xmlkit.check_xsd(tree, V2)
    xmlkit.check_rules(tree, RULES)
    assert tree.findtext(".//{*}credits") == "+3"
    tree.set("submittedAt", "20260-08-15T09:30:00")
    xmlkit.check_xsd(tree, V2)
    with pytest.raises(xmlkit.Rejected, match="BR-04"):
        xmlkit.check_rules(tree, RULES)
