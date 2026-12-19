# `examples/lucy-android-icon/` — Worked Case Study

Complete preserved 3-round **Full Salon (8×3)** Creative Guild run that produced Lucy's Android app icon (`E2_R3`, *"The Lamplight Tilt"*) and motivated the protocol upgrades baked into `../../skill/SKILL.md`.

## Artifacts
- `plan.md` — Initial Guild roster, neutral brief, and round plan.
- `archivist_dossier.md` — Privacy-preserving Explainer Q&A (16 Guild questions + redacted answers).
- `results.md` — Final 10-finalist ranked-choice standings, 4–4 IRV photo-finish (`E2_R3` vs. Wildcard Save `E1_R2`), polarization highlights, and Full Ballot Matrix.
- `retrospective.md` — Independent Coordinator + all 8 Guild expert debriefs.
- `ballots.json` & `tally_results.json` — Raw ranked ballots and deterministic `tally_votes.py` output (used as a golden regression fixture by `../../tests/test_tally_votes.py`).
- `galleries/` — Compiled R1, R2, R3, and 10-Finalist 48 dp adaptive stress-test sheets.
- `rounds/` — All 24 generated candidate icons across Rounds 1–3.
- `selected/` — Winning icon (`E2_R3`, `lamplight_tilt.png`).

## Reproducing the Tally
From the repository root:

```bash
python3 skill/scripts/tally_votes.py \
  --ballots examples/lucy-android-icon/ballots.json \
  --out /tmp/lucy_tally_check.json
```
