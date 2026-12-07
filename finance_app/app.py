"""Finance API: POST/GET invoice và trang HTML."""
import os
import sqlite3
from pathlib import Path

from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import Response
from lxml import etree

from pipeline import xmlkit

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_DB = ROOT / "finance_app" / "finance.db"


def create_app(db_path=None):
    db_path = Path(db_path or os.environ.get("FINANCE_DB", DEFAULT_DB))
    db_path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(db_path)
    conn.execute("CREATE TABLE IF NOT EXISTS invoices (request_id TEXT PRIMARY KEY, c14n TEXT NOT NULL, xml TEXT NOT NULL)")
    conn.commit()
    conn.close()
    app = FastAPI(title="Finance")

    def upsert(request_id, c14n, payload):
        conn = sqlite3.connect(db_path)
        try:
            row = conn.execute("SELECT c14n FROM invoices WHERE request_id=?", (request_id,)).fetchone()
            if row is None:
                conn.execute("INSERT INTO invoices(request_id,c14n,xml) VALUES(?,?,?)",
                             (request_id, c14n, payload))
                conn.commit()
                return 201
            if row[0] != c14n:
                conn.close()
                return 409
            conn.close()
            return 200
        finally:
            try:
                conn.close()
            except Exception:
                pass

    @app.post("/invoice-requests")
    async def receive(request: Request):
        payload = await request.body()
        try:
            root = xmlkit.finance_accept(payload)
        except xmlkit.Rejected as exc:
            return Response(content=__import__("json").dumps({"stage": exc.stage, "errors": exc.errors}, ensure_ascii=False),
                            status_code=400, media_type="application/json")
        request_id = root.get("requestId")
        c14n = etree.tostring(root, method="c14n", exclusive=True).decode("utf-8")
        status = upsert(request_id, c14n, payload.decode("utf-8"))
        if status == 409:
            raise HTTPException(409, "trùng requestId nhưng nội dung khác")
        return Response(status_code=status)

    @app.get("/invoices/{invoice_id}")
    def get_invoice(invoice_id: str):
        conn = sqlite3.connect(db_path)
        row = conn.execute("SELECT xml FROM invoices WHERE request_id=?", (invoice_id,)).fetchone()
        conn.close()
        if row is None:
            raise HTTPException(404, "không tìm thấy hóa đơn")
        return Response(row[0], media_type="application/xml")

    @app.get("/invoices/{invoice_id}/html")
    def get_html(invoice_id: str):
        conn = sqlite3.connect(db_path)
        row = conn.execute("SELECT xml FROM invoices WHERE request_id=?", (invoice_id,)).fetchone()
        conn.close()
        if row is None:
            raise HTTPException(404, "không tìm thấy hóa đơn")
        tree = xmlkit.parse_safe(row[0].encode("utf-8"))
        xslt = etree.XSLT(etree.parse(str(ROOT / "xslt" / "invoice_to_html.xsl")))
        html = etree.tostring(xslt(tree), encoding="UTF-8", method="html", pretty_print=True)
        return Response(html, media_type="text/html")

    return app


app = create_app()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=int(os.environ.get("FINANCE_PORT", 5002)))
