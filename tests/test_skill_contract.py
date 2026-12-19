"""Structural contract & integrity tests for skill/SKILL.md and its bundled references/scripts."""
import os
import re
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = REPO_ROOT / "skill"
SKILL_MD = SKILL_DIR / "SKILL.md"


def _parse_frontmatter(text: str) -> dict[str, str]:
    match = re.match(r"^---\n(.*?)\n---\n", text, flags=re.DOTALL)
    assert match, "SKILL.md must start with valid YAML frontmatter delimited by ---"
    fm: dict[str, str] = {}
    current_key = None
    for line in match.group(1).splitlines():
        if re.match(r"^[a-zA-Z0-9_-]+:", line):
            k, v = line.split(":", 1)
            current_key = k.strip()
            fm[current_key] = v.strip()
        elif current_key and line.startswith("  "):
            fm[current_key] = (fm[current_key] + " " + line.strip()).strip()
    return fm


def test_skill_frontmatter_schema():
    text = SKILL_MD.read_text()
    fm = _parse_frontmatter(text)
    assert fm.get("name") == "creative-guild"
    assert re.match(r"^[a-z0-9-]+$", fm["name"]), "Skill name must be lowercase hyphenated"
    desc = fm.get("description", "")
    assert len(desc) >= 40, "Skill description should clearly state what it does and when to use it"


def test_all_referenced_files_exist_and_scripts_executable():
    text = SKILL_MD.read_text()
    refs = re.findall(r"`((?:references|scripts)/[a-zA-Z0-9_./-]+)`", text)
    assert len(refs) >= 5, "Expected SKILL.md to reference bundled domain packs and scripts"
    for rel in set(refs):
        target = SKILL_DIR / rel
        assert target.exists(), f"Missing referenced file: {rel}"
        if rel.startswith("scripts/") and rel.endswith(".py"):
            assert os.access(target, os.X_OK), f"Script must be executable: {rel}"


def test_required_retrospective_invariants_present():
    text = SKILL_MD.read_text()
    required_phrases = [
        "Sprint",
        "Standard",
        "Full Salon",
        "1-Retry Private QC Gate",
        "Anti-Bandwagon Guardrail",
        "Surgical Wildcard Saves",
        "No Self-Voting",
        "Post-Winner Production Handoff",
    ]
    for phrase in required_phrases:
        assert phrase in text, f"Missing required protocol invariant in SKILL.md: {phrase}"
