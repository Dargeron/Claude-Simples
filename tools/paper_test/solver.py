"""Brute-force checker for the Simples paper test: is each order solvable,
how many ways, what are the smallest solutions, and which tempting plans fail."""
import itertools, math, sys
from collections import Counter

MILD = {("c","m"):"Soothing", ("c","d"):"Binding", ("h","m"):"Warming", ("h","d"):"Cleansing"}
STRONG = {("c","m"):"Sleep", ("c","d"):"Clarity", ("h","m"):"Vigour", ("h","d"):"Courage"}

PARTS = {
 # id: (name, nature D/H, heat, moist, virtues, harm)
 "sage_leaf":   ("Moon Sage leaf", "D", -1, 1, {"Soothing":2}, 0),
 "sage_flower": ("Moon Sage flower", "D", -2, 3, {"Sleep":3}, 0),
 "daisy":       ("Mother's Daisy flower", "D", -1, 2, {"Soothing":2, "Sleep":1}, 0),
 "knit_root":   ("Knitbone root", "H", -1, -2, {"Binding":3}, 0),
 "mint_leaf":   ("Brookmint leaf", "D", -2, -2, {"Clarity":2, "Binding":1}, 0),
 "bell_flower": ("Fever Bell flower", "D", 2, 1, {"Warming":2}, 0),
 "bell_root":   ("Fever Bell root", "H", 2, 3, {"Vigour":3}, 0),
 "lion_flower": ("Lion's Tongue flower", "D", 3, -2, {"Courage":3}, 0),
 "willow":      ("Willow bark", "H", 0, -2, {"Cleansing":2, "Binding":1}, 0),
 "lace_root":   ("Lady's Lace root", "H", 1, -1, {"Cleansing":2}, 0),
 "pale_leaf":   ("Pale Lace leaf", "D", -2, 2, {"Sleep":2}, 2),
}
ADDS = {"Water":(-1,2), "Honey":(1,2), "Vinegar":(-1,-2), "Salt":(1,-2)}

def clamp(v): return max(-3, min(3, v))

def variants():
    """Every way to bring one coin of something to the pot: (label, x, y, virt, harm, stage-dependent?)"""
    out = []
    for pid, (name, nat, x, y, v, h) in PARTS.items():
        procs = [("chopped", nat, x, y, v, h)]
        procs.append(("dried", nat, x, clamp(y-1), v, h))
        procs.append(("dried+powdered", "P", x, clamp(y-1), v, h))
        procs.append(("roasted", nat, clamp(x+1), clamp(y-1), ({} if nat == "D" else v), max(0, h-1)))
        if nat == "D":
            procs.append(("distilled", "D", x, clamp(y+1), v, 0))
        for pname, n2, x2, y2, v2, h2 in procs:
            for stage in (1, 2):
                gives = (n2 == "P") or (n2 == "H" and stage == 1) or (n2 == "D" and stage == 2)
                out.append((f"{name}, {pname}, {'on the boil' if stage == 1 else 'off the boil'}", pid, x2, y2, v2 if gives else {}, h2))
    for a, (x, y) in ADDS.items():
        out.append((a, a, x, y, {}, 0))
    return out

def rnd(v):
    # nearest whole degree; halves go away from temperate
    return int(math.copysign(math.floor(abs(v) + 0.5), v)) if v else 0

def judge(items):
    n = len(items)
    sx = sum(i[2] for i in items); sy = sum(i[3] for i in items)
    x, y = rnd(sx / n), rnd(sy / n)
    virt = Counter(); harm = 0
    for i in items:
        virt.update(i[4]); harm += i[5]
    awake = set()
    if x and y:
        q = ("h" if x > 0 else "c", "m" if y > 0 else "d")
        deg = max(abs(x), abs(y))
        if deg <= 2 and virt[MILD[q]] > 0: awake.add(MILD[q])
        if deg >= 2 and virt[STRONG[q]] > 0: awake.add(STRONG[q])
    return (x, y), virt, harm, awake

def check(order, items):
    pt, virt, harm, awake = judge(items)
    for v, n in order["need"].items():
        if v not in awake or virt[v] < n: return False
    for v in order.get("forbid", []):
        if v in awake: return False
    if harm > order.get("harm", 0): return False
    for a in order.get("must", []):
        if not any(i[0] == a for i in items): return False
    stock = order.get("stock", {})
    c = Counter(i[1] for i in items)
    for pid, k in c.items():
        if pid in stock and k > stock[pid]: return False
    return True

ORDERS = [
 dict(name="1 Miller", need={"Sleep":4}),
 dict(name="2 Child", need={"Soothing":4}, forbid=["Sleep","Clarity","Vigour","Courage"], must=["Honey"]),
 dict(name="3 Apprentice", need={"Binding":3, "Clarity":2}),
 dict(name="4 Marta", need={"Sleep":4}, stock={"sage_leaf":0, "sage_flower":0, "daisy":2}),
 dict(name="5 Traveller", need={"Warming":3, "Vigour":3}),
 dict(name="6 Tanner", need={"Cleansing":4}, forbid=["Courage"], stock={"lace_root":0}),
]

if __name__ == "__main__":
    V = variants()
    seen = {}
    for v in V:
        key = (v[1], v[2], v[3], tuple(sorted(v[4].items())), v[5])
        seen.setdefault(key, v)
    V = list(seen.values())
    print(len(V), "distinct ways to bring a coin")
    only = sys.argv[2].split(",") if len(sys.argv) > 2 else None
    import sys
    maxn = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    for o in ORDERS:
        if only and o["name"][0] not in only: continue
        sols = []
        for n in range(1, maxn + 1):
            for combo in itertools.combinations_with_replacement(range(len(V)), n):
                items = [V[i] for i in combo]
                if check(o, items):
                    sols.append(items)
            if sols and n >= 3 and len(sols) > 2000:
                break
        sizes = Counter(len(s) for s in sols)
        print(f"== {o['name']}: {len(sols)} solutions up to {maxn} coins; by size {dict(sorted(sizes.items()))}")
        for s in sorted(sols, key=len)[:4]:
            print("   ", " + ".join(i[0] for i in s), "->", judge(s)[0])
