class_name Cat
extends Node2D
## Mouse, the old grey tabby who came with the house. She keeps to the warm
## places as the day goes round: under the glasshouse bench in the morning
## sun, the doorstep at noon in fair weather, the shop floor when the bell
## goes, and the hearth stone at night. Tap her and she shuts her eyes and
## purrs. She does nothing useful at all.

const POSES := {
	"sit": "res://assets/art/cat_sit.png",
	"sit_closed": "res://assets/art/cat_sit_closed.png",
	"loaf": "res://assets/art/cat_loaf.png",
	"sleep": "res://assets/art/cat_sleep.png",
	"walk": "res://assets/art/cat_walk.png",
}
const SCALE := 0.5

var g
var sprite: Sprite2D
var tex := {}
var spot := ""
var pose := "sit"
var met := false             # the first time you touch her, a word about her
var _pet_t := 0.0
var _walk: Dictionary = {}   # {dir, left} while she walks off-screen
var _fade := 1.0
var t := 0.0
var _check_t := 0.0

func setup(garden) -> void:
	g = garden
	for k in POSES:
		tex[k] = load(POSES[k])
	sprite = Sprite2D.new()
	sprite.centered = false
	add_child(sprite)
	_set_pose("loaf")

## Where she likes to be at this hour, in this weather and season.
func wanted_spot() -> String:
	var dt: float = g.day_t
	var cold: bool = g.season == "winter" or g.weather.today in ["rain", "snow"]
	if g.shop.waiting() and dt < 0.85:
		return "shop"
	if dt < 0.25:
		return "glass"
	if dt < 0.55:
		return "hearth" if cold else "lane"
	if dt < 0.8:
		return "shop"
	return "hearth"

## Each place: where her feet go in the world, how big she is there, and
## how she sits.
func spot_info(s: String) -> Dictionary:
	match s:
		"glass":
			return {"pos": Vector2(g.garden_w - 700.0, g.vs.y - 34.0), "k": g.bg_scale / 0.893, "pose": "loaf"}
		"lane":
			return {"pos": g.lane.at(Vector2(330, 1090)), "k": g.lane.s / 0.893, "pose": "sit"}
		"shop":
			return {"pos": g.shop.at(Vector2(1165, 1046)), "k": g.shop.s, "pose": "sit"}
	return {"pos": g.hearth.at(Vector2(1975, 1066)), "k": g.hearth.s, "pose": "sleep"}

func _set_pose(p: String) -> void:
	pose = p
	var tx: Texture2D = tex[p]
	sprite.texture = tx
	# the node sits at the middle of her feet
	sprite.position = Vector2(-tx.get_width() * 0.5, -tx.get_height())

func on_screen() -> bool:
	var sx: float = global_position.x
	return sx > -150.0 and sx < g.vs.x + 150.0

func hit(gp: Vector2) -> bool:
	if not visible or not _walk.is_empty():
		return false
	var lp := to_local(gp)
	var r := Rect2(sprite.position, sprite.texture.get_size()).grow(20.0)
	return r.has_point(lp)

## Stroked: eyes shut, a purr, and if she was asleep she stays asleep.
func pet() -> void:
	_pet_t = 3.2
	if pose == "sit":
		_set_pose("sit_closed")
	g._play("purr", -8.0, randf_range(0.95, 1.05))
	g._buzz(15)
	if not met:
		met = true
		g.senses.say(["Mouse. She came with the house,", "and she'll let you know where", "the warm places are."], 5.0)

func place(s: String) -> void:
	spot = s
	var info := spot_info(s)
	position = info.pos
	scale = Vector2.ONE * SCALE * info.k
	sprite.flip_h = s == "shop"
	_set_pose(info.pose)

func _process(delta: float) -> void:
	if g == null:
		return
	t += delta
	if _pet_t > 0.0:
		_pet_t -= delta
		if _pet_t <= 0.0 and pose == "sit_closed":
			_set_pose("sit")
	# breathing, when she is lying down
	var breathe := 1.0 + (0.012 * sin(t * 2.1) if pose in ["sleep", "loaf"] else 0.0)
	sprite.scale = Vector2(1.0, breathe)
	sprite.position.y = -sprite.texture.get_height() * breathe
	if not _walk.is_empty():
		position.x += _walk.dir * 210.0 * delta * scale.x / SCALE
		sprite.position.y += absf(sin(t * 9.0)) * -4.0
		_walk.left -= delta
		if _walk.left <= 0.0 or not on_screen():
			_walk = {}
			place(wanted_spot())
			_fade = 0.0
		return
	_fade = move_toward(_fade, 1.0, delta * 1.5)
	modulate.a = _fade
	_check_t -= delta
	if _check_t > 0.0:
		return
	_check_t = 1.0
	var want := wanted_spot()
	if want == spot:
		return
	if on_screen() and _pet_t <= 0.0 and pose != "sleep":
		# she gets up and wanders off, towards wherever she is going
		var dest: Vector2 = spot_info(want).pos
		_set_pose("walk")
		var dir := 1.0 if dest.x > position.x else -1.0
		sprite.flip_h = dir < 0.0
		_walk = {"dir": dir, "left": 6.0}
	elif not on_screen():
		place(want)
	elif pose == "sleep" and g.day_t < 0.2:
		# asleep on screen at dawn: she is simply gone when you look away
		pass
