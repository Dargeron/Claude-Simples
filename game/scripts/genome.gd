class_name Genome
extends RefCounted
## Species genomes and the rule set that grows a plant tree from them.
## The same genome will later draw the engraving in the herbal.

static var SPECIES := {
	"lace": {
		"label": "Lady's Lace", "latin": "Simplex daucoides", "seed": 11,
		"nodes": 6, "internode": 46.0, "taper": 0.88, "stem_w": 5.0, "curve": 0.035,
		"branch_depth": 2, "branch_prob": 0.75, "branch_angle": 30.0, "branch_scale": 0.6, "phyllo": "alternate",
		"leaf": {"shape": "fern", "len": 54.0, "width": 0.5, "lobes": 4, "serr": 0.0},
		"leaf_color": Color("6f8f45"), "stem_color": Color("6a7f3c"),
		"flower": {"type": "umbel", "size": 34.0, "rays": 9, "color": Color("f3eee0"), "heart": Color("5b2442")},
		"hairy": true, "spots": false,
	},
	"sage": {
		"label": "Moon Sage", "latin": "Simplex lunaria", "seed": 27,
		"nodes": 7, "internode": 34.0, "taper": 0.93, "stem_w": 4.5, "curve": 0.02,
		"branch_depth": 1, "branch_prob": 0.85, "branch_angle": 26.0, "branch_scale": 0.72, "phyllo": "opposite",
		"leaf": {"shape": "ovate", "len": 40.0, "width": 0.62, "lobes": 0, "serr": 0.0},
		"leaf_color": Color("8ea58c"), "stem_color": Color("77866a"),
		"flower": {"type": "spike", "size": 11.0, "color": Color("a495e0")},
		"square": true, "cutting": true,
	},
	"bell": {
		"tender": true, "label": "Fever Bell", "latin": "Simplex febrifuga", "seed": 5,
		"nodes": 6, "internode": 52.0, "taper": 0.86, "stem_w": 5.5, "curve": 0.09,
		"branch_depth": 2, "branch_prob": 0.98, "branch_angle": 36.0, "branch_scale": 0.7, "phyllo": "alternate",
		"leaf": {"shape": "serrate", "len": 54.0, "width": 0.56, "lobes": 0, "serr": 0.16},
		"leaf_color": Color("4f7d3d"), "stem_color": Color("5a6e33"),
		"flower": {"type": "bell", "size": 17.0, "color": Color("e9b24b"), "lobes": 5},
	},
	"lion": {
		"tender": true, "label": "Lion's Tongue", "latin": "Simplex leonina", "seed": 41,
		"nodes": 7, "internode": 40.0, "taper": 0.9, "stem_w": 5.0, "curve": 0.03,
		"branch_depth": 1, "branch_prob": 0.6, "branch_angle": 24.0, "branch_scale": 0.66, "phyllo": "alternate",
		"leaf": {"shape": "lanceolate", "len": 58.0, "width": 0.32, "lobes": 0, "serr": 0.1},
		"leaf_color": Color("5c7f3a"), "stem_color": Color("7a5a32"),
		"flower": {"type": "tube", "size": 20.0, "color": Color("d8572a"), "lip": Color("f2a24a"), "tubes": 6},
	},
	"knit": {
		"label": "Knitbone", "latin": "Simplex symphytum", "seed": 61,
		"nodes": 5, "internode": 42.0, "taper": 0.9, "stem_w": 6.0, "curve": 0.03,
		"branch_depth": 1, "branch_prob": 0.5, "branch_angle": 28.0, "branch_scale": 0.62, "phyllo": "alternate",
		"leaf": {"shape": "lanceolate", "len": 78.0, "width": 0.42, "lobes": 0, "serr": 0.0},
		"leaf_color": Color("5b7a3a"), "stem_color": Color("66804a"),
		"flower": {"type": "bell", "size": 14.0, "color": Color("8a5aa8"), "lobes": 5},
		"hairy": true,
	},
	"cham": {
		"label": "Mother's Daisy", "latin": "Simplex chamaemelum", "seed": 73,
		"nodes": 5, "internode": 28.0, "taper": 0.9, "stem_w": 3.5, "curve": 0.04,
		"branch_depth": 2, "branch_prob": 0.9, "branch_angle": 32.0, "branch_scale": 0.7, "phyllo": "alternate",
		"leaf": {"shape": "fern", "len": 32.0, "width": 0.5, "lobes": 6, "serr": 0.0},
		"leaf_color": Color("7a9a4a"), "stem_color": Color("7a8e4c"),
		"flower": {"type": "daisy", "size": 13.0, "color": Color("fbfbf4"), "heart": Color("f2c230")},
	},
	"mint": {
		"label": "Brookmint", "latin": "Simplex aquatica", "seed": 83,
		"nodes": 6, "internode": 30.0, "taper": 0.92, "stem_w": 4.0, "curve": 0.03,
		"branch_depth": 1, "branch_prob": 0.7, "branch_angle": 30.0, "branch_scale": 0.66, "phyllo": "opposite",
		"leaf": {"shape": "serrate", "len": 34.0, "width": 0.58, "lobes": 0, "serr": 0.12},
		"leaf_color": Color("5a8a4a"), "stem_color": Color("7a5a6a"),
		"flower": {"type": "spike", "size": 8.0, "color": Color("c8a0d8")},
		"square": true, "cutting": true,
	},
	"crocus": {
		"label": "Saffron Crocus", "latin": "Simplex crocata", "seed": 67, "foreign": true,
		"nodes": 3, "internode": 20.0, "taper": 0.9, "stem_w": 3.5, "curve": 0.01,
		"branch_depth": 1, "branch_prob": 0.8, "branch_angle": 14.0, "branch_scale": 0.85, "phyllo": "alternate",
		"leaf": {"shape": "lanceolate", "len": 78.0, "width": 0.085, "lobes": 0, "serr": 0.0},
		"leaf_color": Color("4f7e3e"), "stem_color": Color("d8d0c0"),
		"flower": {"type": "cup", "size": 25.0, "color": Color("a888d8"), "threads": Color("d63a18")},
	},
	"cap": {
		"label": "Meadow Cap", "latin": "Simplex campestris", "seed": 71, "fungus": true, "leafless": true,
		"nodes": 1, "internode": 30.0, "taper": 1.0, "stem_w": 10.0, "curve": 0.02,
		"branch_depth": 0, "branch_prob": 0.0, "branch_angle": 0.0, "branch_scale": 0.5, "phyllo": "alternate",
		"leaf": {"shape": "ovate", "len": 1.0, "width": 0.5, "lobes": 0, "serr": 0.0},
		"leaf_color": Color("e8e0d0"), "stem_color": Color("ece4d6"),
		"flower": {"type": "cap", "size": 24.0, "color": Color("eadfcc"), "gills": Color("c97a74"), "ring": true},
	},
	"willow": {
		"label": "Willow Bark", "latin": "Simplex salicina", "seed": 91, "tree": true,
		"nodes": 1, "internode": 40.0, "taper": 1.0, "stem_w": 14.0, "curve": 0.0,
		"branch_depth": 0, "branch_prob": 0.0, "branch_angle": 0.0, "branch_scale": 0.5, "phyllo": "alternate",
		"leaf": {"shape": "lanceolate", "len": 30.0, "width": 0.2, "lobes": 0, "serr": 0.0},
		"leaf_color": Color("8a9a6a"), "stem_color": Color("6e5a44"),
		"flower": {"type": "umbel", "size": 1.0, "rays": 1, "color": Color("8a9a6a")},
	},
	"ramsons": {
		"label": "Bear's Garlic", "latin": "Simplex ursina", "seed": 53, "wild": true,
		"nodes": 4, "internode": 30.0, "taper": 0.9, "stem_w": 4.0, "curve": 0.02,
		"branch_depth": 1, "branch_prob": 0.3, "branch_angle": 20.0, "branch_scale": 0.62, "phyllo": "alternate",
		"leaf": {"shape": "lanceolate", "len": 80.0, "width": 0.36, "lobes": 0, "serr": 0.0},
		"leaf_color": Color("5e9c40"), "stem_color": Color("7a9a52"),
		"flower": {"type": "umbel", "size": 30.0, "rays": 8, "color": Color("fbfbf4")},
	},
}

## What a crushed leaf smells of: the surest way to tell some twins apart.
const SMELL := {
	"lace": "Sweet, like a carrot pulled from the ground.",
	"lace2": "Musty. Like mice in a barn.",
	"sage": "Warm and resinous, a summer hillside.",
	"sage2": "Dusty. Like the inside of a church.",
	"bell": "Peppery, and a little like lemon peel.",
	"bell2": "Peppery. Something sour behind it.",
	"lion": "Honey, faintly.",
	"lion2": "Honey, faintly, and something rank under it.",
	"ramsons": "Garlic. There's no mistaking it.",
	"knit": "Like cucumber, and wet earth.",
	"knit2": "Bitter, faintly. Not much else.",
	"cham": "Apples. Sweet hay.",
	"cham2": "Rank. Like a wet dog.",
	"mint": "Mint, cold and clean. It clears the head.",
	"mint2": "Nothing at all. Green, like any weed.",
	"willow": "Bitter bark, and the river.",
	"crocus": "Hay and honey, and something like iron.",
	"cap": "Mushroom, earthy, and a little of almonds.",
	"cap2": "Faintly sweet. Pleasant, even.",
	"crocus2": "Hay, faintly. Nothing sweet in it.",
	"ramsons2": "Nothing much. Green, and cool.",
}

## What a leaf does thrown on the fire: [what you see, flame colour].
const FLAME := {
	"lace": ["It burns with a clean yellow flame.", Color(1.0, 0.85, 0.3)],
	"lace2": ["It burns green at the edges, and spits.", Color(0.5, 1.0, 0.4)],
	"sage": ["It smoulders, and the smoke is sweet.", Color(0.85, 0.8, 0.7)],
	"sage2": ["It flares up white and is gone at once.", Color(1.0, 1.0, 0.95)],
	"bell": ["It crackles, orange.", Color(1.0, 0.6, 0.2)],
	"bell2": ["It crackles, and a blue flame runs along it.", Color(0.4, 0.6, 1.0)],
	"lion": ["It burns quietly, like paper.", Color(1.0, 0.75, 0.35)],
	"lion2": ["It fizzes, and stinks.", Color(0.7, 0.9, 0.3)],
	"ramsons": ["It burns, and the room smells of garlic.", Color(1.0, 0.85, 0.45)],
	"ramsons2": ["It burns, and smells of nothing at all.", Color(1.0, 0.9, 0.6)],
	"knit": ["It won't catch. It steams and blackens.", Color(0.7, 0.7, 0.7)],
	"knit2": ["It catches at once, with a violet flame.", Color(0.75, 0.45, 1.0)],
	"cham": ["It flares, and smells of apples.", Color(1.0, 0.9, 0.4)],
	"cham2": ["It flares, and smells of wet dog.", Color(1.0, 0.85, 0.35)],
	"mint": ["It sizzles, and the smoke is cold in the nose.", Color(0.8, 1.0, 0.85)],
	"mint2": ["It sizzles. The smoke is only smoke.", Color(0.85, 0.85, 0.8)],
	"crocus": ["The red threads flash gold as they go.", Color(1.0, 0.8, 0.2)],
	"crocus2": ["A dull flame, and an acrid smoke.", Color(0.8, 0.5, 0.3)],
	"cap": ["It shrivels, and smells like supper.", Color(0.9, 0.65, 0.4)],
	"cap2": ["It shrivels, and the smoke is faintly sweet.", Color(0.95, 0.75, 0.55)],
	"willow": ["It burns slowly, with a bitter smoke.", Color(1.0, 0.6, 0.3)],
}

static func flame_of(id: String) -> Array:
	if FLAME.has(id):
		return FLAME[id]
	var g: Dictionary = SPECIES.get(id, {})
	if g.has("parents"):
		return FLAME.get(g.parents[0], ["It burns.", Color(1.0, 0.7, 0.3)])
	return ["It burns.", Color(1.0, 0.7, 0.3)]

## What a piece does dropped in a glass of water: [floats, the colour it
## gives the water (alpha: how much), what you notice]. Some twins differ
## here; some don't.
const WATER := {
	"lace": [true, Color(0.8, 0.88, 0.8, 0.0), "The water stays clear."],
	"lace2": [true, Color(0.5, 0.26, 0.62, 0.58), "A faint purple threads out of the cut end."],
	"sage": [true, Color(0.8, 0.85, 0.75, 0.08), "Tiny bubbles cling to the hairs."],
	"sage2": [true, Color(0.8, 0.85, 0.75, 0.08), "Tiny bubbles cling to the hairs."],
	"bell": [false, Color(0.92, 0.82, 0.3, 0.3), "The water yellows a little."],
	"bell2": [false, Color(0.92, 0.82, 0.3, 0.3), "The water yellows a little."],
	"lion": [true, Color(0.96, 0.95, 0.9, 0.35), "A thread of milk comes from the stem."],
	"lion2": [true, Color(0.56, 0.74, 0.3, 0.45), "A thread of milk, and the water greens."],
	"ramsons": [false, Color(0.8, 0.88, 0.8, 0.0), "The water smells of garlic."],
	"ramsons2": [false, Color(0.8, 0.88, 0.8, 0.0), "The water stays clear."],
	"knit": [false, Color(0.8, 0.86, 0.68, 0.3), "The water goes thick and slippery."],
	"knit2": [true, Color(0.8, 0.88, 0.8, 0.0), "The water stays thin and clear."],
	"cham": [true, Color(0.96, 0.86, 0.45, 0.3), "A pale gold creeps into the water."],
	"cham2": [true, Color(0.96, 0.86, 0.45, 0.3), "A pale gold creeps into the water."],
	"mint": [true, Color(0.8, 0.88, 0.8, 0.0), "The water smells cold and clean."],
	"mint2": [true, Color(0.8, 0.88, 0.8, 0.0), "The water stays clear."],
	"crocus": [false, Color(1.0, 0.74, 0.12, 0.62), "Gold bleeds out of it in slow streaks."],
	"crocus2": [false, Color(0.58, 0.44, 0.28, 0.32), "The water turns a dull brown."],
	"cap": [true, Color(0.58, 0.54, 0.48, 0.3), "The water greys a little."],
	"cap2": [true, Color(0.8, 0.88, 0.8, 0.0), "The water stays clear."],
	"willow": [false, Color(0.62, 0.4, 0.2, 0.5), "The water slowly turns the colour of tea."],
}

static func water_of(id: String) -> Array:
	if WATER.has(id):
		return WATER[id]
	var g: Dictionary = SPECIES.get(id, {})
	if g.has("parents"):
		return WATER.get(g.parents[0], [true, Color(0.8, 0.88, 0.8, 0.0), "The water stays clear."])
	return [true, Color(0.8, 0.88, 0.8, 0.0), "The water stays clear."]

## What a piece tastes of, chewed. Mostly the twins tell themselves apart
## here; the worst of them does not.
const TASTE := {
	"lace": "Sweet, like a young carrot.",
	"lace2": "Bitter, and it clings to the tongue.",
	"sage": "Warm and bitter, pleasantly.",
	"sage2": "Dusty and bitter.",
	"bell": "Peppery. It warms the tongue.",
	"bell2": "Peppery, then sour.",
	"lion": "Honeyed, and a little bitter.",
	"lion2": "Honeyed, then a bitterness that stays.",
	"ramsons": "Garlic, hot and green.",
	"ramsons2": "Bland, and a little bitter.",
	"knit": "Like cucumber, and slimy.",
	"knit2": "Bitter. It catches in the throat.",
	"cham": "Apples, and bitter after.",
	"cham2": "Rank and bitter.",
	"mint": "Cold. It fills the whole mouth.",
	"mint2": "Green, like chewing grass.",
	"crocus": "Hay and honey, and bitter after.",
	"crocus2": "Bitter, and it burns a little.",
	"cap": "Earthy, like mushrooms in butter.",
	"cap2": "Mild. Pleasant, even.",
	"willow": "Bitter bark. It puckers the mouth.",
}

static func taste_of(id: String) -> String:
	if TASTE.has(id):
		return TASTE[id]
	var g: Dictionary = SPECIES.get(id, {})
	if g.has("parents"):
		return TASTE.get(g.parents[0], "Green, and bitter.")
	return "Green, and bitter."

static func smell_of(id: String) -> String:
	if SMELL.has(id):
		return SMELL[id]
	var g: Dictionary = SPECIES.get(id, {})
	if g.has("parents"):
		return SMELL.get(g.parents[0], "Green.")
	return "Green."

## Lookalike twins: copies of a species with one or two genes changed.
static var _twins_added := false
static func ensure_twins() -> void:
	if _twins_added:
		return
	_twins_added = true
	var lace2: Dictionary = SPECIES.lace.duplicate(true)
	lace2.label = "Widow's Lace"
	lace2.latin = "Simplex cicutoides"
	lace2.leaf.width = 0.44
	lace2.leaf.lobes = 5
	lace2.leaf_color = Color("5f8a4a")
	lace2.flower.color = Color("f6f3ea")
	lace2.flower.erase("heart")
	lace2.hairy = false
	lace2.spots = true
	lace2.twin_of = "lace"
	SPECIES["lace2"] = lace2
	var sage2: Dictionary = SPECIES.sage.duplicate(true)
	sage2.label = "Grave Sage"
	sage2.latin = "Simplex sepulcralis"
	sage2.leaf.shape = "lanceolate"
	sage2.leaf.width = 0.5
	sage2.leaf.len = 42.0
	sage2.leaf_color = Color("86a08f")
	sage2.flower.color = Color("8b9ce6")
	sage2.square = false
	sage2.twin_of = "sage"
	SPECIES["sage2"] = sage2
	var bell2: Dictionary = SPECIES.bell.duplicate(true)
	bell2.label = "False Bell"
	bell2.latin = "Simplex mendax"
	bell2.leaf.serr = 0.08
	bell2.leaf_color = Color("557f3f")
	bell2.flower.color = Color("ecb850")
	bell2.flower.lobes = 6
	bell2.twin_of = "bell"
	SPECIES["bell2"] = bell2
	var lion2: Dictionary = SPECIES.lion.duplicate(true)
	lion2.label = "Wolf's Tongue"
	lion2.latin = "Simplex lupina"
	lion2.leaf.width = 0.4
	lion2.leaf.serr = 0.0
	lion2.stem_color = Color("5f6a34")
	lion2.flower.color = Color("c4483a")
	lion2.flower.lip = Color("e08a5a")
	lion2.flower.tubes = 5
	lion2.twin_of = "lion"
	SPECIES["lion2"] = lion2
	var ram2: Dictionary = SPECIES.ramsons.duplicate(true)
	ram2.label = "May Lily"
	ram2.latin = "Simplex convallaria"
	ram2.leaf.width = 0.44
	ram2.leaf.len = 74.0
	ram2.leaf_color = Color("4f8a44")
	ram2.stem_color = Color("6f8a4c")
	ram2.flower = {"type": "bell", "size": 13.0, "color": Color("f6f4ea"), "lobes": 6}
	ram2.twin_of = "ramsons"
	SPECIES["ramsons2"] = ram2
	var knit2: Dictionary = SPECIES.knit.duplicate(true)
	knit2.label = "Foxbane"
	knit2.latin = "Simplex digitalis"
	knit2.leaf.width = 0.38
	knit2.leaf.serr = 0.06
	knit2.leaf_color = Color("5f7d40")
	knit2.hairy = false
	knit2.flower = {"type": "tube", "size": 18.0, "color": Color("b05a9a"), "lip": Color("e8b0d8"), "tubes": 7}
	knit2.twin_of = "knit"
	SPECIES["knit2"] = knit2
	var cham2: Dictionary = SPECIES.cham.duplicate(true)
	cham2.label = "Stinking Mayweed"
	cham2.latin = "Simplex foetida"
	cham2.leaf_color = Color("6e8e44")
	cham2.leaf.lobes = 7
	cham2.flower.heart = Color("e8b830")
	cham2.flower.size = 14.0
	cham2.twin_of = "cham"
	SPECIES["cham2"] = cham2
	var mint2: Dictionary = SPECIES.mint.duplicate(true)
	mint2.label = "Dumbmint"
	mint2.latin = "Simplex muta"
	mint2.leaf.serr = 0.2
	mint2.leaf.width = 0.5
	mint2.leaf_color = Color("5e8648")
	mint2.stem_color = Color("6a6a50")
	mint2.flower.color = Color("e8dcef")
	mint2.twin_of = "mint"
	SPECIES["mint2"] = mint2
	var crocus2: Dictionary = SPECIES.crocus.duplicate(true)
	crocus2.label = "Naked Lady"
	crocus2.latin = "Simplex colchica"
	crocus2.flower.color = Color("c99ad6")
	crocus2.flower.erase("threads")
	crocus2.flower.anthers = Color("f0c230")
	crocus2.leaf.width = 0.13
	crocus2.leaf_color = Color("557f40")
	crocus2.twin_of = "crocus"
	SPECIES["crocus2"] = crocus2
	var cap2: Dictionary = SPECIES.cap.duplicate(true)
	cap2.label = "White Angel"
	cap2.latin = "Simplex phalloides"
	cap2.flower.color = Color("f8f6f0")
	cap2.flower.gills = Color("f2efe8")
	cap2.stem_color = Color("f4f1ea")
	cap2.volva = true
	cap2.twin_of = "cap"
	SPECIES["cap2"] = cap2

const SCALE := 2.15

# ---------------------------------------------------------------- hybrids
static var hybrid_count := 0

static func _mix(a, b, rng: RandomNumberGenerator):
	if a is float or a is int:
		return lerpf(float(a), float(b), rng.randf_range(0.3, 0.7)) * rng.randf_range(0.93, 1.07)
	if a is Color:
		return (a as Color).lerp(b, rng.randf_range(0.3, 0.7))
	return a if rng.randf() < 0.5 else b

## Seeds from a cross: a new genome blended from both parents, with its own
## place in the brewing table. Returns the new species id.
static func make_hybrid(pa: String, pb: String) -> String:
	ensure_twins()
	var ga: Dictionary = SPECIES[pa]
	var gb: Dictionary = SPECIES[pb]
	var rng := RandomNumberGenerator.new()
	rng.randomize()
	hybrid_count += 1
	var id := "x%d" % hybrid_count
	var g: Dictionary = ga.duplicate(true)
	for k in ["nodes", "internode", "taper", "stem_w", "curve", "branch_prob", "branch_angle", "branch_scale"]:
		g[k] = _mix(ga[k], gb[k], rng)
	g.nodes = int(round(g.nodes))
	g.branch_depth = ga.branch_depth if rng.randf() < 0.5 else gb.branch_depth
	g.phyllo = ga.phyllo if rng.randf() < 0.5 else gb.phyllo
	g.leaf = (ga.leaf if rng.randf() < 0.5 else gb.leaf).duplicate(true)
	g.leaf.len = _mix(ga.leaf.len, gb.leaf.len, rng)
	g.leaf.width = _mix(ga.leaf.width, gb.leaf.width, rng)
	g.leaf_color = _mix(ga.leaf_color, gb.leaf_color, rng)
	g.stem_color = _mix(ga.stem_color, gb.stem_color, rng)
	g.flower = (ga.flower if rng.randf() < 0.5 else gb.flower).duplicate(true)
	g.flower.color = _mix(ga.flower.color, gb.flower.color, rng)
	g.seed = rng.randi_range(100, 99999)
	g.label = "No. %d" % hybrid_count
	g.latin = ""
	g.erase("twin_of")
	g.erase("tree")
	# whether it roots from a sprig comes from one parent or the other
	g.cutting = ga.get("cutting", false) if rng.randf() < 0.5 else gb.get("cutting", false)
	g.parents = [pa, pb]
	SPECIES[id] = g
	# the brew: temperaments meet in the middle, virtues from both, a little changed
	var table := {}
	for part in ["leaf", "flower", "stem", "root"]:
		var ra: Dictionary = Brew.TABLE[pa][part]
		var rb: Dictionary = Brew.TABLE[pb][part]
		var v := {}
		for name in ra.v:
			v[name] = ra.v[name] * rng.randf_range(0.5, 0.8)
		for name in rb.v:
			v[name] = v.get(name, 0.0) + rb.v[name] * rng.randf_range(0.5, 0.8)
		var tt: Vector2 = (ra.t + rb.t) * 0.5 + Vector2(rng.randf_range(-0.5, 0.5), rng.randf_range(-0.5, 0.5))
		table[part] = {"t": tt, "v": v, "bane": (ra.bane + rb.bane) * rng.randf_range(0.3, 0.7), "dye": (ra.dye as Color).lerp(rb.dye, 0.5)}
	Brew.TABLE[id] = table
	return id

static func hybrids_to_save() -> Dictionary:
	var out := {"count": hybrid_count, "species": {}}
	for id in SPECIES:
		if String(id).begins_with("x"):
			out.species[id] = {"g": SPECIES[id], "t": Brew.TABLE.get(id, {})}
	return out

static func hybrids_restore(d: Dictionary) -> void:
	ensure_twins()
	hybrid_count = maxi(hybrid_count, int(d.get("count", 0)))
	var sp: Dictionary = d.get("species", {})
	for id in sp:
		SPECIES[id] = sp[id].g
		Brew.TABLE[id] = sp[id].t

static func leaf_shape(L: Dictionary, rng: RandomNumberGenerator) -> PackedVector2Array:
	var n := 26
	var top := PackedVector2Array()
	var bot := PackedVector2Array()
	for k in n + 1:
		var t := float(k) / n
		var prof := 0.0
		match L.shape:
			"ovate": prof = pow(sin(PI * pow(t, 0.72)), 0.85)
			"lanceolate": prof = sin(PI * t) * (1.0 - 0.4 * t)
			"serrate": prof = sin(PI * pow(t, 0.8))
			_: prof = sin(PI * t) * (0.42 + 0.58 * absf(sin(t * PI * L.lobes)))
		var hw: float = prof * L.width * 0.5
		if L.serr > 0.0 and t > 0.1 and t < 0.94:
			hw *= 1.0 + L.serr * (1.0 if k % 2 == 1 else -0.7)
		top.append(Vector2(t, -hw))
		bot.append(Vector2(t, hw * (0.94 + rng.randf() * 0.12)))
	bot.reverse()
	top.append_array(bot)
	return top

## A node is a Dictionary so the tree stays plain data (easy to save later).
static func build(g: Dictionary, seed_v := 0) -> Dictionary:
	var rng := RandomNumberGenerator.new()
	rng.seed = g.seed if seed_v == 0 else g.seed * 7919 + seed_v
	return _branch(g, rng, 0, g.internode * SCALE, g.stem_w * SCALE * 0.62, 0.0, g.nodes, 0.0)

static func _branch(g: Dictionary, rng: RandomNumberGenerator, depth: int, length: float, w: float, ang: float, nodes: int, t0: float) -> Dictionary:
	var head := {}
	var prev := {}
	for i in nodes:
		var n := {
			"len": length * pow(g.taper, i) * (0.92 + rng.randf() * 0.16),
			"w": w * pow(0.84, i),
			"depth": depth,
			"ang": (ang if i == 0 else 0.0) + (rng.randf() - 0.5) * 0.14 + g.curve * (-1.0 if depth % 2 == 1 else 1.0) * (1.6 if depth > 0 else 1.0),
			"birth": t0 + i * 0.07,
			"phase": rng.randf() * TAU,
			"kids": [], "leaves": [], "flower": {},
			"theta": 0.0, "omega": 0.0,
			"base": Vector2.ZERO, "tip": Vector2.ZERO, "abs": 0.0,
		}
		var sides := [1, -1] if g.phyllo == "opposite" else [1 if i % 2 == 1 else -1]
		if g.get("leafless", false):
			sides = []
		for s in sides:
			n.leaves.append({
				"side": s,
				"ang": s * (0.95 + rng.randf() * 0.35),
				"size": g.leaf.len * SCALE * (0.72 if depth > 0 else 1.0) * (1.0 - float(i) / nodes * 0.42) * (0.85 + rng.randf() * 0.3),
				"birth": n.birth + 0.05,
				"phase": rng.randf() * TAU,
				"pts": leaf_shape(g.leaf, rng),
				"theta": 0.0, "omega": 0.0,
				"cut": false,
			})
		if depth < g.branch_depth and i > 0 and i < nodes - 1 and rng.randf() < g.branch_prob:
			var s2 := -1.0 if i % 2 == 1 else 1.0
			n.kids.append(_branch(g, rng, depth + 1, length * g.branch_scale, w * 0.62,
				s2 * deg_to_rad(g.branch_angle) * (0.8 + rng.randf() * 0.4), maxi(2, nodes - i - 1 - depth), n.birth + 0.06))
		if prev.is_empty():
			head = n
		else:
			prev.kids.push_front(n)
		prev = n
	prev.flower = {"birth": prev.birth + 0.1, "phase": rng.randf() * TAU, "theta": 0.0, "omega": 0.0}
	return head

## Every node in the tree, parents before children.
static func flatten(root: Dictionary) -> Array:
	var out := []
	var stack := [root]
	while not stack.is_empty():
		var n: Dictionary = stack.pop_back()
		out.append(n)
		for k in n.kids:
			stack.append(k)
	return out
