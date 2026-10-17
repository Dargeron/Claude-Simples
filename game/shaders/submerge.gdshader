shader_type canvas_item;
// For a tool dipped into the brew: the part under the surface is tinted and dimmed.
uniform vec4 liquid_col : source_color = vec4(0.2, 0.2, 0.2, 1.0);
uniform vec2 bowl_uv = vec2(0.19, 0.84);
uniform float radius_uv = 0.3;
uniform float submerge = 0.0;
uniform float thick = 0.0;

void fragment() {
	vec4 c = texture(TEXTURE, UV);
	float d = distance(UV * vec2(1.0, 1.09), bowl_uv * vec2(1.0, 1.09));
	float under = submerge * (1.0 - smoothstep(radius_uv * 0.8, radius_uv, d));
	c.rgb = mix(c.rgb, liquid_col.rgb, under * mix(0.55, 0.9, thick));
	c.a *= 1.0 - under * mix(0.35, 0.7, thick);
	COLOR = c;
}
