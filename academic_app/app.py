"""Academic API (cổng 5001).

Chạy: python -m academic_app.create_db   rồi   python -m academic_app.app
GET /registrations/{id}/xml?version=2.0|2.1|3.0  (mặc định 2.1)
  200 XML | 404 không có phiếu | 422 version sai | 500 XML tự sinh sai hợp đồng
"""
import os
from pathlib import Path
from typing import Literal

from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import Response

from academic_app import repository
from academic_app.create_db import DEFAULT_DB, create_db
from academic_app.render import render
from pipeline import xmlkit


def self_check(data):
    """Academic không gửi đi thứ mình chưa kiểm tra: PARSE, VERSION, XSD (và RULES cho bản 2.x)."""
    tree = xmlkit.parse_safe(data)
    version = xmlkit.detect_version(tree)
    xmlkit.check_xsd(tree, xmlkit.load_schema(xmlkit.SUPPORTED_VERSIONS[version]))
    if version[0] == xmlkit.AC_NS:  # academic.sch viết cho namespace 2.x
        xmlkit.check_rules(tree, xmlkit.load_rules())


def create_app(db_path=None):
    db_path = Path(db_path or os.environ.get("ACADEMIC_DB", DEFAULT_DB))
    if not db_path.exists():
        create_db(db_path)
    app = FastAPI(title="Academic")

    @app.get("/registrations/{registration_id}/xml", response_class=Response, responses={
        200: {"description": "XML phiếu đăng ký", "content": {"application/xml": {"schema": {"type": "string"}}}},
        404: {"description": "Không có phiếu"},
        500: {"description": "XML tự sinh sai hợp đồng"}})
    def registration_xml(registration_id: str,
                         version: Literal["2.0", "2.1", "3.0"] = Query("2.1")):
        with repository.connect(db_path) as conn:
            registration = repository.get_registration(conn, registration_id)
        if registration is None:
            raise HTTPException(404, f"không có phiếu {registration_id}")
        try:
            data = render(registration, version)
            self_check(data)
        except (ValueError, xmlkit.Rejected) as exc:
            stage = getattr(exc, "stage", "RENDER")
            errors = getattr(exc, "errors", [str(exc)])
            raise HTTPException(500, {"stage": stage, "errors": errors}) from exc
        return Response(data, media_type="application/xml")

    @app.get("/registrations")
    def registration_ids():
        with repository.connect(db_path) as conn:
            return repository.list_registration_ids(conn)

    return app


app = create_app()

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=int(os.environ.get("ACADEMIC_PORT", 5001)))
