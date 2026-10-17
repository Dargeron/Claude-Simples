class_name Woozy
extends ColorRect
## After chewing something you shouldn't have: the room swims a while, the
## edges go a sickly green, and things are doubled. It passes.

const SHADER := """
shader_type canvas_item;
uniform sampler2D screen_tex : hint_screen_texture, filter_linear;
uniform float amt = 0.0;
uniform float tt = 0.0;
void fragment() {
	vec2 uv = SCREEN_UV;
	uv.x += sin(uv.y * 9.0 + tt * 1.3) * 0.006 * amt;
	uv.y += sin(uv.x * 7.0 + tt * 1.1) * 0.005 * amt;
	vec4 c = texture(screen_tex, uv);
	vec4 c2 = texture(screen_tex, uv + vec2(0.006, 0.003) * amt * sin(tt * 0.7));
	c = mix(c, c2, 0.35 * amt);
	float v = distance(SCREEN_UV, vec2(0.5));
	c.rgb = mix(c.rgb, c.rgb * vec3(0.9, 1.0, 0.82), smoothstep(0.3, 0.75, v) * amt);
	COLOR = vec4(c.rgb, 1.0);
}
"""

var left := 0.0          # seconds of it still to go
var total := 1.0
var strength := 0.0
var t := 0.0
var _mat: ShaderMaterial

func _ready() -> void:
	mouse_filter = Control.MOUSE_FILTER_IGNORE
	var sh := Shader.new()
	sh.code = SHADER
	_mat = ShaderMaterial.new()
	_mat.shader = sh
	material = _mat
	visible = false

func start(secs: float, k: float) -> void:
	total = maxf(secs, left)
	left = total
	strength = clampf(maxf(k, strength), 0.0, 1.0)
	visible = true

func _process(delta: float) -> void:
	if left <= 0.0:
		if visible:
			visible = false
		return
	t += delta
	left -= delta
	# comes on over a few seconds, eases off at the end
	var u := 1.0 - left / total
	var a := strength * smoothstep(0.0, 0.12, u) * (1.0 - smoothstep(0.7, 1.0, u))
	_mat.set_shader_parameter("amt", a)
	_mat.set_shader_parameter("tt", t)
	if left <= 0.0:
		strength = 0.0
		visible = false
