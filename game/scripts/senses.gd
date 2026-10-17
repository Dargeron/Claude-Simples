class_name Senses
extends Node2D
## Tasting the brew: a few words in your own head, and for a little while
## the world looks the way the brew makes you feel.

var rect: ColorRect
var mat: ShaderMaterial
var font: Font
var fx := {"sleepy": 0.0, "sick": 0.0, "bright": 0.0, "warm": 0.0, "soft": 0.0, "pulse": 0.0}
var lines: Array = []
var _text_a := 0.0
var _text_t := 0.0
var t := 0.0
var vs := Vector2(1920, 1200)

func _ready() -> void:
	rect = ColorRect.new()
	rect.mouse_filter = Control.MOUSE_FILTER_IGNORE
	mat = ShaderMaterial.new()
	mat.shader = load("res://shaders/senses.gdshader")
	rect.material = mat
	rect.visible = false
	add_child(rect)

## Taste a spoonful: returns nothing, shows the thought and starts the effects.
func taste(b: Brew) -> void:
	_feel(describe(b), b.awake, b.bane)

## Taste something already drawn off: a finger dipped in the crock.
func taste_snapshot(sn: Dictionary, extra: Array = []) -> void:
	var out: Array = extra.duplicate()
	if sn.is_empty():
		out.append("Nothing there.")
	else:
		out.append_array(_base_notes(sn.get("honey", 0.0), sn.get("spirit", 0.0)))
		if sn.conc >= 0.06 or out.size() == extra.size():
			out.append_array(_describe(sn.point, sn.conc, sn.awake, sn.strengths, sn.bane, sn.get("scorch", 0.0)))
		if sn.get("impurity", 0.0) >= 0.3:
			out.append("Gritty. Earthy, like a ditch.")
	_feel(out, sn.get("awake", {}), sn.get("bane", 0.0))

## A passing thought, in the same place as a taste or a smell.
func say(l: Array, secs := 3.5) -> void:
	lines = l
	_text_t = secs

## Crush a leaf between finger and thumb and smell it.
func sniff(h: Herb) -> void:
	var out: Array = []
	var crushed: bool = h.prep.get("chop", 0.0) > 0.3 or h.prep.get("ground", 0.0) > 0.3
	var dried: bool = h.prep.get("dried", 0.0) > 0.5
	if dried:
		out.append("Dry and papery, but it still smells:")
	elif crushed:
		out.append("Bruised, it smells strongly:")
	out.append(Genome.smell_of(h.species_id))
	if h.freshness < 0.3 and not dried:
		out.append("Gone limp. Faint, now.")
	lines = out
	_text_t = 4.0

func _feel(l: Array, aw: Dictionary, bane: float) -> void:
	lines = l
	_text_t = 6.0
	var strength := func(v): return clampf(aw.get(v, 0.0) * 1.6, 0.0, 1.0)
	fx.sleepy = maxf(fx.sleepy, strength.call("sleep"))
	fx.soft = maxf(fx.soft, strength.call("soothing"))
	fx.bright = maxf(fx.bright, strength.call("clarity"))
	fx.warm = maxf(fx.warm, maxf(strength.call("warming"), strength.call("vigour") * 0.6))
	fx.pulse = maxf(fx.pulse, strength.call("courage"))
	fx.sick = maxf(fx.sick, clampf((bane - 0.08) * 3.0, 0.0, 1.0))

static func describe(b: Brew) -> Array:
	if b.water < 0.03:
		return ["Nothing in the pot but a crust."]
	var out := _base_notes(b.honey_k(), b.spirit_k())
	if b.conc < 0.06:
		if out.is_empty():
			return ["Just water, " + ("hot." if b.temp > 0.6 else "and cold." if b.temp < 0.3 else "warm.")]
		return out
	out.append_array(_describe(b.point, b.conc, b.awake, b.strengths, b.bane, b.scorch))
	if b.scum > 0.1:
		out.append("A mouthful of grey scum. Earthy.")
	elif b.murk() >= Requests.MURKY:
		out.append("Gritty. Earthy, like a ditch.")
	return out

## Honey and spirit you taste before anything else.
static func _base_notes(hk: float, sk: float) -> Array:
	var out := []
	if hk > 0.06:
		out.append("Sweet as a comb." if hk > 0.15 else "A little sweet.")
	if sk > 0.06:
		out.append("It burns going down." if sk > 0.15 else "A warmth of spirit in it.")
	return out

static func _describe(p: Vector2, conc: float, awake: Dictionary, strengths: Dictionary, bane: float, scorch: float) -> Array:
	var out: Array = []
	if conc < 0.06:
		return ["Hardly anything. Water."]
	var feel := []
	if p.x > 1.2:
		feel.append("peppery, it warms me all the way down")
	elif p.x < -1.2:
		feel.append("cool in the mouth, like mint")
	if p.y > 1.2:
		feel.append("thin and watery")
	elif p.y < -1.2:
		feel.append("thick, it coats my tongue")
	if not feel.is_empty():
		out.append("It's " + ", ".join(feel) + ".")
	const NOTES := {"soothing": "Honeyed and soft.", "sleep": "Heavy. My eyelids want to close.",
		"cleansing": "Bitter, and very clean after.", "courage": "Sharp. My heart's going faster.",
		"binding": "It puckers, draws my mouth tight.", "clarity": "Bright, like cold air at dawn.",
		"warming": "Sweet and spicy.", "vigour": "Zesty. My fingers tingle."}
	const FAINT := {"soothing": "a little honey", "sleep": "something heavy", "cleansing": "a bitter edge",
		"courage": "a sharpness", "binding": "a dryness", "clarity": "something bright",
		"warming": "a little spice", "vigour": "a tingle"}
	for v in awake:
		out.append(NOTES[v])
	var hints := []
	for v in Brew.VIRTUES:
		if awake.has(v):
			continue
		var near := clampf(Brew.membership_at(v, p), 0.0, 1.0) * clampf(strengths.get(v, 0.0) / Brew.WAKE, 0.0, 1.0)
		if near > 0.4:
			hints.append(FAINT[v])
	if not hints.is_empty():
		out.append("Under it, " + " and ".join(hints.slice(0, 2)) + "...")
	if bane > 0.12:
		out.append("A tang like old pennies. My stomach turns.")
	if scorch > 0.2:
		out.append("Burnt.")
	if out.is_empty():
		out.append("Muddy. Like stewed grass.")
	return out

func _process(delta: float) -> void:
	t += delta
	vs = get_viewport_rect().size
	var any := false
	for k in fx:
		fx[k] = move_toward(fx[k], 0.0, delta / 18.0)
		if fx[k] > 0.001:
			any = true
		mat.set_shader_parameter(k, fx[k])
	mat.set_shader_parameter("t", t)
	rect.visible = any
	rect.size = vs
	_text_t -= delta
	_text_a = move_toward(_text_a, 1.0 if _text_t > 0.0 else 0.0, delta * 2.0)
	queue_redraw()

func _draw() -> void:
	if _text_a <= 0.01 or font == null:
		return
	var h := 40.0 + lines.size() * 44.0
	var w := 0.0
	for l in lines:
		w = maxf(w, font.get_string_size(l, HORIZONTAL_ALIGNMENT_LEFT, -1, 38).x)
	var r := Rect2(Vector2((vs.x - w) * 0.5 - 30.0, 150.0), Vector2(w + 60.0, h))
	draw_rect(r, Color(0.1, 0.07, 0.05, 0.45 * _text_a))
	for i in lines.size():
		draw_string(font, r.position + Vector2(30, 52 + i * 44), lines[i], HORIZONTAL_ALIGNMENT_LEFT, -1, 38, Color(1.0, 0.96, 0.86, _text_a))
