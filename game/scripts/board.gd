class_name Board
extends Node2D
## Chopping board with its knife. Lay a herb on the board, then tap along it:
## the knife comes down where you tap. Finer pieces give themselves up faster
## in the pot, but delicate flowers bruise if you overdo it.

signal chopped(fine: float)

const TEX := Vector2(640, 395)
const TOP := Rect2(70, 60, 470, 250)      # the flat chopping surface, texture px
const KNIFE_TEX := Vector2(420, 70)

var board: Sprite2D
var knife: Sprite2D
var item: Herb = null
var t := 0.0
var _chop := 0.0             # knife animation 1 -> 0
var _chop_at := Vector2.ZERO

func _ready() -> void:
	board = Sprite2D.new()
	board.texture = load("res://assets/art/board.png")
	add_child(board)
	knife = Sprite2D.new()
	knife.texture = load("res://assets/art/knife.png")
	knife.z_index = 2
	add_child(knife)
	_rest_knife()

func top_rect() -> Rect2:
	return Rect2(TOP.position - TEX * 0.5, TOP.size)

func center() -> Vector2:
	return top_rect().get_center() + Vector2(0, 10)

func _rest_knife() -> void:
	knife.position = top_rect().position + Vector2(top_rect().size.x * 0.62, top_rect().size.y * 0.92)
	knife.rotation = -0.38

func catches(gp: Vector2) -> bool:
	var lp := to_local(gp)
	return top_rect().grow(30).has_point(lp) or (absf(lp.x - center().x) < 180.0 and lp.y < center().y and lp.y > center().y - 160.0)

func hit(gp: Vector2) -> bool:
	return top_rect().grow(20).has_point(to_local(gp))

func place(h: Herb) -> void:
	item = h
	h.held = false
	h.resting = true
	h.in_basket = true
	var big := h.kind in ["sprig", "plant"]
	var target := to_global(center())
	var tw := h.create_tween().set_parallel(true).set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_OUT)
	tw.tween_property(h, "global_position", target, 0.25)
	tw.tween_property(h, "rotation", PI * 0.5 + randf_range(-0.2, 0.2), 0.25)
	tw.tween_property(h, "scale", Vector2.ONE * h.base_scale * (0.62 if big else 1.0), 0.25)

func release_item() -> Herb:
	var h := item
	item = null
	return h

## A tap on the board: bring the knife down there.
func chop(gp: Vector2) -> void:
	_chop = 1.0
	_chop_at = to_local(gp)
	if item:
		var c: float = item.prep.get("chop", 0.0)
		item.prep["chop"] = minf(1.5, c + 0.11)
		item.queue_redraw()
		chopped.emit(item.prep.chop)
	else:
		chopped.emit(-1.0)

func _process(delta: float) -> void:
	t += delta
	_chop = move_toward(_chop, 0.0, delta * 6.0)
	if _chop > 0.0:
		var down := sin(_chop * PI)
		knife.position = _chop_at + Vector2(-30, -60 + 50.0 * down)
		knife.rotation = lerpf(-0.05, 0.08, down)
	elif knife.position.distance_to(top_rect().position + Vector2(top_rect().size.x * 0.62, top_rect().size.y * 0.92)) > 1.0:
		knife.position = knife.position.lerp(top_rect().position + Vector2(top_rect().size.x * 0.62, top_rect().size.y * 0.92), clampf(delta * 6.0, 0.0, 1.0))
		knife.rotation = lerp_angle(knife.rotation, -0.38, clampf(delta * 6.0, 0.0, 1.0))
