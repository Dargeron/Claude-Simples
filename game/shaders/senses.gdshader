shader_type canvas_item;
// What a taste of the brew does to you, for a little while.
uniform sampler2D screen_tex : hint_screen_texture, filter_linear;
uniform float sleepy = 0.0;     // heavy eyelids: dark edges that blink
uniform float sick = 0.0;       // queasy: green and swimming
uniform float bright = 0.0;     // clarity: sharper, more saturated
uniform float warm = 0.0;       // a glow
uniform float soft = 0.0;       // soothing: softened edges
uniform float pulse = 0.0;      // courage: heartbeat at the edges
uniform float t = 0.0;

void fragment() {
	vec2 uv = SCREEN_UV;
	vec2 c = uv - 0.5;
	float r = length(c * vec2(1.6, 1.0));
	// swimming
	uv += vec2(sin(uv.y * 9.0 + t * 1.3), cos(uv.x * 7.0 + t * 1.1)) * 0.006 * sick;
	float blur = soft * smoothstep(0.25, 0.75, r) * 2.5 + sick * 1.2 + sleepy * smoothstep(0.3, 0.8, r) * 2.0;
	vec2 o = vec2(0.0025, 0.004) * blur;
	vec3 col = texture(screen_tex, uv).rgb * 0.4;
	col += texture(screen_tex, uv + vec2(o.x, 0.0)).rgb * 0.15;
	col += texture(screen_tex, uv - vec2(o.x, 0.0)).rgb * 0.15;
	col += texture(screen_tex, uv + vec2(0.0, o.y)).rgb * 0.15;
	col += texture(screen_tex, uv - vec2(0.0, o.y)).rgb * 0.15;
	// clarity: push saturation and contrast a little
	float l = dot(col, vec3(0.3, 0.59, 0.11));
	col = mix(col, mix(vec3(l), col, 1.35), bright);
	col = mix(col, (col - 0.5) * 1.12 + 0.5, bright * 0.6);
	col = mix(col, col * vec3(1.08, 0.98, 0.86) + vec3(0.06, 0.03, 0.0), warm);
	col = mix(col, col * vec3(0.85, 1.05, 0.8), sick * 0.8);
	// heavy eyelids: the edges close and open slowly
	float lid = sleepy * (0.55 + 0.45 * sin(t * 0.9));
	col *= 1.0 - smoothstep(0.75 - lid * 0.45, 1.05 - lid * 0.4, r) * sleepy;
	// heartbeat
	float beat = pow(max(0.0, sin(t * 7.5)), 12.0);
	col = mix(col, col * vec3(1.15, 0.85, 0.8), pulse * beat * smoothstep(0.4, 1.0, r));
	COLOR = vec4(col, 1.0);
}
