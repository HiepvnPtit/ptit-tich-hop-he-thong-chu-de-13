"""Chạy từ gốc repo: python -m experiments.run_experiments."""
import json
from pathlib import Path

from lxml import etree, isoschematron

from pipeline.xmlkit import Rejected, check_rules, check_xsd

ROOT = Path(__file__).resolve().parents[1]
SAMPLES = ROOT / "samples"


def schema(name):
    return etree.XMLSchema(etree.parse(str(ROOT / name)))


def sample(case, expected):
    parser = etree.XMLParser(resolve_entities=False, load_dtd=False, no_network=True)
    return etree.parse(str(SAMPLES / expected[case]["path"]), parser)


def table(headers, rows):
    return "\n".join("| " + " | ".join(map(str, row)) + " |"
                     for row in [headers, ["---"] * len(headers), *rows])


def experiments():
    expected = json.loads((SAMPLES / "expected.json").read_text(encoding="utf-8"))
    current = schema("contracts/academic.xsd")
    old = schema("experiments/e7/academic-2.0.xsd")
    v3 = schema("contracts/academic-v3.xsd")
    rules = isoschematron.Schematron(etree.parse(str(ROOT / "rules/academic.sch")))
    rows = []
    for case in ("R1", "R2", "R3", "R4", "R5"):
        tree = sample(case, expected)
        check_xsd(tree, current)
        try:
            check_rules(tree, rules)
        except Rejected as exc:
            if not any(f"[{expected[case]['rule']}]" in msg for msg in exc.errors):
                raise
            rows.append([case, "Đạt", " ".join(exc.errors)])
        else:
            raise AssertionError(f"{case} phải bị chặn")
    e3 = table(["Mẫu", "XSD", "Schematron"], rows)
    dtd = etree.DTD(str(ROOT / "experiments/academic.dtd"))
    verdict = {True: "Đạt", False: "Chặn"}
    rows = []
    for i in range(1, 10):
        case = f"X{i}"
        tree = sample(case, expected)
        rows.append([case, verdict[dtd.validate(tree)], verdict[current.validate(tree)]])
    e5 = table(["Mẫu", "DTD", "XSD v2 trực tiếp"], rows)
    rows = []
    for case in ("V2", "V7", "V8", "X10", "X12", "X13"):
        tree = sample(case, expected)
        rows.append([case, tree.getroot().get("schemaVersion"),
                     *[verdict[s.validate(tree)] for s in (old, current, v3)]])
    e7 = table(["Mẫu", "Bản", "XSD cũ 2.0", "XSD 2.x", "XSD 3.0"], rows)
    return {"E3": e3, "E5": e5, "E7b–c": e7}


if __name__ == "__main__":
    from experiments import a_experiments, c_experiments

    results = {**experiments(), **a_experiments.experiments(), **c_experiments.experiments()}
    output = ROOT / "output/experiments.md"
    output.parent.mkdir(exist_ok=True)
    report = "\n\n".join(f"## {name}\n\n{result}" for name, result in results.items())
    output.write_text(report + "\n", encoding="utf-8")
    print(report)
