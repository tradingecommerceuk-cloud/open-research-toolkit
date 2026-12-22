"""Offline structural audit of a research evidence CSV. Python 3.9+."""
import argparse
import csv
import json
from urllib.parse import urlparse

REQUIRED = ("claim", "source", "evidence", "status")

def audit(rows):
    findings = []
    total = 0
    complete = 0
    for number, row in enumerate(rows, 2):
        total += 1
        issues = []
        for field in REQUIRED:
            if not (row.get(field) or "").strip():
                issues.append("missing_" + field)
        source = (row.get("source") or "").strip()
        if source:
            parsed = urlparse(source)
            if not ((parsed.scheme in ("https", "http") and parsed.hostname) or source.startswith("10.")):
                issues.append("source_format_unrecognised")
        if (row.get("status") or "").strip().lower() != "verified":
            issues.append("not_marked_verified")
        if not issues:
            complete += 1
        else:
            findings.append({"row": number, "issues": issues})
    return {"rows": total, "structurally_complete_and_marked_verified": complete,
            "coverage_percent": round(100 * complete / total, 1) if total else None,
            "findings": findings,
            "limitation": "Structural checks only; source existence, accuracy and entailment are not verified."}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file")
    args = parser.parse_args()
    with open(args.csv_file, encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        if not set(REQUIRED).issubset(reader.fieldnames or []):
            parser.error("CSV requires columns: " + ", ".join(REQUIRED))
        print(json.dumps(audit(reader), indent=2))

if __name__ == "__main__":
    main()
