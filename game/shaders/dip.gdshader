shader_type canvas_item;
// For things put into the cauldron (ladle, bottles): what lies below the
// liquid surface is tinted by the brew, and what has gone down behind the
// pot's front wall is hidden. Ellipses are in canvas coordinates.

uniform vec2 l_center = vec2(0.0);
uniform vec2 l_radii = vec2(1.0);
uniform vec2 o_center = vec2(0.0);
uniform vec2 o_radii = vec2(1.0);
uniform vec4 liquid_col : source_color = vec4(0.2, 0.2, 0.2, 1.0);
uniform float thick = 0.0;
uniform float active = 0.0;
uniform float has_liquid = 1.0;

varying vec2 world;

void vertex() {
	world = (MODEL_MATRIX * vec4(VERTEX, 0.0, 1.0)).xy;
}

void fragment() {
	vec4 c = COLOR;
	if (active > 0.0) {
		vec2 dO = (world - o_center) / o_radii;
		if (abs(dO.x) < 1.0) {
			float front = o_center.y + o_radii.y * sqrt(1.0 - dO.x * dO.x);
			float hide = smoothstep(front - 2.0, front + 2.0, world.y);
			c.a *= 1.0 - hide * active;
		}
		vec2 dl = (world - l_center) / l_radii;
		float under = (1.0 - smoothstep(0.96, 1.02, length(dl))) * active * has_liquid;
		c.rgb = mix(c.rgb, liquid_col.rgb, under * mix(0.55, 0.92, thick));
		c.a *= 1.0 - under * mix(0.3, 0.75, thick);
	}
	COLOR = c;
}
