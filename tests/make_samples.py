"""Sinh bộ mẫu Academic và oracle tính tay theo hướng dẫn 05."""
import json
from pathlib import Path

from lxml import etree

ROOT = Path(__file__).resolve().parents[1]
AC = "http://university.example/academic"
FIN = "http://university.example/finance"
THEORY = "THEORY"
LAB = "LAB"
ONE = [(THEORY, 3)]
PAIR = [*ONE, (LAB, 1)]


def registration(courses=ONE, version="2.0", semester="2026-1", namespace=None):
    uri = (AC + "/v3" if version == "3.0" else AC) if namespace is None else namespace
    prefix = f"{{{uri}}}" if uri else ""
    root = etree.Element(prefix + "registration", nsmap={None: uri} if uri else {})
    root.attrib.update(dict(schemaVersion=version, semester=semester,
                            registrationId="REG-2026-0001", submittedAt="2026-08-15T09:30:00"))
    student = etree.SubElement(root, prefix + "student")
    fields = [("studentId", "SV20260001")]
    if version == "3.0":
        fields += [("familyName", "Nguyễn Minh"), ("givenName", "An")]
    else:
        fields.append(("fullName", "Nguyễn Minh An"))
    fields.append(("email", "an+ptit@example.org"))
    if version in ("2.1", "3.0"):
        fields.append(("phone", "0912345678"))
    for key, value in fields:
        etree.SubElement(student, prefix + key).text = value
    items = etree.SubElement(root, prefix + "courses")
    for i, (kind, credits) in enumerate(courses, start=1):
        course = etree.SubElement(items, prefix + "course", kind=kind)
        if kind == LAB:
            course.set("coreq", "IS301")
        for key, value in [("courseCode", f"IS{300+i}"), ("courseName", f"Học phần {i}"),
                           ("credits", str(credits))]:
            etree.SubElement(course, prefix + key).text = value
    return root


def generate(folder):
    expected = {}

    def save(case, group, root, stage, **details):
        target = folder / group / f"{case}.xml"
        target.parent.mkdir(parents=True, exist_ok=True)
        data = root if isinstance(root, bytes) else etree.tostring(
            root, encoding="UTF-8", xml_declaration=True, pretty_print=True)
        target.write_bytes(data)
        expected[case] = dict(path=f"{group}/{case}.xml", stage=stage, **details)

    valid = [
        ("V1", registration(), 3, 1800000),
        ("V2", registration(PAIR), 4, 2550000),
        ("V3", registration([(THEORY, 6)] * 4), 24, 14400000),
        ("V4", registration([(THEORY, 2)] * 8 + [(LAB, 1)] * 2), 18, 11100000),
        ("V5", registration(PAIR, semester="2026-2"), 4, 2640000),
        ("V6", registration(ONE * 2), 6, 3600000),
        ("V7", registration(PAIR, version="2.1"), 4, 2550000),
        ("V8", registration(version="3.0"), 3, 1800000),
    ]
    for case, root, credits, amount in valid:
        # V7 and V8 replay V2 and V1 through newer contracts.
        number = {"V7": "2", "V8": "1"}.get(case, case[1:])
        root.set("registrationId", f"REG-2026-{int(number):04d}")
        if case == "V6":
            root.find(".//{*}courseName").text = "Dữ liệu & tích hợp"
        save(case, "valid", root, "PASS", totalCredits=credits, totalAmount=amount)
    save("W1", "not_wellformed", b"<registration>", "PARSE")
    # Inert identifier, never referenced. The parser must reject the DOCTYPE itself.
    save("A1", "attack", b'<!DOCTYPE registration [<!ENTITY marker SYSTEM "urn:example:unused">]>\n'
         + etree.tostring(registration()), "PARSE")
    for case, root in [("X1", registration(namespace="")), ("N1", registration(version="9.0")),
                       ("N2", registration(namespace=AC + "/v4"))]:
        save(case, "version_invalid", root, "VERSION")

    def invalid(case, root):
        save(case, "xsd_invalid", root, "XSD")

    invalid("X2", registration([(THEORY, 7)]))
    invalid("X3", registration([("PRACTICE", 3)]))
    root = registration(ONE * 2)
    root.findall(".//{*}courseCode")[1].text = "IS301"
    invalid("X4", root)
    root = registration(PAIR)
    root.find(".//{*}course[@kind='LAB']").set("coreq", "IS999")
    invalid("X5", root)
    root = registration()
    root[0].remove(root.find(".//{*}email"))
    invalid("X6", root)
    invalid("X7", registration([(THEORY, 1)] * 11))
    root = registration()
    root.find(".//{*}fullName").text = "   "
    invalid("X8", root)
    root = registration()
    root.set("submittedAt", "15/08/2026 09:30")
    invalid("X9", root)
    root = registration(version="3.0")
    root[0].remove(root.find(".//{*}givenName"))
    invalid("X10", root)
    root = registration(version="2.1")
    root.find(".//{*}phone").text = "+84912345678"
    invalid("X11", root)
    root = registration(namespace=AC + "/v3")
    root.set("schemaVersion", "3.0")
    invalid("X12", root)
    root = registration()
    root.find(".//{*}courseName").text = "Đ" * 101
    invalid("X13", root)
    r2 = registration(PAIR)
    del r2[1][1].attrib["coreq"]
    r3 = registration(PAIR + [(LAB, 1)])
    r3[1][2].set("coreq", "IS302")
    r4 = registration()
    r4.set("submittedAt", "2025-08-15T09:30:00")
    for n, root in enumerate([registration([(THEORY, 5)] * 5), r2, r3, r4], 1):
        save(f"R{n}", "rule_invalid", root, "RULES", rule=f"BR-0{n}")
    save("R5", "rule_invalid", registration(ONE + [(LAB, 1)] * 3), "RULES", rule="BR-05")
    (folder / "expected.json").write_text(json.dumps(expected, indent=2) + "\n", encoding="utf-8")
    return expected


if __name__ == "__main__":
    expected = generate(ROOT / "samples")
    from collections import Counter
    for stage, count in Counter(case["stage"] for case in expected.values()).items():
        print(f"{stage:8} {count:2}")
    print(f"Total    {len(expected):2}")
