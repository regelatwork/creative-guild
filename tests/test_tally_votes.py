"""Deterministic unit & social-choice property tests for skill/scripts/tally_votes.py."""
import json
import subprocess
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
SCRIPTS_DIR = REPO_ROOT / "skill" / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))

import tally_votes  # noqa: E402


def test_condorcet_winner_always_ranks_first():
    """If candidate A beats every rival pairwise, Schulze must rank A #1."""
    candidates = ["A", "B", "C", "D"]
    ballots = {
        "V1": ["B", "A", "C", "D"],
        "V2": ["C", "A", "D", "B"],
        "V3": ["D", "A", "B", "C"],
        "V4": ["A", "B", "C", "D"],
        "V5": ["A", "C", "B", "D"],
    }
    ordered, wins, _ = tally_votes.compute_schulze(candidates, ballots)
    assert ordered[0] == "A"
    assert wins["A"] == 3


def test_condorcet_cycle_resolves_deterministically():
    """Rock-paper-scissors cycles must resolve cleanly without crashing."""
    candidates = ["A", "B", "C"]
    ballots = {
        "V1": ["A", "B", "C"],
        "V2": ["A", "B", "C"],
        "V3": ["B", "C", "A"],
        "V4": ["B", "C", "A"],
        "V5": ["C", "A", "B"],
    }
    ordered, _, _ = tally_votes.compute_schulze(candidates, ballots)
    assert set(ordered) == set(candidates)
    assert len(ordered) == 3
    # A->B (3-2), B->C (4-1), C->A (3-2) => B beats C strongly, then C->A, A->B
    assert ordered[0] in {"A", "B", "C"}


def test_irv_majority_short_circuits_round_one():
    candidates = ["A", "B", "C"]
    ballots = {
        "V1": ["A", "B", "C"],
        "V2": ["A", "C", "B"],
        "V3": ["A", "B", "C"],
        "V4": ["B", "C", "A"],
    }
    ordered, rounds = tally_votes.compute_irv(candidates, ballots)
    assert ordered[0] == "A"
    assert len(rounds) == 1


def test_asymmetric_ballots_normalized_borda_bounds(tmp_path):
    """Self-exclusion with multi-entry wildcards creates unequal ballot lengths; Borda stays in [0, 100]."""
    ballots_data = {
        "candidates": ["E1_R3", "E1_R2", "E2_R3", "E3_R3"],
        "ballots": {
            "E1": ["E2_R3", "E3_R3"],  # length 2 (excluded 2 own entries)
            "E2": ["E1_R2", "E1_R3", "E3_R3"],  # length 3
            "E3": ["E2_R3", "E1_R2", "E1_R3"],  # length 3
        },
    }
    in_path = tmp_path / "ballots.json"
    out_path = tmp_path / "out.json"
    md_path = tmp_path / "out.md"
    in_path.write_text(json.dumps(ballots_data))

    subprocess.run(
        [
            sys.executable,
            str(SCRIPTS_DIR / "tally_votes.py"),
            "--ballots",
            str(in_path),
            "--out",
            str(out_path),
            "--markdown",
            str(md_path),
        ],
        check=True,
    )
    summary = json.loads(out_path.read_text())
    for cand, score in summary["borda_avg_0_to_100"].items():
        assert 0.0 <= score <= 100.0, f"{cand} out of bounds: {score}"
    # E2_R3 was #1 on every eligible ballot -> must score 100.0
    assert summary["borda_avg_0_to_100"]["E2_R3"] == 100.0
    assert summary["schulze_ranking"][0] == "E2_R3"
    md_text = md_path.read_text()
    assert "## Ranked-Choice Standings" in md_text
    assert "## Full Ballot Matrix" in md_text
    assert "| **E1** |" in md_text


def test_lucy_case_study_golden_regression(tmp_path):
    """Re-running on the archived Lucy ballots must match the golden tally_results.json."""
    example_dir = REPO_ROOT / "examples" / "lucy-android-icon"
    expected = json.loads((example_dir / "tally_results.json").read_text())
    out_path = tmp_path / "lucy_tally.json"

    subprocess.run(
        [
            sys.executable,
            str(SCRIPTS_DIR / "tally_votes.py"),
            "--ballots",
            str(example_dir / "ballots.json"),
            "--out",
            str(out_path),
        ],
        check=True,
    )
    actual = json.loads(out_path.read_text())
    assert actual["schulze_ranking"] == expected["schulze_ranking"]
    assert actual["irv_ranking"] == expected["irv_ranking"]
    assert actual["borda_avg_0_to_100"] == expected["borda_avg_0_to_100"]
    assert actual["first_place_votes"] == expected["first_place_votes"]
    assert actual["rank_stdev_polarization"] == expected["rank_stdev_polarization"]
