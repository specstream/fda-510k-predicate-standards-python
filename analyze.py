"""Summarize the FDA 510(k) predicate and standards dataset.

Usage: python analyze.py [path/to/fda_510k_predicates_standards_2026.csv]
Standard library only.
"""
import collections
import csv
import re
import sys
from pathlib import Path

DEFAULT = Path(__file__).parent / "data" / "fda_510k_predicates_standards_2026.csv"
K_NUMBER = re.compile(r"\b(?:K|DEN|P)\d{6}\b")

STANDARDS = {
    "ISO 10993 (biocompatibility)": "ISO 10993",
    "IEC 60601 (electrical safety and EMC)": "IEC 60601",
    "IEC 62304 (software life cycle)": "IEC 62304",
    "ISO 14971 (risk management)": "ISO 14971",
    "IEC 62366 (usability)": "IEC 62366",
    "IEC 62133 (batteries)": "IEC 62133",
    "ISO 11135 (ethylene oxide sterilization)": "ISO 11135",
    "ISO 11137 (radiation sterilization)": "ISO 11137",
}


def cites(row, standard):
    return standard in (row["Standards cited"] or "")


def show(title, pairs, total):
    print(f"\n{title}")
    for label, count in pairs:
        print(f"  {label:<44} {count:>4}  {100 * count / total:5.1f}%")


def main(path):
    rows = list(csv.DictReader(open(path, newline="", encoding="utf-8")))
    n = len(rows)
    print(f"{n} clearances, decided {min(r['Decision date'] for r in rows)} to {max(r['Decision date'] for r in rows)}")

    predicates = collections.Counter()
    for r in rows:
        predicates.update(set(K_NUMBER.findall(r["Predicate devices"] or "")))
    with_pred = sum(bool(K_NUMBER.search(r["Predicate devices"] or "")) for r in rows)
    multi = sum(len(set(K_NUMBER.findall(r["Predicate devices"] or ""))) > 1 for r in rows)
    show("Predicates", [("name at least one predicate", with_pred), ("name two or more", multi)], n)
    print("\nMost cited predicate devices")
    for k, c in predicates.most_common(10):
        print(f"  {k}  cited by {c} clearances")

    show("Standards cited", [(label, sum(cites(r, s) for r in rows)) for label, s in STANDARDS.items()], n)
    both = sum(cites(r, "ISO 10993") and cites(r, "IEC 60601") for r in rows)
    show("ISO 10993 against IEC 60601", [("both", both),
         ("ISO 10993 only", sum(cites(r, "ISO 10993") and not cites(r, "IEC 60601") for r in rows)),
         ("IEC 60601 only", sum(cites(r, "IEC 60601") and not cites(r, "ISO 10993") for r in rows)),
         ("neither", sum(not cites(r, "ISO 10993") and not cites(r, "IEC 60601") for r in rows))], n)

    sterility = collections.Counter((r["Sterility"] or "unknown").replace("unknown", "not stated") for r in rows)
    show("Sterility as the Summary states it", sterility.most_common(), n)
    methods = collections.Counter()
    for r in rows:
        methods.update(m.strip() for m in (r["Sterilization method"] or "").split(";") if m.strip())
    show("Sterilization methods named", methods.most_common(), n)

    show("Top product codes", collections.Counter(r["Product code"] for r in rows).most_common(10), n)
    show("Review panels", collections.Counter(r["Panel"] for r in rows).most_common(8), n)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else DEFAULT)
