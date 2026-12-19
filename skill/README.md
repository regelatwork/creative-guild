# `skill/` — Installable Creative Guild Skill

Self-contained Agent Skill directory symlinked to `~/.agents/skills/creative-guild` by `../install.sh`.

## Contents
- `SKILL.md` — Core Creative Guild protocol (`Sprint` 4×2, `Standard` 6×3, `Full Salon` 8×3), 1-Retry Private QC Gate, Anti-Bandwagon Guardrail, Surgical Wildcard Saves, and bias-visible ranked-choice voting.
- `references/domains/` — Domain adapters defining each medium's atomic unit, reality-check stress test, and post-winner production handoff:
  - `visual_icons.md`
  - `ui_product.md`
  - `writing_naming.md`
  - `creative_systems.md`
- `scripts/tally_votes.py` — Deterministic ranked-choice tally engine (Condorcet/Schulze, IRV, normalized Borda 0–100, Polarization σ, Markdown report).
- `scripts/icon_stress_test.py` — 48 dp Android Adaptive Icon stress-test strip generator (circle, squircle, rounded square, foreground-segmented monochrome, and optional `--crowded-grid` launcher context).

## Script CLI Contracts

```bash
# Ranked-choice election tally
python3 scripts/tally_votes.py \
  --ballots ballots.json \
  --out tally_results.json \
  --markdown report_tables.md

# Icon reality-check gallery (+ optional crowded home-screen grid)
python3 scripts/icon_stress_test.py \
  --manifest manifest.json \
  --out-dir strips/ \
  --sheet-out gallery.png \
  --sheet-title "Round 1 Gallery" \
  --crowded-grid crowded_grid.png
```

## Contract & Invariants
- `SKILL.md` frontmatter (`name: creative-guild`) and all relative `references/` and `scripts/` paths are enforced by `../tests/test_skill_contract.py`.
- Both scripts under `scripts/` must remain executable (`chmod +x`).
