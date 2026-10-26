"""Which of the night's visitors can be served together from one pantry, cleanly or with poison?

Usage: python3 night.py [pantry-json] [nudges-per-brew]   (defaults: the booklet's night)
"""
import witch as W, itertools, sys, json
from collections import Counter
VISITORS = [("Tobin", "Invisibility"), ("Agnes", "Death"), ("Maid", "Compulsion"), ("Wat", "Death"), ("Anselm", "Courage")]

def plantsets(target, pantry, poison_ok, nb):
    out = {}
    for items, perm in W.solutions(target, pantry, poison_ok=poison_ok, max_basics=nb):
        use = tuple(sorted(Counter(i[1] for i in items if i[1] in W.PLANTS).items()))
        p = sum(i[2][2] for i in items)
        if use not in out or p < out[use][0]: out[use] = (p, perm)
    return out

def analyse(pantry, nb, show=3):
    table = {w: plantsets(t, pantry, 9, nb) for w, t in VISITORS}
    for w, t in VISITORS:
        clean = {u: v for u, v in table[w].items() if v[0] == 0}
        print(f"  {w:7s} {t:12s} clean mixes {len(clean):3d}, poisoned mixes {len(table[w]) - len(clean):3d}")
        for use, (p, perm) in sorted(clean.items(), key=lambda kv: sum(n for _, n in kv[0]))[:show]:
            print("        ", " -> ".join(x[0] for x in perm))
    names = [w for w, _ in VISITORS]
    def groups(clean_only):
        res = []
        for k in range(len(names), 0, -1):
            for g in itertools.combinations(names, k):
                def fits(i, used):
                    if i == len(g): return True
                    for use, (p, perm) in table[g[i]].items():
                        if clean_only and p: continue
                        u = used.copy()
                        for n, c in use: u[n] += c
                        if all(u[n] <= pantry[n] for n in u) and fits(i + 1, u): return True
                    return False
                if fits(0, Counter()): res.append(g)
            if res: return res
    print("  most served, all clean:", groups(True))
    print("  most served, poison allowed:", groups(False))

BOOKLET = {"Fern seed":1, "Henbane":2, "Belladonna":1, "Mandrake":1, "Mugwort":2, "Wolfsbane":2, "Rue":1, "Nettle":2, "Yarrow":2}
pantry = json.loads(sys.argv[1]) if len(sys.argv) > 1 else BOOKLET
nb = int(sys.argv[2]) if len(sys.argv) > 2 else 1
analyse(pantry, nb)
