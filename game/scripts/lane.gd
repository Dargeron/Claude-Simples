class_name Lane
extends Node2D
## The lane outside the front door: a verge of wild plants along the path and
## a few more at the foot of the wall. Nothing out here comes with a packet.
## What you pull up may come back overnight, and not always as the same thing.

const REF_H := 1344.0                  # bg_lane is 3168 x 1344
const FRONT_Y := 1262.0                # the verge, in background pixels
const BACK_Y := 905.0                  # the foot of the wall, behind the path
const FRONT_X := [430.0, 1000.0, 1570.0, 2140.0, 2710.0]
const BACK_X := [720.0, 1290.0, 1860.0, 2430.0, 2990.0]
const FRONT_SCALE := 0.8
const BACK_SCALE := 0.56
# what grows where, by season, as weights: the verge is sunny, the wall foot shady
const MIX := {
	"spring": [{"lace": 3, "lace2": 3, "lion": 1, "lion2": 1}, {"ramsons": 4, "ramsons2": 4, "knit": 1, "knit2": 1}],
	"summer": [{"lace": 2, "lace2": 2, "lion": 2, "lion2": 2, "bell": 2, "bell2": 2, "cham": 2, "cham2": 2}, {"ramsons": 1, "ramsons2": 1, "lace2": 1, "sage": 1, "knit": 2, "knit2": 2}],
	"autumn": [{"bell": 2, "bell2": 2, "lion": 1, "lion2": 1, "lace2": 1}, {"sage": 2, "sage2": 2}],
	"winter": [{}, {"sage2": 1}],
}
const REGROW := {"spring": 0.8, "summer": 0.6, "autumn": 0.4, "winter": 0.08}
const BG := {"spring": "res://assets/art/bg_lane_spring.jpg", "summer": "res://assets/art/bg_lane.jpg",
	"autumn": "res://assets/art/bg_lane_autumn.jpg", "winter": "res://assets/art/bg_lane_winter.jpg"}

var g
var ox := 0.0
var s := 1.0
var bg: Sprite2D
var wild: Array = []                   # [{plant, row, bx}]
var season := "spring"
# what this place is like: the river reuses all of this with its own values
var front_y: float = FRONT_Y
var back_y: float = BACK_Y
var front_x: Array = FRONT_X
var back_x: Array = BACK_X
var mix: Dictionary = MIX
var bgs: Dictionary = BG
var regrow: Dictionary = REGROW
# mushrooms: the chance a bare spot has one by morning, by season
var fungi: Dictionary = {"autumn": 0.12}

func build(garden, x0: float, k: float) -> void:
	g = garden
	season = Seasons.of_day(g.day)
	bg = Sprite2D.new()
	bg.texture = load(bgs[season])
	bg.centered = false
	bg.z_index = -10
	add_child(bg)
	var rng := RandomNumberGenerator.new()
	rng.randomize()
	for i in back_x.size():
		_add(1, back_x[i], _pick(_mix(1), rng), rng)
	for i in front_x.size():
		_add(0, front_x[i], _pick(_mix(0), rng), rng)
	layout(x0, k)

func _mix(row: int) -> Dictionary:
	return mix[season][row]

## The year turns: a new picture of the lane, and in winter the wild
## things die back to the root.
func set_season(sn: String) -> void:
	if sn == season:
		return
	season = sn
	bg.texture = load(bgs[season])
	# what is out of its season dies back: all of it in winter, most of it otherwise
	for e in wild:
		var p: Plant = e.plant
		if not p.alive or p.species_id.begins_with("x"):
			continue
		var in_season: bool = mix[season][0].has(p.species_id) or mix[season][1].has(p.species_id)
		if season == "winter" and not in_season:
			p.alive = false
		elif not in_season and randf() < 0.6:
			p.alive = false

func _pick(mix: Dictionary, rng: RandomNumberGenerator) -> String:
	if mix.is_empty():
		return ""
	var total := 0
	for k in mix:
		total += mix[k]
	var r := rng.randi_range(1, total)
	for k in mix:
		r -= mix[k]
		if r <= 0:
			return k
	return mix.keys()[0]

func _add(row: int, bx: float, id: String, rng: RandomNumberGenerator) -> void:
	var p := Plant.new()
	p.set_meta("wild", true)
	p.z_index = 1 if row == 0 else -2
	p.set_species(id if id != "" else "lace", rng.randf_range(1.0, 1.4), rng.randi_range(1, 100000))
	if id == "":
		p.alive = false
	add_child(p)
	p.rustled.connect(g._on_rustle)
	wild.append({"plant": p, "row": row, "bx": bx})

func at(p: Vector2) -> Vector2:
	return Vector2(ox, 0) + p * s

func width() -> float:
	return bg.texture.get_width() * s

func layout(x0: float, k: float) -> void:
	ox = x0
	s = k
	bg.position = Vector2(ox, 0)
	bg.scale = Vector2.ONE * s
	for e in wild:
		var p: Plant = e.plant
		var y: float = front_y if e.row == 0 else back_y
		p.position = at(Vector2(e.bx, y))
		p.scale = Vector2.ONE * (FRONT_SCALE if e.row == 0 else BACK_SCALE) * s / (1200.0 / REF_H)

func plants() -> Array:
	var out := []
	for e in wild:
		out.append(e.plant)
	return out

## Where a loose thing comes to rest: the verge.
func surface_y(_x: float) -> float:
	return (front_y - 20.0) * s

## Out here plants water themselves and the light is generous.
func tend(delta: float) -> void:
	for e in wild:
		var p: Plant = e.plant
		p.moisture = 0.85
		p.light = 0.85 if e.row == 0 else 0.6

func set_growth_speed(k: float) -> void:
	for e in wild:
		e.plant.growth_speed = k

## Overnight: what was pulled up may seed itself again, as one thing or
## another; now and then something new comes up in a gap.
func night(wet := false) -> void:
	var rng := RandomNumberGenerator.new()
	rng.randomize()
	for e in wild:
		var p: Plant = e.plant
		if p.alive and Genome.SPECIES.get(p.species_id, {}).get("fungus", false):
			# a mushroom lasts a day, then it is slime
			p.alive = false
			continue
		if p.alive:
			p.ripen()
			continue
		# after rain (and the mist counts) the caps come up overnight
		var fc: float = fungi.get(season, 0.0) * (2.2 if wet else 1.0)
		if e.row == 0 and fc > 0.0 and rng.randf() < fc:
			p.set_species("cap" if rng.randf() < 0.55 else "cap2", 1.6, rng.randi_range(1, 100000))
			continue
		var id := _pick(_mix(e.row), rng)
		if id != "" and rng.randf() < regrow[season]:
			p.set_species(id, rng.randf_range(0.25, 0.5), rng.randi_range(1, 100000))

func to_save() -> Array:
	var out := []
	for e in wild:
		var p: Plant = e.plant
		out.append({"species": p.species_id, "seed": p.plant_seed, "clock": p.clock, "alive": p.alive, "cuts": p.cuts_to_save()})
	return out

func restore(list: Array) -> void:
	for i in mini(list.size(), wild.size()):
		var sv: Dictionary = list[i]
		if not Genome.SPECIES.has(sv.get("species", "")):
			continue
		var p: Plant = wild[i].plant
		p.set_species(sv.species, sv.get("clock", 1.0), sv.get("seed", -1))
		p.alive = sv.get("alive", true)
		p.cuts_restore(sv.get("cuts", []))
