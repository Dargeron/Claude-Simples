"""Engraving maps for the Alchemy Table in the game: white brass, black engraved lines.

    python3 tools/alchemy/plate_texture.py OUTDIR      then  node tools/alchemy/shoot_concepts.js OUTDIR plate disk

plate.svg: the square plate: the 25 x 25 grid, heavier region borders, the branch names, letters and numbers in
           the margin, the empty centre cross-hatched, the minor ring a shade lighter than the great ring.
disk.svg:  the round field the plate sits on, where doubled Ingredients lie: faint rings and a degree rim.
Sizes in metres match AlchemyTable.cs: the plate is PLATE_M across, the disk DISK_M.
"""
import math, os, sys
from table25 import REGIONS, COLS

PLATE_M, DISK_M = 0.82, 1.32
GRID_UNITS, PLATE_UNITS = 25, 27.4          # the plate keeps a margin of 1.2 squares for the coordinates
PX = 2048
INK = "#000"


def plate():
    u = PX / PLATE_UNITS
    o = (PLATE_UNITS - GRID_UNITS) / 2 * u        # where the grid starts
    def P(c, r): return o + c * u, PX - (o + r * u)   # grid corner (c, r) in pixels, row 0 at the bottom
    b = [f'<rect width="{PX}" height="{PX}" fill="#fff"/>']
    for (i, j), (nm, sub) in REGIONS.items():
        ring = max(abs(i), abs(j))
        x0, y1 = P(5 * i + 10, 5 * j + 10); x1, y0 = P(5 * i + 15, 5 * j + 15)
        tone = {0: "#d8d8d8", 1: "#f4f4f4", 2: "#e2e2e2"}[ring]
        b.append(f'<rect x="{x0:.1f}" y="{y0:.1f}" width="{x1 - x0:.1f}" height="{y1 - y0:.1f}" fill="{tone}"/>')
    # the empty centre, cross-hatched
    x0, y1 = P(10, 10); x1, y0 = P(15, 15)
    b.append(f'<clipPath id="c"><rect x="{x0:.1f}" y="{y0:.1f}" width="{x1 - x0:.1f}" height="{y1 - y0:.1f}"/></clipPath>')
    for k in range(-12, 13):
        b.append(f'<line x1="{x0 + k * u * 0.5:.1f}" y1="{y0:.1f}" x2="{x0 + k * u * 0.5 + 5 * u:.1f}" y2="{y1:.1f}" stroke="{INK}" stroke-width="1.6" opacity="0.45" clip-path="url(#c)"/>')
    for k in range(26):
        heavy = k % 5 == 0
        w = 5 if heavy else 1.6
        a, bb = P(k, 0), P(k, 25)
        b.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{bb[0]:.1f}" y2="{bb[1]:.1f}" stroke="{INK}" stroke-width="{w}" opacity="{1 if heavy else 0.55}"/>')
        a, bb = P(0, k), P(25, k)
        b.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{bb[0]:.1f}" y2="{bb[1]:.1f}" stroke="{INK}" stroke-width="{w}" opacity="{1 if heavy else 0.55}"/>')
    x0, y0 = P(0, 25); x1, y1 = P(25, 0)
    b.append(f'<rect x="{x0 - 10:.1f}" y="{y0 - 10:.1f}" width="{x1 - x0 + 20:.1f}" height="{y1 - y0 + 20:.1f}" fill="none" stroke="{INK}" stroke-width="4"/>')
    for (i, j), (nm, sub) in REGIONS.items():
        cx, cy = P(5 * i + 12.5, 5 * j + 12.5)
        size = 44 if len(nm) <= 7 else (38 if len(nm) <= 9 else (33 if len(nm) <= 11 else 28))
        b.append(f'<text x="{cx:.1f}" y="{cy - 8:.1f}" font-family="Cinzel" font-weight="700" font-size="{size}" fill="{INK}" text-anchor="middle" letter-spacing="3">{nm.upper()}</text>')
        b.append(f'<text x="{cx:.1f}" y="{cy + 34:.1f}" font-family="EB Garamond" font-style="italic" font-size="27" fill="{INK}" text-anchor="middle">{sub}</text>')
    for k in range(25):
        x, _ = P(k + 0.5, 0); _, y = P(0, k + 0.5)
        for yy in (P(0, 25)[1] - 0.42 * u, P(0, 0)[1] + 0.72 * u):
            b.append(f'<text x="{x:.1f}" y="{yy:.1f}" font-family="Cinzel" font-weight="700" font-size="30" fill="{INK}" text-anchor="middle">{COLS[k]}</text>')
        for xx, anc in ((P(0, 0)[0] - 0.25 * u, "end"), (P(25, 0)[0] + 0.25 * u, "start")):
            b.append(f'<text x="{xx:.1f}" y="{y + 10:.1f}" font-family="Cinzel" font-weight="700" font-size="26" fill="{INK}" text-anchor="{anc}">{k + 1}</text>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{PX}" height="{PX}" viewBox="0 0 {PX} {PX}">' + "\n".join(b) + "</svg>"


def disk():
    c = PX / 2
    m_per_px = DISK_M / PX
    unit_px = (PLATE_M * GRID_UNITS / PLATE_UNITS / GRID_UNITS) / m_per_px     # one square of the grid, in disk pixels
    R = PX / 2 - 6
    b = [f'<rect width="{PX}" height="{PX}" fill="#fff"/>']
    # faint rings every two squares from the plate's corner outward: where doubled Ingredients rest
    for k in range(18, 22, 1):
        r = k * unit_px
        if r < R - 60:
            b.append(f'<circle cx="{c}" cy="{c}" r="{r:.1f}" fill="none" stroke="{INK}" stroke-width="2" opacity="0.35" stroke-dasharray="10 12"/>')
    for r, w in ((R - 4, 8), (R - 70, 4)):
        b.append(f'<circle cx="{c}" cy="{c}" r="{r:.1f}" fill="none" stroke="{INK}" stroke-width="{w}"/>')
    for i in range(360):
        a = math.radians(i)
        L = 44 if i % 10 == 0 else (28 if i % 5 == 0 else 14)
        r1 = R - 6
        b.append(f'<line x1="{c + r1 * math.cos(a):.1f}" y1="{c + r1 * math.sin(a):.1f}" x2="{c + (r1 - L) * math.cos(a):.1f}" y2="{c + (r1 - L) * math.sin(a):.1f}" stroke="{INK}" stroke-width="{3 if i % 10 == 0 else 1.8}"/>')
    for name, ang in (("IGNIS", -90), ("AER", 0), ("AQUA", 90), ("TERRA", 180)):
        a = math.radians(ang); r = R - 110
        x, y = c + r * math.cos(a), c + r * math.sin(a)
        rot = ang + 90 + (180 if ang == 90 else 0)     # AQUA reads from the near side
        b.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="Cinzel" font-weight="700" font-size="52" fill="{INK}" text-anchor="middle" dominant-baseline="middle" letter-spacing="10" transform="rotate({rot} {x:.1f} {y:.1f})">{name}</text>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{PX}" height="{PX}" viewBox="0 0 {PX} {PX}">' + "\n".join(b) + "</svg>"


if __name__ == "__main__":
    out = sys.argv[1]
    os.makedirs(os.path.join(out, "out"), exist_ok=True)
    open(os.path.join(out, "out", "plate.svg"), "w").write(plate())
    open(os.path.join(out, "out", "disk.svg"), "w").write(disk())
    print("wrote plate.svg and disk.svg")
