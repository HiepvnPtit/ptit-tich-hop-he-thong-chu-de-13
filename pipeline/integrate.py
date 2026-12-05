"""Đường ống tích hợp Academic -> Finance.

  python -m pipeline.integrate files samples/valid samples/xsd_invalid ...
  python -m pipeline.integrate api REG-2026-0001 REG-2026-0002 [--version 3.0]
Tùy chọn: --no-send (không gọi Finance), --sign (ký trước khi gửi).
Địa chỉ dịch vụ: biến môi trường ACADEMIC_URL (mặc định http://127.0.0.1:5001),
FINANCE_URL (mặc định http://127.0.0.1:5002).

Ghi output/finance/<tên>.xml cho mỗi tài liệu biến đổi thành công và output/run_report.csv
(case, expected_stage, actual_stage, match, detail). Finance không phản hồi: ghi SEND_FAILED,
giữ lại XML, chạy tiếp tài liệu sau.
"""
import argparse
import csv
import json
import os
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Callable, Optional

import requests
from lxml import etree

from pipeline import xmlkit

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "output"
EXPECTED_FILE = ROOT / "samples" / "expected.json"
TIMEOUT = 5
NO_XSLT = "NO_XSLT"  # tài liệu qua hết các tầng phía Academic nhưng chưa có academic_to_finance (C)
REPORT_COLUMNS = ["case", "expected_stage", "actual_stage", "match", "detail"]


@dataclass(frozen=True)
class Result:
    case: str
    expected_stage: str
    actual_stage: str
    detail: str

    @property
    def match(self):
        if not self.expected_stage:
            return ""
        return "yes" if self.expected_stage == self.actual_stage else "no"

    def row(self):
        return [self.case, self.expected_stage, self.actual_stage, self.match, self.detail]


def transform(data):
    """bytes Academic -> cây Finance, hoặc None nếu C chưa có academic_to_finance."""
    if hasattr(xmlkit, "academic_to_finance"):
        return xmlkit.academic_to_finance(data)
    xmlkit.validate_academic(data)
    return None


def send(data, finance_url):
    """Trả (actual_stage, detail) sau khi POST sang Finance."""
    try:
        response = requests.post(f"{finance_url}/invoice-requests", data=data, timeout=TIMEOUT,
                                 headers={"Content-Type": "application/xml"})
    except requests.RequestException as exc:
        return "PASS", f"SEND_FAILED: {type(exc).__name__} – XML vẫn giữ trong output/finance/"
    if response.status_code == 201:
        return "PASS", "Finance 201: tạo mới"
    if response.status_code == 200:
        return "PASS", "Finance 200: đã nhận trước đó (cùng nội dung)"
    if response.status_code == 400:
        try:
            body = response.json()
            return f"FINANCE:{body.get('stage')}", "; ".join(body.get("errors", []))
        except ValueError:
            return "FINANCE:400", response.text[:300]
    if response.status_code == 409:
        return "FINANCE:CONFLICT", "Finance 409: trùng requestId nhưng khác nội dung"
    return f"FINANCE:{response.status_code}", response.text[:300]


def process(case, data, expected_stage, options):
    try:
        invoice = transform(data)
    except xmlkit.Rejected as exc:
        return Result(case, expected_stage, exc.stage, "; ".join(exc.errors))
    if invoice is None:
        return Result(case, expected_stage, NO_XSLT,
                      "qua PARSE..RULES; chờ academic_to_finance() của C")
    if options.sign:
        invoice = options.signer(invoice)
        payload = etree.tostring(invoice, encoding="UTF-8", xml_declaration=True)
    else:
        payload = etree.tostring(invoice, encoding="UTF-8", xml_declaration=True,
                                 pretty_print=True)
    target = options.output / "finance" / f"{case}.xml"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(payload)
    if options.no_send:
        return Result(case, expected_stage, "PASS", f"đã ghi {target.name}; không gửi (--no-send)")
    stage, detail = send(payload, options.finance_url)
    return Result(case, expected_stage, stage, detail)


def load_expected(path=EXPECTED_FILE):
    if not Path(path).exists():
        return {}
    return {case: row["stage"] for case, row in
            json.loads(Path(path).read_text(encoding="utf-8")).items()}


def collect_files(paths):
    files = []
    for path in map(Path, paths):
        if path.is_dir():
            files.extend(sorted(path.rglob("*.xml")))
        elif path.is_file():
            files.append(path)
        else:
            raise SystemExit(f"Không tìm thấy: {path}")
    return files


def run_files(paths, options):
    expected = load_expected()
    for file in collect_files(paths):
        yield process(file.stem, file.read_bytes(), expected.get(file.stem, ""), options)


def fetch(registration_id, version, academic_url):
    """Trả (bytes, None) hoặc (None, lỗi)."""
    url = f"{academic_url}/registrations/{registration_id}/xml"
    try:
        response = requests.get(url, params={"version": version}, timeout=TIMEOUT)
    except requests.RequestException as exc:
        return None, f"không gọi được Academic: {type(exc).__name__}"
    if response.status_code != 200:
        return None, f"Academic {response.status_code}: {response.text[:300]}"
    return response.content, None


def run_api(registration_ids, options):
    for registration_id in registration_ids:
        data, error = fetch(registration_id, options.version, options.academic_url)
        if error:
            yield Result(registration_id, "PASS", "FETCH_FAILED", error)
        else:
            yield process(registration_id, data, "PASS", options)


def write_report(results, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8-sig") as stream:  # BOM để Excel đọc đúng tiếng Việt
        writer = csv.writer(stream)
        writer.writerow(REPORT_COLUMNS)
        writer.writerows(result.row() for result in results)


def load_signer():
    try:
        from pipeline import signing
        return signing.sign
    except (ImportError, AttributeError):
        raise SystemExit("--sign: chưa có pipeline/signing.py với hàm sign(tree) (phần của C)")


@dataclass(frozen=True)
class Options:
    output: Path
    no_send: bool
    sign: bool
    version: str
    academic_url: str
    finance_url: str
    signer: Optional[Callable] = None


def parse_args(argv):
    parser = argparse.ArgumentParser(prog="python -m pipeline.integrate",
                                     description="Đường ống Academic -> Finance")
    parser.add_argument("mode", choices=["files", "api"])
    parser.add_argument("targets", nargs="+", help="thư mục/tệp XML (files) hoặc mã phiếu (api)")
    parser.add_argument("--version", default="2.1", choices=["2.0", "2.1", "3.0"],
                        help="phiên bản yêu cầu từ Academic (chế độ api)")
    parser.add_argument("--no-send", action="store_true", help="không gửi sang Finance")
    parser.add_argument("--sign", action="store_true", help="ký XML trước khi gửi")
    parser.add_argument("--output", type=Path, default=OUTPUT, help="thư mục kết quả")
    return parser.parse_args(argv)


def main(argv=None):
    args = parse_args(argv)
    options = Options(
        output=args.output, no_send=args.no_send, sign=args.sign, version=args.version,
        academic_url=os.environ.get("ACADEMIC_URL", "http://127.0.0.1:5001").rstrip("/"),
        finance_url=os.environ.get("FINANCE_URL", "http://127.0.0.1:5002").rstrip("/"),
        signer=load_signer() if args.sign else None)
    run = run_files if args.mode == "files" else run_api
    results = []
    for result in run(args.targets, options):
        results.append(result)
        print(f"{result.case:16} {result.actual_stage:12} {result.match:3} {result.detail}")
    report = options.output / "run_report.csv"
    write_report(results, report)
    mismatches = sum(result.match == "no" for result in results)
    print(f"\n{len(results)} tài liệu, {mismatches} lệch kỳ vọng. Báo cáo: {report}")
    return 1 if mismatches else 0


if __name__ == "__main__":
    sys.exit(main())
