#!/usr/bin/env python3
"""Domain-agnostic Guild Ranked-Choice Election Engine.

Computes Condorcet (Schulze), Instant-Runoff Voting (IRV), normalized Borda Count
(0-100, fair under asymmetric self-exclusion ballot lengths), First-Place Passion,
Polarization (rank standard deviation), and an optional Markdown report.
"""
import argparse
import json
import statistics
from pathlib import Path


def compute_schulze(candidates: list[str], ballots: dict[str, list[str]]):
    n = len(candidates)
    d = [[0] * n for _ in range(n)]

    for _, ranking in ballots.items():
        pos = {c: r for r, c in enumerate(ranking)}
        for i, ci in enumerate(candidates):
            for j, cj in enumerate(candidates):
                if i != j and ci in pos and cj in pos and pos[ci] < pos[cj]:
                    d[i][j] += 1

    p = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if i != j and d[i][j] > d[j][i]:
                p[i][j] = d[i][j]

    for i in range(n):
        for j in range(n):
            if i != j:
                for k in range(n):
                    if i != k and j != k:
                        p[j][k] = max(p[j][k], min(p[j][i], p[i][k]))

    wins = {c: 0 for c in candidates}
    pairwise_net = {c: 0 for c in candidates}
    for i, ci in enumerate(candidates):
        for j, cj in enumerate(candidates):
            if i != j:
                if p[i][j] > p[j][i]:
                    wins[ci] += 1
                pairwise_net[ci] += d[i][j] - d[j][i]

    ordered = sorted(candidates, key=lambda c: (wins[c], pairwise_net[c]), reverse=True)
    return ordered, wins, pairwise_net


def compute_irv(candidates: list[str], ballots: dict[str, list[str]]):
    remaining = list(candidates)
    rounds = []
    eliminated_order = []

    while len(remaining) > 1:
        counts = {c: 0 for c in remaining}
        for _, ranking in ballots.items():
            for c in ranking:
                if c in remaining:
                    counts[c] += 1
                    break
        total = sum(counts.values())
        rounds.append(dict(counts))
        leader = max(remaining, key=lambda c: counts[c])
        if counts[leader] > total / 2:
            break
        min_v = min(counts.values())
        tied = [c for c in remaining if counts[c] == min_v]
        if len(tied) == len(remaining):
            break

        def avg_rank(cand):
            ranks = [r.index(cand) for r in ballots.values() if cand in r]
            return sum(ranks) / max(1, len(ranks))

        to_drop = max(tied, key=avg_rank)
        remaining.remove(to_drop)
        eliminated_order.append(to_drop)

    final_counts = rounds[-1] if rounds else {c: 0 for c in remaining}
    ordered_rem = sorted(remaining, key=lambda c: final_counts.get(c, 0), reverse=True)
    return ordered_rem + list(reversed(eliminated_order)), rounds


def render_markdown(summary: dict, ballots: dict[str, list[str]]) -> str:
    lines = [
        "## Ranked-Choice Standings",
        "",
        "| Rank | Candidate | Schulze Wins (Net) | IRV | Borda (0–100) | #1 Votes | Top-3 | Avg Rank | Polarization (σ) |",
        "| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |",
    ]
    irv_pos = {c: i + 1 for i, c in enumerate(summary["irv_ranking"])}
    for rank, c in enumerate(summary["schulze_ranking"], 1):
        sw = summary["schulze_pairwise_wins"][c]
        net = summary["pairwise_net_margin"][c]
        net_s = f"+{net}" if net > 0 else str(net)
        lines.append(
            f"| **{rank}** | `{c}` | {sw} ({net_s}) | #{irv_pos[c]} | "
            f"{summary['borda_avg_0_to_100'][c]} | {summary['first_place_votes'][c]} | "
            f"{summary['top3_votes'][c]} | {summary['avg_rank'][c]} | {summary['rank_stdev_polarization'][c]} |"
        )

    max_len = max((len(r) for r in ballots.values()), default=0)
    lines.extend(["", "## Full Ballot Matrix", ""])
    header = "| Voter | " + " | ".join(f"#{i}" for i in range(1, max_len + 1)) + " |"
    sep = "| :--- | " + " | ".join(":---:" for _ in range(max_len)) + " |"
    lines.extend([header, sep])
    for voter, ranking in ballots.items():
        cells = [f"`{c}`" for c in ranking] + ["—"] * (max_len - len(ranking))
        lines.append(f"| **{voter}** | " + " | ".join(cells) + " |")
    return "\n".join(lines) + "\n"


def main():
    ap = argparse.ArgumentParser(description="Tally Creative Guild ranked-choice ballots.")
    ap.add_argument("--ballots", required=True, help="JSON file with {candidates: [...], ballots: {voter: [...]}}")
    ap.add_argument("--out", required=True, help="Output JSON summary path")
    ap.add_argument("--markdown", help="Optional Markdown report table output path")
    args = ap.parse_args()

    data = json.loads(Path(args.ballots).read_text())
    candidates = data["candidates"]
    ballots = data["ballots"]

    schulze_order, schulze_wins, pairwise_net = compute_schulze(candidates, ballots)
    irv_order, irv_rounds = compute_irv(candidates, ballots)

    borda_sum = {c: 0.0 for c in candidates}
    borda_cnt = {c: 0 for c in candidates}
    first_place = {c: 0 for c in candidates}
    top3_place = {c: 0 for c in candidates}
    ranks_map = {c: [] for c in candidates}

    for _, ranking in ballots.items():
        m = len(ranking)
        for r, c in enumerate(ranking):
            if c not in borda_sum:
                continue
            score = 100.0 * (m - 1 - r) / max(1, m - 1)
            borda_sum[c] += score
            borda_cnt[c] += 1
            ranks_map[c].append(r + 1)
            if r == 0:
                first_place[c] += 1
            if r < 3:
                top3_place[c] += 1

    summary = {
        "candidates": candidates,
        "schulze_ranking": schulze_order,
        "schulze_pairwise_wins": schulze_wins,
        "pairwise_net_margin": pairwise_net,
        "irv_ranking": irv_order,
        "irv_rounds": irv_rounds,
        "borda_avg_0_to_100": {c: round(borda_sum[c] / max(1, borda_cnt[c]), 1) for c in candidates},
        "first_place_votes": first_place,
        "top3_votes": top3_place,
        "avg_rank": {c: round(sum(ranks_map[c]) / max(1, len(ranks_map[c])), 2) for c in candidates},
        "rank_stdev_polarization": {
            c: round(statistics.pstdev(ranks_map[c]), 2) if len(ranks_map[c]) > 1 else 0.0
            for c in candidates
        },
        "ranks_received": ranks_map,
    }

    Path(args.out).write_text(json.dumps(summary, indent=2))
    if args.markdown:
        Path(args.markdown).write_text(render_markdown(summary, ballots))
    print("Schulze / Condorcet:", schulze_order)
    print("IRV:", irv_order)
    print("Borda (0-100):", sorted(summary["borda_avg_0_to_100"].items(), key=lambda x: x[1], reverse=True))


if __name__ == "__main__":
    main()
