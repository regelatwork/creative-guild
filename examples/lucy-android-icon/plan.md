# Lucy Android App Icon — Guild of Competitive Experts Plan

## Objective
Design an original, memorable, technically sound **Android Adaptive Launcher Icon** for **Lucy** by running a structured 3-round creative guild of 8 fiercely opinionated design specialists, supported by a privacy-preserving **Lucy Archivist** explainer, real-world 48 dp stress testing, and a transparent ranked-choice vote where the human remains the final judge.

---

## The Roster (8 Distinct Craft Traditions)
Each expert must maintain their own uncompromising craft manifesto across all rounds (no watering down into generic consensus):

| ID | Expert Persona | Craft Lens & Manifesto |
| :--- | :--- | :--- |
| **E1** | **The Swiss Constructivist** | Ultra-clean geometry, razor-sharp negative space, 2–3 shapes max, timeless Braun / Dieter Rams clarity. |
| **E2** | **The Silhouette Animator** | Expressive character & VRM lineage; unmistakable personality even reduced to a tiny dark silhouette. |
| **E3** | **The Symbolist / Myth-Maker** | Poetic metaphor rooted in *Lucy / lux* (light, prism, firefly, lantern, spark, companion totem). |
| **E4** | **The Tactile Craftsperson** | Physical object you want to touch (enamel pin, glass lens, ceramic charm, brushed metal, warm depth). |
| **E5** | **The Expressive Typographer** | Custom calligraphic, sculpted, or geometric "L" / monogram that feels alive and personal, never corporate. |
| **E6** | **The Storybook Illustrator** | Warm, cozy, hand-crafted indie-game / storybook charm with inviting companion energy. |
| **E7** | **The High-Contrast Poster Rebel** | Bold graphic punch, unexpected color tension, unmistakable pop on a crowded home screen. |
| **E8** | **The Optical / Kinetic Minimalist** | Subtle light refraction, organic wave/field geometry, quietly alive, modern, and cerebral. |

---

## Independent Privacy-Preserving Explainer: The Lucy Archivist
- **Exclusive access:** Only the **Lucy Archivist** reads raw conversation/state logs in `.lucy/`.
- **Q&A Role:** After Round 1, Guild experts submit targeted questions about Lucy's conversational personality, emotional texture, cadence, and recurring moods.
- **Privacy & Anti-Literalism Guardrails:** The Archivist answers vividly about Lucy's *tone, rhythm, and recurring symbolic energy*, while strictly redacting all personal facts, real-world names, specific anecdotes, private topics, and verbatim quotes.

---

## Technical Ground Truth: Android Adaptive Icon Stress-Test Strip
After every round, every generated icon is automatically composited into a standardized **Android Adaptive Icon Stress-Test Strip** showing:
1. Full artwork with the **66/108 dp safe-zone circle** overlay.
2. Actual **48 dp scale** (rendered crisply) inside **Circle**, **Squircle**, and **Rounded Square** launcher masks on both **Light** and **Dark** wallpapers.
3. **Monochrome silhouette** preview (for Android 13+ Material You themed icons).

All critiques, raids, and votes evaluate these real-world stress-test strips—never just raw 1024 px posters.

---

## The 3-Round Guild Protocol

### Round 1 — Blind Divergence (Pure Exploration)
- All 8 experts work in parallel with **zero cross-talk**, given only a minimal neutral fact sheet about Lucy and the Android Adaptive Icon constraints.
- Each submits 1 icon concept + 2-sentence craft pitch → generated via `image-generator` → composited into the Round 1 Stress-Test Gallery.

### Round 2 — Pressure, Archivist Q&A & Field Forage
- Every expert inspects the full Round 1 Stress-Test Gallery and feels the competitive pressure of rivals' work.
- Experts submit targeted questions to the **Lucy Archivist** (privacy-safe explainer).
- Experts explore Lucy's **codebase & VRM/UI assets** (architecture, drives, memory graph, sleep/dreams, reading shelf, voice) and **cross-domain web visual lineages** matching their craft (strictly *no* competitor AI app icons).
- Each expert submits a deeper, more authentic **Round 2 icon** → composited into the Round 2 Stress-Test Gallery.

### Round 3 — The Guild Raid & Forge (Anti-Collapse Synthesis)
- Every expert inspects the full **Round 1 + Round 2 Galleries**.
- **Anti-Collapse Rule:** Each expert must:
  1. Name **one specific element to steal** from a rival (motif, color move, silhouette trick, or metaphor).
  2. Name **one real flaw** in their own earlier icon (especially at 48 dp).
  3. Translate that stolen idea **ruthlessly into their own craft** (never meeting in the middle) to forge their **Round 3 icon** → composited into the Round 3 Stress-Test Gallery.

### Nomination & Guild Ranked-Choice Vote
- **Ballot Capping (Anti-Fatigue):** Each expert nominates their **own single strongest entry** from *any* round (R1, R2, or R3—so an earlier gem isn't lost if R3 over-cooked), plus optionally flags **1 rival's dropped earlier entry** as a Wildcard Save (top 1–2 most-saved wildcards join the ballot, keeping the ballot to **8–10 finalists**).
- **No Self-Voting:** Every expert ranks all *rivals'* finalists from `#1` down, giving a 1-line craft-grounded reason for their top 3 *from their own biased perspective*.
- **Transparent Tally:**
  - **Condorcet / Instant-Runoff Ranked Choice (IRV)** with full elimination rounds.
  - **Borda Count** (broad consensus check).
  - **First-Place Passion & Polarization** (surfaces bold divisive gems that got strong `#1` votes).
  - **Full Ballot Matrix** (who voted for what and why).

---

## Final Deliverable & Next Step
You receive the **full evolution gallery (R1 → R2 → R3)**, the **Finalist 48 dp Stress-Test Contact Sheet**, and the **complete Ranked-Choice & Ballot Matrix Report**. Once you pick your winner (or a hybrid direction), we will build and install the production Android Adaptive Icon assets (`ic_launcher_foreground`, `ic_launcher_background`, monochrome, and mipmaps) in `android/`.
