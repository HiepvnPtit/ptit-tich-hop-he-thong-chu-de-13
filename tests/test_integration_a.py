"""Test phần của A: parse_safe, nhận diện phiên bản, normalize, Academic API, đường ống, E7a."""
import csv
import json

import pytest
from fastapi.testclient import TestClient
from lxml import etree

from academic_app.app import create_app
from academic_app.create_db import REGISTRATIONS
from experiments import a_experiments
from pipeline import integrate, xmlkit
from tests.make_samples import ROOT, registration

SAMPLES = ROOT / "samples"
EXPECTED = json.loads((SAMPLES / "expected.json").read_text(encoding="utf-8"))
HAS_V3_XSLT = (ROOT / xmlkit.V3_TO_V2_XSL).exists()


def sample(case):
    return (SAMPLES / EXPECTED[case]["path"]).read_bytes()


# ---- PARSE -----------------------------------------------------------------

def test_parse_safe_accepts_valid_document():
    root = xmlkit.parse_safe(sample("V2"))
    assert etree.QName(root).localname == "registration"


@pytest.mark.parametrize("case", ["W1", "A1"])
def test_parse_safe_rejects_malformed_and_doctype(case):
    with pytest.raises(xmlkit.Rejected) as caught:
        xmlkit.parse_safe(sample(case))
    assert caught.value.stage == "PARSE"


def test_parse_safe_never_expands_internal_entities():
    bomb = (b'<!DOCTYPE r [<!ENTITY a "aaaaaaaaaa"><!ENTITY b "&a;&a;&a;&a;&a;&a;&a;&a;">]>'
            b"<r>&b;</r>")
    with pytest.raises(xmlkit.Rejected, match="DOCTYPE"):
        xmlkit.parse_safe(bomb)


def test_parse_safe_requires_bytes():
    with pytest.raises(TypeError):
        xmlkit.parse_safe("<registration/>")


# ---- VERSION / NORMALIZE ---------------------------------------------------

@pytest.mark.parametrize("case", ["X1", "N1", "N2"])
def test_unknown_versions_stop_at_version(case):
    with pytest.raises(xmlkit.Rejected) as caught:
        xmlkit.normalize(xmlkit.parse_safe(sample(case)))
    assert caught.value.stage == "VERSION"


@pytest.mark.parametrize("version", ["2.0", "2.1"])
def test_normalize_keeps_v2_documents(version):
    tree = registration(version=version)
    assert xmlkit.normalize(tree) is tree


def test_v3_layout_errors_stop_at_xsd_before_normalize():
    with pytest.raises(xmlkit.Rejected) as caught:
        xmlkit.normalize(xmlkit.parse_safe(sample("X10")))
    assert caught.value.stage == "XSD"


@pytest.mark.skipif(HAS_V3_XSLT, reason="đã có XSLT chuẩn hóa của C")
def test_missing_v3_xslt_is_reported_as_normalize():
    with pytest.raises(xmlkit.Rejected) as caught:
        xmlkit.normalize(xmlkit.parse_safe(sample("V8")))
    assert caught.value.stage == "NORMALIZE"


@pytest.mark.skipif(not HAS_V3_XSLT, reason="chờ xslt/academic_v3_to_v2.xsl của C")
def test_v3_is_normalized_to_valid_v21():
    tree = xmlkit.normalize(xmlkit.parse_safe(sample("V8")))
    assert tree.get("schemaVersion") == "2.1"
    xmlkit.check_xsd(tree, xmlkit.load_schema("contracts/academic.xsd"))


@pytest.mark.parametrize("case", [c for c, row in EXPECTED.items() if row["stage"] != "PASS"])
def test_validate_academic_stops_at_expected_stage(case):
    with pytest.raises(xmlkit.Rejected) as caught:
        xmlkit.validate_academic(sample(case))
    assert caught.value.stage == EXPECTED[case]["stage"]


# ---- Academic API ----------------------------------------------------------

@pytest.fixture(scope="module")
def client(tmp_path_factory):
    return TestClient(create_app(tmp_path_factory.mktemp("academic") / "academic.db"))


@pytest.mark.parametrize("registration_id", [r[0] for r in REGISTRATIONS])
@pytest.mark.parametrize("version", ["2.0", "2.1", "3.0"])
def test_api_serves_every_registration_in_every_version(client, registration_id, version):
    response = client.get(f"/registrations/{registration_id}/xml", params={"version": version})
    assert response.status_code == 200
    assert response.headers["content-type"].startswith("application/xml")
    root = xmlkit.parse_safe(response.content)
    assert root.get("schemaVersion") == version
    assert root.get("registrationId") == registration_id


def test_api_defaults_to_v21_and_drops_phone_in_v20(client):
    v21 = xmlkit.parse_safe(client.get("/registrations/REG-2026-0001/xml").content)
    v20 = xmlkit.parse_safe(
        client.get("/registrations/REG-2026-0001/xml", params={"version": "2.0"}).content)
    assert v21.get("schemaVersion") == "2.1" and v21.find(".//{*}phone") is not None
    assert v20.find(".//{*}phone") is None


def test_api_status_codes(client):
    assert client.get("/registrations/REG-2026-9999/xml").status_code == 404
    assert client.get("/registrations/REG-2026-0001/xml?version=9.0").status_code == 422


def test_api_returns_500_when_own_xml_breaks_contract(client, monkeypatch):
    from academic_app import app as app_module

    monkeypatch.setattr(app_module, "render", lambda *_: b"<registration/>")
    response = client.get("/registrations/REG-2026-0001/xml")
    assert response.status_code == 500
    assert response.json()["detail"]["stage"] == "VERSION"


# ---- Đường ống -------------------------------------------------------------

def options(tmp_path, **overrides):
    values = dict(output=tmp_path, no_send=True, sign=False, version="2.1",
                  academic_url="http://127.0.0.1:9", finance_url="http://127.0.0.1:9")
    return integrate.Options(**{**values, **overrides})


def fake_invoice(data):
    xmlkit.validate_academic(data)
    return etree.fromstring(b'<invoiceRequest xmlns="http://university.example/finance"/>')


def test_files_mode_reports_every_sample(tmp_path):
    results = list(integrate.run_files([SAMPLES], options(tmp_path)))
    assert len(results) == len(EXPECTED)
    for result in results:
        if EXPECTED[result.case]["stage"] != "PASS":
            assert result.match == "yes", result


def test_report_has_agreed_columns(tmp_path):
    results = list(integrate.run_files([SAMPLES / "attack"], options(tmp_path)))
    integrate.write_report(results, tmp_path / "run_report.csv")
    with (tmp_path / "run_report.csv").open(encoding="utf-8-sig") as stream:
        rows = list(csv.DictReader(stream))
    assert list(rows[0]) == integrate.REPORT_COLUMNS
    assert rows[0]["case"] == "A1" and rows[0]["match"] == "yes"


def test_finance_down_does_not_crash_and_keeps_xml(tmp_path, monkeypatch):
    monkeypatch.setattr(integrate, "transform", fake_invoice)
    results = list(integrate.run_files([SAMPLES / "valid" / "V1.xml"],
                                       options(tmp_path, no_send=False)))
    assert results[0].actual_stage == "PASS"
    assert results[0].detail.startswith("SEND_FAILED")
    assert (tmp_path / "finance" / "V1.xml").exists()


def test_api_mode_reports_fetch_failure(tmp_path):
    results = list(integrate.run_api(["REG-2026-0001"], options(tmp_path)))
    assert results[0].actual_stage == "FETCH_FAILED"


def test_main_exit_code_reflects_mismatches(tmp_path):
    args = ["files", str(SAMPLES / "xsd_invalid"), "--no-send", "--output", str(tmp_path)]
    assert integrate.main(args) == 0
    assert (tmp_path / "run_report.csv").exists()


# ---- E7a -------------------------------------------------------------------

def test_e7a_old_and_new_database_give_identical_v20_xml():
    table = a_experiments.e7a()
    assert table.count("| Giống |") == len(REGISTRATIONS)
