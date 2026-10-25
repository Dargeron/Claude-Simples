"""Checks every solution and trap printed in docs/paper_test/paper_test.html against the rules in solver.py."""
import solver as S
V = S.variants()
def find(label):
    for v in V:
        if v[0] == label: return v
    raise KeyError(label)
ON, OFF = "on the boil", "off the boil"
def it(part, proc, stage): return find(f"{part}, {proc}, {stage}")
cases = [
 ("1 Miller", True,  [it("Moon Sage flower","chopped",OFF)]*2),
 ("1 Miller", True,  [it("Mother's Daisy flower","chopped",OFF)]*4),
 ("1 Miller trap: boiled flowers", False, [it("Moon Sage flower","chopped",ON)]*2),
 ("2 Child", True,  [it("Moon Sage leaf","chopped",OFF)]*3 + [find("Honey")]),
 ("2 Child", True,  [it("Moon Sage leaf","chopped",OFF)]*2 + [it("Mother's Daisy flower","dried",OFF), find("Honey")]),
 ("2 Child trap: fresh daisy", False, [it("Moon Sage leaf","chopped",OFF)]*2 + [it("Mother's Daisy flower","chopped",OFF), find("Honey")]),
 ("2 Child trap: 2 leaves + honey", False, [it("Moon Sage leaf","chopped",OFF)]*2 + [find("Honey")]),
 ("3 Apprentice", True, [it("Knitbone root","chopped",ON), it("Brookmint leaf","chopped",OFF)]),
 ("3 Apprentice", True, [it("Knitbone root","chopped",ON)] + [it("Brookmint leaf","chopped",OFF)]*2),
 ("3 Apprentice trap: root off the boil", False, [it("Knitbone root","chopped",OFF), it("Brookmint leaf","chopped",OFF)]),
 ("4 Marta", True, [it("Pale Lace leaf","distilled",OFF)]*2),
 ("4 Marta", True, [it("Mother's Daisy flower","chopped",OFF)]*2 + [it("Pale Lace leaf","distilled",OFF)]),
 ("4 Marta trap: fresh pale lace", False, [it("Pale Lace leaf","chopped",OFF)]*2),
 ("4 Marta trap: roasted pale lace", False, [it("Pale Lace leaf","roasted",OFF)]*3),
 ("5 Traveller", True, [it("Fever Bell root","chopped",ON)] + [it("Fever Bell flower","chopped",OFF)]*2),
 ("5 Traveller", True, [it("Fever Bell root","dried+powdered",ON)] + [it("Fever Bell flower","chopped",OFF)]*2),
 ("5 Traveller trap: one of each", False, [it("Fever Bell root","chopped",ON), it("Fever Bell flower","chopped",OFF)]),
 ("6 Tanner", True, [it("Willow bark","chopped",ON)]*2 + [find("Salt")]*2),
 ("6 Tanner", True, [it("Willow bark","chopped",ON)]*2 + [it("Fever Bell flower","chopped",ON)]),
 ("6 Tanner trap: willow alone", False, [it("Willow bark","chopped",ON)]*2),
 ("6 Tanner trap: roasted willow", False, [it("Willow bark","roasted",ON)]*2),
 ("6 Tanner trap: lion's tongue", False, [it("Willow bark","chopped",ON)]*2 + [it("Lion's Tongue flower","chopped",OFF)]),
]
orders = {o["name"][0]: o for o in S.ORDERS}
bad = 0
for name, expect, items in cases:
    ok = S.check(orders[name[0]], items)
    pt, virt, harm, awake = S.judge(items)
    flag = "OK " if ok == expect else "XX "
    bad += ok != expect
    print(flag, name, "->", pt, dict(virt), "harm", harm, "awake", sorted(awake))
print("mismatches:", bad)
