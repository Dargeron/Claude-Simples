class_name River
extends Lane
## The riverbank below the village, past the end of the lane: water mint and
## its dumb twin along the edge, Knitbone in the wet grass, and an old
## pollarded willow whose bark, scored with the shears, can be peeled once
## a day.

const WILLOW := Rect2(300, 450, 420, 560)     # the trunk, in background pixels

var bark_day := -1

func _init() -> void:
	front_y = 1262.0
	back_y = 975.0
	front_x = [980.0, 1520.0, 2080.0, 2620.0, 3020.0]
	back_x = [1250.0, 1800.0, 2350.0, 2850.0]
	mix = {
		"spring": [{"mint": 2, "mint2": 2, "knit": 2, "knit2": 1}, {"mint": 3, "mint2": 3, "cham": 1}],
		"summer": [{"mint": 3, "mint2": 3, "knit": 1, "lace2": 1, "cham": 1, "cham2": 1}, {"mint": 2, "mint2": 2, "knit": 1, "knit2": 1}],
		"autumn": [{"mint": 2, "mint2": 2, "knit": 1}, {"mint": 1, "mint2": 1}],
		"winter": [{}, {}],
	}
	bgs = {"spring": "res://assets/art/bg_river_spring.jpg", "summer": "res://assets/art/bg_river.jpg",
		"autumn": "res://assets/art/bg_river_autumn.jpg", "winter": "res://assets/art/bg_river_winter.jpg"}
	regrow = {"spring": 0.8, "summer": 0.7, "autumn": 0.4, "winter": 0.0}
	fungi = {"summer": 0.04, "autumn": 0.3}

func willow_hit(gp: Vector2) -> bool:
	var lp := (to_local(gp) - Vector2(ox, 0)) / s
	return WILLOW.has_point(lp)

## Shears on the trunk: a strip of bark, if the tree has not given one today.
func take_bark(day: int) -> bool:
	if bark_day == day:
		return false
	bark_day = day
	return true

func to_save() -> Array:
	var out := super.to_save()
	out.append({"bark_day": bark_day})
	return out

func restore(list: Array) -> void:
	if not list.is_empty() and list[list.size() - 1].has("bark_day"):
		bark_day = list[list.size() - 1].bark_day
		list = list.slice(0, list.size() - 1)
	super.restore(list)
