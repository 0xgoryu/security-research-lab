#!/usr/bin/env python3
"""Turn a simple findings CSV (id,title,severity,status) into a markdown table.

Usage: python3 findings_to_table.py findings.csv
"""
import csv
import sys


def main(path: str) -> None:
    with open(path, newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    print("| ID | Title | Severity | Status |")
    print("|---|---|---|---|")
    for r in rows:
        print(f"| {r['id']} | {r['title']} | {r['severity']} | {r['status']} |")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        raise SystemExit(2)
    main(sys.argv[1])
