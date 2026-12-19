# Creative Guild

A reusable, domain-agnostic **Guild of Competitive Experts** skill for multi-agent creative work—born out of a 3-round Android app icon competition for [Lucy](../lucy) and refined through a full 9-voice retrospective (8 persistent craft experts + Coordinator).

## Why a Guild Instead of a Single Agent (or a Simple Competition)?
- **Blind Divergence first** prevents premature anchoring on the first cliché.
- **Delayed Field Forage + Privacy-Preserving Explainer** injects authentic domain soul without leaking private data or breeding literal inside jokes.
- **Objective Reality-Check Stress Tests** every round eliminate "prompt rhetoric bias" (judging real-world behavior, not persuasive pitches).
- **Anti-Collapse Raiding (`Steal 1 + Fix 1 + Stay True`)** creates real cross-pollination without sanding bold ideas down into bland committee mush.
- **Surgical Wildcard Saves + Bias-Visible Ranked-Choice Voting** (Condorcet/Schulze, IRV, normalized Borda, Polarization σ, and Full Ballot Matrix) preserve peak earlier breakthroughs and give the human judge a rich, transparent decision surface.

## Repository Layout
```text
creative-guild/
├── README.md
├── install.sh                         # Symlinks skill/ -> ~/.agents/skills/creative-guild
├── skill/                             # Clean, lightweight, installable skill
│   ├── SKILL.md                       # Core Guild protocol (Sprint / Standard / Full Salon)
│   ├── scripts/
│   │   ├── tally_votes.py             # Condorcet/Schulze, IRV, Borda (0-100), Polarization & Markdown output
│   │   └── icon_stress_test.py        # 48dp adaptive strips + foreground-segmented mono + crowded home-screen grid
│   └── references/
│       └── domains/
│           ├── visual_icons.md        # Visual identity, logos & app icons adapter
│           ├── ui_product.md          # UI screens, components & product concepts adapter
│           ├── writing_naming.md      # Copy, naming, taglines & storytelling adapter
│           └── creative_systems.md    # Creative architecture, game mechanics & system design adapter
└── examples/
    └── lucy-android-icon/             # Full preserved worked case study
        ├── plan.md
        ├── archivist_dossier.md       # All 16 Guild questions + privacy-redacted Archivist answers
        ├── results.md                 # Full ranked-choice standings & Ballot Matrix
        ├── retrospective.md           # Independent Coordinator + all 8 Guild member debriefs
        ├── ballots.json & tally_results.json
        ├── galleries/                 # R1, R2, R3 & 10-Finalist 48dp stress-test sheets
        ├── rounds/                    # All 24 generated candidate icons (R1–R3)
        └── selected/                  # Winning icon: E2_R3 ("The Lamplight Tilt")
```

## Installation
Install globally for Antigravity (and any agent using `~/.agents/skills/`):
```bash
./install.sh
```
This creates a symlink `~/.agents/skills/creative-guild` → `<repo>/skill`, keeping this Git repository as the single source of truth without bloating the installed skill with the case-study images.

## Worked Case Study: Lucy's Android App Icon
See [`examples/lucy-android-icon/results.md`](./examples/lucy-android-icon/results.md) and [`examples/lucy-android-icon/retrospective.md`](./examples/lucy-android-icon/retrospective.md) for the complete 3-round evolution, the 4–4 IRV photo-finish between **`E2_R3` ("The Lamplight Tilt")** and Wildcard Save **`E1_R2` ("Constructivist Folio Lens")**, and the 6 retrospective upgrades baked directly into `skill/SKILL.md`.
