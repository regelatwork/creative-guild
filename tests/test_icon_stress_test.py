"""Deterministic visual & geometry tests for skill/scripts/icon_stress_test.py."""
import json
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw

REPO_ROOT = Path(__file__).resolve().parents[1]
SCRIPTS_DIR = REPO_ROOT / "skill" / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))

import icon_stress_test  # noqa: E402


def _make_synthetic_icon(bg_rgb: tuple[int, int, int], fg_rgb: tuple[int, int, int]) -> Image.Image:
    """Create a 256x256 icon with a bold centered L inside the 56% safe zone."""
    img = Image.new("RGB", (256, 256), bg_rgb)
    d = ImageDraw.Draw(img)
    # Bold L centered strictly inside safe zone
    d.rectangle((92, 78, 122, 178), fill=fg_rgb)
    d.rectangle((92, 148, 168, 178), fill=fg_rgb)
    return img


def _white_ratio(img: Image.Image) -> float:
    rgb = img.convert("RGB")
    px = list(rgb.get_flattened_data() if hasattr(rgb, "get_flattened_data") else rgb.getdata())
    white = sum(1 for r, g, b in px if r > 200 and g > 200 and b > 200)
    return white / len(px)


def test_monochrome_segmentation_handles_both_dark_and_bright_fields():
    """Regression test: bright-field icons must NOT invert into solid white discs."""
    dark_icon = _make_synthetic_icon(bg_rgb=(18, 23, 42), fg_rgb=(245, 240, 228))
    bright_icon = _make_synthetic_icon(bg_rgb=(245, 156, 26), fg_rgb=(18, 23, 42))

    mono_dark = icon_stress_test.make_foreground_monochrome(dark_icon, 96)
    mono_bright = icon_stress_test.make_foreground_monochrome(bright_icon, 96)

    ratio_dark = _white_ratio(mono_dark)
    ratio_bright = _white_ratio(mono_bright)

    # Both should highlight only the centered 'L' (~15-35% of the inner 72/108 viewport),
    # never inverting into >70% white background!
    assert 0.10 < ratio_dark < 0.45, f"Dark-field mono ratio unexpected: {ratio_dark:.2f}"
    assert 0.10 < ratio_bright < 0.45, f"Bright-field mono inverted! ratio: {ratio_bright:.2f}"
    assert abs(ratio_dark - ratio_bright) < 0.05


def test_cli_generates_strips_sheet_and_crowded_grid(tmp_path):
    """End-to-end CLI check including RGBA/non-square input safety and --crowded-grid."""
    p1 = tmp_path / "dark_rgba.png"
    p2 = tmp_path / "bright_rect.png"

    _make_synthetic_icon((18, 23, 42), (245, 240, 228)).convert("RGBA").save(p1)
    _make_synthetic_icon((245, 156, 26), (18, 23, 42)).resize((300, 220)).save(p2)

    manifest = [
        {"id": "T1", "expert": "Tester 1", "title": "Dark L", "image_path": str(p1)},
        {"id": "T2", "expert": "Tester 2", "title": "Bright L", "image_path": str(p2)},
    ]
    manifest_path = tmp_path / "manifest.json"
    manifest_path.write_text(json.dumps(manifest))

    out_dir = tmp_path / "strips"
    sheet_path = tmp_path / "sheet.png"
    grid_path = tmp_path / "grid.png"

    subprocess.run(
        [
            sys.executable,
            str(SCRIPTS_DIR / "icon_stress_test.py"),
            "--manifest",
            str(manifest_path),
            "--out-dir",
            str(out_dir),
            "--sheet-out",
            str(sheet_path),
            "--crowded-grid",
            str(grid_path),
        ],
        check=True,
    )

    assert (out_dir / "T1_strip.png").exists()
    assert (out_dir / "T2_strip.png").exists()
    with Image.open(out_dir / "T1_strip.png") as st:
        assert st.size == (960, 220)
    with Image.open(sheet_path) as sh:
        assert sh.width == 980
        assert sh.height == 46 + 2 * (220 + 10) + 10
    with Image.open(grid_path) as gr:
        assert gr.width > 300 and gr.height > 100
