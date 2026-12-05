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
