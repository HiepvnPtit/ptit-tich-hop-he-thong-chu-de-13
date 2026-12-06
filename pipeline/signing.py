"""Ký và xác minh XMLDSig cho XML Finance bằng một cặp khóa demo cố định.

Academic (bên gửi) giữ khóa bí mật để ký; Finance (bên nhận) chỉ tin đúng chứng chỉ của Academic.
Khóa sinh một lần vào thư mục keys/ (đã có trong .gitignore), đổi chỗ bằng biến SIGNING_KEYS_DIR.
"""
import datetime
import os
from copy import deepcopy
from pathlib import Path

from cryptography import x509
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.x509.oid import NameOID
from lxml import etree
from signxml import XMLSigner, XMLVerifier

from pipeline.xmlkit import Rejected

ROOT = Path(__file__).resolve().parents[1]
DS = "http://www.w3.org/2000/09/xmldsig#"
KEY_FILE = "academic-key.pem"
CERT_FILE = "academic-cert.pem"


def keys_dir():
    return Path(os.environ.get("SIGNING_KEYS_DIR", ROOT / "keys"))


def ensure_demo_keys(directory=None):
    """Sinh cặp khóa + chứng chỉ tự ký nếu chưa có; trả (đường dẫn khóa, đường dẫn chứng chỉ)."""
    directory = Path(directory or keys_dir())
    key_path, cert_path = directory / KEY_FILE, directory / CERT_FILE
    if key_path.exists() and cert_path.exists():
        return key_path, cert_path
    directory.mkdir(parents=True, exist_ok=True)
    key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    subject = x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, "Academic demo (PTIT)")])
    now = datetime.datetime.now(datetime.timezone.utc)
    cert = (x509.CertificateBuilder().subject_name(subject).issuer_name(subject)
            .public_key(key.public_key()).serial_number(x509.random_serial_number())
            .not_valid_before(now - datetime.timedelta(minutes=5))
            .not_valid_after(now + datetime.timedelta(days=365))
            .sign(key, hashes.SHA256()))
    key_path.write_bytes(key.private_bytes(serialization.Encoding.PEM,
                                           serialization.PrivateFormat.PKCS8,
                                           serialization.NoEncryption()))
    cert_path.write_bytes(cert.public_bytes(serialization.Encoding.PEM))
    return key_path, cert_path


def sign(tree):
    """Trả bản sao đã ký (enveloped, cuối invoiceRequest). Định dạng trước khi ký, không sau."""
    root = deepcopy(tree.getroot() if hasattr(tree, "getroot") else tree)
    etree.indent(root, space="  ")
    key_path, cert_path = ensure_demo_keys()
    try:
        return XMLSigner(signature_algorithm="rsa-sha256", digest_algorithm="sha256").sign(
            root, key=key_path.read_bytes(), cert=cert_path.read_bytes())
    except Exception as exc:
        raise Rejected("SIG", [f"không ký được: {exc}"]) from exc


def verify(tree):
    """Xác minh bằng chứng chỉ Academic đã biết trước, không tin chứng chỉ đi kèm trong tài liệu."""
    root = tree.getroot() if hasattr(tree, "getroot") else tree
    if root.find(f"{{{DS}}}Signature") is None:
        raise Rejected("SIG", ["thiếu chữ ký XMLDSig"])
    cert_path = keys_dir() / CERT_FILE
    if not cert_path.exists():
        raise Rejected("SIG", [f"Finance chưa có chứng chỉ của Academic ({cert_path})"])
    try:
        result = XMLVerifier().verify(root, x509_cert=cert_path.read_bytes())
    except Exception as exc:
        raise Rejected("SIG", [f"chữ ký không hợp lệ: {exc}"]) from exc
    if etree.QName(result.signed_xml).localname != etree.QName(root).localname:
        raise Rejected("SIG", ["chữ ký không bao toàn bộ invoiceRequest"])
    return result.signed_xml
