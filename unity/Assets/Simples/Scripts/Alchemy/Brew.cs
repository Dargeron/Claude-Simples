using System.Collections.Generic;
using UnityEngine;

namespace Simples.Alchemy
{
	/// The brew in the great cauldron: a glowing surface in the potion's colour
	/// and bubbles that rise and burst. How hard it bubbles (0 = still, 1 = a
	/// rolling boil) is the cauldron's heat made visible.
	public class Brew : MonoBehaviour
	{
		public Material living;
		public float radius = 0.43f;
		public Color colour = new Color(0.38f, 0.82f, 0.44f);
		[Range(0, 1)] public float heat = 0.35f;
		/// How brightly it shines: the cauldron's sign that the heat is right (0 dull, 1 shining).
		[Range(0, 1)] public float shine;

		Mesh surface;
		MeshFilter surfaceFilter;
		readonly List<MeshFilter> bubbleFilters = new List<MeshFilter>();
		Color shown;
		readonly List<Transform> bubbles = new List<Transform>();
		readonly List<float> life = new List<float>();

		void Start()
		{
			var k = new MeshKit(Matrix4x4.identity).Paint(new Color(colour.r, colour.g, colour.b, 1f), MeshKit.Uv.None);
			k.Cylinder(new Vector3(0, -0.01f, 0), radius, 0.01f, 40);
			var go = k.Make("Surface", transform, living, false);
			surface = go.GetComponent<MeshFilter>().sharedMesh;
			surfaceFilter = go.GetComponent<MeshFilter>();
			shown = colour;
			for (int i = 0; i < 9; i++)
			{
				var b = new MeshKit(Matrix4x4.identity).Paint(new Color(colour.r, colour.g, colour.b, 1f), MeshKit.Uv.None);
				b.Cylinder(new Vector3(0, -0.012f, 0), 0.02f, 0.024f, 10, 0.006f);
				var bg = b.Make("Bubble", transform, living, false);
				bubbles.Add(bg.transform);
				bubbleFilters.Add(bg.GetComponent<MeshFilter>());
				life.Add(Random.value);
			}
		}

		AudioSource boil;

		void Update()
		{
			// the sound of it: a simmer that rises with the heat
			if (boil == null)
				boil = Sfx.Loop("boil_loop", transform, 0f, 1f, 7f);
			boil.volume = Mathf.Clamp01(heat * heat) * Mathf.Clamp01(radius / 0.43f + 0.3f) * 0.55f * Sfx.volume;
			boil.pitch = 0.85f + 0.3f * heat;

			// dull when the heat is wrong, shining when it is right (in steps, so the mesh isn't repainted every frame)
			float glow = Mathf.Lerp(0.7f, 1.22f, Mathf.Round(shine * 8f) / 8f);
			var eff = new Color(Mathf.Clamp01(colour.r * glow), Mathf.Clamp01(colour.g * glow), Mathf.Clamp01(colour.b * glow), 1f);
			if (shown != eff)
			{
				shown = eff;
				PlantShapes.Paint(surfaceFilter, eff);
				var light = new Color(Mathf.Clamp01(eff.r * 1.15f), Mathf.Clamp01(eff.g * 1.15f), Mathf.Clamp01(eff.b * 1.15f), 1f);
				foreach (var b in bubbleFilters)
					PlantShapes.Paint(b, light);
			}
			// bubbles swell and burst; more and faster the hotter it is
			float rate = Mathf.Lerp(0.15f, 2.2f, heat);
			for (int i = 0; i < bubbles.Count; i++)
			{
				life[i] += Time.deltaTime * rate * (0.7f + 0.6f * ((i * 0.37f) % 1f));
				if (life[i] >= 1f)
				{
					life[i] -= 1f;
					float a = Random.value * Mathf.PI * 2, r = Mathf.Sqrt(Random.value) * radius * 0.8f;
					bubbles[i].localPosition = new Vector3(Mathf.Cos(a) * r, 0, Mathf.Sin(a) * r);
				}
				bool active = i < Mathf.CeilToInt(bubbles.Count * Mathf.Clamp01(heat * 1.2f + 0.1f));
				float s = active ? Mathf.Sin(life[i] * Mathf.PI) * Mathf.Lerp(0.6f, 1.6f, heat) : 0f;
				bubbles[i].localScale = new Vector3(s, s, s);
			}
		}
	}
}
