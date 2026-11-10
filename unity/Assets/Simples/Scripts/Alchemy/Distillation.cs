using System.Collections.Generic;
using UnityEngine;

namespace Simples.Alchemy
{
	/// Catch the heart: drops run cloudy (the head), then clear (the heart), then
	/// oily (the tail). Swap the flask in when they run clear, and out before the tail.
	public class Distillation : HearthStation
	{
		Transform flask, spoutTip;
		readonly List<(Transform t, float born, int kind)> drops = new List<(Transform, float, int)>();
		float headEnd, heartEnd, tailEnd, nextDrop;
		readonly Mesh[] dropMesh = new Mesh[3];
		readonly System.Collections.Generic.Stack<GameObject> dropPool = new System.Collections.Generic.Stack<GameObject>();
		float steamAt;
		bool flaskIn;
		int presses, headIn, heartIn, tailIn, heartAll;
		static readonly Color[] DropColour = { new Color(0.86f, 0.86f, 0.82f), new Color(0.6f, 0.86f, 0.98f), new Color(0.88f, 0.68f, 0.2f) };
		Vector3 dropFrom => new Vector3(0.36f, 0.16f, 0f);
		Vector3 flaskIn_ => new Vector3(0.36f, 0f, 0f);
		Vector3 flaskOut_ => new Vector3(0.36f, 0f, -0.22f);

		protected override string HowTo => "Click (tap, Space) to swap the flask in when the drops run clear, and again to swap it out before they turn oily.";

		protected override void Build()
		{
			var w = transform.localToWorldMatrix;
			bool modelled = Model("Distillation") != null;
			if (!modelled)
			{
				var pot = new MeshKit(w).Paint(MeshKit.Ink(0.5f, 3), MeshKit.Uv.Lines, Vector3.up);
				pot.Cylinder(Vector3.zero, 0.12f, 0.16f, 20, 0.08f);
				pot.Make("Cucurbit", transform, ink);
				var g = new MeshKit(Matrix4x4.identity).Paint(Tint(new Color(0.8f, 0.86f, 0.84f)), MeshKit.Uv.None);
				g.Sphere(new Vector3(0, 0.24f, 0), 0.09f, 8, 14, new Vector3(1f, 0.9f, 1f));
				g.Rod(new Vector3(0.06f, 0.26f, 0), dropFrom + new Vector3(0, 0.02f, 0), 0.016f, 6);
				g.Make("Head and spout", transform, living);
			}
			spoutTip = new GameObject("Spout tip").transform;
			spoutTip.SetParent(transform, false);
			spoutTip.localPosition = dropFrom;
			var f = new MeshKit(Matrix4x4.identity).Paint(Tint(new Color(0.84f, 0.9f, 0.9f)), MeshKit.Uv.None);
			f.Sphere(new Vector3(0, 0.05f, 0), 0.05f, 8, 12);
			f.Cylinder(new Vector3(0, 0.09f, 0), 0.016f, 0.05f, 10);
			flask = f.Make("Receiving flask", transform, living).transform;
			flask.localPosition = flaskOut_;
			if (modelled)
				return;
			var bowl = new MeshKit(w).Paint(MeshKit.Ink(0.35f, 3), MeshKit.Uv.Lines, Vector3.up);
			bowl.Cylinder(new Vector3(0.36f, 0, 0), 0.05f, 0.03f, 14, 0.07f);
			bowl.Make("Slop bowl", transform, ink);
		}

		protected override void Begin()
		{
			headEnd = Random.Range(2.0f, 3.4f);
			heartEnd = headEnd + Mathf.Lerp(3.0f, 1.8f, Hardness);
			tailEnd = heartEnd + 2.2f;
			nextDrop = 0.3f;
			flaskIn = false;
			presses = headIn = heartIn = tailIn = heartAll = 0;
			flask.localPosition = flaskOut_;
			foreach (var d in drops) { d.t.gameObject.SetActive(false); dropPool.Push(d.t.gameObject); }
			drops.Clear();
		}

		protected override (bool, string)? Tick(MiniInput input)
		{
			float t = playTime;
			if (input.press && presses < 2)
			{
				presses++;
				flaskIn = presses == 1;
				flask.localPosition = flaskIn ? flaskIn_ : flaskOut_;
			}
			// the cucurbit breathes a little steam while it works
			if (Time.time - steamAt > 0.9f)
			{
				steamAt = Time.time;
				Fx.Steam(transform.TransformPoint(new Vector3(0f, 0.36f, 0f)), 1, 0.03f);
			}
			// a drop every quarter second
			if (t >= nextDrop && t < tailEnd)
			{
				nextDrop += 0.25f;
				int kind = t < headEnd ? 0 : t < heartEnd ? 1 : 2;
				// drops are pooled: three meshes (head, heart, tail) made once
				if (dropMesh[kind] == null)
				{
					var k = new MeshKit(Matrix4x4.identity).Paint(kind == 1 ? Glow(DropColour[1]) : Tint(DropColour[kind]), MeshKit.Uv.None);
					k.Sphere(Vector3.zero, 0.009f, 5, 8, new Vector3(1f, 1.4f, 1f));
					dropMesh[kind] = k.Build("Drop " + kind);
				}
				GameObject go;
				if (dropPool.Count > 0)
				{
					go = dropPool.Pop();
					go.SetActive(true);
				}
				else
				{
					go = new GameObject("Drop");
					go.transform.SetParent(transform, false);
					go.AddComponent<MeshFilter>();
					var mr = go.AddComponent<MeshRenderer>();
					mr.sharedMaterial = living;
					mr.shadowCastingMode = UnityEngine.Rendering.ShadowCastingMode.Off;
				}
				go.GetComponent<MeshFilter>().sharedMesh = dropMesh[kind];
				go.transform.localPosition = dropFrom;
				drops.Add((go.transform, t, kind));
				if (kind == 1) heartAll++;
			}
			for (int i = drops.Count - 1; i >= 0; i--)
			{
				var (tr, born, kind) = drops[i];
				float age = t - born;
				tr.localPosition = dropFrom - new Vector3(0, 0.5f * 9.8f * age * age, 0);
				if (tr.localPosition.y < 0.06f)
				{
					if (flaskIn) { if (kind == 0) headIn++; else if (kind == 1) heartIn++; else tailIn++; }
					// a drop into the glass rings; into the dish, it only taps
					Sfx.Play(flaskIn ? "drip" : "drip_2", flaskIn ? 0.3f : 0.18f, Random.Range(0.9f, 1.15f));
					tr.gameObject.SetActive(false);
					dropPool.Push(tr.gameObject);
					drops.RemoveAt(i);
				}
			}
			bool over = presses >= 2 || t >= tailEnd + 0.6f;
			if (!over)
				return null;
			float purity = heartAll == 0 ? 0 : (heartIn - 0.6f * (headIn + tailIn)) / (float)heartAll;
			float need = Mathf.Lerp(0.6f, 0.8f, Hardness);
			string got = "You caught " + Mathf.RoundToInt(Mathf.Clamp01(purity) * 100) + "% of the heart" + (headIn + tailIn > 0 ? ", with some head or tail in it" : "") + ".";
			return purity >= need ? (true, got + " A clean spirit.") : (false, got + " Not clean enough.");
		}

		protected override MiniInput BotInput()
		{
			float t = playTime;
			bool p = (presses == 0 && t >= headEnd + 0.05f) || (presses == 1 && t >= heartEnd - 0.12f);
			return new MiniInput { press = p, held = p };
		}
	}
}
