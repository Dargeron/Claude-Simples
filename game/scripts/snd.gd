class_name Snd
extends RefCounted
## Sound helpers.
##
## Every change to the volume of a sound that is playing makes the mixer swap
## that sound's settings while it mixes. Done every frame for every loop it is
## wasteful, and under load it has crashed the mixer (seen in testing, 0.33).
## So a volume is only set when it has really changed, and a loop that has
## gone quiet is paused rather than mixed at -80 dB.

const QUIET := -58.0          # below this a loop might as well be silent

## (Layered music stems pass pause_quiet false: paused, a stem would drift
## out of step with the others.)
static func set_vol(p: AudioStreamPlayer, db: float, pause_quiet := true) -> void:
	if p == null:
		return
	if db <= QUIET and pause_quiet:
		if not p.stream_paused:
			p.stream_paused = true
		return
	if absf(p.volume_db - db) > 0.15:
		p.volume_db = db
	if p.stream_paused:
		p.stream_paused = false
