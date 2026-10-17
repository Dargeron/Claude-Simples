shader_type canvas_item;
// The brew's surface, drawn from the dye canvas. UV spans the liquid ellipse's
// bounding box, so p = UV*2-1 is a point on the unit disk.

uniform float thick = 0.0;          // 0 thin and clear .. 1 syrupy
uniform float glow = 0.0;           // pulse when a virtue wakes
uniform vec4 glow_col : source_color = vec4(1.0, 0.95, 0.8, 1.0);
uniform float swirl = 0.0;          // accumulated rotation of the vortex
uniform float fire = 0.0;
uniform float boil = 0.0;
uniform float t_time = 0.0;

float hash(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
float noise(vec2 p) {
	vec2 i = floor(p); vec2 f = fract(p);
	f = f * f * (3.0 - 2.0 * f);
	return mix(mix(hash(i), hash(i + vec2(1, 0)), f.x), mix(hash(i + vec2(0, 1)), hash(i + vec2(1, 1)), f.x), f.y);
}

void fragment() {
	vec2 p = UV * 2.0 - 1.0;
	float r = length(p);
	float a = atan(p.y, p.x) + swirl;
	// ripples rotate with the swirl; thin liquids wobble more
	float wob = mix(0.014, 0.004, thick) + boil * 0.01;
	vec2 rp = vec2(cos(a), sin(a)) * r;
	vec2 off = vec2(noise(rp * 4.0 + t_time * 0.6) - 0.5, noise(rp * 4.0 - t_time * 0.5 + 7.0) - 0.5) * wob * 2.0;
	vec4 c = texture(TEXTURE, UV + off);
	// depth: the wall's shadow darkens the edge, more at the back
	float edge = smoothstep(0.5, 1.02, r);
	c.rgb *= mix(1.0, 0.5, edge * (0.7 + 0.3 * smoothstep(0.3, -0.8, p.y)));
	// thick brews grow a matte skin
	float skin = noise(rp * 9.0 + t_time * 0.05) * noise(rp * 3.0 - 3.0);
	c.rgb = mix(c.rgb, c.rgb * (0.85 + skin * 0.35), thick * 0.6);
	// window light: a soft streak on the upper left, broken by ripples
	vec2 hp = (p + off * 14.0) - vec2(-0.32, -0.42);
	float spec = exp(-(hp.x * hp.x * 2.2 + hp.y * hp.y * 9.0) * 3.0);
	float ring = 0.5 + 0.5 * sin(r * 22.0 - t_time * 1.4 + a * 2.0);
	c.rgb += vec3(1.0, 0.96, 0.86) * spec * mix(0.42, 0.1, thick) * mix(0.6, 1.0, ring);
	// the fire below warms the near edge
	c.rgb += vec3(1.0, 0.45, 0.12) * fire * 0.16 * smoothstep(0.2, 1.0, p.y) * (0.8 + 0.2 * sin(t_time * 9.0));
	// waking glow
	c.rgb = mix(c.rgb, glow_col.rgb, glow * 0.55 * (1.0 - r * 0.5));
	COLOR = vec4(c.rgb, 1.0);
}
