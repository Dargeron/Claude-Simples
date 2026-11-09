"""The Table's arithmetic, done exactly (in tenths), as the game does it.

Element values have one decimal, so an Ingredient's place is a whole number of tenths, and a brew's point
(the average of three) is a whole number of thirtieths. About one brew in twenty lands exactly on the line
between two squares; float rounding would then choose at random. The rule, here and in AlchemyData.SquareOf:
**a point on a line belongs to the lower square** (toward Water, toward Earth).

    from exact import ingredients, brew_square, name
"""
import json, os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "unity", "Assets", "Simples", "Data")
COLS = "ABCDEFGHIJKLMNOPQRSTUVWXY"
PATHS = ["Calcination", "Fermentation", "Distillation", "Trituration", "Decoction", "Sublimation"]

def plants():
    return {p["name"]: p for p in json.load(open(os.path.join(ROOT, "plants.json")))["plants"]}

def potions():
    return json.load(open(os.path.join(ROOT, "potions.json")))["potions"]

def place(plant, path):
    """An Ingredient's point, in tenths: (x = Air - Earth, y = Fire - Water)."""
    f, w, a, e = (int(round(plant[k] * 10)) for k in ("fire", "water", "air", "earth"))
    return {"Calcination": (-e, f), "Fermentation": (a, f), "Distillation": (a, -w), "Trituration": (-e, -w),
            "Decoction": (0, f - w), "Sublimation": (a - e, 0)}[path]

def token_square(pt):
    """The square stamped on a token at pt (tenths): (col, row), 0-based."""
    return ((pt[0] + 124) // 10, (pt[1] + 124) // 10)

def brew_square(a, b, c):
    """The square a brew of three Ingredients (points in tenths) lands on: (col, row), 0-based."""
    return ((a[0] + b[0] + c[0] + 374) // 30, (a[1] + b[1] + c[1] + 374) // 30)

def name(sq):
    return COLS[sq[0]] + str(sq[1] + 1) if 0 <= sq[0] < 25 and 0 <= sq[1] < 25 else "off the grid"

def ingredients(names=None):
    """[((plant, path), point)] for the named plants (default: all in plants.json)."""
    P = plants()
    return [((n, k), place(P[n], k)) for n in (names or P) for k in PATHS]
