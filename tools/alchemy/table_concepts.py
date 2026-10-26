"""Five concept designs of the Alchemy Table, drawn as SVG.

Usage: python3 table_concepts.py OUTDIR, then node shoot_concepts.js DIR names...
(DIR needs fonts/all.css with the Google Fonts used: IM Fell English, EB Garamond,
Cinzel, UnifrakturMaguntia, Pirata One).

Shared content: the 20 x 20 grid (map units -10..10, Air right, Fire up), a wide
frame where ingredient tokens may lie (to +-14), the areas of magic, some
discovered squares, three real ingredient tokens with the compass construction,
and the square the potion lands on.
"""
import math, random
import numpy as np

W = H = 1600
U = 44.0                      # pixels per map unit
CX, CY = W / 2, H / 2 + 10
def P(x, y): return (CX + x * U, CY - y * U)

# ---------------- shared content ----------------
AREAS = [  # name, x, y, radius, wash colour, dark?
    ("Courage", 0.5, 4.6, 2.3, "#f0b48a", False),
    ("Fury", 0.0, 8.2, 1.8, "#d9643c", False),
    ("Flight", 7.4, 7.2, 2.2, "#f1dc8c", True),
    ("Silence", 4.6, 0.6, 1.8, "#dfe7ec", False),
    ("Invisibility", 7.7, -0.9, 1.7, "#b9c9d6", False),
    ("Glamour", 7.3, -7.2, 2.2, "#e7b2c4", True),
    ("Dreams", 3.0, -5.0, 2.1, "#b9c8ee", False),
    ("Compulsion", 0.2, -8.2, 1.9, "#6d7cc2", False),
    ("Healing", -2.6, -2.6, 2.0, "#bfdcae", False),
    ("Death", -7.5, -7.4, 2.2, "#2a2422", True),
    ("Binding", -8.4, -0.2, 1.7, "#a39563", False),
    ("Warding", -4.6, 1.4, 1.9, "#d9d3a6", False),
    ("Blight", -7.3, 7.3, 2.2, "#b9c27a", True),
    ("Small charms", 0.0, 0.0, 1.4, "#efe6cf", False),
]
REVEALED = [  # discovered squares (lower-left corner), colour
    (4, -4, "#9fb3e8"), (3, -5, "#8e9fe0"), (2, -4, "#b7c3f0"), (4, -3, "#a9bdf0"),
    (-3, -3, "#a6d38a"), (-2, -2, "#bfe0a4"), (-3, -2, "#8cc56a"),
    (0, 4, "#f0a070"), (1, 5, "#f5bf8f"), (0, 5, "#e88a5a"),
    (-5, 1, "#d6cc8e"), (-4, 1, "#cfc27a"),
    (0, 0, "#e9dfc4"), (-1, 0, "#e3d6b0"),
    (5, 0, "#e7eef2"), (8, -1, "#c9d6e0"),
]
TOKENS = [  # plant, process, position (already on the Table, frame included)
    ("Mugwort", "distilled", (8.68, -9.24)),
    ("Vervain", "triturated", (-8.12, -4.62)),
    ("Fern", "fermented", (13.02, 1.96)),
]
POTION = np.mean([np.array(t[2]) for t in TOKENS], axis=0)
POTION_SQ = (int(math.floor(POTION[0])), int(math.floor(POTION[1])))
ELEMENTS = [("Fire", "Ignis", 0, 1), ("Water", "Aqua", 0, -1), ("Air", "Aer", 1, 0), ("Earth", "Terra", -1, 0)]

def blob(x, y, r, seed, wobble=0.22, n=60):
    rnd = random.Random(seed)
    ph = [rnd.uniform(0, 6.28) for _ in range(4)]
    pts = []
    for i in range(n):
        a = 2 * math.pi * i / n
        rr = r * (1 + wobble * (0.5 * math.sin(3 * a + ph[0]) + 0.3 * math.sin(5 * a + ph[1]) + 0.2 * math.sin(9 * a + ph[2])))
        pts.append(P(x + rr * math.cos(a), y + rr * math.sin(a)))
    return "M" + " L".join(f"{px:.1f},{py:.1f}" for px, py in pts) + " Z"

def symbol(kind, cx, cy, s, stroke, fill="none", sw=4):
    """Alchemical element triangles."""
    up = kind in ("Fire", "Air")
    if up: pts = [(cx, cy - s), (cx - s * 0.9, cy + s * 0.6), (cx + s * 0.9, cy + s * 0.6)]
    else: pts = [(cx, cy + s), (cx - s * 0.9, cy - s * 0.6), (cx + s * 0.9, cy - s * 0.6)]
    d = f'<path d="M{pts[0][0]:.1f},{pts[0][1]:.1f} L{pts[1][0]:.1f},{pts[1][1]:.1f} L{pts[2][0]:.1f},{pts[2][1]:.1f} Z" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"/>'
    if kind in ("Air", "Earth"):
        yb = cy + (s * 0.05 if kind == "Air" else -s * 0.05)
        d += f'<line x1="{cx - s * 0.75:.1f}" y1="{yb:.1f}" x2="{cx + s * 0.75:.1f}" y2="{yb:.1f}" stroke="{stroke}" stroke-width="{sw}"/>'
    return d

def construction(col_circle, col_line, col_star, sw=2.0, circles=True, dash="none", star_size=26):
    """Compass circles (vesica pairs), the midpoints, the three medians, the potion."""
    out = []
    pts = [np.array(t[2]) for t in TOKENS]
    if circles:
        out.append(compass_marks(pts, col_circle, sw))
    mids = [(pts[(i + 1) % 3] + pts[(i + 2) % 3]) / 2 for i in range(3)]
    for p, m in zip(pts, mids):
        a, b = P(*p), P(*m)
        out.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="{col_line}" stroke-width="{sw}" stroke-dasharray="{dash}"/>')
        out.append(f'<circle cx="{b[0]:.1f}" cy="{b[1]:.1f}" r="{sw * 2.4}" fill="{col_line}"/>')
    sx, sy = P(*POTION)
    out.append(star(sx, sy, star_size, col_star, col_line))
    return "\n".join(out)

def compass_marks(pts, col, sw):
    """What a draughtsman scratches: for each pair of tokens, the two short arcs from each
    end where the equal circles cross, and a light line through the crossings."""
    out = []
    for i, j in [(0, 1), (1, 2), (0, 2)]:
        a, b = pts[i], pts[j]
        m = (a + b) / 2; d = b - a; L = np.linalg.norm(d); n = np.array([-d[1], d[0]]) / L
        R = 0.56 * L      # any radius over half the side marks the same middle; this keeps the marks close
        h = math.sqrt(R * R - (L / 2) ** 2)
        xs = [m + n * h, m - n * h]
        for X in xs:
            for c in (a, b):
                ang = math.atan2(X[1] - c[1], X[0] - c[0]); dlt = 1.6 / R
                p1 = c + R * np.array([math.cos(ang - dlt), math.sin(ang - dlt)]); p2 = c + R * np.array([math.cos(ang + dlt), math.sin(ang + dlt)])
                (x1, y1), (x2, y2) = P(*p1), P(*p2)
                out.append(f'<path d="M{x1:.1f},{y1:.1f} A{R*U:.1f},{R*U:.1f} 0 0,0 {x2:.1f},{y2:.1f}" fill="none" stroke="{col}" stroke-width="{sw*0.8:.1f}" opacity="0.85"/>')
        (x1, y1), (x2, y2) = P(*xs[0]), P(*xs[1])
        out.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{sw*0.5:.1f}" stroke-dasharray="3 6" opacity="0.6"/>')
    return "\n".join(out)

def star(cx, cy, r, fill, stroke):
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        pts.append(f"{cx + rr * math.cos(a):.1f},{cy + rr * math.sin(a):.1f}")
    return f'<polygon points="{" ".join(pts)}" fill="{fill}" stroke="{stroke}" stroke-width="2"/>'

def square_px(sx, sy):
    x0, y0 = P(sx, sy + 1)
    return x0, y0, U, U

def grid_lines(stroke, sw, every5=None, sw5=None, opacity=1.0):
    out = []
    for i in range(-10, 11):
        a, b = P(i, -10), P(i, 10)
        c, d = P(-10, i), P(10, i)
        s, w = (every5, sw5) if (every5 and i % 5 == 0) else (stroke, sw)
        out.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="{s}" stroke-width="{w}" opacity="{opacity}"/>')
        out.append(f'<line x1="{c[0]:.1f}" y1="{c[1]:.1f}" x2="{d[0]:.1f}" y2="{d[1]:.1f}" stroke="{s}" stroke-width="{w}" opacity="{opacity}"/>')
    return "\n".join(out)

def svg(body, defs="", bg="#fff"):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>{defs}</defs>
<rect width="{W}" height="{H}" fill="{bg}"/>
{body}
</svg>'''

def label(x, y, text, size, fill, family, anchor="middle", weight=400, extra=""):
    px, py = P(x, y)
    return f'<text x="{px:.1f}" y="{py:.1f}" font-family="{family}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-weight="{weight}" dominant-baseline="middle" {extra}>{text}</text>'

def token_labels(fill, family, size=20, halo=None):
    out = []
    for name, proc, (x, y) in TOKENS:
        px, py = P(x, y)
        h = f'stroke="{halo}" stroke-width="6" paint-order="stroke"' if halo else ""
        out.append(f'<text x="{px:.1f}" y="{py + 44:.1f}" font-family="{family}" font-size="{size}" fill="{fill}" text-anchor="middle" {h}>{name}, {proc}</text>')
    return "\n".join(out)

# =====================================================================================
# 1. PORTOLAN CHART
# =====================================================================================
def portolan():
    vellum = "#e9d9b2"; ink = "#3b2a1c"; red = "#a8321f"; green = "#3c6a3e"
    defs = f'''
    <filter id="stain" x="0" y="0" width="100%" height="100%">
      <feTurbulence type="fractalNoise" baseFrequency="0.012" numOctaves="4" seed="3" result="n"/>
      <feColorMatrix in="n" type="matrix" values="0 0 0 0 0.45  0 0 0 0 0.33  0 0 0 0 0.18  0 0 0 0.55 -0.12"/>
    </filter>
    <radialGradient id="edge" cx="50%" cy="50%" r="72%"><stop offset="60%" stop-color="#000" stop-opacity="0"/><stop offset="100%" stop-color="#4a2e14" stop-opacity="0.55"/></radialGradient>
    '''
    b = [f'<rect width="{W}" height="{H}" fill="{vellum}"/>', f'<rect width="{W}" height="{H}" filter="url(#stain)" opacity="0.6"/>']
    # rhumb lines from five roses
    roses = [(0, 0)] + [(dx * 12.2, dy * 12.2) for _, _, dx, dy in ELEMENTS]
    cols = [ink, red, green]
    for k, (rx, ry) in enumerate(roses):
        cx, cy = P(rx, ry)
        for i in range(32):
            a = i * math.pi / 16
            ex, ey = cx + 2600 * math.cos(a), cy + 2600 * math.sin(a)
            col = cols[0] if i % 4 == 0 else (cols[1] if i % 2 == 0 else cols[2])
            b.append(f'<line x1="{cx:.0f}" y1="{cy:.0f}" x2="{ex:.0f}" y2="{ey:.0f}" stroke="{col}" stroke-width="{0.9 if i % 4 else 1.3}" opacity="0.38"/>')
    b.append(f'<clipPath id="chart"><rect x="{P(-14.4,0)[0]}" y="{P(0,14.4)[1]}" width="{28.8*U}" height="{28.8*U}"/></clipPath>')
    b = [b[0], b[1], f'<g clip-path="url(#chart)">' + "\n".join(b[2:-1]) + "</g>", b[-1]]
    b.append(grid_lines("#6b5434", 0.8, every5="#6b5434", sw5=1.6, opacity=0.45))
    # islands of magic
    for i, (name, x, y, r, col, dark) in enumerate(AREAS):
        d = blob(x, y, r, i + 11)
        fill = "#3a2c22" if dark else col
        b.append(f'<path d="{d}" fill="{fill}" fill-opacity="{0.85 if dark else 0.55}" stroke="{ink}" stroke-width="2.2"/>')
        # coastal hatching: an echo of the shore
        b.append(f'<path d="{blob(x, y, r * 1.12, i + 11)}" fill="none" stroke="{ink}" stroke-width="1" stroke-dasharray="2 5" opacity="0.6"/>')
    for sx, sy, col in REVEALED:
        x0, y0, w, h = square_px(sx, sy)
        b.append(f'<rect x="{x0+5:.1f}" y="{y0+5:.1f}" width="{w-10:.1f}" height="{h-10:.1f}" fill="{col}" stroke="{red}" stroke-width="2"/>')
    for i, (name, x, y, r, col, dark) in enumerate(AREAS):
        fam = "UnifrakturMaguntia" if dark else "Pirata One"
        b.append(label(x, y, name, 34 if dark else 30, "#f3e6c4" if dark else (red if i % 3 == 0 else ink), fam,
                       extra=f'stroke="{"#3a2c22" if dark else vellum}" stroke-width="5" paint-order="stroke"'))
    # waves in the open sea
    rnd = random.Random(5)
    for _ in range(70):
        x, y = rnd.uniform(-9.6, 9.6), rnd.uniform(-9.6, 9.6)
        if any((x - a[1]) ** 2 + (y - a[2]) ** 2 < (a[3] + 0.8) ** 2 for a in AREAS): continue
        px, py = P(x, y)
        b.append(f'<path d="M{px-9:.0f},{py:.0f} q4.5,-6 9,0 t9,0" fill="none" stroke="{ink}" stroke-width="1.4" opacity="0.5"/>')
    # compass roses
    for k, (rx, ry) in enumerate(roses):
        cx, cy = P(rx, ry); R = 70 if k else 95
        for i in range(16):
            a = -math.pi / 2 + i * math.pi / 8; rr = R if i % 2 == 0 else R * 0.55
            a1, a2 = a - math.pi / 16 * 0.9, a + math.pi / 16 * 0.9
            tip = (cx + rr * math.cos(a), cy + rr * math.sin(a))
            l = (cx + rr * 0.22 * math.cos(a1), cy + rr * 0.22 * math.sin(a1)); r_ = (cx + rr * 0.22 * math.cos(a2), cy + rr * 0.22 * math.sin(a2))
            b.append(f'<path d="M{cx:.1f},{cy:.1f} L{l[0]:.1f},{l[1]:.1f} L{tip[0]:.1f},{tip[1]:.1f} Z" fill="{red if i % 4 == 0 else ink}"/>')
            b.append(f'<path d="M{cx:.1f},{cy:.1f} L{r_[0]:.1f},{r_[1]:.1f} L{tip[0]:.1f},{tip[1]:.1f} Z" fill="{vellum}" stroke="{ink}" stroke-width="1"/>')
        b.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{R*0.16:.1f}" fill="{vellum}" stroke="{ink}" stroke-width="2"/>')
    for name, latin, dx, dy in ELEMENTS:
        x, y = dx * 12.2, dy * 12.2
        cx, cy = P(x, y)
        off = 108
        tx, ty = cx + dx * 0, cy - dy * 0
        b.append(f'<text x="{cx + (130 if dx > 0 else -130 if dx < 0 else 0):.0f}" y="{cy + (0 if dx else (-100 if dy > 0 else 110)):.0f}" font-family="UnifrakturMaguntia" font-size="44" fill="{red}" text-anchor="middle" dominant-baseline="middle">{latin}</text>')
    # here be dragons, in the dark corners
    for (x, y) in [(-12.6, 12.6), (12.6, 12.6), (12.6, -12.6), (-12.6, -12.6)]:
        px, py = P(x, y)
        d = f"M{px-60:.0f},{py+10:.0f} c20,-40 40,40 60,0 s40,-40 60,0"
        b.append(f'<path d="{d}" fill="none" stroke="{ink}" stroke-width="7" stroke-linecap="round"/>')
        b.append(f'<path d="{d}" fill="none" stroke="{green}" stroke-width="3" stroke-linecap="round" stroke-dasharray="4 6"/>')
        b.append(f'<circle cx="{px+62:.0f}" cy="{py+8:.0f}" r="9" fill="{ink}"/><circle cx="{px+65:.0f}" cy="{py+5:.0f}" r="2.5" fill="{vellum}"/>')
        b.append(f'<text x="{px:.0f}" y="{py+48:.0f}" font-family="IM Fell English" font-style="italic" font-size="22" fill="{ink}" text-anchor="middle">hic sunt dracones</text>')
    # the voyage: tokens as wax seals, the course ruled in red
    b.append(construction(red, red, "#e8b23a", sw=2.6, dash="10 6"))
    for name, proc, (x, y) in TOKENS:
        px, py = P(x, y)
        b.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="24" fill="#9e2b1c" stroke="#5d140b" stroke-width="3"/><circle cx="{px:.1f}" cy="{py:.1f}" r="15" fill="none" stroke="#c9584a" stroke-width="2"/>')
    b.append(token_labels(ink, "IM Fell English", 22, halo=vellum))
    # border: a portolan scale band
    for inset, sw in [(30, 4), (52, 1.5)]:
        b.append(f'<rect x="{inset}" y="{inset}" width="{W-2*inset}" height="{H-2*inset}" fill="none" stroke="{ink}" stroke-width="{sw}"/>')
    for i in range(int((W - 104) / 26)):
        x = 52 + i * 26
        if i % 2: b += [f'<rect x="{x}" y="34" width="26" height="14" fill="{ink}"/>', f'<rect x="{x}" y="{H-48}" width="26" height="14" fill="{ink}"/>',
                        f'<rect x="34" y="{x}" width="14" height="26" fill="{ink}"/>', f'<rect x="{W-48}" y="{x}" width="14" height="26" fill="{ink}"/>']
    # title cartouche
    b.append(f'<rect x="{W/2-260}" y="{H-150}" width="520" height="78" rx="10" fill="{vellum}" stroke="{ink}" stroke-width="3"/>')
    b.append(f'<text x="{W/2}" y="{H-103}" font-family="UnifrakturMaguntia" font-size="46" fill="{red}" text-anchor="middle">Carta Elementorum</text>')
    b.append(f'<rect width="{W}" height="{H}" fill="url(#edge)"/>')
    return svg("\n".join(b), defs, vellum)

# =====================================================================================
# 2. BRASS ASTROLABE
# =====================================================================================
def astrolabe():
    gold = "#e2bd72"; dim = "#a07c3e"
    defs = f'''
    <radialGradient id="bronze" cx="45%" cy="40%" r="75%"><stop offset="0%" stop-color="#6e5228"/><stop offset="60%" stop-color="#43301a"/><stop offset="100%" stop-color="#1f150b"/></radialGradient>
    <radialGradient id="enamel" cx="35%" cy="30%" r="80%"><stop offset="0%" stop-color="#fff" stop-opacity="0.55"/><stop offset="45%" stop-color="#fff" stop-opacity="0"/></radialGradient>
    <radialGradient id="pin" cx="35%" cy="30%" r="70%"><stop offset="0%" stop-color="#fff6d8"/><stop offset="40%" stop-color="#d9b066"/><stop offset="100%" stop-color="#5a3e14"/></radialGradient>
    <filter id="brush"><feTurbulence type="fractalNoise" baseFrequency="0.9 0.012" numOctaves="2" seed="4"/><feColorMatrix type="matrix" values="0 0 0 0 1  0 0 0 0 0.9  0 0 0 0 0.6  0 0 0 0.08 0"/></filter>
    '''
    b = [f'<rect width="{W}" height="{H}" fill="url(#bronze)"/>', f'<rect width="{W}" height="{H}" filter="url(#brush)"/>']
    cx, cy = CX, CY
    R1, R2, R3 = 14.6 * U * 1.02, 13.4 * U, 10.0 * U * 1.414
    for r, sw in [(R1 + 26, 6), (R1, 3), (R2, 2)]:
        b.append(f'<circle cx="{cx}" cy="{cy}" r="{r:.1f}" fill="none" stroke="{gold}" stroke-width="{sw}"/>')
    # degree ticks
    for i in range(360):
        a = math.radians(i); L = 22 if i % 10 == 0 else (14 if i % 5 == 0 else 7)
        x1, y1 = cx + (R1 + 24) * math.cos(a), cy + (R1 + 24) * math.sin(a)
        x2, y2 = cx + (R1 + 24 - L) * math.cos(a), cy + (R1 + 24 - L) * math.sin(a)
        b.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{gold}" stroke-width="{1.6 if i % 10 == 0 else 1}"/>')
    # element quarters on the ring, named in engraved capitals
    for k, (name, latin, dx, dy) in enumerate(ELEMENTS):
        ang = math.atan2(-dy, dx)
        px, py = cx + (R1 - 56) * math.cos(ang), cy + (R1 - 56) * math.sin(ang)
        rot = math.degrees(ang) + 90
        if dy < 0: rot += 180
        b.append(f'<text x="{px:.1f}" y="{py:.1f}" font-family="Cinzel" font-weight="700" font-size="40" fill="{gold}" text-anchor="middle" dominant-baseline="middle" letter-spacing="8" transform="rotate({rot:.1f} {px:.1f} {py:.1f})">{latin.upper()}</text>')
        sx, sy = cx + (R1 - 128) * math.cos(ang), cy + (R1 - 128) * math.sin(ang)
        b.append(symbol(name, sx, sy, 26, gold, sw=4))
    # guilloche between square and ring
    for i in range(18):
        r = 10.6 * U + i * 13
        b.append(f'<circle cx="{cx}" cy="{cy}" r="{r:.1f}" fill="none" stroke="{dim}" stroke-width="0.8" opacity="0.6" stroke-dasharray="{3 + i % 4} 4"/>')
    # the engraved square
    x0, y0 = P(-10, 10)
    b.append(f'<rect x="{x0}" y="{y0}" width="{20*U}" height="{20*U}" fill="#2a1e10" fill-opacity="0.55" stroke="{gold}" stroke-width="4"/>')
    b.append(grid_lines(dim, 1.0, every5=gold, sw5=1.8, opacity=0.9))
    for sx, sy, col in REVEALED:
        x, y, w, h = square_px(sx, sy)
        b.append(f'<rect x="{x+4:.1f}" y="{y+4:.1f}" width="{w-8:.1f}" height="{h-8:.1f}" rx="5" fill="{col}" stroke="{gold}" stroke-width="2"/>')
        b.append(f'<rect x="{x+4:.1f}" y="{y+4:.1f}" width="{w-8:.1f}" height="{h-8:.1f}" rx="5" fill="url(#enamel)"/>')
    for i, (name, x, y, r, col, dark) in enumerate(AREAS):
        b.append(f'<path d="{blob(x, y, r, i + 11, 0.12)}" fill="none" stroke="{gold}" stroke-width="1.4" stroke-dasharray="2 4" opacity="0.9"/>')
        b.append(label(x, y, name.upper(), 22 if len(name) > 9 else 25, gold, "Cinzel", weight=700,
                       extra=f'letter-spacing="3" stroke="#2a1e10" stroke-width="6" paint-order="stroke"'))
    # the alidade: a rule laid across the dial, through the potion
    ang = math.radians(58)
    sx, sy = P(*POTION)
    L = R1 + 30
    ux, uy = math.cos(ang), math.sin(ang)
    px_, py_ = -uy, ux
    pts = [(sx - ux * L + px_ * 14, sy - uy * L + py_ * 14), (sx + ux * L + px_ * 14, sy + uy * L + py_ * 14),
           (sx + ux * L - px_ * 14, sy + uy * L - py_ * 14), (sx - ux * L - px_ * 14, sy - uy * L - py_ * 14)]
    b.append(f'<polygon points="{" ".join(f"{a:.1f},{c:.1f}" for a, c in pts)}" fill="#c9a050" fill-opacity="0.22" stroke="{gold}" stroke-width="2"/>')
    b.append(construction("#d9e3e8", "#eef3f5", "#f6d77a", sw=2.4))
    for name, proc, (x, y) in TOKENS:
        px, py = P(x, y)
        b.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="22" fill="url(#pin)" stroke="#3a260c" stroke-width="2"/>')
    b.append(token_labels(gold, "Cinzel", 19, halo="#2a1e10"))
    b.append(f'<circle cx="{cx}" cy="{cy}" r="10" fill="url(#pin)"/>')
    b.append(f'<text x="{W/2}" y="74" font-family="Cinzel" font-weight="700" font-size="40" fill="{gold}" text-anchor="middle" letter-spacing="10">QVADRATVRA ELEMENTORVM</text>')
    return svg("\n".join(b), defs, "#2a1e10")

# =====================================================================================
# 3. ILLUMINATED GRIMOIRE PAGE
# =====================================================================================
def grimoire():
    parch = "#efe2c2"; brown = "#4a3020"; red = "#b23a26"; blue = "#2c4f9e"; goldc = "#c9982c"
    defs = f'''
    <filter id="vellum"><feTurbulence type="fractalNoise" baseFrequency="0.02" numOctaves="5" seed="8"/><feColorMatrix type="matrix" values="0 0 0 0 0.5  0 0 0 0 0.37  0 0 0 0 0.2  0 0 0 0.35 -0.05"/></filter>
    <linearGradient id="gold" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stop-color="#f6dc84"/><stop offset="50%" stop-color="#c9982c"/><stop offset="100%" stop-color="#8a6416"/></linearGradient>
    <filter id="wash"><feTurbulence type="fractalNoise" baseFrequency="0.08" numOctaves="2" seed="2" result="t"/><feDisplacementMap in="SourceGraphic" in2="t" scale="6"/></filter>
    '''
    b = [f'<rect width="{W}" height="{H}" fill="{parch}"/>', f'<rect width="{W}" height="{H}" filter="url(#vellum)"/>']
    # ruled frame lines in red, double
    for inset, sw in [(70, 3), (82, 1.4)]:
        b.append(f'<rect x="{inset}" y="{inset}" width="{W-2*inset}" height="{H-2*inset}" fill="none" stroke="{red}" stroke-width="{sw}"/>')
    # vine scrolls in the margins
    rnd = random.Random(9)
    for side in range(4):
        for k in range(7):
            t = 0.12 + k * 0.125
            if side == 0: x, y, nx, ny = 76, 120 + t * (H - 240), 1, 0
            elif side == 1: x, y, nx, ny = W - 76, 120 + t * (H - 240), -1, 0
            elif side == 2: x, y, nx, ny = 120 + t * (W - 240), 76, 0, 1
            else: x, y, nx, ny = 120 + t * (W - 240), H - 76, 0, -1
            c = blue if k % 2 else red
            b.append(f'<path d="M{x:.0f},{y:.0f} c{nx*30 + ny*20:.0f},{ny*30 + nx*20:.0f} {nx*10 - ny*30:.0f},{ny*10 - nx*30:.0f} {nx*36:.0f},{ny*36:.0f}" fill="none" stroke="{c}" stroke-width="3"/>')
            b.append(f'<ellipse cx="{x + nx*36:.0f}" cy="{y + ny*36:.0f}" rx="9" ry="5" fill="#5f8a3c" transform="rotate({rnd.uniform(0,180):.0f} {x + nx*36:.0f} {y + ny*36:.0f})"/>')
    # the grid, ruled in red ink with blue every fifth line
    x0, y0 = P(-10, 10)
    b.append(f'<rect x="{x0}" y="{y0}" width="{20*U}" height="{20*U}" fill="#f6ecd2" stroke="{brown}" stroke-width="3"/>')
    for i, (name, x, y, r, col, dark) in enumerate(AREAS):
        b.append(f'<path d="{blob(x, y, r, i + 11)}" fill="{"#3b2a22" if dark else col}" fill-opacity="{0.8 if dark else 0.45}" filter="url(#wash)"/>')
    b.append(grid_lines(red, 0.9, every5=blue, sw5=1.6, opacity=0.75))
    for sx, sy, col in REVEALED:
        x, y, w, h = square_px(sx, sy)
        b.append(f'<rect x="{x+3:.1f}" y="{y+3:.1f}" width="{w-6:.1f}" height="{h-6:.1f}" fill="{col}" filter="url(#wash)"/>')
        b.append(f'<rect x="{x+3:.1f}" y="{y+3:.1f}" width="{w-6:.1f}" height="{h-6:.1f}" fill="none" stroke="url(#gold)" stroke-width="2.5"/>')
    for i, (name, x, y, r, col, dark) in enumerate(AREAS):
        b.append(label(x, y, name, 30, "#f2e3c2" if dark else (red if i % 2 else brown), "UnifrakturMaguntia",
                       extra=f'stroke="{"#3b2a22" if dark else "#f6ecd2"}" stroke-width="5" paint-order="stroke"'))
    # illuminated roundels for the four elements
    for name, latin, dx, dy in ELEMENTS:
        x, y = dx * 12.3, dy * 12.3
        px, py = P(x, y)
        b.append(f'<circle cx="{px:.0f}" cy="{py:.0f}" r="74" fill="url(#gold)" stroke="{brown}" stroke-width="3"/>')
        b.append(f'<circle cx="{px:.0f}" cy="{py:.0f}" r="60" fill="{blue if name in ("Water", "Air") else red}" stroke="{brown}" stroke-width="2"/>')
        for k in range(12):
            a = k * math.pi / 6
            b.append(f'<circle cx="{px + 67*math.cos(a):.0f}" cy="{py + 67*math.sin(a):.0f}" r="3.5" fill="#fff6d6"/>')
        b.append(symbol(name, px, py + 2, 30, "#fff6d6", sw=5))
        tx = px + (0 if dx == 0 else dx * 0)
        b.append(f'<text x="{px:.0f}" y="{py + (102 if dy <= 0 else -96):.0f}" font-family="UnifrakturMaguntia" font-size="40" fill="{red}" text-anchor="middle">{latin}</text>')
    # marginal notes in a brown hand
    notes = [(-13.2, 6.5, "Mandragora: terra"), (-13.2, 5.8, "fortissima, aqua fortis."), (13.1, -3.0, "Filix in fermento"),
             (13.1, -3.7, "volat ad aerem."), (-13.2, -5.4, "nota: duo et tria"), (-13.2, -6.1, "in medio concurrunt")]
    for x, y, t in notes:
        b.append(label(x, y, t, 23, brown, "IM Fell English", extra='font-style="italic"'))
    b.append(construction(brown, brown, "url(#gold)", sw=2.2))
    for name, proc, (x, y) in TOKENS:
        px, py = P(x, y)
        b.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="20" fill="#f6ecd2" stroke="{red}" stroke-width="3"/><text x="{px:.1f}" y="{py+8:.1f}" font-family="UnifrakturMaguntia" font-size="24" fill="{red}" text-anchor="middle">{name[0]}</text>')
    b.append(token_labels(brown, "IM Fell English", 22, halo="#f6ecd2"))
    # title with an illuminated initial
    b.append(f'<rect x="{W/2-560}" y="100" width="70" height="70" fill="url(#gold)" stroke="{brown}" stroke-width="2"/>')
    b.append(f'<text x="{W/2-525}" y="158" font-family="UnifrakturMaguntia" font-size="62" fill="{blue}" text-anchor="middle">T</text>')
    b.append(f'<text x="{W/2-482}" y="150" font-family="UnifrakturMaguntia" font-size="46" fill="{brown}">abula Quattuor</text>')
    b.append(f'<text x="{W/2+170}" y="150" font-family="UnifrakturMaguntia" font-size="46" fill="{brown}">Elementorum</text>')
    return svg("\n".join(b), defs, parch)

# =====================================================================================
# 4. LINOCUT (the game's own look: bistre on cream, colour only where magic is known)
# =====================================================================================
def linocut():
    cream = "#f1ead9"; ink = "#36271d"; navy = "#1e2448"
    defs = f'''
    <filter id="rough"><feTurbulence type="fractalNoise" baseFrequency="0.05" numOctaves="2" seed="6" result="t"/><feDisplacementMap in="SourceGraphic" in2="t" scale="3.5"/></filter>
    <filter id="paper"><feTurbulence type="fractalNoise" baseFrequency="0.6" numOctaves="2" seed="1"/><feColorMatrix type="matrix" values="0 0 0 0 0.3  0 0 0 0 0.2  0 0 0 0 0.1  0 0 0 0.10 0"/></filter>
    '''
    b = [f'<rect width="{W}" height="{H}" fill="{cream}"/>']
    g = []
    # carved hatching inside each square: denser toward the rim (the unknown, the powerful)
    for sx in range(-10, 10):
        for sy in range(-10, 10):
            d = max(abs(sx + 0.5), abs(sy + 0.5))
            x, y, w, h = square_px(sx, sy)
            dark = abs(sx + 0.5) > 6 and abs(sy + 0.5) > 6
            if dark:
                g.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{ink}"/>')
                continue
            n = int(d // 2.2)
            if n == 0: continue
            horiz = int(d) % 2 == 0
            for k in range(n):
                t = (k + 0.5) / n
                if horiz: g.append(f'<line x1="{x+3:.1f}" y1="{y + t*h:.1f}" x2="{x+w-3:.1f}" y2="{y + t*h:.1f}" stroke="{ink}" stroke-width="{0.8 + d*0.22:.1f}" stroke-linecap="round"/>')
                else: g.append(f'<line x1="{x + t*w:.1f}" y1="{y+3:.1f}" x2="{x + t*w:.1f}" y2="{y+h-3:.1f}" stroke="{ink}" stroke-width="{0.8 + d*0.22:.1f}" stroke-linecap="round"/>')
    # carved rings: mild and strong
    for r in (4.0, 7.0):
        x0r, y0r = P(-r, r)
        g.append(f'<rect x="{x0r:.1f}" y="{y0r:.1f}" width="{2*r*U:.1f}" height="{2*r*U:.1f}" fill="none" stroke="{ink}" stroke-width="5" stroke-dasharray="14 6"/>')
    g.append(grid_lines(ink, 1.6, opacity=1))
    # revealed squares: the only colour on the board, hand-tinted
    for sx, sy, col in REVEALED:
        x, y, w, h = square_px(sx, sy)
        g.append(f'<rect x="{x+2:.1f}" y="{y+2:.1f}" width="{w-4:.1f}" height="{h-4:.1f}" fill="{col}" stroke="{ink}" stroke-width="2"/>')
    b.append(f'<g filter="url(#rough)">' + "\n".join(g) + "</g>")
    # names on small carved plates, kept sharp
    for i, (name, x, y, r, col, dark) in enumerate(AREAS):
        px, py = P(x, y)
        wpl = len(name) * 15 + 26
        if dark:
            b.append(label(x, y, name.upper(), 26, cream, "IM Fell English", extra='letter-spacing="3"'))
        else:
            b.append(f'<rect x="{px - wpl/2:.0f}" y="{py - 17:.0f}" width="{wpl:.0f}" height="34" rx="4" fill="{cream}" stroke="{ink}" stroke-width="2.5"/>')
            b.append(label(x, y, name.upper(), 22, ink, "IM Fell English", extra='letter-spacing="3"'))
    # heavy carved border with element tabs
    x0, y0 = P(-14.3, 14.3)
    b.append(f'<rect x="{x0:.0f}" y="{y0:.0f}" width="{28.6*U:.0f}" height="{28.6*U:.0f}" fill="none" stroke="{ink}" stroke-width="16" filter="url(#rough)"/>')
    gx0, gy0 = P(-10, 10)
    b.append(f'<rect x="{gx0:.0f}" y="{gy0:.0f}" width="{20*U:.0f}" height="{20*U:.0f}" fill="none" stroke="{ink}" stroke-width="8" filter="url(#rough)"/>')
    # frame band: carved radiating lines toward the elements
    for i in range(160):
        a = i * 2 * math.pi / 160
        cx, cy = P(0, 0)
        r1, r2 = 10.6 * U, 13.9 * U
        x1, y1 = cx + r1 * 1.45 * math.cos(a), cy + r1 * 1.45 * math.sin(a)
        b.append(f'<line x1="{cx + r1*math.cos(a)/max(abs(math.cos(a)),abs(math.sin(a))):.1f}" y1="{cy + r1*math.sin(a)/max(abs(math.cos(a)),abs(math.sin(a))):.1f}" x2="{cx + r2*math.cos(a)/max(abs(math.cos(a)),abs(math.sin(a))):.1f}" y2="{cy + r2*math.sin(a)/max(abs(math.cos(a)),abs(math.sin(a))):.1f}" stroke="{ink}" stroke-width="{2.5 if i % 2 else 1.2}" opacity="0.8" filter="url(#rough)"/>')
    for name, latin, dx, dy in ELEMENTS:
        px, py = P(dx * 12.2, dy * 12.2)
        b.append(f'<rect x="{px-92:.0f}" y="{py-62:.0f}" width="184" height="124" rx="8" fill="{ink}" filter="url(#rough)"/>')
        b.append(symbol(name, px, py - 12, 30, cream, sw=6))
        b.append(f'<text x="{px:.0f}" y="{py + 42:.0f}" font-family="IM Fell English" font-size="30" fill="{cream}" text-anchor="middle" letter-spacing="6">{name.upper()}</text>')
    b.append(construction(navy, navy, "#e3b23c", sw=3.0, circles=True))
    for name, proc, (x, y) in TOKENS:
        px, py = P(x, y)
        b.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="23" fill="{ink}" filter="url(#rough)"/><circle cx="{px:.1f}" cy="{py:.1f}" r="13" fill="none" stroke="{cream}" stroke-width="3"/>')
    b.append(token_labels(ink, "IM Fell English", 22, halo=cream))
    b.append(f'<text x="{W/2}" y="64" font-family="IM Fell English" font-size="44" fill="{ink}" text-anchor="middle" letter-spacing="12">THE ALCHEMY TABLE</text>')
    b.append(f'<rect width="{W}" height="{H}" filter="url(#paper)"/>')
    return svg("\n".join(b), defs, cream)

# =====================================================================================
# 5. CARVED WOODEN BOARD, chalk and thread
# =====================================================================================
def wood():
    defs = '''
    <filter id="grain" x="0" y="0" width="100%" height="100%">
      <feTurbulence type="fractalNoise" baseFrequency="0.0035 0.09" numOctaves="4" seed="12" result="n"/>
      <feColorMatrix in="n" type="matrix" values="0 0 0 0 0.42  0 0 0 0 0.27  0 0 0 0 0.14  0 0 0 1.4 -0.35"/>
    </filter>
    <filter id="burn"><feGaussianBlur stdDeviation="1.4"/></filter>
    <filter id="chalk"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="1" seed="5" result="t"/><feDisplacementMap in="SourceGraphic" in2="t" scale="2.5"/></filter>
    <radialGradient id="nail" cx="35%" cy="30%" r="70%"><stop offset="0%" stop-color="#fff3c8"/><stop offset="45%" stop-color="#c49a4a"/><stop offset="100%" stop-color="#4a3210"/></radialGradient>
    <radialGradient id="wax" cx="35%" cy="30%" r="70%"><stop offset="0%" stop-color="#fff" stop-opacity="0.6"/><stop offset="35%" stop-color="#fff" stop-opacity="0"/></radialGradient>
    <radialGradient id="bone" cx="35%" cy="30%" r="75%"><stop offset="0%" stop-color="#fbf3dc"/><stop offset="70%" stop-color="#d9c79c"/><stop offset="100%" stop-color="#8a7448"/></radialGradient>
    <radialGradient id="shade" cx="50%" cy="50%" r="72%"><stop offset="55%" stop-color="#000" stop-opacity="0"/><stop offset="100%" stop-color="#1a0e05" stop-opacity="0.7"/></radialGradient>
    '''
    b = [f'<rect width="{W}" height="{H}" fill="#8a5f36"/>', f'<rect width="{W}" height="{H}" filter="url(#grain)"/>']
    # planks
    for k in range(1, 6):
        y = k * H / 6
        b.append(f'<line x1="0" y1="{y:.0f}" x2="{W}" y2="{y:.0f}" stroke="#2b190b" stroke-width="3" opacity="0.7"/>')
    # burned grid
    burned = []
    for i in range(-10, 11):
        a, c = P(i, -10), P(i, 10)
        d, e = P(-10, i), P(10, i)
        w = 3.2 if i % 5 == 0 else 1.8
        burned.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{c[0]:.1f}" y2="{c[1]:.1f}" stroke="#1d0f05" stroke-width="{w}"/>')
        burned.append(f'<line x1="{d[0]:.1f}" y1="{d[1]:.1f}" x2="{e[0]:.1f}" y2="{e[1]:.1f}" stroke="#1d0f05" stroke-width="{w}"/>')
    x0, y0 = P(-10, 10)
    b.append(f'<rect x="{x0:.0f}" y="{y0:.0f}" width="{20*U:.0f}" height="{20*U:.0f}" fill="#1d0f05" fill-opacity="0.12" stroke="#1d0f05" stroke-width="7" filter="url(#burn)"/>')
    b.append('<g filter="url(#burn)" opacity="0.85">' + "\n".join(burned) + "</g>")
    # chalk: areas as rough circles and scrawled names
    rnd = random.Random(21)
    chalk = []
    for i, (name, x, y, r, col, dark) in enumerate(AREAS):
        for k in range(2):
            chalk.append(f'<path d="{blob(x + rnd.uniform(-0.08, 0.08), y + rnd.uniform(-0.08, 0.08), r * (1 + k * 0.04), i + 31 + k, 0.1)}" fill="none" stroke="#f3efe4" stroke-width="{2.2 - k:.1f}" opacity="{0.75 - k*0.25:.2f}"/>')
    b.append('<g filter="url(#chalk)">' + "\n".join(chalk) + "</g>")
    # wax drops on discovered squares
    for sx, sy, col in REVEALED:
        cx, cy = P(sx + 0.5, sy + 0.5)
        r = rnd.uniform(15, 19)
        b.append(f'<path d="M{cx:.1f},{cy - r:.1f} a{r:.1f},{r:.1f} 0 1,1 -0.1,0 Z" fill="{col}" stroke="#2b190b" stroke-width="1.2"/>')
        b.append(f'<circle cx="{cx + r*0.55:.1f}" cy="{cy + r*0.75:.1f}" r="{r*0.32:.1f}" fill="{col}"/>')
        b.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="url(#wax)"/>')
    for i, (name, x, y, r, col, dark) in enumerate(AREAS):
        px, py = P(x, y)
        b.append(f'<text x="{px:.1f}" y="{py:.1f}" font-family="IM Fell English" font-style="italic" font-size="29" fill="#f6f2e8" text-anchor="middle" dominant-baseline="middle" filter="url(#chalk)" opacity="0.92" transform="rotate({rnd.uniform(-6, 6):.1f} {px:.1f} {py:.1f})">{name}</text>')
    # brass nails round the rim, branded symbols for the elements
    for i in range(-10, 11, 2):
        for (x, y) in [(i, 10.55), (i, -10.55), (10.55, i), (-10.55, i)]:
            px, py = P(x, y)
            b.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="7" fill="url(#nail)"/>')
    for name, latin, dx, dy in ELEMENTS:
        px, py = P(dx * 12.0, dy * 12.0)
        b.append(f'<g filter="url(#burn)">{symbol(name, px, py - 14, 40, "#1d0f05", sw=9)}</g>')
        b.append(f'<text x="{px:.0f}" y="{py + 52:.0f}" font-family="UnifrakturMaguntia" font-size="40" fill="#1d0f05" text-anchor="middle" filter="url(#burn)">{latin}</text>')
    # compass circles in chalk, medians in red thread pinned to the tokens
    pts = [np.array(t[2]) for t in TOKENS]
    b.append('<g filter="url(#chalk)">' + compass_marks(pts, "#f3efe4", 2.2) + "</g>")
    mids = [(pts[(i + 1) % 3] + pts[(i + 2) % 3]) / 2 for i in range(3)]
    for p, m in zip(pts, mids):
        a, c = P(*p), P(*m)
        b.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{c[0]:.1f}" y2="{c[1]:.1f}" stroke="#2b0a06" stroke-width="5" opacity="0.4" transform="translate(3,4)"/>')
        b.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{c[0]:.1f}" y2="{c[1]:.1f}" stroke="#b3261b" stroke-width="3"/>')
        b.append(f'<circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="8" fill="url(#nail)"/>')
    sx, sy = P(*POTION)
    b.append(f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="13" fill="url(#nail)" stroke="#1d0f05" stroke-width="2"/>')
    x, y, w, h = square_px(*POTION_SQ)
    b.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="none" stroke="#f3efe4" stroke-width="3" filter="url(#chalk)"/>')
    for name, proc, (x, y) in TOKENS:
        px, py = P(x, y)
        b.append(f'<circle cx="{px+4:.1f}" cy="{py+6:.1f}" r="28" fill="#000" opacity="0.35"/>')
        b.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="27" fill="url(#bone)" stroke="#5a4626" stroke-width="2"/>')
        b.append(f'<text x="{px:.1f}" y="{py + 9:.1f}" font-family="UnifrakturMaguntia" font-size="28" fill="#3a2410" text-anchor="middle">{name[0]}</text>')
    b.append(token_labels("#f6f2e8", "IM Fell English", 22, halo="#3a230f"))
    # knife scratches
    for _ in range(26):
        x, y = rnd.uniform(60, W - 60), rnd.uniform(60, H - 60)
        a = rnd.uniform(0, math.pi); L = rnd.uniform(20, 70)
        b.append(f'<line x1="{x:.0f}" y1="{y:.0f}" x2="{x + L*math.cos(a):.0f}" y2="{y + L*math.sin(a):.0f}" stroke="#e8c79a" stroke-width="1.2" opacity="0.35"/>')
    b.append(f'<rect width="{W}" height="{H}" fill="url(#shade)"/>')
    return svg("\n".join(b), defs, "#8a5f36")

DESIGNS = [("1_portolan", "The Sea Chart", portolan), ("2_astrolabe", "The Brass Instrument", astrolabe),
           ("3_grimoire", "The Grimoire Page", grimoire), ("4_linocut", "The Carved Print", linocut), ("5_wood", "The Burned Board", wood)]

if __name__ == "__main__":
    import sys
    out = sys.argv[1]
    for key, title, fn in DESIGNS:
        open(f"{out}/{key}.svg", "w").write(fn())
        print("wrote", key)
