"""Give each of the 72 potions (docs/REGIONS.md) its square on the 25 x 25 Table, and check it can be brewed.

    python3 tools/alchemy/potions.py [out.json]     (default: unity/Assets/Simples/Data/potions.json)

Squares are (col, row), 0-based: col 0 = A at the Earth edge, row 0 = 1 at the Water edge; map x = col - 12,
y = row - 12. A potion lands where the average of three Ingredients falls (plants.py), optionally with one or
two of them doubled (the later tool that doubles an Ingredient's elements).

Placement rules:
- minor element branches: each potion sits toward the great branch it echoes;
- minor corners: near, middle and far along the line from the centre to the great corner;
- great branches: near (inner edge), middle, rim (outer edge);
- never on a region's two label rows (its centre row and the row below), never next to another potion;
- minor potions must brew from plain Ingredients; great near and middle with at most one doubled; rims with two.
"""
import itertools, json, math, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from plants import ingredients
from table25 import REGIONS, COLS

# branch -> (region x, y); potions in order. Minor element potions name the great branch they lean to;
# corners and great branches list near, middle, far/rim.
BRANCHES = {
    "Fire": (0, 1), "Air": (1, 0), "Water": (0, -1), "Earth": (-1, 0),
    "Spark": (-1, 1), "Light": (1, 1), "Mist": (1, -1), "Garden": (-1, -1),
    "Forgecraft": (-2, 2), "Spiritmancy": (-1, 2), "Destruction": (0, 2), "Heartcraft": (1, 2), "Stormcalling": (2, 2),
    "Transmutation": (-2, 1), "Kinetics": (2, 1), "Warding": (-2, 0), "Wordcraft": (2, 0),
    "Fleshcraft": (-2, -1), "Mentalism": (2, -1),
    "Wildcraft": (-2, -2), "Vitamancy": (-1, -2), "Arcanism": (0, -2), "Fatecraft": (1, -2), "Dreamweaving": (2, -2),
}
POTIONS = {
    # minor element branches: (name, effect, the great branch it leans toward)
    "Fire": [("Burning", "Sets things on fire.", "Destruction"), ("Boldness", "Fills the drinker with courage, or rage.", "Heartcraft"),
             ("Exorcism", "Drives out ghosts and spirits.", "Spiritmancy")],
    "Air": [("Levitation", "Makes the drinker float.", "Kinetics"), ("Truth", "The drinker can't lie.", "Wordcraft"),
            ("Forgetting", "Makes the drinker forget.", "Mentalism")],
    "Water": [("Healing", "Heals wounds and sickness.", "Vitamancy"), ("Luck", "Brings good luck.", "Fatecraft"),
              ("Cleansing", "Washes away spells, curses and poisons.", "Arcanism")],
    "Earth": [("Petrification", "Turns flesh to stone, a little (stone skin) or all the way.", "Transmutation"),
              ("Protection", "Protects from harm.", "Warding"), ("Strength", "Gives great strength.", "Fleshcraft")],
    # minor corners and great branches: near, middle, far (rim)
    "Spark": [("Gluing", "Makes things stick together."), ("Melting", "Melts metal and stone."), ("Animation", "Brings objects to life.")],
    "Light": [("Night Vision", "Lets the drinker see in the dark."), ("Silence", "Takes away all sound."), ("Invisibility", "Makes the drinker invisible.")],
    "Mist": [("Sleep", "Puts the drinker to sleep."), ("Charm", "Makes the drinker irresistible."), ("Visions", "Fills the mind with visions.")],
    "Garden": [("Growth", "Makes things grow and be fertile."), ("Animal Speech", "Lets the drinker talk with animals."), ("Poison", "Poisons the drinker.")],
    "Transmutation": [("Conjuring", "Creates an object out of nothing."), ("Transformation", "Turns one thing into another."), ("Gold", "Turns lead into gold.")],
    "Warding": [("Fireproof", "Fire can't burn the drinker."), ("Sealing", "Seals anything shut for good."), ("Binding", "Imprisons any being, even a god.")],
    "Fleshcraft": [("Enlargement", "Makes the drinker huge."), ("Shapeshifting", "Turns the drinker into someone or something else."), ("Monstrosity", "Turns the drinker into a monster.")],
    "Kinetics": [("Swiftness", "Makes the drinker incredibly fast."), ("Flight", "Lets the drinker fly."), ("Teleportation", "Takes the drinker anywhere, instantly.")],
    "Wordcraft": [("Tongues", "Lets the drinker speak every language."), ("Oath", "Binds the drinker to a promise, on pain of death."), ("Wish", "Whatever the drinker says aloud comes true.")],
    "Mentalism": [("Mind Reading", "Lets the drinker hear thoughts."), ("Illusion", "Makes others see what isn't there."), ("Domination", "Enslaves the drinker's will.")],
    "Vitamancy": [("Youth", "Makes the drinker young again."), ("Plague", "Spreads a deadly sickness."), ("Resurrection", "Brings the dead back to life.")],
    "Fatecraft": [("Curse", "Brings misfortune."), ("Prophecy", "Shows the future."), ("Time Reversal", "Turns back time.")],
    "Arcanism": [("Magic Sight", "Shows all magic."), ("Permanence", "Makes another potion's effect permanent."), ("Antimagic", "Ends all magic in the land.")],
    "Heartcraft": [("Fear", "Fills the drinker with terror."), ("Love", "Makes the drinker fall in love."), ("Devotion", "Makes everyone willing to die for the drinker.")],
    "Destruction": [("Explosion", "Explodes with great force."), ("Firestorm", "A fire nothing can put out."), ("Annihilation", "Unmakes anything completely.")],
    "Spiritmancy": [("Séance", "Lets the drinker speak with the dead."), ("Soul Transfer", "Moves a soul into another body."), ("Summoning", "Summons a demon, or the Devil himself.")],
    "Forgecraft": [("Artifact", "Turns any object into a magic artifact."), ("Golem", "Creates a servant of clay or iron."), ("Necromancy", "Grants control over the dead.")],
    "Stormcalling": [("Weather", "Changes the weather."), ("Lightning", "Calls down lightning."), ("Skyfire", "Brings fire down from the sky.")],
    "Dreamweaving": [("Endless Sleep", "A sleep no one can wake from."), ("Disguise", "Makes the drinker look like someone else."), ("Madness", "Drives the drinker mad.")],
    "Wildcraft": [("Thorns", "Raises a wall of thorns."), ("Beast Calling", "Calls the beasts of the forest."), ("Walking Forest", "Makes the forest rise and march.")],
}
DEPTHS = ["near", "middle", "far"]


def reach():
    """For every square, the fewest doubled Ingredients needed to land there, and how many plain brews do."""
    pts = np.array([q for _, q in ingredients()], float)
    combos = np.array(list(itertools.combinations(range(len(pts)), 3)))
    need = np.full((25, 25), 9)
    plain = np.zeros((25, 25), int)
    for doubled in (0, 1, 2):
        for dset in itertools.combinations(range(3), doubled):
            p = pts[combos].copy()
            for d in dset:
                p[:, d] *= 2
            cen = p.mean(1)
            sq = np.floor(cen + 12.5).astype(int)
            ok = (sq >= 0).all(1) & (sq < 25).all(1)
            for c, r in sq[ok]:
                need[c, r] = min(need[c, r], doubled)
                if doubled == 0:
                    plain[c, r] += 1
    return need, plain


def region_centre(i, j):
    return np.array([5 * i + 12, 5 * j + 12], float)


def place(need, plain):
    taken = []
    out = []
    for branch, (i, j) in BRANCHES.items():
        c = region_centre(i, j)
        ring = max(abs(i), abs(j))
        for k, p in enumerate(POTIONS[branch]):
            name, effect = p[0], p[1]
            if ring == 1 and (i == 0 or j == 0):
                gi, gj = BRANCHES[p[2]]
                v = region_centre(gi, gj) - c
                target = c + 1.7 * v / np.linalg.norm(v)
                depth, limit = "toward " + p[2], 0
            else:
                out_dir = np.array([i, j], float)
                if ring == 2 and (i == 0 or j == 0 or abs(i) != abs(j)):
                    out_dir = np.array([np.sign(i) if abs(i) == 2 else 0, np.sign(j) if abs(j) == 2 else 0], float)
                out_dir /= np.linalg.norm(out_dir)
                t = {0: -1.7, 1: 0.6, 2: 1.9}[k]
                # a little sideways too, so the three don't stand in a line
                side = np.array([-out_dir[1], out_dir[0]]) * {0: 0.9, 1: -1.0, 2: 0.6}[k]
                target = c + t * out_dir + side
                depth = DEPTHS[k] if ring == 1 else ["near", "middle", "rim"][k]
                limit = 0 if ring == 1 else (1 if k < 2 else 2)
            best = None
            for lim in range(limit, 3):                     # relax only if nothing fits
              if best is not None:
                  break
              for col in range(5 * i + 10, 5 * i + 15):
                for row in range(5 * j + 10, 5 * j + 15):
                    ly = row - (5 * j + 12)
                    if ly in (0, -1):                       # the region's label rows
                        continue
                    if any(max(abs(col - a), abs(row - b)) <= 1 for a, b in taken):
                        continue
                    if need[col, row] > lim:
                        continue
                    d = math.hypot(col - target[0], row - target[1])
                    if best is None or d < best[0]:
                        best = (d, col, row)
            if best is None:
                raise SystemExit(f"no square for {name} in {branch}")
            _, col, row = best
            taken.append((col, row))
            out.append({"name": name, "effect": effect, "branch": branch, "ring": ring, "depth": depth,
                        "square": f"{COLS[col]}{row + 1}", "col": col, "row": row,
                        "doubledNeeded": int(need[col, row]), "plainBrews": int(plain[col, row])})
    return out


if __name__ == "__main__":
    dst = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "..", "unity", "Assets", "Simples", "Data", "potions.json")
    need, plain = reach()
    pots = place(need, plain)
    json.dump({"note": "The 72 potions and their squares on the Alchemy Table (docs/REGIONS.md). col 0 = A, row 0 = 1; "
                       "doubledNeeded = fewest doubled Ingredients that reach the square with the ten prototype plants. "
                       "Made by tools/alchemy/potions.py.", "potions": pots}, open(dst, "w"), indent=1, ensure_ascii=False)
    for b in BRANCHES:
        row = [p for p in pots if p["branch"] == b]
        print(f"{b:13s} " + "  ".join(f"{p['name']} {p['square']} ({p['doubledNeeded']}d,{p['plainBrews']})" for p in row))
