#!/usr/bin/env python3
"""Play the story thousands of times with dice, to find holes in it: python3 tools/story_sim.py [runs]

It reads the callers' files as the game does (Callers.For and Callers.Match in Night/Callers.cs, the dawn in
Night.Sleep) and plays the five nights, giving every caller a random bottle or a shut door. It reports:
  - nights where a slot (order 1, 2 or 3) has nobody, or two callers at once, under some set of flags;
  - how often the torches come, by night, for random play and for a player who always shuts the door;
  - silver at the tithe; how many epilogue lines a finished chapter shows (none is a hole);
  - endings that random play never reached (dead text), and flags set but never read.
Keep its rules in step with Rules in unity/Assets/Simples/Scripts/Night/Game.cs.
"""
import glob, json, os, random, sys
from collections import Counter

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "unity", "Assets", "Simples", "Data")
LAST_NIGHT, START_SILVER, START_GOODWILL, MAX_GOODWILL, TITHE, TITHE_DAWNS = 5, 4, 5, 8, 5, (3,)

potions = json.load(open(os.path.join(ROOT, "potions.json")))["potions"]
BY_NAME = {p["name"]: p for p in potions}
# what a player can hold today (docs/WRITING_CALLERS.md): the 24 minor potions and five great ones
HOLDABLE = [p["name"] for p in potions if p["ring"] == 1] + ["Explosion", "Conjuring", "Fireproof", "Tongues", "Youth"]

callers, news, epilogue = [], [], []
for path in sorted(glob.glob(os.path.join(ROOT, "Callers", "callers_*.json"))):
    d = json.load(open(path, encoding="utf-8"))
    callers += d.get("callers", []); news += d.get("news", []); epilogue += d.get("epilogue", [])

def meets(x, flags):
    return all(f in flags for f in x.get("requires") or []) and not any(f in flags for f in x.get("forbids") or [])

def match(c, potion):
    for i, e in enumerate(c["endings"]):
        for w in e["when"]:
            if potion is None:
                if w == "none": return i
                continue
            p = BY_NAME[potion]
            if w == potion or w == "any" or (w == "great" and p["ring"] == 2) or (w.startswith("branch:") and w[7:] == p["branch"]):
                return i
    return None

def play(rng, policy, reached, holes, seen):
    flags, silver, goodwill, rep = set(), START_SILVER, START_GOODWILL, 0
    tithe_silver = None
    for night in range(1, LAST_NIGHT + 1):
        tonight = sorted((c for c in callers if c["night"] == night and meets(c, flags) and c.get("kind") != "pedlar"), key=lambda c: (c["order"], c["id"]))
        orders = Counter(c["order"] for c in tonight)
        for o in (1, 2, 3):
            if orders[o] > 1: holes[f"night {night} order {o}: {orders[o]} callers at once ({[c['id'] for c in tonight if c['order'] == o]})"] += 1
        if len(orders) < 2: holes[f"night {night}: only {len(orders)} caller(s)"] += 1
        for c in tonight:
            seen[c["id"]] += 1
            given = policy(rng, c)
            i = match(c, given)
            if i is None:
                holes[f"{c['id']}: no ending for {given}"] += 1
                continue
            e = c["endings"][i]
            reached[(c["id"], i)] += 1
            silver += e.get("silver", 0); goodwill += e.get("goodwill", 0); rep += e.get("reputation", 0)
            flags.update(e.get("sets") or [])
        if night in TITHE_DAWNS:
            tithe_silver = silver
            if silver >= TITHE: silver -= TITHE; flags.add("tithe_paid")
            else: silver = 0; goodwill -= 1; flags.add("tithe_missed")
        silver = max(0, silver); goodwill = min(goodwill, MAX_GOODWILL)
        if goodwill <= 0:
            return dict(over=night, silver=silver, tithe=tithe_silver, rep=rep, goodwill=goodwill, lines=0)
    lines = sum(1 for n in epilogue if meets(n, flags))
    if lines == 0: holes["a finished chapter with no epilogue line"] += 1
    return dict(over=None, silver=silver, tithe=tithe_silver, rep=rep, goodwill=goodwill, lines=lines)

def report(name, policy, runs):
    rng = random.Random(1)
    reached, holes, seen = Counter(), Counter(), Counter()
    res = [play(rng, policy, reached, holes, seen) for _ in range(runs)]
    over = Counter(r["over"] for r in res)
    done = [r for r in res if r["over"] is None]
    print(f"\n== {name}: {runs} runs")
    print("   the torches came on night:", {k: f"{100 * v / runs:.0f}%" for k, v in sorted(over.items(), key=lambda kv: (kv[0] is None, kv[0])) if k}, f"| finished the chapter: {100 * len(done) / runs:.0f}%")
    tithe = [r["tithe"] for r in res if r["tithe"] is not None]
    if tithe: print(f"   silver at the tithe: mean {sum(tithe) / len(tithe):.1f}, short of {TITHE} in {100 * sum(t < TITHE for t in tithe) / len(tithe):.0f}% of runs")
    if done:
        print(f"   at the thaw: goodwill mean {sum(r['goodwill'] for r in done) / len(done):.1f}, reputation mean {sum(r['rep'] for r in done) / len(done):.1f}, "
              f"silver mean {sum(r['silver'] for r in done) / len(done):.1f}, epilogue lines {min(r['lines'] for r in done)} to {max(r['lines'] for r in done)}")
    for h, n in holes.most_common(): print(f"   HOLE ({n} runs): {h}")
    return reached, holes, seen

runs = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
reached, holes, seen = report("random bottles (one in six doors shut)", lambda rng, c: None if rng.random() < 1 / 6 else rng.choice(HOLDABLE), runs)
_, h2, _ = report("every door shut", lambda rng, c: None, 2000)
_, h3, _ = report("the commonest bottles only (Cleansing, Growth, Night Vision, Strength, Gluing, Forgetting, Sleep)", lambda rng, c: rng.choice(["Cleansing", "Growth", "Night Vision", "Strength", "Gluing", "Forgetting", "Sleep"]), 5000)

never = [c["id"] for c in callers if c.get("kind") != "pedlar" and seen[c["id"]] == 0]
if never: print("\ncallers who never came in random play:", never)
dead = [(c["id"], c["endings"][i]["when"]) for c in callers if c.get("kind") != "pedlar" and seen[c["id"]] for i in range(len(c["endings"])) if reached[(c["id"], i)] == 0]
if dead: print("\nendings random play never reached:", dead)
sets = set(f for c in callers for e in c.get("endings", []) for f in e.get("sets") or []) | {"tithe_paid", "tithe_missed"}
reads = set(f for x in callers + news + epilogue for f in (x.get("requires") or []) + (x.get("forbids") or []))
print(f"\n{len(sets)} flags are set; {len(sets & reads)} of them are read by a later caller, a news line or the epilogue.")
bad = bool(holes or h2 or h3 or never)
print("\nNO HOLES" if not bad else "\nHOLES FOUND: see above")
sys.exit(1 if bad else 0)
