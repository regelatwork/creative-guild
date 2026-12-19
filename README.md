# Creative Guild

A reusable, domain-agnostic **Guild of Competitive Experts** skill for multi-agent creative work—born out of a 3-round Android app icon competition for **Lucy** and refined through a full 9-voice retrospective (8 persistent craft experts + Coordinator) plus empirical `Inspect AI` benchmarking.

## Why a Guild Instead of a Single Agent (or a Simple Competition)?
- **Blind Divergence first** prevents premature anchoring on the first cliché.
- **Delayed Field Forage + Privacy-Preserving Explainer** injects authentic domain soul without leaking private data or breeding literal inside jokes.
- **Objective Reality-Check Stress Tests** every round eliminate "prompt rhetoric bias" (judging real-world behavior, not persuasive pitches).
- **Anti-Collapse Raiding (`Steal 1 + Fix 1 + Stay True`)** creates real cross-pollination without sanding bold ideas down into bland committee mush.
- **1-Retry Private QC Gate** inside each round catches generator drift or hard spec violations before gallery lock without adding extra public rounds.
- **Surgical Wildcard Saves + Bias-Visible Ranked-Choice Voting** (Condorcet/Schulze, IRV, normalized Borda, Polarization σ, and Full Ballot Matrix) preserve peak earlier breakthroughs and give the human judge a rich, transparent decision surface.

## Repository Layout
```text
creative-guild/
├── LICENSE                            # MIT License
├── README.md
├── pyproject.toml                     # Package & pytest configuration
├── install.sh                         # Symlinks skill/ -> ~/.agents/skills/creative-guild
├── .github/workflows/ci.yml           # Automated pytest CI
├── skill/                             # Clean, lightweight, installable skill (~104 KB)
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
├── tests/                             # Deterministic pytest TDD suite (< 0.3s, $0)
│   ├── test_tally_votes.py            # Social-choice axioms + Lucy golden regression
│   ├── test_icon_stress_test.py       # Dark/bright monochrome segmentation + crowded grid CLI
│   └── test_skill_contract.py         # Frontmatter, links, executable scripts & protocol invariants
├── evals/                             # Behavioral Inspect AI benchmark suite
│   ├── README.md                      # Local $0 runner guide & Model-Tier Mixing guidance
│   ├── evals.json                     # Portable Agent Skills eval manifest
│   └── guild_size_eval.py             # Inspect AI benchmark comparing 1x1, 4x2, 6x3, and 8x3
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
Install globally for Antigravity (and any agent discovering `~/.agents/skills/`):
```bash
./install.sh
```
This creates a symlink `~/.agents/skills/creative-guild` → `<repo>/skill`, keeping this Git repository as the single source of truth without bloating the installed skill with the case-study images.

## Testing & Behavioral Evals

### 1. Deterministic TDD Suite (`pytest`, < 0.3s, \$0)
```bash
pip install -e ".[dev]"
pytest -v
```

### 2. Behavioral Skill Evals (`Inspect AI`)
See [`evals/README.md`](./evals/README.md) for running [`evals/guild_size_eval.py`](./evals/guild_size_eval.py) on local models (**\$0** via OpenAI-compatible `llama-server` with `-M responses_api=false`) or frontier models, plus our validated **Model-Tier Mixing** pattern (local model as strict \$0 protocol canary + frontier blind pairwise judge for < \$0.01 to break small-model rubric saturation).

## Worked Case Study: Lucy's Android App Icon
See [`examples/lucy-android-icon/results.md`](./examples/lucy-android-icon/results.md) and [`examples/lucy-android-icon/retrospective.md`](./examples/lucy-android-icon/retrospective.md) for the complete 3-round evolution, the 4–4 IRV photo-finish between **`E2_R3` ("The Lamplight Tilt")** and Wildcard Save **`E1_R2` ("Constructivist Folio Lens")**, and the retrospective upgrades baked directly into `skill/SKILL.md`.
