---
name: creative-guild
description: >-
  Run a multi-agent "Guild of Competitive Experts" to produce high-craft creative
  output (app icons, brand identity, UI concepts, writing, naming, storytelling,
  or system design) using blind divergence, delayed field forage with an optional
  privacy-preserving Explainer, anti-collapse raiding, objective reality-check
  stress tests, surgical Wildcard Saves, and bias-visible ranked-choice voting.
---

# Creative Guild — Competitive Multi-Agent Creative Engine

A structured, domain-agnostic creative studio protocol that maximizes **originality**, **cross-pollination**, and **real-world craft** without collapsing into bland "design by committee." The human always remains the final judge.

---

## Core Design Principles
1. **Delayed Grounding (Blind First, Forage Second):** Never feed rich research or internal lore before Round 1—let experts diverge on pure craft instinct first, then feel competitive pressure before foraging.
2. **Reality-Check Stress Tests Every Round:** Never judge creative work in a vacuum or on persuasive prose. Every round must pass through an objective, domain-specific stress test showing how the work behaves in real-world conditions.
3. **Anti-Collapse Raiding:** Experts steal from rivals, *never* by averaging styles into the middle—every stolen idea must be translated ruthlessly into the thief's own craft manifesto.
4. **Biases Visible as a Feature:** Experts vote *through* their own craft lenses (with self-voting excluded), and the tally surfaces both **broad consensus** and **passionate polarization** alongside the full Ballot Matrix.

---

## Step 0: Choose Guild Size & Domain Adapter

Before spawning agents, declare **two things** with the user (or infer cleanly from task stakes):

### 1. Guild Size Preset
| Preset | Roster | Public Rounds | Best For |
| :--- | :---: | :---: | :--- |
| **Sprint** | 4 experts | 2 *(Blind → Grounded Raid)* | Fast naming, headlines, micro-copy, quick concepts. |
| **Standard** | 6 experts | 3 *(Blind → Forage → Raid)* | UI layouts, essays, visual concepts, architectures. |
| **Full Salon** | 8 experts | 3 *(Blind → Forage → Raid + Explainer)* | Flagship visual identity, app icons, key creative milestones. |

> **Why 2–3 public rounds are enough:** More than 3 public rounds causes ballot fatigue and over-polishing. Instead, each round includes a **1-Retry Private QC Gate** (below) so technical or generator drift is fixed *inside* the round rather than burning a public round.

### 2. Domain Adapter (Required Contract)
Load the matching domain pack from `references/domains/` (or define one inline for a novel medium):
- **Visual Identity & Icons:** `references/domains/visual_icons.md` (includes `scripts/icon_stress_test.py`)
- **UI & Product Design:** `references/domains/ui_product.md`
- **Writing, Naming & Storytelling:** `references/domains/writing_naming.md`
- **Creative Architecture & Systems:** `references/domains/creative_systems.md`

Every run MUST define:
1. **Atomic Comparable Unit** (small enough to inspect 8–10 finalists side-by-side without context collapse).
2. **Objective Reality-Check Stress Test** (what breaks the work in the real world?).
3. **Post-Winner Production Handoff** (how the chosen finalist becomes real shipping assets).

---

## Step 1: Assemble an Archetype-Balanced Roster
Define `N` persistent `guild-designer` subagents (`E1`..`EN`) with **genuinely opposing craft manifestos**.
- **Balance major archetypes** (e.g., for visual work, include figurative/character, geometric/minimalist, typographic, tactile/material, emblematic, and bold graphic lanes—never 6 variations of the same modernist lane).
- **Keep experts persistent across all rounds** via `send_message` to each expert's conversation ID so they accumulate real creative memory and rivalry.

---

## Step 2: The 3-Round Guild Loop

### Round 1 — Blind Divergence (Zero Cross-Talk)
- Give all experts **only** a minimal, vibe-free neutral fact sheet + hard technical constraints. No codebase reading, no web search, no seeing rivals.
- **1-Retry Private QC Gate:** Before locking into the gallery, each expert privately inspects their own generated output against hard technical specs (e.g., safe-zone, forbidden outlines, length/format constraints). If it violates a hard spec or suffers generator drift, allow **1 fast private retry** (or deterministic post-process such as safe-zone auto-padding) before locking.
- Run the **Reality-Check Stress Test** on all locked R1 entries and compile the **Round 1 Gallery**.

### Round 2 — Pressure, Optional Explainer Q&A & Field Forage *(Standard / Full Salon)*
1. **Inspect R1 Gallery:** Every expert views all R1 stress-tested entries and submits 1 reaction + **1–2 targeted questions** for the **Source-Material Explainer** (if private/sprawling source material exists).
2. **Optional Privacy-Preserving Source-Material Explainer:**
   - Spawn **one** independent `source-explainer` subagent with exclusive access to private logs, user journals, customer interviews, or sprawling repos.
   - **Guardrails:** Strictly redact personal identifiers, names, dates, private anecdotes, and verbatim quotes. Answer with **vivid emotional texture, cadence, recurring motifs, and explicit "wrong vibes"** (what would feel out of character).
   - **Record both Questions and Answers** in the shared Explainer Dossier so every expert sees the full Q&A context (deduplicate near-identical questions when batching).
3. **Field Forage:** Experts read the Explainer Dossier, inspect allowed project artifacts, and perform **1 cross-domain web search** strictly *outside* direct competitors (e.g., vintage bookplates, industrial hardware, kamon crests, architectural optics—never "top competitor X").
4. **Create R2 + 1-Retry Private QC Gate** → run **Reality-Check Stress Test** → compile **Round 2 Gallery**.
5. **Optional Lightweight Human Pulse Check:** Optionally show the user the R2 Gallery for a 1-line gut check (*"keep wide open"* or *"lean figurative + geometric, drop busy scenes"*). Skip if the user prefers full surprise until the vote.

### Round 3 — Anti-Collapse Raid & Forge *(or Round 2 Grounded Raid in Sprint)*
1. **Anti-Bandwagon Guardrail (Mandatory):** Before sending the Raid prompt, the Coordinator publishes a **2-line Cluster Summary** noting any over-crowded palette, trope, or obvious R1 cliché (e.g., *"7/8 R2 entries used dark navy; do NOT all stampede onto identical amber grounds"* or *"ban the #1 obvious R1 cliché name"*).
2. **Sprint Grounding Rule (2-Round Preset Only):** Because Sprint skips a dedicated Forage round, Sprint's Round 2 MUST pair the Raid with a **1-line cross-domain craft grounding nudge** (concrete physical craft/metaphor outside tech) so peers don't amplify abstract jargon.
3. **Raid Rules:** Every expert inspects prior galleries and must:
   - Name **one specific structural/compositional move to steal** from a rival (prefer mechanics, contrast polarity, or framing over copying identical surface hues).
   - Name **one real flaw** in their own earlier entry exposed by the stress test.
   - Translate that stolen move **ruthlessly into their own craft manifesto**—zero meeting in the middle.
   - **Self-Contained Output Rule:** Final deliverables must read cleanly to an external audience—*never* leak internal Guild meta-references (e.g., *"fixing E2's flaw"* or *"in Round 2"*).
3. **Create R3 + 1-Retry Private QC Gate** → run **Reality-Check Stress Test** → compile **Round 3 Gallery**.

---

## Step 3: Two-Step Surgical Nomination & Wildcard Saves
Prevent both **ballot bloat** (ranking 24 items degrades judgment) and **recency loss** (losing a peak R1/R2 gem when an expert pivots in R3):
1. **Step 3A — Primary Nominations:** Each expert nominates their **own single strongest entry** across R1–R3.
2. **Step 3B — Surgical Wildcard Saves:** Reveal the primary nominees first, then let each expert flag **1 orphaned earlier rival entry** (R1/R2 not already nominated) to rescue. Promote the top **1–2 most-saved wildcards** so the final ballot stays a sharp **8–10 finalists**.
3. Compile the unified **Finalists Stress-Test Gallery** (for visual marks, include a **crowded real-world grid preview**).

---

## Step 4: Bias-Visible Ranked-Choice Election
1. **No Self-Voting:** Each expert excludes their own entry(ies) and ranks **all remaining finalists** from `#1` down, giving a 1-line craft-grounded reason for their Top 3 *through their own authentic aesthetic bias*.
2. **Deterministic Tally (`scripts/tally_votes.py`):** Never tally ranked ballots by hand. Run:
   ```bash
   python3 scripts/tally_votes.py --ballots ballots.json --out tally_results.json --markdown report_tables.md
   ```
   This computes:
   - **Condorcet (Schulze)** pairwise ranking & net margin (handles unequal ballot lengths cleanly when multi-entry wildcards exist).
   - **Instant-Runoff Voting (IRV)** with full elimination rounds.
   - **Normalized Borda Count (0–100)** (fair across unequal ballot lengths).
   - **First-Place Passion & Polarization (σ)** (surfaces bold divisive masterpieces that broad consensus alone can hide).
   - **Full Ballot Matrix** (who voted for what and why).

---

## Step 5: Human Final Decision & Production Handoff
Present the **Finalists Gallery**, **Ranked-Choice Standings**, **Polarization highlights**, **Full Ballot Matrix**, and **Round 1→3 Evolution Carousel** to the user. Once the user picks a winner (or hybrid), execute the domain pack's **Post-Winner Production Handoff** (e.g., adaptive icon layers + monochrome + favicon, production code/copy, or archived assets).
