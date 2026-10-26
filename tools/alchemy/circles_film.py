"""A short film for Albert: two ways to find the potion from three tokens.

Option A: his six circles, and the point where their three lines meet.
Option B: the same circles mark the middle of each side; lines from each token
to the opposite middle meet at the centre (the average), which is the potion.
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.animation import FuncAnimation, FFMpegWriter
from matplotlib.patches import Circle, Arc, Rectangle, FancyArrowPatch
import textwrap, sys

import os
# EB Garamond and IM Fell English TTFs (Google Fonts), in a fonts/ folder beside this script
FD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts") + "/"
for f in ["EBGaramond-normal-400.ttf", "EBGaramond-normal-600.ttf", "EBGaramond-italic-400.ttf", "IMFellEnglish-normal-400.ttf"]:
    fm.fontManager.addfont(FD + f)
SERIF = "EB Garamond"; FELL = "IM Fell English"

PAPER = "#f1ead9"; INK = "#36271d"; NAVY = "#1e2448"; FAINT = "#d8cdb6"
COL = {"A": "#8a5a2b", "B": "#2c4f9e", "C": "#b8401c"}
FPS = 30
A0 = np.array([-6.0, 5.0]); B0 = np.array([6.0, 3.0])
C_START = np.array([-1.0, -7.0]); C_END = np.array([1.5, 3.25])   # C_END sits just off the line A-B
TARGET = (1, 2)   # the square aimed at in the last scene (its lower-left corner)

def ease(t): t = np.clip(t, 0, 1); return t * t * (3 - 2 * t)

def circumcentre(a, b, c):
    ax, ay = a; bx, by = b; cx, cy = c
    d = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    if abs(d) < 1e-9: return np.array([1e6, 1e6])
    ux = ((ax*ax+ay*ay)*(by-cy) + (bx*bx+by*by)*(cy-ay) + (cx*cx+cy*cy)*(ay-by)) / d
    uy = ((ax*ax+ay*ay)*(cx-bx) + (bx*bx+by*by)*(ax-cx) + (cx*cx+cy*cy)*(bx-ax)) / d
    return np.array([ux, uy])

def crossings(p, q):
    """The two points where the circle round p through q meets the circle round q through p."""
    m = (p + q) / 2; d = q - p; n = np.array([-d[1], d[0]]) / np.linalg.norm(d)
    h = np.linalg.norm(d) * np.sqrt(3) / 2
    return m + n * h, m - n * h

# ---------------- the timeline (seconds) ----------------
SCENES = [
    # (start, end, name)
    (0.0, 3.5, "title"),
    (3.5, 18.0, "A"),
    (18.0, 33.5, "B"),
    (33.5, 42.0, "window"),
    (42.0, 47.0, "end"),
]
TOTAL = SCENES[-1][1]

def scene_at(t):
    for s, e, n in SCENES:
        if s <= t < e: return n, t - s
    return SCENES[-1][2], t - SCENES[-1][0]

def c_path(u):
    """C slides toward the line through A and B and back again, u from 0 to 1."""
    k = ease(u * 2) if u < 0.5 else ease((1 - u) * 2)
    return C_START + (C_END - C_START) * k

fig = plt.figure(figsize=(12.8, 7.2), dpi=100)
fig.patch.set_facecolor(PAPER)
ax = fig.add_axes([0.015, 0.02, 0.53, 0.94])
tx = fig.add_axes([0.57, 0.02, 0.41, 0.94]); tx.axis("off")

def draw_board():
    ax.set_xlim(-11.5, 11.5); ax.set_ylim(-11.5, 11.5); ax.set_aspect("equal"); ax.axis("off")
    ax.add_patch(Rectangle((-10, -10), 20, 20, fill=True, fc="#f7f2e6", ec=INK, lw=1.6, zorder=0))
    for i in range(-10, 11):
        ax.plot([i, i], [-10, 10], color=FAINT, lw=0.6, zorder=0.5)
        ax.plot([-10, 10], [i, i], color=FAINT, lw=0.6, zorder=0.5)
    ax.plot([0, 0], [-10, 10], color="#c4b69c", lw=1.0, zorder=0.6); ax.plot([-10, 10], [0, 0], color="#c4b69c", lw=1.0, zorder=0.6)
    kw = dict(family=FELL, fontsize=15, ha="center", va="center", zorder=5)
    ax.text(0, 10.75, "FIRE", color="#b8401c", **kw); ax.text(0, -10.8, "WATER", color="#2c4f9e", **kw)
    ax.text(10.8, 0, "AIR", color="#5c7890", rotation=-90, **kw); ax.text(-10.8, 0, "EARTH", color="#6b5a2a", rotation=90, **kw)

def token(p, name, alpha=1.0):
    ax.add_patch(Circle(p, 0.62, fc=COL[name], ec=INK, lw=1.2, zorder=10, alpha=alpha))
    ax.text(p[0], p[1] - 0.05, name, color="white", family=FELL, fontsize=14, ha="center", va="center", zorder=11, alpha=alpha)

def compass_circle(centre, through, name, frac, alpha=0.9):
    """A circle swept like a compass, frac from 0 to 1."""
    if frac <= 0: return
    r = np.linalg.norm(through - centre)
    a0 = np.degrees(np.arctan2(*(through - centre)[::-1]))
    ax.add_patch(Arc(centre, 2 * r, 2 * r, theta1=a0, theta2=a0 + 360 * min(frac, 1), color=COL[name], lw=1.3, alpha=alpha, zorder=3))
    if frac < 1:
        ang = np.radians(a0 + 360 * frac); tip = centre + r * np.array([np.cos(ang), np.sin(ang)])
        ax.plot([centre[0], tip[0]], [centre[1], tip[1]], color=COL[name], lw=0.9, alpha=0.6, zorder=3)

def six_circles(a, b, c, frac):
    pts = {"A": a, "B": b, "C": c}
    pairs = [("A", "B"), ("B", "A"), ("A", "C"), ("C", "A"), ("B", "C"), ("C", "B")]
    for i, (p, q) in enumerate(pairs):
        compass_circle(pts[p], pts[q], p, frac * 6 - i)

def bisectors(a, b, c, alpha=1.0, crossing_marks=True):
    for p, q in [(a, b), (a, c), (b, c)]:
        x1, x2 = crossings(p, q)
        d = x2 - x1; d /= np.linalg.norm(d)
        ax.plot(*np.array([x1 - d * 40, x2 + d * 40]).T, color=NAVY, lw=1.1, ls=(0, (5, 3)), alpha=alpha, zorder=4)
        if crossing_marks:
            for x in (x1, x2): ax.plot(*x, marker="x", color=NAVY, ms=8, mew=1.8, alpha=alpha, zorder=6)

def star(p, colour, label=None):
    ax.plot(*p, marker="*", color=colour, mec=INK, ms=26, zorder=12)
    if label: ax.text(p[0] + 0.9, p[1] + 0.9, label, family=FELL, fontsize=15, color=INK, zorder=12)

def off_table_arrow(p, colour):
    """Point at a potion that has left the table."""
    d = p / np.linalg.norm(p); edge = d * 9.0 / max(abs(d[0]), abs(d[1]))
    ax.add_patch(FancyArrowPatch(edge - d * 3, edge + d * 1.6, arrowstyle="-|>", mutation_scale=30, color=colour, lw=3, zorder=12))
    ax.text(*(edge - d * 4.2), "off the table!", family=FELL, fontsize=17, color=colour, ha="center", va="center", zorder=12,
            bbox=dict(fc=PAPER, ec="none", alpha=0.85))

def caption(head, body, sub=None):
    tx.clear(); tx.axis("off"); tx.set_xlim(0, 1); tx.set_ylim(0, 1)
    tx.text(0.0, 0.93, head, family=FELL, fontsize=30, color=INK, va="top")
    tx.text(0.0, 0.78, "\n".join(textwrap.wrap(body, 34)), family=SERIF, fontsize=21, color=INK, va="top", linespacing=1.35)
    if sub: tx.text(0.0, 0.12, "\n".join(textwrap.wrap(sub, 44)), family=SERIF, style="italic", fontsize=15, color="#6b5a4a", va="bottom", linespacing=1.3)

def frame(i):
    t = i / FPS
    ax.clear(); draw_board()
    name, u = scene_at(t)
    a, b = A0, B0
    if name == "title":
        c = C_START
        k = ease(u / 1.5)
        for p, n in ((a, "A"), (b, "B"), (c, "C")): token(p, n, alpha=k)
        caption("Three tokens", "Three ingredients lie on the Alchemy Table. Where does the potion land?",
                "Two ways to find it. Watch what happens to each when one ingredient moves a little.")
        return
    if name == "A":
        c = C_START if u < 7.0 else c_path((u - 7.0) / 7.0)
        frac = min(1, u / 3.2)
        six_circles(a, b, c, frac)
        if u > 3.4: bisectors(a, b, c, alpha=min(1, (u - 3.4) / 1.0))
        if u > 5.0:
            p = circumcentre(a, b, c)
            if np.abs(p).max() < 10.5: star(p, "#e3b23c", "potion?")
            else: off_table_arrow(p, "#b8401c")
        for p, n in ((a, "A"), (b, "B"), (c, "C")): token(p, n)
        if u < 5.0: caption("Option A", "Your six circles: one round each token, through each other token. Each pair of circles crosses twice, and a line through the crossings...")
        elif u < 7.0: caption("Option A", "...gives three lines. They all meet at one point. Option A puts the potion there.")
        else: caption("Option A", "Now move ingredient C a little. The point flies far away, and often right off the table.",
                      "It is the centre of the circle through all three tokens. When the tokens come close to a straight line, that circle becomes enormous.")
        return
    if name == "B":
        c = C_START if u < 8.5 else c_path((u - 8.5) / 7.0)
        six_circles(a, b, c, min(1, u / 1.6))
        if u > 1.8: bisectors(a, b, c, alpha=0.35, crossing_marks=False)
        mids = [(a + b) / 2, (b + c) / 2, (a + c) / 2]
        if u > 3.0:
            for m in mids: ax.plot(*m, marker="o", color=INK, ms=10, zorder=9)
        if u > 5.0:
            k = min(1, (u - 5.0) / 1.8)
            for p, m in ((a, (b + c) / 2), (b, (a + c) / 2), (c, (a + b) / 2)):
                e = p + (m - p) * 1.0 * k
                ax.plot([p[0], e[0]], [p[1], e[1]], color=INK, lw=2.0, zorder=8)
        if u > 7.0: star((a + b + c) / 3, "#e3b23c", "potion")
        for p, n in ((a, "A"), (b, "B"), (c, "C")): token(p, n)
        if u < 3.0: caption("Option B", "The same six circles. But this time, look where each crossing-line cuts the side between two tokens...")
        elif u < 5.0: caption("Option B", "...exactly in the middle. Mark the three middles.")
        elif u < 8.5: caption("Option B", "Rule a line from each token to the middle of the opposite side. The three lines meet at the centre of the triangle: the potion.")
        else: caption("Option B", "Move ingredient C the same way. The potion moves a little, and always stays inside the triangle.",
                      "This point is simply the average of the three ingredients.")
        return
    if name == "window":
        tx_, ty_ = TARGET
        ax.add_patch(Rectangle((tx_, ty_), 1, 1, fc="#e3b23c", ec=INK, lw=1.6, zorder=2, alpha=0.9))
        # where C must lie so that (A + B + C) / 3 falls in the target square
        lo = np.array([tx_, ty_]) * 3 - a - b
        if u > 1.5: ax.add_patch(Rectangle(lo, 3, 3, fc=COL["C"], ec=COL["C"], lw=2, alpha=0.22, zorder=2))
        if u > 1.5: ax.text(lo[0] + 1.5, lo[1] - 0.6, "C must go here", family=FELL, fontsize=15, color=COL["C"], ha="center", va="top", zorder=12)
        k = ease((u - 3.0) / 2.5)
        c = C_START + (lo + 1.5 - C_START) * k
        if u > 3.0:
            for p, m in ((a, (b + c) / 2), (b, (a + c) / 2), (c, (a + b) / 2)):
                ax.plot([p[0], m[0]], [p[1], m[1]], color=INK, lw=1.4, alpha=0.6, zorder=8)
            star((a + b + c) / 3, "#e3b23c")
        for p, n in ((a, "A"), (b, "B"), (c, "C")): token(p, n)
        caption("Option B's gift", "Want the potion on that golden square? With A and B on the table, C must go inside one small window.",
                "That window is your search: \"I need an ingredient about here.\" Option A has no such window.")
        return
    if name == "end":
        c = C_START
        for p, n in ((a, "A"), (b, "B"), (c, "C")): token(p, n)
        star((a + b + c) / 3, "#e3b23c")
        caption("In short", "Option A is wild: a small change can throw the potion anywhere. Option B is steady, and you can aim.",
                "I recommend B, drawn with your circles. The prototype can carry both, so you can feel the difference yourself.")

if __name__ == "__main__":
    out = sys.argv[1]
    nframes = int(TOTAL * FPS)
    anim = FuncAnimation(fig, frame, frames=nframes, interval=1000 / FPS)
    anim.save(out, writer=FFMpegWriter(fps=FPS, codec="libx264", bitrate=3500, extra_args=["-pix_fmt", "yuv420p", "-movflags", "+faststart"]), dpi=100, savefig_kwargs={"facecolor": PAPER})
    print("wrote", out, nframes, "frames")
