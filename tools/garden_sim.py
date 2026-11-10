#!/usr/bin/env python3
"""Balance simulator for the garden (docs/DIRECTION.md, "The garden").

It reads the numbers from `class Rules` in Game.cs (so it follows the game when they change),
reproduces Garden.Grow (unity/Assets/Simples/Scripts/Alchemy/Garden.cs) exactly, and plays the chapter
(Rules.LastNight nights) with four player policies, many runs each.

    python3 tools/garden_sim.py                    # 3000 runs per policy
    python3 tools/garden_sim.py --runs 10000 --seed 7
    python3 tools/garden_sim.py --set VigourMax=6 --set DryPerDay=0.3   # try numbers without editing Game.cs

Words used below:
  available  the cuttings on the plants at dusk (the sum of the bearing plants' parts)
  taken      the cuttings the player really cut that night (a policy that leaves a part on takes fewer)

What it leaves out: the candle (a calcination for ash costs a notch; walking to the bucket costs nothing
here), the can's contents at the start of the chapter (empty), and the dawn after the last night
(the epilogue follows it, so its growth never matters).
"""
import argparse
import math
import random
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GAME_CS = ROOT / "unity/Assets/Simples/Scripts/Night/Game.cs"

# From Garden.cs (Start and Liking). Kept here by hand: they change rarely and are not tuning numbers.
START = ["Mandrake", "", "Belladonna", "", "Wolfsbane", "", "Vervain", "", "Yarrow", "Fern"]
DRY = {"Mandrake", "Yarrow", "Henbane", "Rue"}
WET_LOVERS = {"Fern", "Wolfsbane"}
FIRST_RECIPE = ["Wolfsbane", "Vervain", "Yarrow"]   # the first lesson's three plants
SOWN, SPROUT, BEARING = 0, 1, 2


def load_rules(overrides):
    text = GAME_CS.read_text()
    m = re.search(r"class\s+Rules\s*\{", text)
    if not m:
        sys.exit("class Rules not found in Game.cs")
    i, depth = m.end(), 1
    while depth and i < len(text):
        depth += {"{": 1, "}": -1}.get(text[i], 0)
        i += 1
    body = text[m.end():i]
    rules = {}
    for decl in re.finditer(r"const\s+(?:int|float)\s+([^;]+);", body):
        for name, val in re.findall(r"(\w+)\s*=\s*(-?[\d.]+)f?", decl.group(1)):
            rules[name] = float(val) if "." in val else int(val)
    for kv in overrides:
        k, v = kv.split("=")
        rules[k] = float(v) if "." in v else int(v)
    need = "VigourStart VigourNew VigourMax LikesDry LikesMoist LikesWet WetTolerance WetFar DryPerDay SproutWet " \
           "PourPerSecond CanPerSecond FedBonus LastNight CandleNotches StationCost BrewCost".split()
    missing = [n for n in need if n not in rules]
    if missing:
        sys.exit("missing in Rules: " + ", ".join(missing))
    return rules


class Pot:
    __slots__ = ("plant", "stage", "vigour", "wet", "parts", "seed", "fed")

    def __init__(self, plant, R):
        self.plant = plant
        self.stage = SOWN if plant == "" else BEARING
        self.vigour = R["VigourStart"]
        self.wet = 0.35 if plant == "" else liking(plant, R)
        self.parts = 0 if plant == "" else self.vigour
        self.seed = False
        self.fed = False


def liking(plant, R):
    if plant in DRY:
        return R["LikesDry"]
    if plant in WET_LOVERS:
        return R["LikesWet"]
    return R["LikesMoist"]


def mood(p, R):
    d = p.wet - liking(p.plant, R)
    if abs(d) <= R["WetTolerance"]:
        return "content"
    if d < 0:
        return "parched" if d < -R["WetFar"] else "thirsty"
    return "sodden" if d > R["WetFar"] else "wet"


def grow(pots, R, stats):
    """Garden.Grow, in its order: judge the mood on the wetness at dawn, then dry the soil, then reset parts."""
    for p in pots:
        if p.plant == "":
            continue
        if p.stage < BEARING:
            if p.wet >= R["SproutWet"]:
                p.stage += 1
                if p.stage == BEARING:
                    p.vigour = R["VigourNew"]
        else:
            m = mood(p, R)
            stripped = p.parts <= 0
            delta = (1 + (R["FedBonus"] if p.fed else 0) if m == "content" else -1 if m in ("parched", "sodden") else 0) \
                + (-1 if stripped else 0)
            p.vigour = max(1, min(R["VigourMax"], p.vigour + delta))
            if p.vigour <= 1:
                stats["hit1"] = True
            if p.vigour >= R["VigourMax"]:
                stats["hitmax"] = True
            if p.vigour >= R["VigourMax"] and m == "content" and not p.seed:
                p.seed = True
                stats["seeds"] += 1
        p.wet = max(0.0, min(1.0, p.wet) - R["DryPerDay"])
        p.fed = False
        p.parts = p.vigour if p.stage == BEARING else 0


class Can:
    """WateringCan: a full can is 1/CanPerSecond seconds of pouring; ash is stirred in at a fill."""

    def __init__(self, R):
        self.R, self.level, self.fed, self.fills, self.seconds = R, 0.0, False, 0, 0.0

    def fill(self, ash):
        self.level, self.fills = 1.0, self.fills + 1
        if ash[0] > 0 and not self.fed:
            ash[0] -= 1
            self.fed = True

    def pour(self, pot, seconds, ash, use_ash=True):
        R = self.R
        while seconds > 1e-9:
            if self.level <= 0:
                self.fill(ash if use_ash else [0])
            amount = min(self.level, R["CanPerSecond"] * seconds)
            used = amount / R["CanPerSecond"]
            self.level -= amount
            self.seconds += used
            seconds -= used
            pot.wet = min(1.1, pot.wet + used * R["PourPerSecond"])
            if self.fed:
                pot.fed = True
            if self.level <= 1e-9:
                self.level, self.fed = 0.0, False


# ---------------------------------------------------------------- policies

def cut_bare(pots):
    n = 0
    for p in pots:
        if p.stage == BEARING:
            n += p.parts
            p.parts = 0
    return n


def cut_leave_one(pots, rng, share=1.0):
    n = 0
    for p in pots:
        if p.stage != BEARING or p.parts <= 0:
            continue
        keep = 1 if rng.random() < share else 0
        n += p.parts - keep
        p.parts = keep
    return n


def water_to(p, can, aim_error, rng, R, ash, only_up=True):
    aim = liking(p.plant, R) + rng.uniform(-aim_error, aim_error)
    need = aim - p.wet
    if need > 0:
        can.pour(p, need / R["PourPerSecond"], ash)


def night_careless(pots, rng, R, st):
    n = cut_bare(pots)
    for p in rng.sample(pots, rng.randint(0, 3)):
        p.wet = min(1.1, p.wet + R["PourPerSecond"] * rng.uniform(0.5, 3.0))
    return n


def night_greedy(pots, rng, R, st):
    n = cut_bare(pots)
    for p in pots:
        if p.stage == BEARING:
            p.wet = max(p.wet, liking(p.plant, R))
    return n


def night_average(pots, rng, R, st):
    can = Can(R)
    for p in pots:
        if p.stage == BEARING:
            water_to(p, can, 0.15, rng, R, [0])
    return cut_leave_one(pots, rng, 0.5)


def night_careful(pots, rng, R, st):
    night, can, ash = st["night"], st["can"], st["ash"]
    # seeds out of the saucers, and into empty pots (only if they would bear before the thaw)
    for p in pots:
        if p.seed:
            p.seed = False
            st["held"].append(p.plant)
    if night + 2 <= R["LastNight"]:
        for p in pots:
            if p.plant == "" and st["held"]:
                p.plant, p.stage, p.vigour, p.parts, p.seed = st["held"].pop(), SOWN, R["VigourNew"], 0, False
    # the furnace's ash: stir it into the can at the bucket before the first pot that can use it
    ash[0] += 1
    before = can.seconds
    if ash[0] > 0 and not can.fed:
        can.fill(ash)
    # the weakest bearing plants first: they gain most from the ash; plants at full vigour last
    order = sorted((p for p in pots if p.plant != ""),
                   key=lambda p: (p.stage != BEARING and 0 or 1, p.vigour >= R["VigourMax"], p.vigour))
    for p in order:
        if p.stage == BEARING:
            water_to(p, can, 0.05, rng, R, ash)
        else:   # a seed in the ground: keep the soil damp
            aim = max(0.3, R["SproutWet"] + 0.15) + rng.uniform(-0.05, 0.05)
            if aim > p.wet:
                can.pour(p, (aim - p.wet) / R["PourPerSecond"], ash)
    st["pour"] = can.seconds - before
    return cut_leave_one(pots, rng, 1.0)


POLICIES = [("careless", night_careless), ("greedy", night_greedy), ("average", night_average), ("careful", night_careful)]


def play(policy, R, rng):
    pots = [Pot(s, R) for s in START]
    stats = {"seeds": 0, "hit1": False, "hitmax": False}
    st = {"can": Can(R), "ash": [0], "held": [], "night": 0, "pour": 0.0}
    avail, taken, pour, recipe_ok, kinds = [], [], [], True, []
    for night in range(1, R["LastNight"] + 1):
        st["night"] = night
        bearing = [p for p in pots if p.stage == BEARING and p.parts > 0]
        avail.append(sum(p.parts for p in bearing))
        names = {p.plant for p in bearing}
        kinds.append(len(names))
        if night == 1 and not all(n in names for n in FIRST_RECIPE):
            recipe_ok = False
        taken.append(policy(pots, rng, R, st))
        pour.append(st["pour"])
        if night < R["LastNight"]:
            grow(pots, R, stats)
    return avail, taken, pour, stats, recipe_ok, min(kinds), st["can"].fills


def mean(xs):
    return sum(xs) / len(xs) if xs else 0.0


def run(R, runs, seed):
    out = {}
    for name, pol in POLICIES:
        rng = random.Random(seed)
        A, T, P, S, H1, HM, OK, K, F = [], [], [], [], 0, 0, 0, 0, []
        for _ in range(runs):
            a, t, po, s, ok, k, fills = play(pol, R, rng)
            A.append(a), T.append(t), P.append(po), S.append(s["seeds"])
            H1 += s["hit1"]
            HM += s["hitmax"]
            OK += ok
            K += k >= 3
            F.append(fills)
        nights = R["LastNight"]
        out[name] = dict(
            avail=[mean([r[i] for r in A]) for i in range(nights)],
            taken=[mean([r[i] for r in T]) for i in range(nights)],
            pour=[mean([r[i] for r in P]) for i in range(nights)],
            pour_p90=[sorted(r[i] for r in P)[int(runs * 0.9)] for i in range(nights)],
            seeds=mean(S), hit1=H1 / runs, hitmax=HM / runs, recipe=OK / runs, kinds3=K / runs,
            taken_runs=[sum(r) for r in T], avail_runs=[sum(r) for r in A], fills=mean(F))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", type=int, default=3000)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--set", action="append", default=[], metavar="Name=value", help="override a Rules number")
    a = ap.parse_args()
    R = load_rules(a.set)
    N = R["LastNight"]
    res = run(R, a.runs, a.seed)

    print("Rules (from Game.cs%s):" % (", with overrides" if a.set else ""))
    print("  " + "  ".join("%s=%g" % (k, R[k]) for k in
                           "VigourStart VigourNew VigourMax LikesDry LikesMoist LikesWet WetTolerance WetFar DryPerDay "
                           "SproutWet PourPerSecond CanPerSecond FedBonus LastNight".split()))
    print("%d runs per policy, %d nights, ten pots (six bearing, four empty)\n" % (a.runs, N))

    head = "%-9s" % "" + "".join("%7s" % ("n%d" % i) for i in range(1, N + 1)) + "%8s" % "total"
    for key, title in (("avail", "Cuttings available at dusk (mean)"), ("taken", "Cuttings taken (mean)")):
        print(title)
        print(head)
        for name, _ in POLICIES:
            v = res[name][key]
            print("%-9s" % name + "".join("%7.1f" % x for x in v) + "%8.1f" % sum(v))
        print()
    print("%-9s%8s%9s%9s%11s" % ("", "seeds", "vig=1", "vig=max", "recipe n1"))
    for name, _ in POLICIES:
        r = res[name]
        print("%-9s%8.2f%8.0f%%%8.0f%%%10.0f%%" % (name, r["seeds"], r["hit1"] * 100, r["hitmax"] * 100, r["recipe"] * 100))
    print("  (seeds: mean seeds set per chapter; vig=1: share of runs where a bearing plant fell to vigour 1;"
          "\n   vig=max: share where a plant reached VigourMax; recipe n1: the first recipe's three plants all had a part)\n")

    c = res["careful"]
    print("Pouring, careful policy (seconds a night, summed over pots; a full can is %.0f s)" % (1 / R["CanPerSecond"]))
    print(head.replace("total", "mean"))
    print("%-9s" % "mean" + "".join("%7.1f" % x for x in c["pour"]) + "%8.1f" % mean(c["pour"]))
    print("%-9s" % "90th pct" + "".join("%7.1f" % x for x in c["pour_p90"]))
    print("  can fills per chapter: %.1f\n" % c["fills"])

    # verdict
    ratio_t = sum(c["taken"]) / sum(res["careless"]["taken"])
    ratio_a = sum(c["avail"]) / sum(res["careless"]["avail"])
    g_t, c_t = sum(res["greedy"]["taken"]), sum(c["taken"])
    pour_mean = max(c["pour"][1:] or c["pour"])
    pour_ok = pour_mean <= 15.0
    ok1 = 1.3 <= ratio_t <= 1.7
    ok2 = g_t <= c_t
    ok3 = all(res[n]["recipe"] == 1.0 for n, _ in POLICIES)
    print("Verdict against the design intent")
    print("  [%s] careful / careless cuttings taken = %.2fx (target 1.3 to 1.7); on cuttings available = %.2fx"
          % ("ok " if ok1 else "NO ", ratio_t, ratio_a))
    print("  [%s] greedy taken %.1f vs careful taken %.1f over %d nights (greedy must not beat careful)"
          % ("ok " if ok2 else "NO ", g_t, c_t, N))
    print("      (greedy by cuttings available at dusk: %.1f, careful: %.1f)" % (sum(res["greedy"]["avail"]), sum(c["avail"])))
    print("  [%s] first recipe (%s) possible on night 1 for every policy in every run"
          % ("ok " if ok3 else "NO ", ", ".join(FIRST_RECIPE)))
    print("  [%s] careful pouring: worst night's mean %.1f s (target under about 15 s)" % ("ok " if pour_ok else "NO ", pour_mean))
    allok = ok1 and ok2 and ok3 and pour_ok
    print("\n" + ("All targets met." if allok else "Some targets are not met."))
    return 0 if allok else 1


if __name__ == "__main__":
    sys.exit(main())
