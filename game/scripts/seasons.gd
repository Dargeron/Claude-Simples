class_name Seasons
extends RefCounted
## The turning year: four seasons of two moons each, sixteen days apiece.
## Spring first. The seasons change the light, what grows wild in the lane,
## how fast the glasshouse grows, the weather, and what the village needs.

const NAMES := ["spring", "summer", "autumn", "winter"]
const DAYS := 16

static func of_day(day: int) -> String:
	return NAMES[(maxi(day, 1) - 1) / DAYS % 4]

## A light over everything: fresh, warm, golden, cold. Gentle, since the
## views outside are painted for each season already.
static func tint(s: String) -> Color:
	match s:
		"summer":
			return Color(1.02, 1.0, 0.96)
		"autumn":
			return Color(1.01, 0.97, 0.91)
		"winter":
			return Color(0.93, 0.95, 1.0)
	return Color(1.0, 1.0, 1.0)

## How fast things grow in the glasshouse. The glass keeps off the worst.
static func growth(s: String) -> float:
	match s:
		"summer":
			return 1.15
		"autumn":
			return 0.85
		"winter":
			return 0.6
	return 1.0

static func weather_chance(s: String) -> Dictionary:
	match s:
		"summer":
			return {"fair": 0.75, "rain": 0.15, "mist": 0.1}
		"autumn":
			return {"fair": 0.4, "rain": 0.3, "mist": 0.3}
		"winter":
			return {"fair": 0.45, "snow": 0.3, "mist": 0.15, "rain": 0.1}
	return {"fair": 0.45, "rain": 0.35, "mist": 0.2}
