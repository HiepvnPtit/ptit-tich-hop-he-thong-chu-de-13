"""Ký và xác minh XMLDSig cho XML Finance bằng khóa demo cục bộ."""
import tempfile
from pathlib import Path

from cryptography import x509
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.x509.oid import NameOID
from lxml import etree
from signxml import XMLSigner, XMLVerifier

from pipeline.xmlkit import Rejected

DS = "http://www.w3.org/2000/09/xmldsig#"


def _make_demo_files(directory):
    directory = Path(directory)
    key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    subject = x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, "PTIT Demo")])
    import datetime
    now = datetime.datetime.now(datetime.timezone.utc)
    cert = (x509.CertificateBuilder().subject_name(subject).issuer_name(subject)
            .public_key(key.public_key()).serial_number(x509.random_serial_number())
            .not_valid_before(now)
            .not_valid_after(now.replace(year=2030))
            .sign(key, hashes.SHA256()))
    key_path = directory / "demo-key.pem"
    cert_path = directory / "demo-cert.pem"
    key_path.write_bytes(key.private_bytes(serialization.Encoding.PEM,
                                           serialization.PrivateFormat.PKCS8,
                                           serialization.NoEncryption()))
    cert_path.write_bytes(cert.public_bytes(serialization.Encoding.PEM))
    return key_path, cert_path


def sign(tree):
    """Pretty-print trước khi ký, thêm XMLDSig tại cuối invoiceRequest."""
    root = tree.getroot() if hasattr(tree, "getroot") else tree
    etree.indent(root, space="  ")
    with tempfile.TemporaryDirectory() as work:
        key_path, cert_path = _make_demo_files(work)
        key = serialization.load_pem_private_key(key_path.read_bytes(), password=None)
        cert_pem = cert_path.read_bytes()
        try:
            signed = XMLSigner(signature_algorithm="rsa-sha256",
                               digest_algorithm="sha256").sign(root, key=key, cert=cert_pem)
        except Exception as exc:
            raise Rejected("SIG", [str(exc)]) from exc
    return signed


def verify(tree):
    """Xác minh chữ ký XMLDSig; sửa dữ liệu làm verify thất bại."""
    root = tree.getroot() if hasattr(tree, "getroot") else tree
    try:
        cert_path = None
        signature = root.find("{%s}Signature" % DS)
        if signature is None:
            raise Rejected("SIG", ["thiếu chữ ký XMLDSig"])
        XMLVerifier().verify(root)
    except Rejected:
        raise
    except Exception as exc:
        raise Rejected("SIG", [f"chữ ký không hợp lệ: {exc}"]) from exc
