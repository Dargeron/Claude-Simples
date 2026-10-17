shader_type canvas_item;
// the view already carries the night and the lights: don't apply them twice
render_mode unshaded;
// The view through the loupe: a disc of the magnified world, a little
// darker and bluer at the rim, with a highlight on the glass.

void fragment() {
	vec2 d = UV - vec2(0.5);
	float r = length(d) * 2.0;
	vec4 c = texture(TEXTURE, UV);
	// slight barrel bulge already comes from the zoom; darken towards the rim
	float rim = smoothstep(0.75, 1.0, r);
	c.rgb = mix(c.rgb, c.rgb * vec3(0.78, 0.8, 0.86), rim);
	// a curved highlight in the upper left
	float hl = smoothstep(0.08, 0.0, abs(length(d - vec2(-0.08, -0.08)) - 0.34)) * smoothstep(0.1, -0.25, d.x + d.y);
	c.rgb += vec3(0.35) * hl;
	c.a = 1.0 - smoothstep(0.96, 1.0, r);
	COLOR = c;
}
