# Domain Pack: Visual Identity, Logos & App Icons

## 1. Atomic Comparable Unit
- Full-bleed 1:1 square artwork (or 1:1 mark on solid ground), zero phone frames, zero rounded-corner cutouts, zero tiny watermarks.
- 2-sentence craft pitch (hidden or minimized during visual review so judges vote on pixels, not rhetoric).

## 2. Suggested Archetype-Balanced Roster (6–8 Experts)
1. **Swiss Constructivist** (flat geometry, 2–3 primitives, Braun/Rams clarity)
2. **Silhouette Animator** (expressive character/mascot silhouette, strong line of action)
3. **Symbolist / Myth-Maker** (poetic heraldry, kamon crests, ex-libris emblems)
4. **Tactile Craftsperson** (enamel pin, ceramic glaze, optical glass, industrial hardware)
5. **Expressive Typographer** (sculpted/calligraphic letterform or monogram)
6. **Storybook Illustrator** (warm hand-crafted gouache/woodblock charm)
7. **High-Contrast Poster Rebel** (Saul Bass / Ikko Tanaka fearless color tension)
8. **Optical / Kinetic Minimalist** (light refraction, wave/aperture precision)

## 3. Reality-Check Stress Test (`scripts/icon_stress_test.py`)
Run after **every** round:
- 108 dp full artwork with 72 dp viewport box + 66 dp safe-zone circle overlay.
- Real **48 dp** scale under Circle, Squircle, and Rounded-Square masks on both Dark and Light wallpapers.
- **Foreground-segmented Monochrome silhouette** (Android 13+ Material You themed icon check).
- **Crowded Home-Screen Grid** (`--crowded-grid`) on the Finalists sheet.

## 4. 1-Retry Private QC Gate Checklist
Before locking into the round gallery, verify:
- Focal mark sits cleanly inside the inner 55–60% safe zone (no edge clipping).
- Zero unwanted outlines, artifacts, or text gibberish.
- Distinct foreground-vs-background contrast.

## 5. Post-Winner Production Handoff
- Android: `ic_launcher_background.xml`, `mipmap-anydpi-v26/ic_launcher*.xml`, `mdpi`–`xxxhdpi` transparent foregrounds, Material You monochrome silhouettes, and legacy square/round mipmaps.
- Web: multi-res `favicon.ico` (16/32/48), `favicon-32x32.png`, `apple-touch-icon.png` (180×180), `icon-192.png`, `icon-512.png`.
- Archive all round candidates and galleries cleanly.
