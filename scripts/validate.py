#!/usr/bin/env python3
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    for d in ["designs/saas-dashboard/DESIGN.md", "designs/dev-terminal/DESIGN.md", "designs/editorial-magazine/DESIGN.md"]:
        assert os.path.isfile(os.path.join(ROOT, d)), f"Missing {d}"
    with open(os.path.join(ROOT, "skills/anti-slop-ui-audit/SKILL.md"), "r", encoding="utf-8") as f:
        txt = f.read()
    assert re.match(r"^---\n.*?name:.*?description:.*?\n---\n", txt, re.S)

    linter = os.path.join(ROOT, "scripts/design_slop_lint.py")
    bad = subprocess.run([sys.executable, linter, os.path.join(ROOT, "tests/sloppy.html")], text=True, capture_output=True)
    assert bad.returncode == 2, bad.stdout
    bdata = json.loads(bad.stdout)
    rules = {x["rule"] for x in bdata["findings"]}
    assert {"purple_gradient_slop", "placeholder_copy", "important_sprawl", "missing_viewport_meta"}.issubset(rules), rules

    good = subprocess.run([sys.executable, linter, os.path.join(ROOT, "tests/clean.html")], text=True, capture_output=True)
    assert good.returncode == 0 and json.loads(good.stdout)["score"] == 10, good.stdout
    print("claude-design-md-starter: ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
