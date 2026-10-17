class_name Lore
extends RefCounted
## What is true about picking a simple, and what is only said. None of it is
## shown; you find it out by how strong the brew comes, or doesn't.
##   - Aromatic herbs (the sages, the Tongues, the garlic) are weak while the
##     dew is on them and strongest mid-morning; rain dulls them.
##   - The Bells want the heat of the day.
##   - Moon lore is true of Widow's Lace (her harm waxes with the moon) and
##     false of everything else, whatever the old women say.
##   - Pinch off a plant's flowers and for a day its leaves are stronger.

static func vitality(species: String, kind: String, day_t: float, phase: float, rain: float, pinched: bool) -> Dictionary:
	var v := 1.0
	var bane := 1.0
	var base := species.trim_suffix("2")
	if base in ["sage", "lion", "ramsons"]:
		v *= lerpf(0.75, 1.0, smoothstep(0.08, 0.22, day_t))
		v *= 1.0 + 0.25 * exp(-pow((day_t - 0.33) / 0.1, 2.0))
		v *= 1.0 - 0.15 * rain
	if base == "bell" and kind in ["flower", "sprig", "plant"]:
		v *= 1.0 + 0.25 * exp(-pow((day_t - 0.5) / 0.12, 2.0))
	if species == "lace2":
		var full := (1.0 - cos(phase * TAU)) * 0.5
		bane *= 1.0 + 0.6 * full
	if pinched and kind == "leaf":
		v *= 1.15
	return {"vital": v, "bane_k": bane}
