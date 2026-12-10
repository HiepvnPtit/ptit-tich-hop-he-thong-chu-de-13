import os

import pytest
from fastapi.testclient import TestClient
from lxml import etree

from finance_app.app import create_app
from pipeline import xmlkit
from tests.make_samples import PAIR, registration


@pytest.fixture
def client(tmp_path):
    return TestClient(create_app(tmp_path / "finance.db"))


def invoice_bytes():
    return etree.tostring(xmlkit.academic_to_finance(etree.tostring(registration(PAIR))))


def test_finance_api_create_repeat_and_conflict(client):
    payload = invoice_bytes()
    first = client.post("/invoice-requests", content=payload, headers={"Content-Type": "application/xml"})
    assert first.status_code == 201
    repeat = client.post("/invoice-requests", content=payload, headers={"Content-Type": "application/xml"})
    assert repeat.status_code == 200

    changed = etree.fromstring(payload)
    ns = "{http://university.example/finance}"
    changed.find(".//" + ns + "payer/" + ns + "payerName").text = "Tên khác"
    conflict = client.post("/invoice-requests", content=etree.tostring(changed),
                           headers={"Content-Type": "application/xml"})
    assert conflict.status_code == 409


def test_finance_api_rejects_bad_xml_and_serves_html(client):
    bad = client.post("/invoice-requests", content=b"<invoiceRequest>",
                      headers={"Content-Type": "application/xml"})
    assert bad.status_code == 400
    assert bad.json()["stage"] == "PARSE"

    created = client.post("/invoice-requests", content=invoice_bytes(),
                          headers={"Content-Type": "application/xml"})
    assert created.status_code == 201
    xml = client.get("/invoices/INV-REG-2026-0001")
    assert xml.status_code == 200
    html = client.get("/invoices/INV-REG-2026-0001/html")
    assert html.status_code == 200
    assert "2550000" in html.text


def test_finance_rejects_old_semester_rate(client):
    data = etree.tostring(registration(PAIR, semester="2026-2"))
    payload = etree.tostring(xmlkit.academic_to_finance(data))
    changed = etree.fromstring(payload)
    ns = "{http://university.example/finance}"
    lab_line = changed.find(".//" + ns + "line[@kind='LAB']")
    lab_line.set("unitPrice", "750000")
    lab_line.set("amount", str(int(lab_line.get("credits")) * 750000))
    lab_subtotal = changed.find(".//" + ns + "subtotal[@kind='LAB']")
    lab_subtotal.set("amount", lab_line.get("amount"))
    theory_subtotal = changed.find(".//" + ns + "subtotal[@kind='THEORY']")
    total_amount = changed.find(".//" + ns + "summary/" + ns + "totalAmount")
    total_amount.text = str(int(theory_subtotal.get("amount")) + int(lab_subtotal.get("amount")))
    response = client.post("/invoice-requests", content=etree.tostring(changed),
                           headers={"Content-Type": "application/xml"})
    assert response.status_code == 400
    assert response.json()["stage"] == "APP"


def test_finance_api_signature_requirement(client, monkeypatch):
    monkeypatch.setenv("REQUIRE_SIGNATURE", "1")
    response = client.post("/invoice-requests", content=invoice_bytes(),
                           headers={"Content-Type": "application/xml"})
    assert response.status_code == 400
    assert response.json()["stage"] == "SIG"


@pytest.fixture
def signing_keys(tmp_path, monkeypatch):
    from pipeline import signing

    monkeypatch.setenv("SIGNING_KEYS_DIR", str(tmp_path / "keys"))
    monkeypatch.setenv("REQUIRE_SIGNATURE", "1")
    return signing


def signed_invoice(signing):
    return signing.sign(etree.fromstring(invoice_bytes()))


def test_finance_api_accepts_valid_signature(client, signing_keys):
    response = client.post("/invoice-requests", content=etree.tostring(signed_invoice(signing_keys)),
                           headers={"Content-Type": "application/xml"})
    assert response.status_code == 201


def test_signature_rejects_tampered_document(signing_keys):
    signed = signed_invoice(signing_keys)
    signed.find(".//{http://university.example/finance}totalAmount").text = "1"
    with pytest.raises(xmlkit.Rejected) as caught:
        xmlkit.finance_accept(etree.tostring(signed))
    assert caught.value.stage == "SIG"


def test_signature_rejects_document_signed_with_another_key(signing_keys, tmp_path, monkeypatch):
    monkeypatch.setenv("SIGNING_KEYS_DIR", str(tmp_path / "attacker"))
    forged = signing_keys.sign(etree.fromstring(invoice_bytes()))
    monkeypatch.setenv("SIGNING_KEYS_DIR", str(tmp_path / "keys"))
    signing_keys.ensure_demo_keys()  # Finance tin đúng chứng chỉ của Academic, không phải của kẻ gian
    with pytest.raises(xmlkit.Rejected) as caught:
        xmlkit.finance_accept(etree.tostring(forged))
    assert caught.value.stage == "SIG"


def test_sign_does_not_modify_caller_tree(signing_keys):
    original = etree.fromstring(invoice_bytes())
    before = etree.tostring(original)
    signing_keys.sign(original)
    assert etree.tostring(original) == before


def test_openapi_describes_xml_body_so_swagger_can_post(client):
    spec = client.get("/openapi.json").json()
    post = spec["paths"]["/invoice-requests"]["post"]
    xml_body = post["requestBody"]["content"]["application/xml"]
    assert "INV-REG-2026-0001" in xml_body["example"]
    assert {"200", "201", "400", "409"} <= set(post["responses"])
    get = spec["paths"]["/invoices/{invoice_id}"]["get"]
    assert "application/xml" in get["responses"]["200"]["content"]


def test_swagger_example_invoice_is_accepted(client):
    example = client.get("/openapi.json").json()["paths"]["/invoice-requests"]["post"][
        "requestBody"]["content"]["application/xml"]["example"]
    response = client.post("/invoice-requests", content=example.encode("utf-8"),
                           headers={"Content-Type": "application/xml"})
    assert response.status_code == 201


def test_rejection_is_logged_with_stage_and_reason(client, caplog):
    with caplog.at_level("WARNING", logger="uvicorn.error"):
        client.post("/invoice-requests", content=b"<invoiceRequest>", headers={"Content-Type": "application/xml"})
    assert "Finance chặn ở tầng PARSE" in caplog.text
