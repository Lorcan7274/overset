"""Minimum font size for a viewing distance, from visual angle.

    uv run scripts/legibility_calc.py

Regenerates the table in docs/evidence/typography.md. A glyph with x-height
`x` pt on a slide `H` pt tall, seen from `k` slide-heights away, subtends
atan(x / (H * k)). The font size follows from the x-height fraction of the em.

Assumptions: 13.333 x 7.5 in slide (H = 540 pt); x-height 0.46 em, the mean of
1049 roman typefaces (Karow 1993, as reported by Legge & Bigelow 2011; the
range across fonts is 0.28-0.58, so a given font can sit 25% either side).
"""

from __future__ import annotations

import math

SLIDE_HEIGHT_PT = 540.0
X_HEIGHT_EM = 0.46

# Legge & Bigelow (2011): reading speed is maximal from about 0.2 deg x-height.
LEGGE_DEG = 0.2
# DISCAS basic decision making: farthest viewer = 200 x element height, i.e. 1/200 rad.
DISCAS_DEG = math.degrees(1 / 200)

DISTANCES = (2.0, 2.5, 3.0, 4.0, 6.0, 8.0)


def min_font_pt(angle_deg: float, k: float) -> float:
    """Smallest font size whose x-height subtends `angle_deg` at `k` slide-heights."""
    x_height_pt = SLIDE_HEIGHT_PT * k * math.tan(math.radians(angle_deg))
    return x_height_pt / X_HEIGHT_EM


def max_distance(font_pt: float, angle_deg: float) -> float:
    """Largest viewing distance, in slide-heights, at which `font_pt` still subtends `angle_deg`."""
    return font_pt * X_HEIGHT_EM / (SLIDE_HEIGHT_PT * math.tan(math.radians(angle_deg)))


def main() -> None:
    print(f"DISCAS angle: {DISCAS_DEG:.3f} deg ({DISCAS_DEG * 60:.1f} arcmin); Legge: {LEGGE_DEG} deg")
    print(f"{'k':>4}  {'Legge 0.2 deg':>14}  {'DISCAS':>8}")
    for k in DISTANCES:
        print(f"{k:>4}  {min_font_pt(LEGGE_DEG, k):>11.1f} pt  {min_font_pt(DISCAS_DEG, k):>5.1f} pt")
    print("\nlargest k at which a size still passes")
    print(f"{'pt':>4}  {'Legge':>6}  {'DISCAS':>6}")
    for pt in (10, 12, 18, 20, 24):
        print(f"{pt:>4}  {max_distance(pt, LEGGE_DEG):>6.1f}  {max_distance(pt, DISCAS_DEG):>6.1f}")


if __name__ == "__main__":
    main()
