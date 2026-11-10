using UnityEngine;

namespace Simples.Alchemy
{
	/// White heat: the crucible glows dull red, cherry, orange, yellow, white. Click
	/// once to pull it out while it's white. Too early it isn't done; too late it cracks.
	public class Calcination : HearthStation
	{
		MeshFilter crucible;
		Transform crucibleTr;
		float whiteAt, whiteFor, pulledAt = -1f;
		static readonly Color[] Heat = { new Color(0.3f, 0.06f, 0.04f), new Color(0.7f, 0.1f, 0.08f), new Color(0.95f, 0.42f, 0.1f), new Color(1f, 0.82f, 0.3f), new Color(1f, 0.98f, 0.92f) };
		static readonly string[] HeatName = { "dull red", "cherry", "orange", "yellow", "white" };

		protected override string HowTo => "Click (or tap, or Space) once, when the crucible glows white.";

		protected override void Build()
		{
			var k = new MeshKit(Matrix4x4.identity).Paint(Tint(Heat[0]), MeshKit.Uv.None);
			k.Cylinder(new Vector3(0, -0.07f, 0), 0.045f, 0.1f, 18, 0.065f);
			crucibleTr = k.Make("Crucible", transform, living).transform;
			crucible = crucibleTr.GetComponent<MeshFilter>();
			if (Model("Calcination") != null)
				return;
			var tongs = new MeshKit(transform.localToWorldMatrix).Paint(MeshKit.Ink(0.1f, MeshKit.Iron), MeshKit.Uv.Lines, Vector3.forward);
			tongs.Rod(new Vector3(0.22f, 0.02f, -0.1f), new Vector3(0.5f, 0.06f, -0.3f), 0.012f);
			tongs.Rod(new Vector3(0.24f, 0.02f, -0.08f), new Vector3(0.52f, 0.06f, -0.27f), 0.012f);
			tongs.Make("Tongs", transform, ink);
		}

		protected override void Begin()
		{
			whiteAt = Random.Range(5.2f, 7.2f) - Hardness * 1.2f;
			whiteFor = Mathf.Lerp(1.2f, 0.4f, Hardness);
			pulledAt = -1f;
			crucibleTr.localPosition = Vector3.zero;
		}

		float Glowing(float t)
		{
			// the coals breathe: the colours come unevenly
			float x = t / whiteAt;
			x += 0.04f * Mathf.Sin(t * 2.3f) + 0.03f * Mathf.Sin(t * 5.1f + 1f);
			return Mathf.Clamp01(x);
		}

		protected override (bool, string)? Tick(MiniInput input)
		{
			float t = playTime;
			float g = t >= whiteAt ? 1f : Glowing(t) * 0.97f;
			int stage = Mathf.Min(4, (int)(g * 4.999f));
			float f = g * 4f - Mathf.Floor(g * 4f);
			Color c = stage >= 4 ? Heat[4] : Color.Lerp(Heat[stage], Heat[stage + 1], f);
			Recolour(crucible, Glow(c));
			if (input.press)
			{
				crucibleTr.localPosition = new Vector3(0.05f, 0.16f, -0.05f);
				Fx.Sparks(crucibleTr.position + Vector3.up * 0.02f, stage >= 3 ? 16 : 6, stage >= 3 ? 1.1f : 0.6f);
				Sfx.Play("sizzle", 1.1f);
				if (t < whiteAt)
					return (false, "Too early: it was only " + HeatName[stage] + ", and isn't done.");
				Game.S.ash++;
				return (true, "Pulled out white-hot: well calcined. A pinch of the ash goes into the pouch: stirred into the watering can, it feeds the plants.");
			}
			if (t > whiteAt + whiteFor)
			{
				Recolour(crucible, Tint(new Color(0.2f, 0.18f, 0.16f)));
				return (false, "Too late: the crucible cracked.");
			}
			return null;
		}

		protected override MiniInput BotInput()
		{
			bool p = playTime >= whiteAt + whiteFor * 0.5f && pulledAt < 0f;
			if (p) pulledAt = playTime;
			return new MiniInput { press = p, held = p };
		}
	}
}
