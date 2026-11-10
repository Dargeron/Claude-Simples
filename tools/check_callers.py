#!/usr/bin/env python3
"""Check the callers' files (docs/WRITING_CALLERS.md): python3 tools/check_callers.py

Reads every unity/Assets/Simples/Data/Callers/callers_*.json and reports: bad JSON, unknown potion or branch
names in "when", callers without an "any" or a "none" ending, endings that can never be reached, over-long
lines, forbidden characters, clashing ids, two callers that can knock in the same slot, callers with no
line for Truth at the hatch, and flags that are required somewhere but never set. Exit code 1 if anything is wrong.
"""
import glob, json, os, re, sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "unity", "Assets", "Simples", "Data")
potions = json.load(open(os.path.join(ROOT, "potions.json")))["potions"]
NAMES = {p["name"] for p in potions}
BRANCHES = {p["branch"] for p in potions}
HEADS = {"hood", "cap", "hat", "veil", "cowl", "bare"}
CARRIES = {"lantern", "staff", "crook", "basket", "bundle", "none"}
BODIES = {"cloak", "robe", "dress", "coat", "small"}
START_FLAGS = set()          # flags the game itself sets (see Night.cs)
GAME_FLAGS = {"tithe_paid", "tithe_missed"}

problems, callers, news, epilogue, truths = [], [], [], [], []
def bad(where, what): problems.append(f"{where}: {what}")

for path in sorted(glob.glob(os.path.join(ROOT, "Callers", "callers_*.json"))):
    name = os.path.basename(path)
    try:
        d = json.load(open(path, encoding="utf-8"))
    except Exception as e:
        bad(name, f"not valid JSON: {e}")
        continue
    for c in d.get("callers", []):
        c["_file"] = name
        callers.append(c)
    truths += [dict(t, _file=name) for t in d.get("truths", [])]
    news += [dict(n, _file=name) for n in d.get("news", [])]
    epilogue += [dict(n, _file=name) for n in d.get("epilogue", [])]

def text_ok(where, s, limit):
    words = len(s.split())
    if words > limit: bad(where, f"{words} words (limit {limit}): {s[:50]}...")
    if "—" in s or "–" in s: bad(where, "has a dash; use commas, colons or full stops")
    if "!" in s: bad(where, "has an exclamation mark")
    if re.search(r"\b(missus|goodwife|mistress|madam|sir)\b", s, re.I): bad(where, "addresses the player with a gendered word")

seen, sets, needs = {}, set(GAME_FLAGS), set()
for c in callers:
    w = f'{c["_file"]} {c.get("id", "?")}'
    for k in ("id", "night", "order", "name", "says", "asks", "endings"):
        if k not in c: bad(w, f'missing "{k}"')
    if c.get("id") in seen: bad(w, f'id also used in {seen[c["id"]]}')
    seen[c.get("id")] = c["_file"]
    look = c.get("look", {})
    if look.get("head", "hood") not in HEADS: bad(w, f'unknown head "{look.get("head")}"')
    if look.get("carries", "none") not in CARRIES: bad(w, f'unknown carries "{look.get("carries")}"')
    if "body" in look and look["body"] not in BODIES: bad(w, f'unknown body "{look.get("body")}"')
    if not 2 <= len(c.get("says", [])) <= 4: bad(w, "says should be two to four lines")
    for s in c.get("says", []): text_ok(w + " says", s, 30)
    text_ok(w + " asks", c.get("asks", ""), 16)
    if c.get("kind") == "pedlar":
        continue
    whens, covered = [], set()
    for e in c.get("endings", []):
        for k in ("when", "text"):
            if k not in e: bad(w, f'an ending is missing "{k}"')
        text_ok(w + f' ending {e.get("when")}', e.get("text", ""), 60)
        if not -3 <= e.get("goodwill", 0) <= 2: bad(w, f'goodwill {e.get("goodwill")} out of range in {e.get("when")}')
        if e.get("reputation", 0) not in (0, 1): bad(w, f'reputation must be 0 or 1 in {e.get("when")}')
        sets.update(e.get("sets", []))
        new = False
        for k in e.get("when", []):
            if k in ("any", "none", "great"): pass
            elif k.startswith("branch:"):
                if k[7:] not in BRANCHES: bad(w, f'unknown branch "{k}"')
            elif k not in NAMES: bad(w, f'unknown potion "{k}"')
            if k not in covered: new = True
            covered.add(k)
        if not new: bad(w, f'ending {e.get("when")} can never be reached')
        whens += e.get("when", [])
    if "any" not in whens: bad(w, 'no "any" ending')
    if "none" not in whens: bad(w, 'no "none" ending')
    if whens and whens[-1] != "none" and "none" in whens and whens.index("any") < len(whens) - 2 and whens.index("any") < whens.index("none") - 0:
        after_any = [k for k in whens[whens.index("any") + 1:] if k != "none"]
        if after_any: bad(w, f'endings after "any" can never be reached: {after_any}')
    needs.update(c.get("requires", []) + c.get("forbids", []))
for n in news + epilogue:
    needs.update(n.get("requires", []) + n.get("forbids", []))
    text_ok(f'{n["_file"]} news/epilogue', n.get("text", ""), 70)

# what callers say under Truth (callers_truths.json)
ids = {c.get("id") for c in callers}
told = set()
for t in truths:
    if t.get("id") not in ids: bad(t["_file"], f'a truth for "{t.get("id")}", who is no caller')
    told.add(t.get("id"))
    for line in t.get("says", []): text_ok(f'{t["_file"]} truth of {t.get("id")}', line, 36)
for c in callers:
    if c.get("kind") != "pedlar" and c.get("id") not in told: bad(f'{c["_file"]} {c.get("id")}', "has no line for Truth at the hatch (callers_truths.json)")

# two callers in one slot whose conditions don't exclude each other
for i, a in enumerate(callers):
    for b in callers[i + 1:]:
        if (a.get("night"), a.get("order")) != (b.get("night"), b.get("order")): continue
        excl = set(a.get("requires", [])) & set(b.get("forbids", [])) or set(b.get("requires", [])) & set(a.get("forbids", []))
        if not excl: bad(f'{a.get("id")} and {b.get("id")}', f'both can knock on night {a.get("night")}, order {a.get("order")}')
for f in sorted(needs - sets):
    bad("flags", f'"{f}" is required or forbidden somewhere but nothing sets it')

by_night = {}
for c in callers: by_night.setdefault(c.get("night"), []).append(c.get("id"))
print("callers by night:", {k: by_night[k] for k in sorted(by_night, key=lambda x: (x is None, x))})
print(f"{len(callers)} callers, {sum(len(c.get('endings', [])) for c in callers)} endings, {len(news)} news, {len(epilogue)} epilogue lines, {len(sets)} flags")
if problems:
    print(f"\n{len(problems)} problems:")
    for p in problems: print("  -", p)
    sys.exit(1)
print("all good")
