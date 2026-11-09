#!/usr/bin/env python3
"""Check what E.W.'s book says (unity/Assets/Simples/Scripts/Night/Grimoire.cs) against the data.

    python3 tools/alchemy/check_grimoire.py

The book's claims are listed here by hand: each potion's square as the book gives it (True/False: whether the
book means it to be right), and each recipe. If potions.json or plants.json change, run this, then mend the
book's pages and this list together.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from exact import plants as load_plants, potions as load_potions, place, brew_square, name as square_name, COLS

plants = load_plants()
potions = {p["name"]: p for p in load_potions()}

def lands(recipe):
    return square_name(brew_square(*[place(plants[pl], pa) for pl, pa in recipe]))

C, F, D, T, K, S = "Calcination", "Fermentation", "Distillation", "Trituration", "Decoction", "Sublimation"
RECIPES = {
    "Sleep": [("Mandrake", D), ("Belladonna", D), ("Vervain", F)],
    "Healing": [("Mandrake", D), ("Mandrake", K), ("Belladonna", T)],
    "Boldness": [("Wolfsbane", C), ("Yarrow", F), ("Fern", F)],
    "Invisibility": [("Wolfsbane", F), ("Vervain", F), ("Yarrow", F)],      # the first rhyme
    "Charm": [("Mandrake", D), ("Belladonna", D), ("Fern", D)],             # the second
    "Poison": [("Mandrake", T), ("Belladonna", T), ("Vervain", T)],         # the third
    "Strength": [("Mandrake", C), ("Mandrake", D), ("Mandrake", S)],
    "Melting": [("Belladonna", C), ("Wolfsbane", C), ("Yarrow", C)],
    "Animation": [("Mandrake", C), ("Wolfsbane", C), ("Yarrow", C)],
    "Visions": [("Belladonna", D), ("Fern", D), ("Fern", S)],
    "Animal Speech": [("Mandrake", C), ("Mandrake", D), ("Mandrake", T)],
    "Youth": [("Mandrake", D), ("Mandrake", T), ("Belladonna", T)],
}
SQUARES = {  # what the book says, and whether it is meant to be right
    "Burning": ("M20", True), "Exorcism": ("K19", True), "Luck": ("N6", True), "Cleansing": ("M9", True),
    "Levitation": ("S13", False), "Truth": ("T11", True), "Forgetting": ("R11", True),
    "Strength": ("H11", True), "Protection": ("F11", True), "Petrification": ("G14", True),
    "Gluing": ("I16", True), "Night Vision": ("Q16", False), "Silence": ("S19", True), "Visions": ("T9", True),
    "Growth": ("J10", False), "Animal Speech": ("G9", True), "Youth": ("I5", True), "Explosion": ("K21", True),
}
bad = 0
for name, recipe in RECIPES.items():
    got, want = lands(recipe), potions[name]["square"]
    if got != want:
        bad += 1
        print(f"RECIPE WRONG: {name} is at {want} but the book's recipe lands on {got}")
for name, (sq, right) in SQUARES.items():
    true = potions[name]["square"]
    if right and sq != true:
        bad += 1
        print(f"SQUARE WRONG: the book says {name} is at {sq}; it is at {true}")
    if not right:
        dc, dr = abs(COLS.index(sq[0]) - COLS.index(true[0])), abs(int(sq[1:]) - int(true[1:]))
        if (dc, dr) == (0, 0) or max(dc, dr) > 1:
            bad += 1
            print(f"A WRONG SQUARE MUST BE ONE STEP OFF: {name} is at {true}, the book says {sq}")
print("the book is as intended" if not bad else f"{bad} problems")
sys.exit(1 if bad else 0)
