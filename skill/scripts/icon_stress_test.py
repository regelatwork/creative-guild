#!/usr/bin/env python3
"""Upgraded Visual/Icon Reality-Check Stress-Test Generator.

Improvements from the Lucy Icon Guild retrospective:
1. True foreground-vs-background Euclidean color segmentation for Monochrome previews
   (so bright-field icons render as clean foreground silhouettes instead of inverted discs).
2. Optional --crowded-grid output simulating a crowded Android home-screen launcher grid.
"""
import argparse
import json
import math
import os
import statistics
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps


def load_font(size: int, bold: bool = True):
    candidates = (
        [
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
            "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
        ]
        if bold
        else [
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
            "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
        ]
    )
    for path in candidates:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def make_circle_mask(size: int) -> Image.Image:
    mask = Image.new("L", (size * 4, size * 4), 0)
    ImageDraw.Draw(mask).ellipse((0, 0, size * 4 - 1, size * 4 - 1), fill=255)
    return mask.resize((size, size), Image.Resampling.LANCZOS)


def make_rounded_mask(size: int, radius_ratio: float = 0.22) -> Image.Image:
    s = size * 4
    mask = Image.new("L", (s, s), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, s - 1, s - 1), radius=int(s * radius_ratio), fill=255)
    return mask.resize((size, size), Image.Resampling.LANCZOS)


def make_squircle_mask(size: int, n: float = 4.2) -> Image.Image:
    s = size * 2
    mask = Image.new("L", (s, s), 0)
    px = mask.load()
    half = (s - 1) / 2.0
    for y in range(s):
        dy = abs((y - half) / half)
        dyn = dy ** n
        for x in range(s):
            dx = abs((x - half) / half)
            val = (dx ** n) + dyn
            if val <= 1.0:
                px[x, y] = 255
            elif val <= 1.06:
                px[x, y] = int(255 * max(0.0, (1.06 - val) / 0.06))
    return mask.resize((size, size), Image.Resampling.LANCZOS)


def adaptive_crop(img: Image.Image, target_size: int) -> Image.Image:
    img = ImageOps.fit(img.convert("RGB"), (512, 512), method=Image.Resampling.LANCZOS)
    margin = int(512 * (18 / 108))  # inner 72/108 adaptive viewport
    return img.crop((margin, margin, 512 - margin, 512 - margin)).resize(
        (target_size, target_size), Image.Resampling.LANCZOS
    )


def estimate_border_bg(img: Image.Image) -> tuple[float, float, float]:
    """Estimate dominant full-bleed background RGB from the outer 6% border ring."""
    small = ImageOps.fit(img.convert("RGB"), (128, 128), method=Image.Resampling.LANCZOS)
    px = small.load()
    rs, gs, bs = [], [], []
    for y in range(128):
        for x in range(128):
            if x < 8 or x >= 120 or y < 8 or y >= 120:
                r, g, b = px[x, y]
                rs.append(r)
                gs.append(g)
                bs.append(b)
    return (statistics.median(rs), statistics.median(gs), statistics.median(bs))


def make_foreground_monochrome(img: Image.Image, target_size: int) -> Image.Image:
    """Segment foreground from outer-border background color so bright-field icons don't invert."""
    bg_r, bg_g, bg_b = estimate_border_bg(img)
    cropped = adaptive_crop(img, target_size).convert("RGB")
    px = cropped.load()
    dists = []
    for y in range(target_size):
        for x in range(target_size):
            r, g, b = px[x, y]
            dists.append(math.sqrt((r - bg_r) ** 2 + (g - bg_g) ** 2 + (b - bg_b) ** 2))
    max_d = max(dists) if dists else 1.0
    thresh = max(32.0, min(75.0, max_d * 0.24))

    out = Image.new("RGB", (target_size, target_size), (32, 35, 42))
    opx = out.load()
    idx = 0
    for y in range(target_size):
        for x in range(target_size):
            d = dists[idx]
            idx += 1
            if d > thresh:
                opx[x, y] = (238, 240, 245)
    return out


def render_strip(item: dict, out_path: Path) -> Image.Image:
    W, H = 960, 220
    bg = Image.new("RGB", (W, H), (24, 26, 32))
    draw = ImageDraw.Draw(bg)
    f_title = load_font(17, bold=True)
    f_tiny = load_font(11, bold=False)

    img = Image.open(item["image_path"]).convert("RGB")
    draw.text((16, 10), f'{item["id"]}  |  {item["expert"]}  —  "{item["title"]}"', fill=(242, 244, 248), font=f_title)

    # Full 108dp + 72dp viewport + 66dp safe circle
    full_sz = 160
    fx, fy = 16, 40
    bg.paste(ImageOps.fit(img, (full_sz, full_sz), method=Image.Resampling.LANCZOS), (fx, fy))
    v_off = int(full_sz * (18 / 108))
    draw.rectangle((fx + v_off, fy + v_off, fx + full_sz - v_off, fy + full_sz - v_off), outline=(180, 180, 180), width=1)
    s_off = int(full_sz * (21 / 108))
    draw.ellipse((fx + s_off, fy + s_off, fx + full_sz - s_off, fy + full_sz - s_off), outline=(255, 210, 60), width=2)
    draw.text((fx, fy + full_sz + 3), "Full 108dp + 66dp safe", fill=(180, 185, 195), font=f_tiny)

    m96_c, m96_s = make_circle_mask(96), make_squircle_mask(96)
    m48 = {"Circle": make_circle_mask(48), "Squircle": make_squircle_mask(48), "RoundSq": make_rounded_mask(48)}

    crop96 = adaptive_crop(img, 96)
    draw.rounded_rectangle((196, 40, 316, 198), radius=12, fill=(16, 18, 22), outline=(55, 60, 70))
    bg.paste(crop96, (208, 60), m96_c)
    draw.text((210, 170), "96px Circle", fill=(180, 185, 195), font=f_tiny)

    draw.rounded_rectangle((328, 40, 448, 198), radius=12, fill=(238, 240, 245), outline=(200, 204, 212))
    bg.paste(crop96, (340, 60), m96_s)
    draw.text((336, 170), "96px Squircle", fill=(55, 60, 70), font=f_tiny)

    crop48 = adaptive_crop(img, 48)
    draw.rounded_rectangle((464, 40, 712, 114), radius=12, fill=(14, 16, 20), outline=(55, 60, 70))
    draw.text((474, 45), "48dp on Dark Wallpaper", fill=(165, 172, 185), font=f_tiny)
    for i, k in enumerate(["Circle", "Squircle", "RoundSq"]):
        bg.paste(crop48, (478 + i * 74, 62), m48[k])

    draw.rounded_rectangle((464, 124, 712, 198), radius=12, fill=(236, 239, 244), outline=(195, 200, 210))
    draw.text((474, 129), "48dp on Light Wallpaper", fill=(65, 70, 80), font=f_tiny)
    for i, k in enumerate(["Circle", "Squircle", "RoundSq"]):
        bg.paste(crop48, (478 + i * 74, 146), m48[k])

    mono96 = make_foreground_monochrome(img, 96)
    mono48 = make_foreground_monochrome(img, 48)
    draw.rounded_rectangle((728, 40, 944, 198), radius=12, fill=(32, 35, 42), outline=(65, 70, 82))
    draw.text((740, 46), "Foreground Monochrome", fill=(185, 190, 202), font=f_tiny)
    bg.paste(mono96, (742, 72), m96_c)
    bg.paste(mono48, (866, 96), m48["Circle"])
    draw.text((870, 152), "48dp", fill=(165, 172, 185), font=f_tiny)

    bg.save(out_path)
    return bg


def render_crowded_grid(items: list[dict], out_path: Path):
    """Render a realistic crowded home-screen context grid comparing candidates amidst everyday apps."""
    distractors = [
        ((52, 168, 83), "Maps"), ((66, 133, 244), "Mail"), ((234, 67, 53), "Video"),
        ((251, 188, 5), "Notes"), ((156, 39, 176), "Music"), ((0, 172, 193), "Weather"),
        ((255, 112, 67), "News"), ((96, 125, 139), "Settings"), ((38, 166, 154), "Chat"),
        ((236, 64, 122), "Photos"), ((63, 81, 181), "Calendar"), ((121, 85, 72), "Books"),
    ]
    cols = 5
    cell = 92
    # Interleave candidates with distractors
    slots = []
    d_idx = 0
    for i, item in enumerate(items):
        if i % 2 == 0:
            slots.append(("distractor", distractors[d_idx % len(distractors)]))
            d_idx += 1
        slots.append(("candidate", item))
    while len(slots) % cols != 0:
        slots.append(("distractor", distractors[d_idx % len(distractors)]))
        d_idx += 1

    rows = len(slots) // cols
    W, H = cols * cell + 40, rows * cell + 70
    canvas = Image.new("RGB", (W, H), (22, 26, 36))
    draw = ImageDraw.Draw(canvas)
    draw.text((20, 16), "Crowded Home-Screen Context Check (48dp Squircle)", fill=(242, 244, 248), font=load_font(16, True))
    mask48 = make_squircle_mask(48)
    f_lbl = load_font(11, False)

    for idx, (kind, payload) in enumerate(slots):
        r, c = divmod(idx, cols)
        x = 20 + c * cell + (cell - 48) // 2
        y = 56 + r * cell
        if kind == "distractor":
            color, name = payload
            tile = Image.new("RGB", (48, 48), color)
            td = ImageDraw.Draw(tile)
            td.ellipse((14, 14, 34, 34), fill=(255, 255, 255))
            canvas.paste(tile, (x, y), mask48)
            draw.text((x + 6, y + 54), name, fill=(140, 148, 162), font=f_lbl)
        else:
            img = Image.open(payload["image_path"]).convert("RGB")
            canvas.paste(adaptive_crop(img, 48), (x, y), mask48)
            draw.text((x + 4, y + 54), payload["id"], fill=(255, 214, 102), font=f_lbl)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(out_path)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--manifest", required=True)
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--sheet-out", required=True)
    ap.add_argument("--sheet-title", default="Guild Stress-Test Gallery")
    ap.add_argument("--crowded-grid", help="Optional path to render a crowded home-screen context grid")
    args = ap.parse_args()

    items = json.loads(Path(args.manifest).read_text())
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    strips = [render_strip(item, out_dir / f'{item["id"]}_strip.png') for item in items]
    header_h, pad = 46, 10
    sheet = Image.new("RGB", (960 + pad * 2, header_h + len(strips) * (220 + pad) + pad), (14, 15, 19))
    draw = ImageDraw.Draw(sheet)
    draw.text((pad + 6, 12), args.sheet_title, fill=(255, 255, 255), font=load_font(22, True))
    y = header_h
    for st in strips:
        sheet.paste(st, (pad, y))
        y += 220 + pad

    Path(args.sheet_out).parent.mkdir(parents=True, exist_ok=True)
    sheet.save(args.sheet_out)
    if args.crowded_grid:
        render_crowded_grid(items, Path(args.crowded_grid))
    print(f"Saved {len(strips)} strips and contact sheet to {args.sheet_out}")


if __name__ == "__main__":
    main()
