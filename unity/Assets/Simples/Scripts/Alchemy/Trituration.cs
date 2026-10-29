using UnityEngine;

namespace Simples.Alchemy
{
	/// Steady circles: grind by circling the pointer round the mortar. Too fast spills,
	/// too slow cakes; in the band the paste grows glossy and the work fills.
	public class Trituration : HearthStation
	{
		Transform pestle;
		MeshFilter paste;
		float angle, lastAngle, speed, work;
		bool had;
		string trouble;
		const float Target = Mathf.PI * 2f * 1.1f;     // about a turn a second

		protected override string HowTo => "Hold and circle round the mortar at a steady pace: about a turn a second.";

		protected override void Build()
		{
			var w = transform.localToWorldMatrix;
			var k = new MeshKit(w).Paint(MeshKit.Ink(0.66f, 3), MeshKit.Uv.Lines, Vector3.up);
			k.Cylinder(Vector3.zero, 0.1f, 0.12f, 24, 0.13f);
			k.Make("Mortar", transform, ink);
			var p = new MeshKit(Matrix4x4.identity).Paint(Tint(new Color(0.45f, 0.55f, 0.3f)), MeshKit.Uv.None);
			p.Cylinder(new Vector3(0, 0.11f, 0), 0.11f, 0.012f, 24);
			paste = p.Make("Paste", transform, living, false).GetComponent<MeshFilter>();
			var pe = new MeshKit(w).Paint(MeshKit.Ink(0.7f, 3), MeshKit.Uv.Lines, Vector3.up);
			pe.Rod(new Vector3(0, 0, 0), new Vector3(0, 0.28f, 0), 0.03f, 10);
			pestle = pe.Make("Pestle", transform, ink).transform;
			pestle.localPosition = new Vector3(0.05f, 0.1f, 0);
		}

		protected override void Begin()
		{
			work = 0f;
			speed = 0f;
			had = false;
			trouble = null;
		}

		Vector2 Centre => Cam.WorldToScreenPoint(transform.TransformPoint(new Vector3(0, 0.12f, 0)));

		protected override (bool, string)? Tick(MiniInput input)
		{
			float band = Mathf.Lerp(0.6f, 0.25f, Hardness);
			if (input.held)
			{
				Vector2 d = input.pos - Centre;
				angle = Mathf.Atan2(d.y, d.x);
				if (had)
				{
					float da = Mathf.DeltaAngle(lastAngle * Mathf.Rad2Deg, angle * Mathf.Rad2Deg) * Mathf.Deg2Rad;
					speed = Mathf.Lerp(speed, Mathf.Abs(da) / Mathf.Max(Time.deltaTime, 1e-4f), 0.15f);
				}
				had = true;
				lastAngle = angle;
			}
			else
			{
				had = false;
				speed = Mathf.Lerp(speed, 0f, 0.1f);
			}
			float rel = speed / Target;
			bool inBand = Mathf.Abs(rel - 1f) <= band;
			if (inBand) { work += Time.deltaTime / 6f; trouble = null; }
			else { work = Mathf.Max(0f, work - Time.deltaTime / 14f); trouble = rel > 1f ? "too fast: it spills" : "too slow: it cakes"; }
			// the pestle follows the hand round the bowl
			pestle.localPosition = new Vector3(Mathf.Cos(angle) * 0.05f, 0.1f, Mathf.Sin(angle) * 0.05f);
			pestle.localRotation = Quaternion.Euler(Mathf.Sin(angle) * 18f, 0, -Mathf.Cos(angle) * 18f);
			Recolour(paste, work > 0.5f ? Glow(Color.Lerp(new Color(0.45f, 0.55f, 0.3f), new Color(0.55f, 0.75f, 0.35f), work)) : Tint(new Color(0.45f, 0.55f, 0.3f)));
			if (work >= 1f)
				return (true, "A smooth, glossy paste.");
			if (playTime > 13f)
				return (false, "Too uneven: the paste " + (trouble != null && trouble.Contains("fast") ? "spilled" : "caked") + ".");
			return null;
		}

		protected override void PlayGUI()
		{
			float u = Screen.height / 30f;
			Progress(new Rect(Screen.width * 0.5f - u * 6, u * 3, u * 12, u * 0.9f), work, "the grinding");
			Gauge(new Rect(Screen.width * 0.5f - u * 6, u * 5.2f, u * 12, u * 0.9f), speed / Target * 0.5f, 0.5f * (1 - Mathf.Lerp(0.6f, 0.25f, Hardness)), 0.5f * (1 + Mathf.Lerp(0.6f, 0.25f, Hardness)), trouble ?? "the pace", new Color(0.21f, 0.15f, 0.11f));
		}

		protected override MiniInput BotInput()
		{
			float a = playTime * Target;
			Vector2 c = Centre;
			return new MiniInput { held = true, press = playTime < 0.05f, pos = c + new Vector2(Mathf.Cos(a), Mathf.Sin(a)) * Screen.height * 0.12f };
		}
	}
}
