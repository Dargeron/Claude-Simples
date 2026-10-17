class_name Brew
extends RefCounted
## The hidden state of whatever is in the cauldron, after Culpeper: every
## ingredient is hot or cold and wet or dry "in some degree", and carries
## virtues that only wake when the whole brew sits in the right zone of that
## temperament plane. Nothing here is ever shown as a number; the cauldron
## turns it into colour, thickness, bubbles, steam and coloured wisps.
##
## Plane: x = heat (hot +, cold -), y = moisture (wet +, dry -), about -3..3.

signal woke(virtue: String)
signal slept(virtue: String)
signal reacted(kind: String)

## Some simples react with each other once both are well steeped. Each pair
## does it once per brew. [species a, part a, species b, part b, kind]
const REACTIONS := [
	["bell", "flower", "sage", "flower", "fizz"],
	["lace", "leaf", "bell2", "flower", "curdle"],
	["sage2", "leaf", "lace", "flower", "flash"],
	["sage2", "flower", "lace", "flower", "flash"],
]
var reacted_set := {}

const VIRTUES := {
	# name: [quadrant x sign, quadrant y sign, ring 0 inner / 1 outer, colour]
	"soothing": [-1, 1, 0, Color("8fd3c8")],
	"sleep": [-1, 1, 1, Color("a7a2f0")],
	"cleansing": [1, -1, 0, Color("f2f2e6")],
	"courage": [1, -1, 1, Color("ff7a3c")],
	"binding": [-1, -1, 0, Color("8cc56a")],
	"clarity": [-1, -1, 1, Color("fff1a8")],
	"warming": [1, 1, 0, Color("ffb35c")],
	"vigour": [1, 1, 1, Color("c8f06a")],
}
const INNER := 0.6
const OUTER := 2.0
const WAKE := 0.28            # virtue strength needed to wake
const WATER_T := Vector2(-0.3, 0.8)
const HONEY_T := Vector2(0.6, 0.8)    # honey: warm and moist, and it soothes
const SPIRIT_T := Vector2(1.4, -1.0)  # spirit: hot and dry, and it draws things out

## Ingredient table: species -> part -> {t: temperament, v: virtues, bane, dye, rate}
## rate is how fast the part gives itself up to hot water.
static var TABLE := {
	"lace": {
		"leaf": {"t": Vector2(-0.9, -1.2), "v": {"binding": 1.0, "clarity": 0.4}, "bane": 0.0, "dye": Color("b8c87a")},
		"flower": {"t": Vector2(-2.0, -1.8), "v": {"clarity": 1.1}, "bane": 0.0, "dye": Color("efe9d2")},
		"stem": {"t": Vector2(-0.6, -0.9), "v": {"binding": 0.4}, "bane": 0.0, "dye": Color("9fb070")},
		"root": {"t": Vector2(1.0, -1.2), "v": {"cleansing": 1.0}, "bane": 0.0, "dye": Color("d8c49a")},
	},
	"lace2": {
		"leaf": {"t": Vector2(-2.4, 1.2), "v": {"sleep": 1.1, "soothing": 0.5}, "bane": 0.55, "dye": Color("5f7a3a")},
		"flower": {"t": Vector2(-2.0, 0.8), "v": {"sleep": 0.8}, "bane": 0.35, "dye": Color("e4e6d8")},
		"stem": {"t": Vector2(-1.5, 0.5), "v": {}, "bane": 0.5, "dye": Color("6a7a4a")},
		"root": {"t": Vector2(-3.0, 1.0), "v": {"sleep": 0.6}, "bane": 1.8, "dye": Color("c8c0a0")},
	},
	"sage": {
		"leaf": {"t": Vector2(-1.2, 1.0), "v": {"soothing": 1.0, "sleep": 0.5}, "bane": 0.0, "dye": Color("9fb8b0")},
		"flower": {"t": Vector2(-2.2, 1.8), "v": {"sleep": 1.2}, "bane": 0.0, "dye": Color("9a8ae0")},
		"stem": {"t": Vector2(-0.7, 0.7), "v": {"soothing": 0.3}, "bane": 0.0, "dye": Color("8fa89a")},
		"root": {"t": Vector2(0.6, 1.0), "v": {"warming": 0.6}, "bane": 0.0, "dye": Color("b89a70")},
	},
	"sage2": {
		"leaf": {"t": Vector2(1.8, -1.4), "v": {"courage": 0.9, "clarity": 0.4}, "bane": 0.12, "dye": Color("8aa4b8")},
		"flower": {"t": Vector2(2.2, -1.8), "v": {"courage": 1.2}, "bane": 0.1, "dye": Color("7f8fe8")},
		"stem": {"t": Vector2(0.8, -1.0), "v": {"cleansing": 0.3}, "bane": 0.05, "dye": Color("7f98a0")},
		"root": {"t": Vector2(1.0, -2.0), "v": {"cleansing": 0.7}, "bane": 0.2, "dye": Color("a08a68")},
	},
	"bell": {
		"leaf": {"t": Vector2(0.8, -1.0), "v": {"cleansing": 1.0}, "bane": 0.0, "dye": Color("8ab060")},
		"flower": {"t": Vector2(1.2, 1.0), "v": {"warming": 1.2, "vigour": 0.6}, "bane": 0.0, "dye": Color("f0b040")},
		"stem": {"t": Vector2(0.7, 0.3), "v": {"warming": 0.3}, "bane": 0.0, "dye": Color("90a860")},
		"root": {"t": Vector2(2.0, 1.8), "v": {"vigour": 1.1}, "bane": 0.0, "dye": Color("c09060")},
	},
	"lion": {
		"leaf": {"t": Vector2(1.4, -0.6), "v": {"cleansing": 0.6, "courage": 0.3}, "bane": 0.0, "dye": Color("7a9a48")},
		"flower": {"t": Vector2(2.2, -1.6), "v": {"courage": 1.1}, "bane": 0.0, "dye": Color("e0603a")},
		"stem": {"t": Vector2(1.0, -0.8), "v": {"courage": 0.2}, "bane": 0.0, "dye": Color("8a6a40")},
		"root": {"t": Vector2(1.8, -2.0), "v": {"vigour": 0.8}, "bane": 0.0, "dye": Color("b07a4a")},
	},
	"lion2": {
		"leaf": {"t": Vector2(-0.8, 0.8), "v": {"soothing": 0.5}, "bane": 0.0, "dye": Color("6a8a4a")},
		"flower": {"t": Vector2(-1.6, 1.6), "v": {"sleep": 0.9}, "bane": 0.0, "dye": Color("b04a4a")},
		"stem": {"t": Vector2(-0.5, 0.5), "v": {}, "bane": 0.05, "dye": Color("6a7040")},
		"root": {"t": Vector2(-1.2, 1.4), "v": {"sleep": 0.5}, "bane": 0.3, "dye": Color("a07a5a")},
	},
	"knit": {
		"leaf": {"t": Vector2(-0.9, -1.0), "v": {"binding": 1.2}, "bane": 0.0, "dye": Color("7a9a5a")},
		"flower": {"t": Vector2(-0.5, 0.5), "v": {"soothing": 0.6}, "bane": 0.0, "dye": Color("a080c0")},
		"stem": {"t": Vector2(-0.6, -0.6), "v": {"binding": 0.3}, "bane": 0.0, "dye": Color("80904a")},
		"root": {"t": Vector2(-1.2, -1.4), "v": {"binding": 1.4}, "bane": 0.15, "dye": Color("c8b090")},
	},
	"knit2": {
		"leaf": {"t": Vector2(1.6, -1.0), "v": {"courage": 1.0}, "bane": 0.6, "dye": Color("6a8a48")},
		"flower": {"t": Vector2(2.2, -1.4), "v": {"courage": 1.3}, "bane": 0.8, "dye": Color("c070a8")},
		"stem": {"t": Vector2(1.0, -0.8), "v": {}, "bane": 0.4, "dye": Color("70804a")},
		"root": {"t": Vector2(1.8, -1.6), "v": {"courage": 0.5}, "bane": 1.2, "dye": Color("b09878")},
	},
	"cham": {
		"leaf": {"t": Vector2(-0.6, 0.6), "v": {"soothing": 0.4}, "bane": 0.0, "dye": Color("9ab070")},
		"flower": {"t": Vector2(-0.9, 0.9), "v": {"soothing": 1.2, "sleep": 0.3}, "bane": 0.0, "dye": Color("f0e8a0")},
		"stem": {"t": Vector2(-0.4, 0.4), "v": {}, "bane": 0.0, "dye": Color("90a060")},
		"root": {"t": Vector2(-0.3, -0.3), "v": {}, "bane": 0.0, "dye": Color("b8a080")},
	},
	"cham2": {
		"leaf": {"t": Vector2(0.6, -0.4), "v": {"cleansing": 0.3}, "bane": 0.1, "dye": Color("8aa060")},
		"flower": {"t": Vector2(0.8, -0.6), "v": {"cleansing": 0.7}, "bane": 0.15, "dye": Color("e8e0a0")},
		"stem": {"t": Vector2(0.5, -0.3), "v": {}, "bane": 0.05, "dye": Color("88985a")},
		"root": {"t": Vector2(0.4, -0.4), "v": {}, "bane": 0.05, "dye": Color("b09878")},
	},
	"mint": {
		"leaf": {"t": Vector2(-1.6, -1.5), "v": {"clarity": 1.1, "binding": 0.3}, "bane": 0.0, "dye": Color("7aa070")},
		"flower": {"t": Vector2(-1.8, -1.2), "v": {"clarity": 0.8}, "bane": 0.0, "dye": Color("c8a8d8")},
		"stem": {"t": Vector2(-0.8, -0.6), "v": {"binding": 0.2}, "bane": 0.0, "dye": Color("8a7a7a")},
		"root": {"t": Vector2(-0.6, -0.4), "v": {}, "bane": 0.0, "dye": Color("b8a890")},
	},
	"mint2": {
		"leaf": {"t": Vector2(-1.0, 0.8), "v": {"sleep": 0.5}, "bane": 0.08, "dye": Color("80986a")},
		"flower": {"t": Vector2(-1.2, 0.8), "v": {"sleep": 0.4}, "bane": 0.05, "dye": Color("e0d8e8")},
		"stem": {"t": Vector2(-0.5, 0.4), "v": {}, "bane": 0.05, "dye": Color("8a8a70")},
		"root": {"t": Vector2(-0.6, 0.6), "v": {}, "bane": 0.1, "dye": Color("b8a890")},
	},
	"crocus": {
		"leaf": {"t": Vector2(0.6, 0.4), "v": {"warming": 0.2}, "bane": 0.02, "dye": Color("8aa070")},
		"flower": {"t": Vector2(1.9, 1.5), "v": {"vigour": 1.3, "warming": 0.7}, "bane": 0.0, "dye": Color("e8a020")},
		"stem": {"t": Vector2(0.5, 0.5), "v": {}, "bane": 0.02, "dye": Color("c8c0a0")},
		"root": {"t": Vector2(0.9, 0.9), "v": {"warming": 0.3}, "bane": 0.05, "dye": Color("e8e0c8")},
	},
	"crocus2": {
		"leaf": {"t": Vector2(0.6, 0.4), "v": {"warming": 0.2}, "bane": 0.4, "dye": Color("8aa070")},
		"flower": {"t": Vector2(1.5, 1.2), "v": {"warming": 0.6, "soothing": 0.3}, "bane": 0.45, "dye": Color("d8b8e0")},
		"stem": {"t": Vector2(0.5, 0.5), "v": {}, "bane": 0.3, "dye": Color("c8c0a0")},
		"root": {"t": Vector2(1.0, 0.8), "v": {"soothing": 0.4}, "bane": 0.7, "dye": Color("e8e0c8")},
	},
	"cap": {
		"leaf": {"t": Vector2(1.0, 1.3), "v": {"vigour": 0.3}, "bane": 0.0, "dye": Color("c8b8a0")},
		"flower": {"t": Vector2(1.3, 1.8), "v": {"vigour": 1.15, "warming": 0.6}, "bane": 0.0, "dye": Color("a07a60")},
		"stem": {"t": Vector2(1.0, 1.3), "v": {"vigour": 0.3}, "bane": 0.0, "dye": Color("c8b8a0")},
		"root": {"t": Vector2(0.8, 1.1), "v": {}, "bane": 0.02, "dye": Color("b8a890")},
	},
	"cap2": {
		"leaf": {"t": Vector2(1.0, 1.3), "v": {"vigour": 0.2}, "bane": 0.8, "dye": Color("d8d0c0")},
		"flower": {"t": Vector2(1.3, 1.7), "v": {"vigour": 0.85, "warming": 0.4}, "bane": 1.0, "dye": Color("d8d0c0")},
		"stem": {"t": Vector2(1.0, 1.3), "v": {"vigour": 0.2}, "bane": 0.8, "dye": Color("d8d0c0")},
		"root": {"t": Vector2(0.8, 1.1), "v": {}, "bane": 1.2, "dye": Color("d0c8b8")},
	},
	"willow": {
		"leaf": {"t": Vector2(-0.4, -0.6), "v": {}, "bane": 0.0, "dye": Color("9aa070")},
		"flower": {"t": Vector2(-0.4, -0.6), "v": {}, "bane": 0.0, "dye": Color("9aa070")},
		"stem": {"t": Vector2(0.2, -1.0), "v": {"cleansing": 0.9, "binding": 0.8}, "bane": 0.0, "dye": Color("a07848")},
		"root": {"t": Vector2(-0.4, -0.6), "v": {}, "bane": 0.0, "dye": Color("a07848")},
	},
	"ramsons": {
		"leaf": {"t": Vector2(1.6, -0.5), "v": {"cleansing": 1.0, "vigour": 0.3}, "bane": 0.0, "dye": Color("8ab858")},
		"flower": {"t": Vector2(1.3, 0.7), "v": {"warming": 0.8}, "bane": 0.0, "dye": Color("f0f0e0")},
		"stem": {"t": Vector2(1.0, -0.3), "v": {"cleansing": 0.3}, "bane": 0.0, "dye": Color("90a860")},
		"root": {"t": Vector2(2.2, 0.8), "v": {"vigour": 1.2}, "bane": 0.0, "dye": Color("e8e0c8")},
	},
	"ramsons2": {
		"leaf": {"t": Vector2(1.3, -1.3), "v": {"courage": 0.9}, "bane": 0.45, "dye": Color("5f8a40")},
		"flower": {"t": Vector2(2.3, -1.0), "v": {"courage": 1.2}, "bane": 0.55, "dye": Color("f2f0e4")},
		"stem": {"t": Vector2(0.9, -0.7), "v": {}, "bane": 0.3, "dye": Color("6a8a4a")},
		"root": {"t": Vector2(2.6, -1.6), "v": {"courage": 0.6}, "bane": 1.6, "dye": Color("d8d0b8")},
	},
	"bell2": {
		"leaf": {"t": Vector2(1.5, -1.5), "v": {"cleansing": 0.6}, "bane": 0.3, "dye": Color("7a9a48")},
		"flower": {"t": Vector2(2.6, -0.6), "v": {"courage": 0.8}, "bane": 0.45, "dye": Color("f09a30")},
		"stem": {"t": Vector2(1.5, -1.0), "v": {}, "bane": 0.2, "dye": Color("80984a")},
		"root": {"t": Vector2(2.4, -1.4), "v": {"courage": 0.5}, "bane": 1.0, "dye": Color("b07a4a")},
	},
}
const AMOUNT := {"leaf": 0.11, "flower": 0.14, "stem": 0.06, "root": 0.5}
const RATE := {"leaf": 0.07, "flower": 0.09, "stem": 0.03, "root": 0.012}

var water := 0.8              # 0 empty .. 1.2 brim
var honey := 0.0              # measures of honey stirred in, in water units
var spirit := 0.0             # and of spirit
var temp := 0.45              # 0 cold .. 1 boiling
var vortex := 0.0             # rad/s of the swirl, + is sunwise
var stir_angle := 0.0         # accumulated rotation of the brew point
var parts: Array = []         # [{species, part, amount, x, potency}]
var impurity := 0.0           # muck in the brew: soil, froth, bits; it clouds a bottle
var scum := 0.0               # muck the simmer has thrown up to the top, to be skimmed off
var scorch := 0.0

# derived each step
var point := Vector2.ZERO
var conc := 0.0
var strengths := {}
var awake := {}
var bane := 0.0
var _awake_prev := {}

func reset() -> void:
	parts.clear()
	reacted_set.clear()
	water = 0.0
	honey = 0.0
	spirit = 0.0
	temp = 0.15
	vortex = 0.0
	stir_angle = 0.0
	impurity = 0.0
	scum = 0.0
	scorch = 0.0
	awake.clear()
	_awake_prev.clear()
	strengths.clear()
	point = Vector2.ZERO
	conc = 0.0
	bane = 0.0

## A harvested herb goes in: break it into parts. prep describes how it was
## handled: chop / ground (0..1.5), dried (0..1), fresh (0..1).
func add_herb(species: String, kind: String, counts: Dictionary, prep := {}) -> void:
	var chop: float = prep.get("chop", 0.0)
	var grd: float = prep.get("ground", 0.0)
	var dried: float = prep.get("dried", 0.0)
	var fresh: float = prep.get("fresh", 1.0)
	var mods := {
		"rate": (1.0 + 2.0 * minf(chop, 1.0)) * (1.0 + 3.0 * minf(grd, 1.0)) * (1.0 + 0.3 * dried),
		"potency": (1.0 + 0.4 * dried) * (lerpf(0.55, 1.0, fresh) if dried < 0.5 else 1.0) * (1.0 - 0.35 * maxf(0.0, grd - 1.0)) * prep.get("vital", 1.0),
		"bane_k": prep.get("bane_k", 1.0),
		"taint": prep.get("taint", 0.0),
		"bruise": 0.25 * minf(chop, 1.5) + 0.2 * minf(grd, 1.0),
		"dry": dried,
	}
	match kind:
		"leaf":
			_add(species, "leaf", 1.0, mods)
		"flower":
			_add(species, "flower", 1.0, mods)
		"sprig":
			_add(species, "leaf", counts.get("leaves", 0), mods)
			_add(species, "flower", counts.get("flowers", 0), mods)
			_add(species, "stem", counts.get("stems", 1), mods)
		"plant":
			_add(species, "leaf", counts.get("leaves", 0), mods)
			_add(species, "flower", counts.get("flowers", 0), mods)
			_add(species, "stem", counts.get("stems", 1), mods)
			_add(species, "root", 1.0, mods)
			impurity += 0.25        # the soil on the roots
	# mushrooms throw a dark froth; stalks and dust and fine-ground bits cloud it
	if species in ["cap", "cap2"]:
		impurity += 0.12
	if kind == "sprig":
		impurity += 0.03
	impurity += 0.05 * clampf(grd - 0.4, 0.0, 1.0) + 0.02 * dried
	impurity = minf(impurity, 1.0)

func _add(species: String, part: String, n: float, mods := {}) -> void:
	if n <= 0.0:
		return
	var rate_k: float = mods.get("rate", 1.0)
	var pot: float = mods.get("potency", 1.0)
	if part == "flower":
		pot *= 1.0 - mods.get("bruise", 0.0)       # delicate petals bruise
	var dry: float = mods.get("dry", 0.0)
	var bk: float = mods.get("bane_k", 1.0)
	var tn: float = mods.get("taint", 0.0)
	for p in parts:
		if p.species == species and p.part == part and absf(p.get("rate_k", 1.0) - rate_k) < 0.25 and absf(p.get("potency", 1.0) - pot) < 0.1 and absf(p.get("dry", 0.0) - dry) < 0.2 and absf(p.get("bane_k", 1.0) - bk) < 0.1 and absf(p.get("taint", 0.0) - tn) < 0.05:
			p.amount += AMOUNT[part] * n
			return
	var np := {"species": species, "part": part, "amount": AMOUNT[part] * n, "x": 0.0, "potency": pot, "rate_k": rate_k, "dry": dry}
	if bk != 1.0:
		np["bane_k"] = bk
	if tn > 0.0:
		np["taint"] = tn
	parts.append(np)

func add_water(amount: float) -> void:
	if amount <= 0.0:
		return
	# cold water pulls the temperature down
	temp = (temp * (water + 0.05) + 0.12 * amount) / (water + 0.05 + amount)
	water = minf(1.25, water + amount)

func add_honey(amount: float) -> void:
	honey = minf(0.6, honey + amount)

func add_spirit(amount: float) -> void:
	# cold spirit cools the pot a little, like water
	temp = (temp * (water + 0.05) + 0.2 * amount) / (water + 0.05 + amount)
	spirit = minf(0.6, spirit + amount)

## The share of the liquid that is honey, or spirit.
func honey_k() -> float:
	return honey / (water + honey + spirit + 0.0001)

func spirit_k() -> float:
	return spirit / (water + honey + spirit + 0.0001)

## The skimmer lifts some of the scum away; returns how much it took.
func skim(amount: float) -> float:
	var a := clampf(amount, 0.0, scum)
	scum -= a
	return a

## All the muck there is, risen or not: what a bottle dipped now would carry.
func murk() -> float:
	return minf(1.0, impurity + scum)

func take(amount: float) -> float:
	var a := minf(amount, water)
	if water > 0.0:
		var k := 1.0 - a / water
		for p in parts:
			p.amount *= k
			p.x *= k
		impurity *= k
		scum *= k
		honey *= k
		spirit *= k
	water -= a
	return a

func step(delta: float, fire: float, stir_speed: float) -> void:
	# heat
	var cap := 0.3 + water
	temp += (fire * 0.035 / cap - (temp - 0.12) * 0.035) * delta
	temp = clampf(temp, 0.0, 1.0)
	if temp > 0.9 and water > 0.0:
		water = maxf(0.0, water - 0.004 * (temp - 0.9) / 0.1 * delta)
	# spirit flies off a hot pot long before the water does
	if spirit > 0.0 and temp > 0.6:
		spirit = maxf(0.0, spirit - 0.006 * (temp - 0.6) / 0.4 * delta)
	if water < 0.04 and fire > 0.3 and not parts.is_empty():
		scorch = minf(1.0, scorch + delta * 0.05)
	# swirl decays; a thick brew is sluggish
	var thick := clampf(-point.y / 2.5, 0.0, 1.0)
	vortex *= pow(0.55 - thick * 0.25, delta)
	stir_angle = clampf(stir_angle + vortex * delta * 0.012, -1.3, 1.3)
	# extraction
	# spirit draws virtues out even cold, roots and all
	var sk := spirit_k()
	var heat_k := (0.08 + 1.2 * temp * temp) * (1.0 + 4.0 * sk)
	var stir_k := 1.0 + clampf(absf(stir_speed), 0.0, 6.0) * 0.3
	var root_k := 0.03 + 1.6 * pow(temp, 3.0) + 1.5 * sk
	for p in parts:
		var r: float = RATE[p.part]
		var hk := root_k if p.part == "root" else heat_k
		p.x += minf(1.0, r * hk * stir_k * p.get("rate_k", 1.0) * delta) * (p.amount - p.x)
		# delicate flowers spoil in a hard boil
		if p.part == "flower" and temp > 0.85:
			p.potency = maxf(0.2, p.potency - delta * 0.02 * (temp - 0.85) / 0.15)
	if temp > 0.95:
		impurity = minf(1.0, impurity + delta * 0.002)
	# a gentle simmer throws the muck up as a grey scum that gathers at the
	# edges; a hard rolling boil, or hard stirring, beats it back in again
	if water > 0.03:
		var simmer := smoothstep(0.5, 0.72, temp) * (1.0 - smoothstep(0.93, 0.99, temp))
		var calm := 1.0 - clampf(absf(vortex) / 2.5, 0.0, 1.0)
		var rise := minf(impurity, impurity * 0.06 * simmer * calm * delta)
		var beat := minf(scum, scum * (0.06 * smoothstep(0.93, 1.0, temp) + 0.5 * clampf((absf(vortex) - 1.0) / 3.0, 0.0, 1.0)) * delta)
		impurity += beat - rise
		scum += rise - beat
	_reactions(delta)
	# spirit near the boil catches: a sheet of blue flame across the pot
	if sk > 0.12 and temp > 0.88 and not reacted_set.has("flare"):
		reacted_set["flare"] = true
		spirit *= 0.3
		reacted.emit("flare")
	_derive()

func _steeped(species: String, part: String) -> float:
	var x := 0.0
	for p in parts:
		if p.species == species and (p.part == part or part == "*"):
			x += p.x
	return x

func _reactions(delta: float) -> void:
	for r in REACTIONS:
		var key: String = "%s.%s+%s.%s" % [r[0], r[1], r[2], r[3]]
		if reacted_set.has(key):
			continue
		if _steeped(r[0], r[1]) > 0.04 and _steeped(r[2], r[3]) > 0.04:
			reacted_set[key] = true
			match r[4]:
				"fizz":
					# a lively fizz that turns the brew sunwise of its own accord
					vortex += 3.5
					stir_angle = clampf(stir_angle + 0.45, -1.3, 1.3)
				"curdle":
					impurity = minf(1.0, impurity + 0.35)
				"flash":
					stir_angle = clampf(stir_angle - 0.35, -1.3, 1.3)
			reacted.emit(r[4])
	# widow's lace boiled hard: the harm goes up in smoke, and some of the sleep with it
	if temp > 0.93 and water > 0.05:
		for p in parts:
			if p.species == "lace2" and p.x > 0.01 and p.get("bane_k", 1.0) > 0.05:
				var loss: float = delta * 0.02 * (temp - 0.9) / 0.1
				p["bane_k"] = maxf(0.0, p.get("bane_k", 1.0) - loss * 2.5)
				p.potency = maxf(0.3, p.potency - loss * 0.6)
				if randf() < delta * 1.5:
					reacted.emit("smoke")

func _derive() -> void:
	var sum_x := 0.0
	var sum_t := Vector2.ZERO
	var vs := {}
	var b := 0.0
	for p in parts:
		var row: Dictionary = TABLE[p.species][p.part]
		var x: float = p.x
		sum_x += x
		# dried herbs pull the brew drier
		sum_t += (row.t + Vector2(0.0, -0.7 * p.get("dry", 0.0))) * x
		for v in row.v:
			vs[v] = vs.get(v, 0.0) + x * row.v[v] * p.potency
		b += x * (row.bane * p.get("bane_k", 1.0) + p.get("taint", 0.0))
	var solvent := water + honey + spirit + 0.08
	conc = sum_x / solvent
	var base := sum_t / sum_x if sum_x > 0.0001 else Vector2.ZERO
	# water makes it wetter and cooler, the fire hotter; boiling down concentrates;
	# honey pulls it warm and moist, spirit hot and dry
	var liq := water + honey + spirit + sum_x * 4.0 + 0.0001
	var ws := 0.5 * water / liq
	var hs := 0.5 * honey / liq
	var ss := 0.5 * spirit / liq
	var p2 := base * (1.0 - ws - hs - ss) + WATER_T * ws + HONEY_T * hs + SPIRIT_T * ss
	p2.x += (temp - 0.45) * 1.2
	# stirring sunwise turns the brew hot -> dry -> cold -> wet; widdershins back
	p2 = p2.rotated(-stir_angle)
	if scorch > 0.0:
		p2 = p2.lerp(Vector2(2.5, -2.5), scorch * 0.6)
	point = p2
	strengths.clear()
	var tincture := 1.0 + 0.6 * spirit_k()
	for v in vs:
		strengths[v] = vs[v] / solvent * tincture
	# honey soothes all by itself
	if honey > 0.0:
		strengths["soothing"] = strengths.get("soothing", 0.0) + honey_k() * 1.2
	bane = b / solvent
	# cleansing that is awake works against bane
	awake.clear()
	for v in strengths:
		var m := membership(v)
		if m > 0.5 and strengths[v] * m >= WAKE:
			awake[v] = strengths[v] * m
	if awake.has("cleansing"):
		bane = maxf(0.0, bane - awake.cleansing * 0.6)
	for v in awake:
		if not _awake_prev.has(v):
			woke.emit(v)
	for v in _awake_prev:
		if not awake.has(v):
			slept.emit(v)
	_awake_prev = awake.duplicate()

## 0..1, how deep the brew point sits inside a virtue's zone.
func membership(v: String) -> float:
	return membership_at(v, point)

static func membership_at(v: String, pt: Vector2) -> float:
	var z: Array = VIRTUES[v]
	var qx := smoothstep(-0.25, 0.25, pt.x * z[0])
	var qy := smoothstep(-0.25, 0.25, pt.y * z[1])
	var r := pt.length()
	var ring: float
	if z[2] == 0:
		ring = smoothstep(INNER - 0.2, INNER + 0.2, r) * (1.0 - smoothstep(OUTER - 0.2, OUTER + 0.2, r))
	else:
		ring = smoothstep(OUTER - 0.2, OUTER + 0.2, r)
	return qx * qy * ring

## How close a sleeping virtue is to waking: 0..1.
func nearness(v: String) -> float:
	if awake.has(v):
		return 1.0
	var s: float = strengths.get(v, 0.0)
	return clampf(membership(v), 0.0, 1.0) * clampf(s / WAKE, 0.0, 1.0)

# ---------------------------------------------------------------- readouts
const HUES := [
	[0.0, Color("e0862a")],      # hot: amber
	[45.0, Color("e2bd3a")],     # hot-wet: gold
	[90.0, Color("62a84e")],     # wet: green
	[135.0, Color("2f9c98")],    # cold-wet: teal
	[180.0, Color("3a68c4")],    # cold: blue
	[225.0, Color("5e4cb4")],    # cold-dry: indigo
	[270.0, Color("9a3f96")],    # dry: plum
	[315.0, Color("c23a3a")],    # hot-dry: crimson
	[360.0, Color("e0862a")],
]
const CLEAR := Color(0.13, 0.15, 0.16)
const MUD := Color("6b5a3e")

static func hue_for(p: Vector2) -> Color:
	var a := rad_to_deg(atan2(p.y, p.x))
	if a < 0.0:
		a += 360.0
	for i in HUES.size() - 1:
		var a0: float = HUES[i][0]
		var a1: float = HUES[i + 1][0]
		if a >= a0 and a <= a1:
			var c0: Color = HUES[i][1]
			var c1: Color = HUES[i + 1][1]
			return c0.lerp(c1, (a - a0) / (a1 - a0))
	return HUES[0][1]

## The colour you see in the pot.
func color() -> Color:
	return tint(color_of(point, conc, bane, scorch), honey_k(), spirit_k())

## Honey turns a brew golden; spirit brightens it.
static func tint(c: Color, hk: float, sk: float) -> Color:
	if hk > 0.0:
		c = c.lerp(Color("d89a2a"), clampf(hk * 1.4, 0.0, 0.5))
	if sk > 0.0:
		c = c.lightened(clampf(sk * 0.4, 0.0, 0.2))
	return c

static func color_of(pt: Vector2, cn: float, bn: float, sc := 0.0) -> Color:
	var hue := hue_for(pt)
	var vivid := smoothstep(0.25, 1.2, pt.length())
	var c := MUD.lerp(hue, vivid)
	var c2 := CLEAR.lerp(c, smoothstep(0.0, 0.55, cn))
	if bn > 0.15:
		c2 = c2.lerp(Color("2a3a1c"), clampf((bn - 0.15) * 0.5, 0.0, 0.35))
	if sc > 0.0:
		c2 = c2.lerp(Color("1c120c"), sc * 0.8)
	return c2

## 0 thin and clear .. 1 thick and syrupy.
func thickness() -> float:
	return clampf(thickness_of(point, conc, scorch) + honey_k() * 1.5, 0.0, 1.2)

static func thickness_of(pt: Vector2, cn: float, sc := 0.0) -> float:
	return clampf(-pt.y / 2.5, 0.0, 1.0) * smoothstep(0.0, 0.5, cn) + sc * 0.5

## Which virtues are awake for these strengths at this point in the plane.
static func awake_at(strs: Dictionary, pt: Vector2) -> Dictionary:
	var aw := {}
	for v in strs:
		var m := membership_at(v, pt)
		if m > 0.5 and strs[v] * m >= WAKE:
			aw[v] = strs[v] * m
	return aw

func snapshot() -> Dictionary:
	return {"point": point, "color": color(), "thick": thickness(), "conc": conc,
		"awake": awake.duplicate(), "strengths": strengths.duplicate(), "bane": bane,
		"impurity": murk(), "scorch": scorch, "honey": honey_k(), "spirit": spirit_k(), "herbs": herbs()}

## The simples that went into it, the most given-up first.
func herbs() -> Array:
	var by := {}
	for p in parts:
		by[p.species] = by.get(p.species, 0.0) + p.x
	var ids := by.keys()
	ids.sort_custom(func(a, b): return by[a] > by[b])
	return ids
