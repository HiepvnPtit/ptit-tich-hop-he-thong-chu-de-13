"""Thí nghiệm của A: E7a (đổi cấu trúc CSDL) và kịch bản Finance tắt.

Chạy riêng: python -m experiments.a_experiments  (run_experiments.py cũng gọi các hàm này).
E6 (DOM/iterparse) nằm ở experiments/e6_local.py.
"""
import csv
import sqlite3
import tempfile
from contextlib import closing
from pathlib import Path

from lxml import etree

from academic_app import repository
from academic_app.create_db import REGISTRATIONS, create_db
from academic_app.render import render
from experiments.e7 import old_repository
from pipeline import integrate

ROOT = Path(__file__).resolve().parents[1]


def _c14n(data):
    return etree.tostring(etree.fromstring(data), method="c14n")


def e7a():
    """So XML 2.0 xuất từ CSDL cũ và CSDL mới bằng C14N."""
    rows = []
    with tempfile.TemporaryDirectory() as work:
        old_db = old_repository.create_old_db(Path(work) / "old.db")
        new_db = create_db(Path(work) / "new.db")
        with closing(sqlite3.connect(old_db)) as old_conn, repository.connect(new_db) as new_conn:
            for registration_id, *_ in REGISTRATIONS:
                old_xml = render(old_repository.get_registration(old_conn, registration_id), "2.0")
                new_xml = render(repository.get_registration(new_conn, registration_id), "2.0")
                same = _c14n(old_xml) == _c14n(new_xml)
                rows.append([registration_id, "Giống" if same else "Khác"])
    table = "\n".join(["| Phiếu | XML 2.0 từ CSDL cũ và mới (C14N) |", "| --- | --- |",
                       *[f"| {a} | {b} |" for a, b in rows]])
    note = ("Tệp phải sửa khi đổi cấu trúc CSDL: `academic_app/create_db.py`, "
            "`academic_app/repository.py`. Không đổi: `render.py`, XSD, Schematron, XSLT, Finance.")
    return table + "\n\n" + note


def finance_down():
    """Chạy pipeline với Finance không chạy: không sập, ghi SEND_FAILED, XML vẫn giữ."""
    if not hasattr(integrate.xmlkit, "academic_to_finance"):
        return "Chưa chạy được: chờ `academic_to_finance()` của C (cần có XML Finance để gửi)."
    with tempfile.TemporaryDirectory() as work:
        output = Path(work)
        options = integrate.Options(output=output, no_send=False, sign=False, version="2.1",
                                    academic_url="http://127.0.0.1:9",
                                    finance_url="http://127.0.0.1:9")  # cổng 9: không có dịch vụ
        results = list(integrate.run_files([ROOT / "samples" / "valid"], options))
        integrate.write_report(results, output / "run_report.csv")
        with (output / "run_report.csv").open(encoding="utf-8-sig") as stream:
            failed = sum("SEND_FAILED" in row["detail"] for row in csv.DictReader(stream))
        kept = len(list((output / "finance").glob("*.xml")))
    return (f"{len(results)} tài liệu chạy hết, {failed} dòng SEND_FAILED, "
            f"{kept} tệp XML Finance vẫn được giữ.")


def experiments():
    return {"E7a": e7a(), "Finance tắt": finance_down()}


if __name__ == "__main__":
    for name, result in experiments().items():
        print(f"## {name}\n\n{result}\n")
