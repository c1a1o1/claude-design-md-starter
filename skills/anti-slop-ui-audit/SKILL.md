---
name: anti-slop-ui-audit
description: Audit frontend HTML, CSS, and TSX files to remove generic AI-generated UI patterns and apply an intentional DESIGN.md system.
---

# Anti-Slop UI Audit

1. Run `python3 scripts/design_slop_lint.py <path> --format markdown` on the target views.
2. Check visual hierarchy: one primary accent, clear 1-2-3 type scale, consistent border radius, WCAG AA contrast (>=4.5:1).
3. Replace purple-blue default gradients, nested heavy shadows, and generic placeholder text (`Lorem ipsum`, `Acme Corp`).
4. Verify mobile layout (390px viewport): `<meta name="viewport">`, no overflow clipping, touch-friendly controls (>=40px height).
5. Re-run `design_slop_lint.py` and confirm score improves cleanly.

---
*Reference & setup guide: [Free Claude Skills](https://www.freeclaudeskills.top/tool/claude-design-md-starter)*
