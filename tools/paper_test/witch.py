"""The witch's brewing rules, as code, to check the paper test.

Board: x = Air (+) / Earth (-), y = Fire (+) / Water (-), from -4 to 4.
The brew starts in the middle. Each handful pushes it; it lands where the push ends.
Landing on the dark diagonal (|x| == |y|, 1..2) curdles the brew. Leaving the board boils it over.
"""
import itertools
from collections import Counter

R = 4

def region(x, y):
    ax, ay = abs(x), abs(y)
    if ax > R or ay > R: return "BOILED OVER"
    if ax == 0 and ay == 0: return "clear water"
    if ax == ay and ax <= 2: return "CURDLED"
    if ax >= 3 and ay >= 3:
        return {(1, 1): "Flight", (1, -1): "Glamour", (-1, -1): "Death", (-1, 1): "Blight"}[(1 if x > 0 else -1, 1 if y > 0 else -1)]
    if ax > ay:
        return ("Silence" if ax <= 2 else "Invisibility") if x > 0 else ("Warding" if ax <= 2 else "Binding")
    return ("Courage" if ay <= 2 else "Fury") if y > 0 else ("Sleep" if ay <= 2 else "Compulsion")

# name: (x, y, poison)
PLANTS = {
 "Fern seed":   (3, 0, 0),
 "Henbane":     (2, 1, 1),
 "Belladonna":  (1, -2, 1),
 "Mandrake":    (-1, -2, 0),
 "Mugwort":     (0, -1, 0),
 "Wolfsbane":   (-2, -1, 2),
 "Rue":         (-2, 0, 0),
 "Nettle":      (0, 2, 0),
 "Yarrow":      (-1, 1, 0),
}
BASICS = {"Water": (0, -1), "Salt": (-1, 0), "Boil": (0, 1), "Froth": (1, 0)}

def process(name, proc):
    x, y, p = PLANTS[name]
    if proc == "dried":   y = max(y, 0)              # the water goes out of it
    if proc == "roasted": y = y + 1                   # fire goes into it
    if proc == "ground":  x, y = 2 * x, 2 * y         # gives up twice as much
    if proc == "distilled": x, p = abs(x), 0          # earth rises into air; poison stays behind
    return (x, y, p)

PROCS = ["fresh", "distilled"]

def handfuls():
    out = []
    for n in PLANTS:
        seen = set()
        for pr in PROCS:
            v = process(n, pr)
            if v in seen: continue
            seen.add(v)
            out.append((f"{n} ({pr})" if pr != "fresh" else n, n, v))
    for b, (x, y) in BASICS.items():
        out.append((b, b, (x, y, 0)))
    return out

def walk(seq):
    """Returns (final region, poison, path) for a sequence of handfuls, or a ruin."""
    x = y = 0; p = 0; path = []
    for label, _, (dx, dy, dp) in seq:
        x += dx; y += dy; p += dp
        r = region(x, y)
        path.append((label, x, y, r))
        if r in ("CURDLED", "BOILED OVER"):
            return r, p, path
    return region(x, y), p, path

def solutions(target, pantry, max_plants=4, max_basics=2, poison_ok=0):
    """Multisets of handfuls (within pantry) that can be ordered to land on target."""
    H = handfuls()
    found = []
    for n in range(1, max_plants + max_basics + 1):
        for combo in itertools.combinations_with_replacement(range(len(H)), n):
            items = [H[i] for i in combo]
            nb = sum(1 for it in items if it[1] in BASICS)
            if nb > max_basics or n - nb > max_plants or n - nb == 0: continue
            use = Counter(it[1] for it in items if it[1] in PLANTS)
            if any(use[k] > pantry.get(k, 0) for k in use): continue
            if sum(it[2][2] for it in items) > poison_ok: continue
            # final spot is order-free; check it first
            fx = sum(it[2][0] for it in items); fy = sum(it[2][1] for it in items)
            if region(fx, fy) != target: continue
            for perm in set(itertools.permutations(items)):
                r, p, path = walk(perm)
                if r == target:
                    found.append((items, perm)); break
    return found
