"""The ten prototype plants and the rules of the Alchemy Table.

Map: x = Air (+) / Earth (-), y = Fire (+) / Water (-), from -10 to 10; squares are 1 x 1.
Each process keeps two elements of a part; the two opposite pairs cancel into an axis.
A potion lands on the centroid (average) of its three ingredients.
"""
import itertools, json, sys
import numpy as np

# name, part, Fire, Water, Air, Earth
PLANTS = [
    ("Mandrake", "root",   2.2, 7.4, 1.3, 9.1),
    ("Henbane", "seed",    5.6, 2.4, 7.8, 3.1),
    ("Belladonna", "berry", 1.7, 8.8, 4.9, 4.2),
    ("Wolfsbane", "root",  6.9, 2.8, 1.9, 7.2),
    ("Mugwort", "leaf",    2.9, 6.6, 6.2, 2.0),
    ("Vervain", "flower",  5.1, 3.3, 4.4, 5.8),
    ("Rue", "leaf",        7.4, 1.6, 3.0, 5.0),
    ("Yarrow", "flower",   8.9, 2.1, 4.6, 3.5),
    ("Fern", "seed",       1.4, 3.9, 9.3, 1.2),
    ("Hellebore", "root",  4.7, 5.2, 1.8, 8.6),
]
# process: (elements kept)
PROCESSES = {
    "Calcination":  ("Fire", "Earth"),
    "Fermentation": ("Fire", "Air"),
    "Distillation": ("Water", "Air"),
    "Trituration":  ("Water", "Earth"),
    "Decoction":    ("Fire", "Water"),
    "Sublimation":  ("Air", "Earth"),
}
def position(p, proc):
    _, _, F, W, A, E = p
    keep = PROCESSES[proc]
    x = (A if "Air" in keep else 0) - (E if "Earth" in keep else 0)
    y = (F if "Fire" in keep else 0) - (W if "Water" in keep else 0)
    return round(x, 1), round(y, 1)

WORDS = ["very low", "low", "average", "strong", "very strong"]
def word(v): return WORDS[min(4, int((v - 1) / 1.8))]

def ingredients():
    return [((p[0], proc), position(p, proc)) for p in PLANTS for proc in PROCESSES]

if __name__ == "__main__":
    ings = ingredients()
    pts = np.array([q for _, q in ings])
    grid = np.zeros((20, 20), int)
    for a, b, c in itertools.combinations(range(len(ings)), 3):
        cx, cy = (pts[a] + pts[b] + pts[c]) / 3
        grid[int(np.floor(cy)) + 10, int(np.floor(cx)) + 10] += 1
    reached = (grid > 0).sum()
    print(f"{len(ings)} ingredients, {len(list(itertools.combinations(range(len(ings)),3))):,} potions possible, squares reached {reached}/400")
    ring = np.maximum(np.abs(np.arange(-10, 10) + 0.5)[None, :], np.abs(np.arange(-10, 10) + 0.5)[:, None])
    for lo, hi in [(0, 3), (3, 5), (5, 7), (7, 9), (9, 10)]:
        m = (ring >= lo) & (ring < hi); g = grid[m]
        print(f"  ring {lo}-{hi}: {m.sum():3d} squares, reached {(g > 0).sum():3d}")
    chars = " .:-=+*#%@"
    print("  Fire at the top, Air on the right")
    for r in range(19, -1, -1):
        print("  " + "".join(chars[min(9, int(np.log10(v + 1) * 2.2))] if v else "·" for v in grid[r]))
    print("\n  ingredient positions (x Air/Earth, y Fire/Water):")
    for p in PLANTS:
        print(f"  {p[0]:11s} " + "  ".join(f"{proc[:4]} {position(p, proc)}" for proc in PROCESSES))
