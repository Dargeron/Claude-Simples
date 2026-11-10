using UnityEngine;

namespace Simples.Alchemy
{
	/// Burp the crock: pressure builds in waves, the lid rattles harder. Lift it (click)
	/// at each peak. Early wastes a wave; late, the lid blows.
	public class Fermentation : HearthStation
	{
		Transform lid;
		MeshFilter foam;
		int wave, hits, misses;
		float waveStart, rise, peakFor;
		bool lifted;
		float liftedAt = -9f;
		const int Waves = 3;

		protected override string HowTo => "Lift the lid (click, tap or Space) at each peak, when the foam shows. Three waves.";

		protected override void Build()
		{
			var w = transform.localToWorldMatrix;
			if (Model("Fermentation") == null)
			{
				var k = new MeshKit(w).Paint(MeshKit.Ink(0.55f, 3), MeshKit.Uv.Lines, Vector3.up);
				k.Cylinder(Vector3.zero, 0.12f, 0.2f, 20, 0.15f);
				k.Cylinder(new Vector3(0, 0.2f, 0), 0.15f, 0.06f, 20, 0.1f);
				k.Make("Crock", transform, ink);
			}
			var f = new MeshKit(Matrix4x4.identity).Paint(Tint(new Color(0.92f, 0.86f, 0.6f)), MeshKit.Uv.None);
			f.Cylinder(new Vector3(0, 0.255f, 0), 0.105f, 0.01f, 20);
			foam = f.Make("Foam", transform, living, false).GetComponent<MeshFilter>();
			var l = new MeshKit(w).Paint(MeshKit.Ink(0.4f, MeshKit.Wood), MeshKit.Uv.Lines, Vector3.right);
			l.Cylinder(new Vector3(0, 0, 0), 0.115f, 0.025f, 20);
			l.Cylinder(new Vector3(0, 0.025f, 0), 0.02f, 0.03f, 10);
			lid = l.Make("Lid", transform, ink).transform;
			lid.localPosition = new Vector3(0, 0.26f, 0);
		}

		protected override void Begin()
		{
			wave = hits = misses = 0;
			NextWave(0.6f);
		}

		void NextWave(float delay)
		{
			waveStart = playTime + delay;
			rise = Random.Range(2.0f, 3.0f) - Hardness * 0.5f;
			peakFor = Mathf.Lerp(0.8f, 0.35f, Hardness);
			lifted = false;
		}

		protected override (bool, string)? Tick(MiniInput input)
		{
			float t = playTime - waveStart;
			float pressure = t < 0 ? 0 : t < rise ? t / rise : 1f;
			bool peak = t >= rise && t < rise + peakFor;
			// the lid rattles harder as it builds; at the peak, foam shows at the rim
			float shake = pressure * pressure * 0.012f;
			lid.localPosition = new Vector3(Mathf.Sin(Time.time * 47f) * shake * 0.3f, 0.26f + Mathf.Abs(Mathf.Sin(Time.time * 31f)) * shake + (Time.time - liftedAt < 0.4f ? 0.08f : 0f), 0);
			Recolour(foam, peak ? Glow(new Color(0.95f, 0.9f, 0.62f)) : Tint(new Color(0.45f, 0.4f, 0.3f)));
			if (input.press && t >= 0)
			{
				liftedAt = Time.time;
				Vector3 rim = transform.TransformPoint(new Vector3(0, 0.27f, 0));
				if (peak)
				{
					// the breath let out at its peak: a puff of steam and a little foam
					Fx.Steam(rim, 3, 0.05f);
					Fx.Splash(rim, new Color(0.95f, 0.9f, 0.62f), 5, 0.35f, 0.01f);
					Sfx.Play("pop", 0.45f, Random.Range(0.9f, 1.1f));
				}
				else
					Sfx.Play("clunk", 0.4f);
				if (peak) hits++; else misses++;
				return WaveDone(peak ? null : "too early");
			}
			if (t >= rise + peakFor)
			{
				liftedAt = Time.time;
				misses++;
				// left too long, it blows the lid
				Vector3 rim2 = transform.TransformPoint(new Vector3(0, 0.27f, 0));
				Fx.Splash(rim2, new Color(0.9f, 0.85f, 0.6f), 12, 0.8f, 0.014f);
				Fx.Steam(rim2, 4, 0.07f);
				Sfx.Play("pop", 0.8f, 0.8f);
				if (level == Level.Hard)
					return (false, "The lid blew off.");
				return WaveDone("the lid blew");
			}
			return null;
		}

		(bool, string)? WaveDone(string why)
		{
			wave++;
			int need = level == Level.Easy ? 2 : 3;
			if (Waves - misses < need)
				return (false, "Three waves, and " + (why ?? "a miss") + ": the must went flat.");
			if (wave >= Waves)
				return (true, "Three good breaths: the must is alive.");
			NextWave(0.7f);
			return null;
		}

		protected override MiniInput BotInput()
		{
			float t = playTime - waveStart;
			bool p = t >= rise + Mathf.Min(0.08f, peakFor * 0.3f) && t < rise + peakFor;
			return new MiniInput { press = p, held = p };
		}
	}
}
