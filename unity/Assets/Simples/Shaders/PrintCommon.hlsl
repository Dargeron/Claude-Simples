// Shared pieces of the linocut print look.
//
// The world is printed in two inks on cream paper: indigo for shadow and cold,
// amber only on flames and lantern panes. Living things (plants, herbs, brews,
// potions) are hand-tinted in their own colours. Tone becomes one of three
// families: bare paper in the light, carved lines in the middle, solid ink in
// the dark. The lines follow each surface's grain, baked by Blender into UV0
// (x = metres across the grain, y = metres along it), and keep a steady
// spacing on screen by fading every other line in or out with distance.
#ifndef SIMPLES_PRINT_COMMON
#define SIMPLES_PRINT_COMMON

// Set by PrintGlobals.cs (already linear)
float4 _PrintPaper;      // cream paper
float4 _PrintInk;        // indigo
float4 _PrintAmber;      // warm ink for flames
float4 _PrintTone;       // x: below = solid ink, y: above = paper, z: exposure, w: ambient
float4 _PrintLines;      // x: target pixels between lines, y: wobble, z: chatter, w: unused
float4 _MoonDir;         // xyz: direction to the moon (world)

// Line period in metres for each surface class (see house_kit.py):
// DEFAULT WOOD PLASTER STONE IRON FLOOR SNOW PINE GLASS FLAME CLOTH FROST LIVING BRASS PAPER SKY
static const float PRINT_PERIOD[16] = { 0.02, 0.016, 0.03, 0.014, 0.012, 0.024, 0.09, 0.06, 0.02, 0.02, 0.012, 0.02, 0.02, 0.012, 0.016, 0.05 };

float PrintHash(float2 p)
{
	p = frac(p * float2(123.34, 456.21));
	p += dot(p, p + 45.32);
	return frac(p.x * p.y);
}

float PrintNoise(float2 p)
{
	float2 i = floor(p);
	float2 f = frac(p);
	float2 u = f * f * (3.0 - 2.0 * f);
	float a = PrintHash(i);
	float b = PrintHash(i + float2(1, 0));
	float c = PrintHash(i + float2(0, 1));
	float d = PrintHash(i + float2(1, 1));
	return lerp(lerp(a, b, u.x), lerp(c, d, u.x), u.y);
}

float PrintLum(float3 c)
{
	return dot(c, float3(0.299, 0.587, 0.114));
}

// Ink coverage (0..1) of carved lines at coordinate x (in line periods),
// each line `w` of a period wide, antialiased over the pixel footprint.
float PrintLineCoverage(float x, float w, float along, float dashAmount)
{
	float idx = round(x);
	float d = abs(x - idx);
	float aa = max(fwidth(x), 1e-4);
	float cov = 1.0 - smoothstep(w * 0.5 - aa, w * 0.5 + aa, d);
	// gouge lines break now and then, like a hand-cut block
	float dash = PrintNoise(float2(along * 9.0, idx * 7.13));
	cov *= 1.0 - dashAmount * step(0.82, dash);
	return cov;
}

// The printed tone of a surface: 1 = ink, 0 = paper. `tone` is the lit
// brightness (0 dark .. 1 bright); `lines` is UV0 in metres; `cls` the class.
float PrintInkCoverage(float tone, float2 lines, int cls)
{
	float lo = _PrintTone.x;
	float hi = _PrintTone.y;
	float period = PRINT_PERIOD[clamp(cls, 0, 15)];

	// a hand-cut line wanders a little
	float wob = (PrintNoise(float2(lines.y * 2.3, lines.x * 0.7)) - 0.5) * _PrintLines.y;
	float c = lines.x / period + wob;

	// keep the spacing near the target on screen: pick the octave whose
	// spacing is between target and twice target, blend toward the next
	float ppl = 1.0 / max(fwidth(c), 1e-5);
	float lvl = log2(_PrintLines.x / ppl);
	float n = floor(lvl);
	float f = lvl - n;
	float s0 = exp2(-n);
	float x0 = c * s0;
	float x1 = c * s0 * 0.5;

	float t = saturate((tone - lo) / max(hi - lo, 1e-3));   // 0 at solid, 1 at paper
	float w = saturate(1.0 - t);                          // line width, as a share of the period
	w = w * 0.9 + 0.05;
	float along = lines.y / period * 0.05;
	// lines break only in the lighter tones; dark tones keep solid runs
	float dashes = 0.7 * t;
	float cov0 = PrintLineCoverage(x0, w, along, dashes);
	float cov1 = PrintLineCoverage(x1, w, along * 0.5, dashes);
	float lineCov = lerp(cov0, cov1, f);

	// solid ink, with a few lines carved out of it along the grain
	float idx = round(x0);
	// short broken gouges, not endless lines
	float carveLine = 1.0 - PrintLineCoverage(x0 + 0.5, 0.86, along, 0.0);
	float gouge = step(0.62, PrintNoise(float2(along * 14.0, idx * 5.7)));
	float solidCov = 1.0 - step(0.9, PrintHash(float2(idx, 3.7))) * gouge * carveLine * 0.9;

	// paper, with a little stray chatter from the gouge
	float chatLine = PrintLineCoverage(x0, 0.14, along, 0.0);
	float chat = step(1.0 - _PrintLines.z, PrintNoise(float2(along * 12.0, idx * 3.1))) * step(tone, hi + 0.35);
	float paperCov = chat * chatLine;

	// (all three are computed above so the derivatives stay outside branches)
	float cov = tone <= lo ? solidCov : (tone >= hi ? paperCov : lineCov);
	return saturate(cov);
}

float3 PrintColour(float inkCov)
{
	return lerp(_PrintPaper.rgb, _PrintInk.rgb, inkCov);
}

#endif
