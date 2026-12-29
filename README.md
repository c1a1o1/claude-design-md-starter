# Claude DESIGN.md Starter

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Validator](https://img.shields.io/badge/self--test-python%20scripts%2Fvalidate.py-blue)](#verify)

An **anti-AI-slop `DESIGN.md` starter pack** for Claude Code: three opinionated, ready-to-drop design systems (SaaS Dashboard, Developer Terminal, Warm Editorial Magazine), a UI review `SKILL.md`, and a zero-dependency Python slop linter (`scripts/design_slop_lint.py`).

> Curated alongside the [Free Claude Skills Directory](https://www.freeclaudeskills.top) — explore verified Claude Code design systems, skills, and hooks.

## What's Inside

| Component | Path | Problem Solved |
|---|---|---|
| SaaS Dashboard System | [`designs/saas-dashboard/DESIGN.md`](designs/saas-dashboard/DESIGN.md) | High-density crisp table, metric, and filter tokens without purple-gradient clutter |
| Developer Terminal System | [`designs/dev-terminal/DESIGN.md`](designs/dev-terminal/DESIGN.md) | Dark monospace-forward UI tokens with clear semantic status colors |
| Editorial Magazine System | [`designs/editorial-magazine/DESIGN.md`](designs/editorial-magazine/DESIGN.md) | Warm, readable typography-first content & directory layout |
| Anti-Slop UI Audit Skill | [`skills/anti-slop-ui-audit/SKILL.md`](skills/anti-slop-ui-audit/SKILL.md) | Step-by-step frontend polish review removing generic AI template patterns |
| Design Slop Linter CLI | [`scripts/design_slop_lint.py`](scripts/design_slop_lint.py) | Flags default purple gradients, `!important` sprawl, missing viewport meta, and placeholder copy |

## Quick Usage

```bash
git clone https://github.com/c1a1o1/claude-design-md-starter.git
cd claude-design-md-starter
python3 scripts/validate.py

# Lint your frontend file:
python3 scripts/design_slop_lint.py tests/sloppy.html --format markdown
```
