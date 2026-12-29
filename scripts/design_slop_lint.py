#!/usr/bin/env python3
"""Zero-dependency heuristic linter detecting common AI-slop UI anti-patterns."""
import argparse
import json
import os
import re
import sys

RULES = [
    ("purple_gradient_slop", 3, re.compile(r"linear-gradient\([^)]*(?:#6366f1|#8b5cf6|#7c3aed|purple|violet)", re.I)),
    ("placeholder_copy", 3, re.compile(r"\b(?:lorem ipsum|acme corp|your awesome product|revolutionize your workflow)\b", re.I)),
    ("important_sprawl", 1, re.compile(r"!important\b", re.I)),
    ("heavy_nested_shadow", 2, re.compile(r"box-shadow\s*:\s*0\s+(?:2\d|3\d|4\d)px", re.I)),
]


def scan_file(path):
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        text = f.read()
    findings = []
    penalty = 0
    for rule_id, weight, pat in RULES:
        matches = pat.findall(text)
        if rule_id == "important_sprawl":
            if len(matches) >= 4:
                findings.append({"rule": rule_id, "count": len(matches), "penalty": 3})
                penalty += 3
        elif matches:
            findings.append({"rule": rule_id, "count": len(matches), "penalty": weight})
            penalty += weight
    if path.lower().endswith((".html", ".htm")) and "<html" in text.lower():
        if 'name="viewport"' not in text.lower() and "name='viewport'" not in text.lower():
            findings.append({"rule": "missing_viewport_meta", "count": 1, "penalty": 3})
            penalty += 3
    score = max(0, 10 - penalty)
    return {"file": path, "score": score, "passed": score >= 8, "findings": findings}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("target", help="HTML/CSS/TSX file path")
    ap.add_argument("--format", choices=["json", "markdown"], default="json")
    args = ap.parse_args()
    res = scan_file(args.target)
    if args.format == "json":
        print(json.dumps(res, indent=2))
    else:
        print(f"## Design Slop Audit: {res['score']}/10 ({'PASS' if res['passed'] else 'NEEDS WORK'})")
        for f in res["findings"]:
            print(f"- `{f['rule']}` (count={f['count']}, -{f['penalty']})")
    return 0 if res["passed"] else 2


if __name__ == "__main__":
    sys.exit(main())
