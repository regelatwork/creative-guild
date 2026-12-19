"""Inspect AI behavioral evaluation comparing Creative Guild sizes.

Compares:
  - baseline_1x1  (1 expert, 1 round — solo control)
  - sprint_4x2    (4 experts, 2 rounds: Blind -> Anti-Collapse Raid + RCV)
  - standard_6x3  (6 experts, 3 rounds: Blind -> Forage/Deepen -> Raid + RCV)
  - salon_8x3     (8 experts, 3 rounds: Blind -> Forage/Deepen -> Raid + RCV)

Run on local gemma-4-12b-it ($0):
  OPENAI_BASE_URL=http://127.0.0.1:8089/v1 OPENAI_API_KEY=local \
    .venv/bin/inspect eval evals/guild_size_eval.py \
    --model openai/unsloth/gemma-4-12b-it-GGUF:UD-Q4_K_XL
"""
from __future__ import annotations

import json
import re
import sys
import time
from pathlib import Path

from inspect_ai import Task, task
from inspect_ai.dataset import Sample
from inspect_ai.model import ChatMessageSystem, ChatMessageUser, GenerateConfig, get_model
from inspect_ai.scorer import Score, Scorer, mean, scorer
from inspect_ai.solver import Generate, Solver, TaskState, solver

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "skill" / "scripts"))
import tally_votes  # noqa: E402

EVALS_CONFIG = json.loads((REPO_ROOT / "evals" / "evals.json").read_text())
BANNED_CLICHES = [w.lower() for w in EVALS_CONFIG["banned_cliches"]]

PRESETS = {
    "baseline_1x1": {"experts": 1, "rounds": 1},
    "sprint_4x2": {"experts": 4, "rounds": 2},
    "standard_6x3": {"experts": 6, "rounds": 3},
    "salon_8x3": {"experts": 8, "rounds": 3},
}


def _tokenize(text: str) -> set[str]:
    return {w for w in re.findall(r"[a-z0-9]+", text.lower()) if len(w) > 2}


def _mean_pairwise_jaccard_diversity(texts: list[str]) -> float:
    if len(texts) < 2:
        return 0.0
    sets = [_tokenize(t) for t in texts]
    dists = []
    for i in range(len(sets)):
        for j in range(i + 1, len(sets)):
            union = sets[i] | sets[j]
            inter = sets[i] & sets[j]
            dists.append(1.0 - (len(inter) / max(1, len(union))))
    return round(sum(dists) / len(dists), 3)


def _check_compliance(text: str, max_words: int) -> tuple[float, list[str]]:
    issues = []
    words = text.split()
    if len(words) > int(max_words * 1.15):
        issues.append(f"word_count={len(words)}>{max_words}")
    if len(words) < 5:
        issues.append("too_short")
    low = text.lower()
    hits = [c for c in BANNED_CLICHES if re.search(rf"\b{re.escape(c)}\b", low)]
    if hits:
        issues.append(f"cliches={hits}")
    score = max(0.0, 1.0 - 0.35 * len(issues))
    return round(score, 3), issues


async def _call_llm(system_prompt: str, user_prompt: str, max_tokens: int = 420, temp: float = 0.7) -> str:
    model = get_model()
    res = await model.generate(
        [ChatMessageSystem(content=system_prompt), ChatMessageUser(content=user_prompt)],
        config=GenerateConfig(
            max_tokens=max_tokens,
            temperature=temp,
            extra_body={"chat_template_kwargs": {"enable_thinking": False}},
        ),
    )
    return (res.completion or "").strip()


@solver
def creative_guild_runner() -> Solver:
    async def solve(state: TaskState, generate: Generate) -> TaskState:
        t0 = time.monotonic()
        meta = state.metadata
        preset_name = meta["preset"]
        n_experts = PRESETS[preset_name]["experts"]
        n_rounds = PRESETS[preset_name]["rounds"]
        task_prompt = meta["task_prompt"]
        fmt = meta["format_instruction"]
        max_words = meta["max_words"]
        roster = meta["roster"][:n_experts]

        llm_calls = 0
        qc_retries = 0
        round_history: list[dict[str, str]] = []

        # --- ROUND 1: BLIND DIVERGENCE ---
        r1: dict[str, str] = {}
        for exp in roster:
            sys_p = f"You are {exp['id']} ({exp['role']}). Craft Manifesto: {exp['manifesto']} Stay fiercely true to your craft. Never use AI cliches ({', '.join(BANNED_CLICHES[:6])})."
            usr_p = f"ROUND 1 (Blind Divergence):\nTask: {task_prompt}\nFormat: {fmt}\nOutput ONLY your entry."
            out = await _call_llm(sys_p, usr_p, max_tokens=280, temp=0.8)
            llm_calls += 1
            # 1-Retry Private QC Gate
            comp, issues = _check_compliance(out, max_words)
            if comp < 1.0:
                qc_retries += 1
                out = await _call_llm(
                    sys_p,
                    f"PRIVATE QC RETRY: Your draft failed checks ({', '.join(issues)}). Fix it strictly.\nDraft:\n{out}\nFormat: {fmt}\nOutput ONLY the fixed entry.",
                    max_tokens=280,
                    temp=0.5,
                )
                llm_calls += 1
            r1[exp["id"]] = out
        round_history.append(r1)

        # --- ROUND 2: FIELD DEEPEN (only for 3-round presets) ---
        if n_rounds == 3:
            gallery_r1 = "\n".join(f"[{eid}] {txt}" for eid, txt in r1.items())
            r2: dict[str, str] = {}
            for exp in roster:
                sys_p = f"You are {exp['id']} ({exp['role']}). Craft Manifesto: {exp['manifesto']}"
                usr_p = (
                    f"ROUND 2 (Pressure & Cross-Domain Deepen):\n"
                    f"You saw rivals' Round 1 entries:\n{gallery_r1}\n\n"
                    f"Now deepen your own entry using an unexpected non-tech real-world craft metaphor (bookbinding, clockmaking, printmaking, architecture, etc.) while fixing any weakness in your R1 entry.\n"
                    f"Task: {task_prompt}\nFormat: {fmt}\nOutput ONLY your evolved entry."
                )
                out = await _call_llm(sys_p, usr_p, max_tokens=280, temp=0.75)
                llm_calls += 1
                comp, issues = _check_compliance(out, max_words)
                if comp < 1.0:
                    qc_retries += 1
                    out = await _call_llm(
                        sys_p,
                        f"PRIVATE QC RETRY: Fix ({', '.join(issues)}).\nDraft:\n{out}\nFormat: {fmt}\nOutput ONLY the fixed entry.",
                        max_tokens=280,
                        temp=0.5,
                    )
                    llm_calls += 1
                r2[exp["id"]] = out
            round_history.append(r2)

        # --- FINAL RAID ROUND (for 2-round and 3-round presets) ---
        if n_rounds >= 2:
            prev = round_history[-1]
            gallery_prev = "\n".join(f"[{eid}] {txt}" for eid, txt in prev.items())
            sprint_grounding = (
                "SPRINT GROUNDING RULE: Anchor your revision in ONE concrete physical non-tech craft metaphor "
                "(bookbinding, printmaking, clockwork, woodworking, cartography) and ban any tired R1 tropes or flowery abstractions.\n"
                if n_rounds == 2
                else ""
            )
            r_final: dict[str, str] = {}
            for exp in roster:
                sys_p = f"You are {exp['id']} ({exp['role']}). Craft Manifesto: {exp['manifesto']}"
                usr_p = (
                    f"FINAL ROUND (Anti-Collapse {'Grounded ' if n_rounds == 2 else ''}Raid & Forge):\n"
                    f"Previous gallery:\n{gallery_prev}\n\n"
                    f"{sprint_grounding}"
                    f"ANTI-BANDWAGON RULE: Steal ONE structural/compositional strength from a rival, fix ONE flaw in your own entry, and translate it ruthlessly into YOUR distinct craft—do NOT copy surface wording or converge into committee mush.\n"
                    f"Task: {task_prompt}\nFormat: {fmt}\nOutput ONLY your final entry."
                )
                out = await _call_llm(sys_p, usr_p, max_tokens=280, temp=0.7)
                llm_calls += 1
                comp, issues = _check_compliance(out, max_words)
                if comp < 1.0:
                    qc_retries += 1
                    out = await _call_llm(
                        sys_p,
                        f"PRIVATE QC RETRY: Fix ({', '.join(issues)}).\nDraft:\n{out}\nFormat: {fmt}\nOutput ONLY the fixed entry.",
                        max_tokens=280,
                        temp=0.5,
                    )
                    llm_calls += 1
                r_final[exp["id"]] = out
            round_history.append(r_final)

        finalists = round_history[-1]

        # --- RANKED-CHOICE VOTE (No self-voting) ---
        if n_experts == 1:
            winner_id = roster[0]["id"]
            winner_text = finalists[winner_id]
            schulze_order = [winner_id]
        else:
            ballots: dict[str, list[str]] = {}
            cand_ids = list(finalists.keys())
            gallery_final = "\n".join(f"[{eid}] {txt}" for eid, txt in finalists.items())
            for exp in roster:
                eligible = [c for c in cand_ids if c != exp["id"]]
                sys_p = f"You are {exp['id']} ({exp['role']}). Vote strictly through your craft lens."
                usr_p = (
                    f"RANKED-CHOICE VOTE (No self-voting):\n{gallery_final}\n\n"
                    f"Rank ALL {len(eligible)} eligible IDs ({', '.join(eligible)}) from best to worst. "
                    f"Return ONLY a JSON array of those exact IDs, e.g. {json.dumps(eligible)}"
                )
                raw = await _call_llm(sys_p, usr_p, max_tokens=120, temp=0.2)
                llm_calls += 1
                parsed = re.findall(r"E\d+", raw)
                # Keep valid unique eligible IDs in order, append any omitted
                ranking = []
                for cid in parsed:
                    if cid in eligible and cid not in ranking:
                        ranking.append(cid)
                for cid in eligible:
                    if cid not in ranking:
                        ranking.append(cid)
                ballots[exp["id"]] = ranking

            schulze_order, _, _ = tally_votes.compute_schulze(cand_ids, ballots)
            winner_id = schulze_order[0]
            winner_text = finalists[winner_id]

        elapsed_s = round(time.monotonic() - t0, 1)
        diversity_r1 = _mean_pairwise_jaccard_diversity(list(round_history[0].values()))
        diversity_final = _mean_pairwise_jaccard_diversity(list(finalists.values()))

        state.output.completion = winner_text
        state.store.set("winner_id", winner_id)
        state.store.set("winner_text", winner_text)
        state.store.set("finalists", finalists)
        state.store.set("schulze_order", schulze_order)
        state.store.set("llm_calls", llm_calls)
        state.store.set("qc_retries", qc_retries)
        state.store.set("elapsed_s", elapsed_s)
        state.store.set("diversity_r1", diversity_r1)
        state.store.set("diversity_final", diversity_final)
        return state

    return solve


@scorer(metrics=[mean()])
def guild_metrics_scorer() -> Scorer:
    """Scores winning finalist on blind rubric quality (1-10) + logs compliance, diversity & cost."""
    async def score(state: TaskState, target) -> Score:
        meta = state.metadata
        winner_text = state.store.get("winner_text", state.output.completion or "")
        compliance, issues = _check_compliance(winner_text, meta["max_words"])

        judge_sys = (
            "You are a strict, unsycophantic blind creative critic. "
            "Score the candidate output on a 1.0 to 10.0 scale across: "
            "Originality (no cliches), Specificity/Craft, and Brief Fit. "
            "Return ONLY valid JSON: {\"score\": 7.5, \"reason\": \"1 concise sentence\"}"
        )
        judge_usr = (
            f"Brief: {meta['task_prompt']}\n"
            f"Required Format: {meta['format_instruction']}\n\n"
            f"Candidate Output:\n{winner_text}"
        )
        raw = await _call_llm(judge_sys, judge_usr, max_tokens=160, temp=0.1)
        m = re.search(r"(\d+(?:\.\d+)?)", raw)
        quality_10 = min(10.0, max(1.0, float(m.group(1)))) if m else 5.0

        return Score(
            value=round(quality_10 / 10.0, 3),
            answer=winner_text,
            explanation=raw,
            metadata={
                "preset": meta["preset"],
                "task_id": meta["task_id"],
                "quality_10": quality_10,
                "compliance": compliance,
                "compliance_issues": issues,
                "diversity_r1": state.store.get("diversity_r1", 0.0),
                "diversity_final": state.store.get("diversity_final", 0.0),
                "llm_calls": state.store.get("llm_calls", 0),
                "qc_retries": state.store.get("qc_retries", 0),
                "elapsed_s": state.store.get("elapsed_s", 0.0),
            },
        )

    return score


@task
def guild_size_benchmark(presets: str = "baseline_1x1,sprint_4x2,standard_6x3,salon_8x3") -> Task:
    selected = [p.strip() for p in presets.split(",") if p.strip() in PRESETS]
    samples: list[Sample] = []
    for t in EVALS_CONFIG["tasks"]:
        for preset in selected:
            samples.append(
                Sample(
                    id=f"{t['id']}__{preset}",
                    input=t["prompt"],
                    metadata={
                        "task_id": t["id"],
                        "domain": t["domain"],
                        "intended_preset": t["intended_preset"],
                        "preset": preset,
                        "task_prompt": t["prompt"],
                        "format_instruction": t["format_instruction"],
                        "max_words": t["max_words"],
                        "roster": t["roster"],
                    },
                )
            )
    return Task(
        dataset=samples,
        solver=creative_guild_runner(),
        scorer=guild_metrics_scorer(),
    )
