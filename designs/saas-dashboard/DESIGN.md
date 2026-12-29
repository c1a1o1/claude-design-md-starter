# DESIGN.md — SaaS Operations Dashboard

## Palette
- Background: `#F8FAFC` (surface: `#FFFFFF`, border: `#E2E8F0`)
- Text: `#0F172A` primary, `#475569` secondary, `#64748B` muted
- Primary Accent: `#0F766E` (hover `#115E59`) — never default indigo-purple gradients
- Semantic: ok `#15803D`, warn `#B45309`, err `#B91C1C`

## Typography & Spacing
- Font: `Inter`, system-ui, sans-serif; tabular numerals (`font-variant-numeric: tabular-nums`) on all KPIs and tables
- Scale: H1 `24px/1.25`, H2 `18px/1.3`, body `14px/1.5`, table/meta `12px/1.4`
- Radius: cards `8px`, controls `6px`, badges `999px`
- Density: `16px` card padding, `24px` section gap, max content width `1280px`

## Anti-Patterns (Avoid)
- Drop-shadow soup on nested cards (prefer 1px borders)
- Unbounded horizontal scroll tables on mobile (use responsive summary cards or `overflow-x: auto`)
- Hero marketing fluff inside an operational workspace

---
*Reference & setup guide: [Free Claude Skills](https://www.freeclaudeskills.top/tool/claude-design-md-starter)*
