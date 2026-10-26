"""Checks every brew printed in the witch paper test."""
import witch as W
H = {h[0]: h for h in W.handfuls()}
def brew(*names):
    return W.walk([H[n] for n in names])
CASES = [
 # (what the booklet says, sequence, expected region, expected poison)
 ("example: flight, poisoned", ["Henbane", "Nettle", "Froth"], "Flight", 1),
 ("example: flight, clean", ["Henbane (distilled)", "Nettle", "Froth"], "Flight", 0),
 ("example: yarrow first curdles", ["Yarrow"], "CURDLED", 0),
 ("Tobin: fern seed", ["Fern seed"], "Invisibility", 0),
 ("Tobin: distilled henbane + froth", ["Henbane (distilled)", "Froth"], "Invisibility", 0),
 ("Tobin: henbane twice (deadly)", ["Henbane", "Henbane"], "Invisibility", 2),
 ("Death, clean (needs the mandrake)", ["Mandrake", "Water", "Rue"], "Death", 0),
 ("Death, clean, other order", ["Rue", "Mandrake", "Water"], "Death", 0),
 ("Death, poisoned", ["Wolfsbane", "Mandrake"], "Death", 2),
 ("Death, poisoned, no mandrake", ["Rue", "Wolfsbane", "Mugwort", "Mugwort"], "Death", 2),
 ("Death trap: curdles", ["Wolfsbane", "Mugwort"], "CURDLED", 2),
 ("Compulsion: mandrake + water", ["Mandrake", "Water"], "Compulsion", 0),
 ("Compulsion: distilled belladonna + water", ["Belladonna (distilled)", "Water"], "Compulsion", 0),
 ("Compulsion: mugwort twice + water", ["Mugwort", "Mugwort", "Water"], "Compulsion", 0),
 ("Compulsion: belladonna fresh (sickens)", ["Belladonna", "Water"], "Compulsion", 1),
 ("Courage: nettle", ["Nettle"], "Courage", 0),
 ("Courage: boil then yarrow", ["Boil", "Yarrow"], "Courage", 0),
 ("Fury: nettle twice", ["Nettle", "Nettle"], "Fury", 0),
 ("Sleep: mugwort", ["Mugwort"], "Sleep", 0),
 ("Sleep: mandrake", ["Mandrake"], "Sleep", 0),
]
bad = 0
for what, seq, region, poison in CASES:
    r, p, path = brew(*seq)
    ok = r == region and p == poison
    bad += not ok
    print("OK " if ok else "XX ", what, "->", r, "poison", p, "|", " ; ".join(f"{l}→({x},{y}) {rg}" for l, x, y, rg in path))
print("mismatches:", bad)
