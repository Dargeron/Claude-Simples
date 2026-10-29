"""The Alchemy Table as decided on 26 October 2026: Albert's brass instrument at 25 x 25 squares,
24 regions of magic of 5 x 5 around an empty centre (Prima Materia), lettered A-Y and numbered 1-25.
Every potion is one square; incense shows which squares hold something.

Map units: one square per unit of element; x = Air (+) / Earth (-), y = Fire (+) / Water (-).
Column A is at the Earth edge, row 1 at the Water edge; the middle square is M13.

Usage: python3 table25.py OUT.svg [named|brew], then node shoot_concepts.js DIR name
("named" is the bare table; "brew" adds an example brew with the halving compass and threads).
"""
import math
import numpy as np

W = H = 1800
U = 38.5
CX, CY = W / 2, H / 2 + 30
def P(x, y): return (CX + x * U, CY - y * U)

# region grid: column -2..2 (Earth to Air), row 2..-2 (Fire to Water)
REGIONS = {
    # the great branches: three along each element's side, two-element branches in the corners
    (-2, 2): ("Forgecraft", "bringing the lifeless to life"), (-1, 2): ("Spiritmancy", "souls and spirits"), (0, 2): ("Destruction", "fire and force"),
    (1, 2): ("Heartcraft", "feelings"), (2, 2): ("Stormcalling", "lightning and weather"),
    (-2, 1): ("Transmutation", "changing matter"), (2, 1): ("Kinetics", "motion and space"),
    (-2, 0): ("Warding", "barriers and seals"), (2, 0): ("Wordcraft", "words as power"),
    (-2, -1): ("Fleshcraft", "the body as clay"), (2, -1): ("Mentalism", "thought and will"),
    (-2, -2): ("Wildcraft", "plants and beasts"), (-1, -2): ("Vitamancy", "healing and disease"), (0, -2): ("Arcanism", "magic upon magic"),
    (1, -2): ("Fatecraft", "time, luck, prophecy"), (2, -2): ("Dreamweaving", "sleep, disguise, madness"),
    # the minor branches: each element's everyday magic, and smaller versions of the corners
    (-1, 1): ("Spark", "joining, melting, waking"), (0, 1): ("Fire", "flame, feeling, spirit"), (1, 1): ("Light", "seeing and hiding"),
    (-1, 0): ("Earth", "matter, protection, body"), (0, 0): ("Prima Materia", "too little magic to take form"), (1, 0): ("Air", "motion, words, mind"),
    (-1, -1): ("Garden", "plants and animals"), (0, -1): ("Water", "life, luck, magic"), (1, -1): ("Mist", "sleep, charm, visions"),
}
COLS = "ABCDEFGHIJKLMNOPQRSTUVWXY"
def square_of(x, y): return int(math.floor(x + 12.5)), int(math.floor(y + 12.5))   # col index, row index (0-based)
def name_of(x, y):
    c, r = square_of(x, y); return f"{COLS[c]}·{r + 1}"
def sq_rect(c, r):
    x0, y0 = P(c - 12.5, r + 1 - 12.5)
    return x0, y0, U, U

# the example brew: three made Ingredients (see plants.py), landing on N16 in the Fire branch
TOKENS = [("Wolfsbane", "calcined", (-7.2, 6.9)), ("Vervain", "decocted", (0.0, 1.8)), ("Fern", "fermented", (9.3, 1.4))]
# (col, row) 0-based, single squares, kept clear of the lettering and of the example brew
DISCOVERED = [(10, 19), (19, 19), (19, 10), (5, 14), (7, 9), (14, 5), (19, 6), (9, 15), (21, 19), (4, 9)]
SMOKE = (14, 15)   # centre of a 3 x 3 suffumigation, (col, row): it showed something at N16, the brew's target
SMOKE_HITS = [(13, 15)]

def build(brew=True):
    gold = "#e2bd72"; dim = "#a07c3e"; deep = "#24190d"
    defs = '''
    <radialGradient id="bronze" cx="45%" cy="40%" r="75%"><stop offset="0%" stop-color="#6e5228"/><stop offset="60%" stop-color="#43301a"/><stop offset="100%" stop-color="#1f150b"/></radialGradient>
    <radialGradient id="enamel" cx="35%" cy="30%" r="80%"><stop offset="0%" stop-color="#fff" stop-opacity="0.55"/><stop offset="45%" stop-color="#fff" stop-opacity="0"/></radialGradient>
    <radialGradient id="pin" cx="35%" cy="30%" r="70%"><stop offset="0%" stop-color="#fff6d8"/><stop offset="40%" stop-color="#d9b066"/><stop offset="100%" stop-color="#5a3e14"/></radialGradient>
    <radialGradient id="smoke" cx="50%" cy="50%" r="50%"><stop offset="0%" stop-color="#d9d2c2" stop-opacity="0.55"/><stop offset="100%" stop-color="#d9d2c2" stop-opacity="0"/></radialGradient>
    <filter id="brush"><feTurbulence type="fractalNoise" baseFrequency="0.9 0.012" numOctaves="2" seed="4"/><feColorMatrix type="matrix" values="0 0 0 0 1  0 0 0 0 0.9  0 0 0 0 0.6  0 0 0 0.08 0"/></filter>
    <filter id="haze"><feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="3" seed="9" result="t"/><feDisplacementMap in="SourceGraphic" in2="t" scale="40"/><feGaussianBlur stdDeviation="3"/></filter>
    '''
    b = [f'<rect width="{W}" height="{H}" fill="url(#bronze)"/>', f'<rect width="{W}" height="{H}" filter="url(#brush)"/>']
    cx, cy = CX, CY
    R_out = 20.4 * U
    # the rings: room for doubled Ingredients, beyond the grid
    for r, sw in [(R_out + 24, 6), (R_out, 3)]:
        b.append(f'<circle cx="{cx}" cy="{cy}" r="{r:.1f}" fill="none" stroke="{gold}" stroke-width="{sw}"/>')
    for i in range(360):
        a = math.radians(i); L = 20 if i % 10 == 0 else (12 if i % 5 == 0 else 6)
        r1 = R_out + 22
        b.append(f'<line x1="{cx + r1*math.cos(a):.1f}" y1="{cy + r1*math.sin(a):.1f}" x2="{cx + (r1-L)*math.cos(a):.1f}" y2="{cy + (r1-L)*math.sin(a):.1f}" stroke="{gold}" stroke-width="{1.5 if i % 10 == 0 else 0.9}"/>')
    for k in range(16):
        r = 13.6 * U + k * 26
        b.append(f'<circle cx="{cx}" cy="{cy}" r="{r:.1f}" fill="none" stroke="{dim}" stroke-width="{1.4 if k % 4 == 0 else 0.6}" opacity="0.6" stroke-dasharray="{"none" if k % 4 == 0 else "3 5"}"/>')
    b.append(f'<path id="ringpath" d="M{cx - 18.4*U:.1f},{cy:.1f} a{18.4*U:.1f},{18.4*U:.1f} 0 0,0 {36.8*U:.1f},0" fill="none"/>')
    b.append(f'<text font-family="Cinzel" font-size="17" fill="{gold}" letter-spacing="4" opacity="0.9" text-anchor="middle"><textPath href="#ringpath" startOffset="24%">THE OUTER RINGS · WHERE DOUBLED INGREDIENTS REST</textPath></text>')
    # elements at the cardinal points
    for name, latin, dx, dy in [("Fire", "IGNIS", 0, 1), ("Water", "AQUA", 0, -1), ("Air", "AER", 1, 0), ("Earth", "TERRA", -1, 0)]:
        ang = math.atan2(-dy, dx)
        px, py = cx + (R_out - 50) * math.cos(ang), cy + (R_out - 50) * math.sin(ang)
        rot = math.degrees(ang) + 90 + (180 if dy < 0 else 0)
        b.append(f'<text x="{px:.1f}" y="{py:.1f}" font-family="Cinzel" font-weight="700" font-size="40" fill="{gold}" text-anchor="middle" dominant-baseline="middle" letter-spacing="8" transform="rotate({rot:.1f} {px:.1f} {py:.1f})">{latin}</text>')
        # its alchemical sign, upright, a little further in: fire and air point up, water and earth down, air and earth barred
        sx_, sy_ = cx + (R_out - 118) * math.cos(ang), cy + (R_out - 118) * math.sin(ang)
        up = name in ("Fire", "Air"); hgt = 34; half = hgt / math.sqrt(3)
        tip, base = (sy_ - hgt / 2, sy_ + hgt / 2) if up else (sy_ + hgt / 2, sy_ - hgt / 2)
        b.append(f'<path d="M{sx_:.1f},{tip:.1f} L{sx_ + half:.1f},{base:.1f} L{sx_ - half:.1f},{base:.1f} Z" fill="none" stroke="{gold}" stroke-width="3" stroke-linejoin="round"/>')
        if name in ("Air", "Earth"):
            bar = sy_ + (hgt * 0.1 if up else -hgt * 0.1)
            b.append(f'<line x1="{sx_ - half * 1.15:.1f}" y1="{bar:.1f}" x2="{sx_ + half * 1.15:.1f}" y2="{bar:.1f}" stroke="{gold}" stroke-width="3"/>')
    # the engraved square, regions tinted: outer ring deeper than the inner
    x0, y0 = P(-12.5, 12.5)
    b.append(f'<rect x="{x0}" y="{y0}" width="{25*U}" height="{25*U}" fill="{deep}" stroke="{gold}" stroke-width="4"/>')
    for (i, j), (nm, sub) in REGIONS.items():
        rx, ry = P(i * 5 - 2.5, j * 5 + 2.5)
        ring = max(abs(i), abs(j))
        fill = {0: "#2b2216", 1: "#5a4527", 2: "#3a2b17"}[ring]
        b.append(f'<rect x="{rx:.1f}" y="{ry:.1f}" width="{5*U:.1f}" height="{5*U:.1f}" fill="{fill}"/>')
    # the empty centre: engraved cross-hatching
    cx0, cy0 = P(-2.5, 2.5)
    for k in range(-10, 11):
        b.append(f'<line x1="{cx0 + k*U*0.6:.1f}" y1="{cy0:.1f}" x2="{cx0 + k*U*0.6 + 5*U:.1f}" y2="{cy0 + 5*U:.1f}" stroke="{dim}" stroke-width="0.8" opacity="0.5" clip-path="url(#centreclip)"/>')
    b.append(f'<clipPath id="centreclip"><rect x="{cx0:.1f}" y="{cy0:.1f}" width="{5*U:.1f}" height="{5*U:.1f}"/></clipPath>')
    # suffumigation smoke over a 3 x 3 patch, its hits marked
    sc, sr = SMOKE
    sx0, sy0, _, _ = sq_rect(sc - 1, sr + 1)
    b.append(f'<rect x="{sx0 - 30:.1f}" y="{sy0 - 30:.1f}" width="{3*U + 60:.1f}" height="{3*U + 60:.1f}" fill="url(#smoke)" filter="url(#haze)"/>')
    b.append(f'<rect x="{sx0:.1f}" y="{sy0:.1f}" width="{3*U:.1f}" height="{3*U:.1f}" fill="none" stroke="#e8e2d2" stroke-width="2" stroke-dasharray="6 4" opacity="0.9"/>')
    # grid lines, region borders heavier
    for k in range(26):
        s = -12.5 + k
        a1, a2 = P(s, -12.5), P(s, 12.5); c1, c2 = P(-12.5, s), P(12.5, s)
        heavy = k % 5 == 0
        col, sw = (gold, 2.6) if heavy else (dim, 0.7)
        b.append(f'<line x1="{a1[0]:.1f}" y1="{a1[1]:.1f}" x2="{a2[0]:.1f}" y2="{a2[1]:.1f}" stroke="{col}" stroke-width="{sw}"/>')
        b.append(f'<line x1="{c1[0]:.1f}" y1="{c1[1]:.1f}" x2="{c2[0]:.1f}" y2="{c2[1]:.1f}" stroke="{col}" stroke-width="{sw}"/>')
    # discovered potions: single enamel squares
    pal = ["#9fb3e8", "#bfe0a4", "#e7b2c4", "#d6cc8e", "#f0a070", "#c9d6e0", "#f1dc8c", "#a6d38a", "#f5bf8f"]
    for k, (c, r) in enumerate(DISCOVERED):
        x, y, w, h = sq_rect(c, r)
        b.append(f'<rect x="{x+3:.1f}" y="{y+3:.1f}" width="{w-6:.1f}" height="{h-6:.1f}" rx="4" fill="{pal[k % len(pal)]}" stroke="{gold}" stroke-width="1.6"/>')
        b.append(f'<rect x="{x+3:.1f}" y="{y+3:.1f}" width="{w-6:.1f}" height="{h-6:.1f}" rx="4" fill="url(#enamel)"/>')
    for (c, r) in SMOKE_HITS:
        x, y, w, h = sq_rect(c, r)
        if (c, r) in DISCOVERED: continue
        b.append(f'<circle cx="{x + w/2:.1f}" cy="{y + h/2:.1f}" r="7" fill="none" stroke="#f3eee0" stroke-width="2.4"/><circle cx="{x + w/2:.1f}" cy="{y + h/2:.1f}" r="2.5" fill="#f3eee0"/>')
    # region names
    for (i, j), (nm, sub) in REGIONS.items():
        px, py = P(i * 5, j * 5)
        size = 26 if len(nm) <= 7 else (23 if len(nm) <= 9 else (20 if len(nm) <= 11 else 17))
        b.append(f'<text id="n{i}_{j}" x="{px:.1f}" y="{py - 8:.1f}" font-family="Cinzel" font-weight="700" font-size="{size}" fill="{gold}" text-anchor="middle" letter-spacing="2" stroke="{deep}" stroke-width="5" paint-order="stroke">{nm.upper()}</text>')
        b.append(f'<text id="s{i}_{j}" x="{px:.1f}" y="{py + 20:.1f}" font-family="EB Garamond" font-style="italic" font-size="17" fill="#d8c08c" text-anchor="middle" stroke="{deep}" stroke-width="4" paint-order="stroke">{sub}</text>')
    # coordinates: letters along the top and bottom, numbers down the sides
    for k in range(25):
        tx, _ = P(-12.5 + k + 0.5, 0)
        _, ty = P(0, -12.5 + k + 0.5)
        for yy in (P(0, 12.5)[1] - 16, P(0, -12.5)[1] + 30):
            b.append(f'<text x="{tx:.1f}" y="{yy:.1f}" font-family="Cinzel" font-size="17" fill="{gold}" text-anchor="middle">{COLS[k]}</text>')
        for xx, anc in ((P(-12.5, 0)[0] - 12, "end"), (P(12.5, 0)[0] + 12, "start")):
            b.append(f'<text x="{xx:.1f}" y="{ty + 6:.1f}" font-family="Cinzel" font-size="15" fill="{gold}" text-anchor="{anc}">{k + 1}</text>')
    if brew:
        b += brew_layer(gold, deep)
    b.append(f'<text x="{W/2}" y="58" font-family="Cinzel" font-weight="700" font-size="40" fill="{gold}" text-anchor="middle" letter-spacing="10">QVADRATVRA ELEMENTORVM</text>')
    b += key(brew, gold, dim, deep)
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><defs>{defs}</defs>' + "\n".join(b) + "</svg>"

def key(brew, gold, dim, deep):
    """A small engraved key in the two lower corners, outside the rings."""
    b = []
    def item(x, y, swatch, text):
        b.append(swatch(x, y))
        b.append(f'<text x="{x + 40:.1f}" y="{y + 19:.1f}" font-family="EB Garamond" font-style="italic" font-size="20" fill="#d8c08c">{text}</text>')
    def sw(fill): return lambda x, y: f'<rect x="{x}" y="{y}" width="26" height="26" fill="{fill}" stroke="{gold}" stroke-width="1.5"/>'
    def hatch(x, y):
        return (f'<rect x="{x}" y="{y}" width="26" height="26" fill="#2b2216" stroke="{gold}" stroke-width="1.5"/>' +
                "".join(f'<line x1="{x + k}" y1="{y}" x2="{x + k + 10}" y2="{y + 26}" stroke="{dim}" stroke-width="0.9" clip-path="none"/>' for k in (2, 9, 16)))
    def enamel(x, y): return f'<rect x="{x + 2}" y="{y + 2}" width="22" height="22" rx="4" fill="#bfe0a4" stroke="{gold}" stroke-width="1.5"/>'
    def smoke(x, y): return (f'<rect x="{x}" y="{y}" width="26" height="26" fill="none" stroke="#e8e2d2" stroke-width="1.6" stroke-dasharray="4 3"/>'
                             f'<circle cx="{x + 13}" cy="{y + 13}" r="6" fill="none" stroke="#f3eee0" stroke-width="2"/><circle cx="{x + 13}" cy="{y + 13}" r="2" fill="#f3eee0"/>')
    def token(x, y): return f'<circle cx="{x + 13}" cy="{y + 13}" r="12" fill="url(#pin)" stroke="#3a260c" stroke-width="1.5"/>'
    def thread(x, y): return f'<line x1="{x}" y1="{y + 22}" x2="{x + 26}" y2="{y + 4}" stroke="#c4302a" stroke-width="2.6"/><circle cx="{x + 26}" cy="{y + 4}" r="4.5" fill="url(#pin)"/>'
    left = [(sw("#5a4527"), "Inner ring: the eight minor branches"), (sw("#3a2b17"), "Outer ring: the sixteen great ones"),
            (hatch, "Prima Materia: nothing takes form")]
    right = [(enamel, "A potion found: one square"), (smoke, "Incense: something lies here")]
    if brew:
        right += [(token, "An Ingredient, its square stamped"), (thread, "Silk thread to a halving nail")]
    for k, (f, t) in enumerate(left):
        item(28, H - 40 - 40 * (len(left) - k), f, t)
    for k, (f, t) in enumerate(right):
        item(W - 345, H - 40 - 40 * (len(right) - k), f, t)
    return b

# The brew shown: which pair the halving compass holds (its nail is their midpoint, and the third token's
# thread runs to it), which token's thread runs to the other nail, the hinge's side and stand-off in squares,
# and where each token's plate sits (above unless "below" or "left" says otherwise).
BREW = dict(pair=(1, 2), second=1, hinge=1.8, below=set(), sides={"Vervain": "left"})

def brew_geometry(tokens=None, cfg=None):
    tokens = tokens or TOKENS; cfg = cfg or BREW
    pts = [np.array(t[2], float) for t in tokens]
    a, bb = cfg["pair"]; c = 3 - a - bb
    o = cfg["second"]; others = [k for k in range(3) if k != o]
    nail1 = (pts[a] + pts[bb]) / 2
    nail2 = (pts[others[0]] + pts[others[1]]) / 2
    d = pts[bb] - pts[a]; nrm = np.array([-d[1], d[0]]) / np.linalg.norm(d)
    return dict(pts=pts, cen=sum(pts) / 3, nails=[nail1, nail2], threads=[(pts[c], nail1), (pts[o], nail2)],
                hinge=nail1 + nrm * cfg["hinge"], legs=[pts[a], pts[bb]],
                plates=[(t[0], name_of(*t[2]), cfg.get("sides", {}).get(t[0], "below" if t[0] in cfg["below"] else "above")) for t in tokens])

def plate_box(nm, sq, side, px, py):
    wl = len(f"{nm.upper()} · {sq}") * 11.5 + 18
    if side == "left": return px - 30 - wl, py - 14, wl
    return px - wl / 2, (py + 30 if side == "below" else py - 58), wl

def brew_shapes(tokens=None, cfg=None):
    """The brew's pieces as simple shapes in pixels, for keeping lettering and squares clear of them:
    ('thread' or 'seg', x1, y1, x2, y2, half-width) and ('box', x0, y0, x1, y1)."""
    g = brew_geometry(tokens, cfg)
    out = [('thread', *P(*p), *P(*m), 3) for p, m in g["threads"]]
    hx, hy = P(*g["hinge"])
    out += [('seg', hx, hy, *P(*leg), 6) for leg in g["legs"]]
    out.append(('seg', hx, hy, *P(*g["nails"][0]), 2))
    out.append(('box', hx - 14, hy - 14, hx + 14, hy + 14))
    for n in g["nails"]:
        nx, ny = P(*n); out.append(('box', nx - 8, ny - 8, nx + 8, ny + 8))
    for p, (nm, sq, below) in zip(g["pts"], g["plates"]):
        px, py = P(*p)
        out.append(('box', px - 22, py - 22, px + 22, py + 22))
        x0, top, wl = plate_box(nm, sq, below, px, py)
        out.append(('box', x0, top, x0 + wl, top + 28))
    sx, sy = P(*g["cen"])
    out.append(('box', sx + 22, sy - 14, sx + 80, sy + 12))
    return out

def brew_layer(gold, deep):
    """The brew: tokens stamped with their places, the halving compass's nails, two silk threads."""
    b = []
    g = brew_geometry()
    c, r = square_of(*g["cen"])
    x, y, w, h = sq_rect(c, r)
    b.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="#f6d77a" fill-opacity="0.35" stroke="#f6d77a" stroke-width="3"/>')
    for p, m in g["threads"]:
        a, e = P(*p), P(*m)
        b.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{e[0]:.1f}" y2="{e[1]:.1f}" stroke="#3a0d08" stroke-width="5" opacity="0.5" transform="translate(2,3)"/>')
        b.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{e[0]:.1f}" y2="{e[1]:.1f}" stroke="#c4302a" stroke-width="2.6"/>')
    for m in g["nails"]:
        mx, my = P(*m)
        b.append(f'<circle cx="{mx:.1f}" cy="{my:.1f}" r="7" fill="url(#pin)" stroke="#3a260c" stroke-width="1.5"/>')
    # the halving compass, lying open across its pair, the hinge standing off the nail it set
    hx, hy = P(*g["hinge"])
    for leg in g["legs"]:
        lx, ly = P(*leg)
        b.append(f'<line x1="{hx:.1f}" y1="{hy:.1f}" x2="{lx:.1f}" y2="{ly:.1f}" stroke="#2a1a08" stroke-width="11" stroke-linecap="round" opacity="0.5" transform="translate(4,5)"/>')
        b.append(f'<line x1="{hx:.1f}" y1="{hy:.1f}" x2="{lx:.1f}" y2="{ly:.1f}" stroke="#d8b46a" stroke-width="8" stroke-linecap="round"/>')
        b.append(f'<line x1="{hx:.1f}" y1="{hy:.1f}" x2="{lx:.1f}" y2="{ly:.1f}" stroke="#fff2cc" stroke-width="2" stroke-linecap="round" opacity="0.6"/>')
    mx, my = P(*g["nails"][0])
    b.append(f'<line x1="{hx:.1f}" y1="{hy:.1f}" x2="{mx:.1f}" y2="{my:.1f}" stroke="#d8b46a" stroke-width="3" stroke-dasharray="4 4"/>')
    b.append(f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="13" fill="url(#pin)" stroke="#3a260c" stroke-width="2"/>')
    for p, (nm, sq, below) in zip(g["pts"], g["plates"]):
        px, py = P(*p)
        b.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="21" fill="url(#pin)" stroke="#3a260c" stroke-width="2"/>')
        x0, top, wl = plate_box(nm, sq, below, px, py)
        b.append(f'<rect x="{x0:.1f}" y="{top:.1f}" width="{wl:.1f}" height="28" rx="5" fill="{deep}" stroke="{gold}" stroke-width="1.5"/>')
        b.append(f'<text x="{x0 + wl / 2:.1f}" y="{top + 20:.1f}" font-family="Cinzel" font-weight="700" font-size="16" fill="{gold}" text-anchor="middle">{nm.upper()} · {sq}</text>')
    sx, sy = P(*g["cen"])
    b.append(f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="6" fill="#fff6d8" stroke="#3a260c" stroke-width="1.5"/>')
    b.append(f'<text x="{sx + 26:.1f}" y="{sy + 7:.1f}" font-family="Cinzel" font-weight="700" font-size="19" fill="#f6d77a" stroke="{deep}" stroke-width="5" paint-order="stroke">{name_of(*g["cen"])}</text>')
    return b

if __name__ == "__main__":
    import sys
    mode = sys.argv[2] if len(sys.argv) > 2 else "brew"
    open(sys.argv[1], "w").write(build(brew=(mode == "brew")))
    pts = [np.array(t[2]) for t in TOKENS]
    print("potion lands on", name_of(*(sum(pts) / 3)), [name_of(*t[2]) for t in TOKENS])
