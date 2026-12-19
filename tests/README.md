# `tests/` — Deterministic TDD Suite

Fast, zero-cost (`$0`, `< 0.3s`) `pytest` suite verifying social-choice math, icon stress-test rendering, and `skill/SKILL.md` structural invariants.

## Test Modules
- `test_tally_votes.py` — Social-choice axioms (Condorcet winner, cycle resolution, IRV majority short-circuit, asymmetric self-exclusion Borda bounds `[0, 100]`) and the Lucy case-study golden regression.
- `test_icon_stress_test.py` — Regression tests ensuring foreground-segmented monochrome handles both dark-field and bright-field icons without inversion, plus end-to-end CLI checks for `--manifest`, `--out-dir`, `--sheet-out`, and `--crowded-grid` on RGBA and non-square inputs.
- `test_skill_contract.py` — Validates `skill/SKILL.md` YAML frontmatter, verifies every referenced `references/*` and `scripts/*` file exists (and scripts are executable), and asserts required protocol invariants remain present.

## Running
From the repository root (see `pyproject.toml`, which sets `pythonpath = ["skill/scripts"]`):

```bash
pip install -e ".[dev]"
pytest -v
```
