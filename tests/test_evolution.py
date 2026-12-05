import pytest
from lxml import etree

from experiments.run_experiments import schema
from pipeline import xmlkit
from tests.make_samples import registration, PAIR


@pytest.mark.parametrize("version,old,new,v3", [
    ("2.0", True, True, False),
    ("2.1", False, True, False),
    ("3.0", False, False, True),
])
def test_schema_compatibility(version, old, new, v3):
    tree = registration(PAIR, version=version)
    for file, expected in [("experiments/e7/academic-2.0.xsd", old),
                           ("contracts/academic.xsd", new), ("contracts/academic-v3.xsd", v3)]:
        assert schema(file).validate(tree) == expected


@pytest.mark.skipif(not hasattr(xmlkit, "academic_to_finance"), reason="Chờ pipeline của A/C")
@pytest.mark.parametrize("version", ["2.0", "3.0"])
def test_same_invoice_after_evolution(version):
    def invoice(ver):
        data = etree.tostring(registration(PAIR, version=ver))
        return etree.tostring(xmlkit.academic_to_finance(data), method="c14n")
    assert invoice(version) == invoice("2.1")

def test_old_reader_accepts_long_course_name():
    tree = registration()
    tree.find(".//{*}courseName").text = "A" * 101
    assert schema("experiments/e7/academic-2.0.xsd").validate(tree)
    assert not schema("contracts/academic.xsd").validate(tree)
