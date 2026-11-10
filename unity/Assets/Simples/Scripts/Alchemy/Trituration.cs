using UnityEngine;

namespace Simples.Alchemy
{
	/// Steady circles: grind by circling the pointer round the mortar. Too fast spills,
	/// too slow cakes; in the band the paste grows glossy and the work fills.
	public class Trituration : HearthStation
	{
		Transform pestle, bob;
		MeshFilter paste;
		readonly System.Collections.Generic.List<Transform> bits = new System.Collections.Generic.List<Transform>();
		float angle, lastAngle, speed, work, spillAt, swingWas;
		bool had;
		string trouble;
		AudioSource grind;
		const float Target = Mathf.PI * 2f * 1.1f;     // about a turn a second

		protected override string HowTo => "Hold and circle round the mortar, once round for every tick of the pendulum. Too fast spills; too slow cakes. The chopped bits go as the paste grows smooth.";
		protected override Vector3 Mouth => new Vector3(0f, 0.18f, 0f);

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
			// the chopped herb, before it is a paste
			var r = new System.Random(7);
			for (int i = 0; i < 12; i++)
			{
				var bk = new MeshKit(Matrix4x4.identity).Paint(Tint(new Color(0.32f, 0.46f, 0.22f)), MeshKit.Uv.None);
				bk.Box(Vector3.zero, new Vector3(0.022f, 0.008f, 0.012f));
				var bt = bk.Make("Bit", transform, living, false).transform;
				float a = (float)r.NextDouble() * Mathf.PI * 2f, d = 0.02f + (float)r.NextDouble() * 0.07f;
				bt.localPosition = new Vector3(Mathf.Cos(a) * d, 0.122f, Mathf.Sin(a) * d);
				bt.localRotation = Quaternion.Euler(0f, (float)r.NextDouble() * 360f, 0f);
				bits.Add(bt);
			}
			// a little pendulum on a stand beside the mortar: one tick for each turn of the pestle
			Model("Trituration");
			if (ApparatusKit.Has("Pendulum") && ApparatusKit.Has("PendulumBob"))
			{
				Model("Pendulum");
				bob = ApparatusKit.Hinged("PendulumBob", transform, "Pivot");
				return;
			}
			var st = new MeshKit(w).Paint(MeshKit.Ink(0.3f, MeshKit.Wood), MeshKit.Uv.Lines, Vector3.up);
			st.Box(new Vector3(0.24f, 0.005f, 0.06f), new Vector3(0.1f, 0.01f, 0.06f));
			st.Rod(new Vector3(0.21f, 0.01f, 0.06f), new Vector3(0.21f, 0.26f, 0.06f), 0.007f, 6);
			st.Rod(new Vector3(0.27f, 0.01f, 0.06f), new Vector3(0.27f, 0.26f, 0.06f), 0.007f, 6);
			st.Rod(new Vector3(0.205f, 0.26f, 0.06f), new Vector3(0.275f, 0.26f, 0.06f), 0.007f, 6);
			st.Make("Pendulum stand", transform, ink);
			bob = new GameObject("Pendulum").transform;
			bob.SetParent(transform, false);
			bob.localPosition = new Vector3(0.24f, 0.255f, 0.06f);
			var pk = new MeshKit(Matrix4x4.identity).Paint(new Color(0.78f, 0.6f, 0.3f), MeshKit.Uv.None);
			pk.Rod(Vector3.zero, new Vector3(0, -0.19f, 0), 0.003f, 4);
			pk.Sphere(new Vector3(0, -0.2f, 0), 0.016f, 6, 10);
			pk.Make("Bob", bob, metal);
		}

		protected override void Update()
		{
			base.Update();
			// the pendulum swings whenever one is at the mortar
			if (bob == null || !Active)
				return;
			float swing = Mathf.Sin(Time.time * Target * 0.5f);
			bob.localRotation = Quaternion.Euler(0f, 0f, swing * 22f);
			if (Mathf.Sign(swing) != Mathf.Sign(swingWas) && Playing)
				Sfx.Play(swing > 0 ? "pendulum_tick" : "pendulum_tock", 0.7f);
			swingWas = swing;
		}

		protected override void Begin()
		{
			work = 0f;
			speed = 0f;
			had = false;
			trouble = null;
			foreach (var b in bits)
				b.gameObject.SetActive(true);
			if (grind == null)
				grind = Sfx.Loop("pestle_grind_loop", transform, 0f, 1f, 4f);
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
			if (grind != null)
			{
				grind.volume = input.held ? Mathf.Clamp01(rel) * 0.8f * Sfx.volume : 0f;
				grind.pitch = Mathf.Clamp(0.8f + rel * 0.25f, 0.7f, 1.4f);
			}
			// too fast flicks paste out of the bowl
			if (input.held && rel > 1f + band && Time.time - spillAt > 0.3f)
			{
				spillAt = Time.time;
				Fx.Splash(transform.TransformPoint(new Vector3(Mathf.Cos(angle) * 0.09f, 0.13f, Mathf.Sin(angle) * 0.09f)), new Color(0.45f, 0.55f, 0.3f), 4, 0.5f, 0.01f);
			}
			// the bits go as the work grows, and turn with the pestle
			int left = Mathf.CeilToInt((1f - work) * bits.Count);
			for (int i = 0; i < bits.Count; i++)
			{
				bits[i].gameObject.SetActive(i < left);
				if (input.held && inBand)
					bits[i].RotateAround(transform.TransformPoint(new Vector3(0, 0.12f, 0)), transform.up, speed * Mathf.Rad2Deg * 0.3f * Time.deltaTime);
			}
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

		protected override MiniInput BotInput()
		{
			float a = playTime * Target;
			Vector2 c = Centre;
			return new MiniInput { held = true, press = playTime < 0.05f, pos = c + new Vector2(Mathf.Cos(a), Mathf.Sin(a)) * Screen.height * 0.12f };
		}
	}
}
