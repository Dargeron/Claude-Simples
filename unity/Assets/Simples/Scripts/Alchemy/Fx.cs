using System.Collections.Generic;
using UnityEngine;

namespace Simples.Alchemy
{
	/// Small things that fly and fade, built for the print shaders: steam and smoke (paper-white
	/// puffs with an ink edge), sparks (glowing amber), drops and splashes (in a brew's colour), and
	/// the brass token a station strikes when it succeeds. Pooled: nothing is made or destroyed while
	/// the game runs, after the first few.
	public class Fx : MonoBehaviour
	{
		public static Material ink, living, metal;
		static Fx instance;

		class Bit { public Transform t; public MeshRenderer r; public MeshFilter f; public Vector3 vel, spin; public float age, life, size, grow, gravity; public string kind; }
		readonly List<Bit> live = new List<Bit>();
		readonly Dictionary<string, Stack<Bit>> idle = new Dictionary<string, Stack<Bit>>();
		readonly Dictionary<string, Mesh> meshes = new Dictionary<string, Mesh>();

		static Fx I
		{
			get
			{
				if (instance == null)
					instance = new GameObject("Fx").AddComponent<Fx>();
				return instance;
			}
		}

		Mesh MeshFor(string kind, Color c)
		{
			if (meshes.TryGetValue(kind, out var m))
				return m;
			MeshKit k;
			switch (kind.StartsWith("glint") ? "glint" : kind)
			{
				case "steam":
					k = new MeshKit(Matrix4x4.identity).Paint(MeshKit.Ink(0.93f, 2), MeshKit.Uv.None);
					k.Sphere(Vector3.zero, 0.5f, 5, 8);
					break;
				case "smoke":
					k = new MeshKit(Matrix4x4.identity).Paint(MeshKit.Ink(0.35f, 2), MeshKit.Uv.None);
					k.Sphere(Vector3.zero, 0.5f, 5, 8);
					break;
				case "spark":
					k = new MeshKit(Matrix4x4.identity).Paint(new Color(1f, 0.6f, 0.15f, 1f), MeshKit.Uv.None);
					k.Box(Vector3.zero, new Vector3(0.4f, 0.4f, 1.6f));
					break;
				case "token":
					k = new MeshKit(Matrix4x4.identity).Paint(new Color(0.8f, 0.62f, 0.3f), MeshKit.Uv.None);
					k.Cylinder(new Vector3(0, -0.06f, 0), 0.5f, 0.12f, 20, -1f, true, Quaternion.Euler(90f, 0, 0));
					break;
				case "glint":
					k = new MeshKit(Matrix4x4.identity).Paint(new Color(c.r, c.g, c.b, 1f), MeshKit.Uv.None);
					k.Box(Vector3.zero, new Vector3(0.6f, 0.6f, 0.6f), Quaternion.Euler(45f, 45f, 0f));
					break;
				default:   // a drop, coloured per use
					k = new MeshKit(Matrix4x4.identity).Paint(new Color(c.r, c.g, c.b, 0.5f), MeshKit.Uv.None);
					k.Sphere(Vector3.zero, 0.5f, 4, 6);
					break;
			}
			m = k.Build(kind);
			meshes[kind] = m;
			return m;
		}

		Bit Get(string kind, Color c, Material mat)
		{
			string key = kind == "drop" || kind == "glint" ? kind + ColorUtility.ToHtmlStringRGB(c) : kind;
			if (!idle.TryGetValue(key, out var stack))
				idle[key] = stack = new Stack<Bit>();
			Bit b;
			if (stack.Count > 0)
				b = stack.Pop();
			else
			{
				var go = new GameObject(key);
				go.transform.SetParent(transform, false);
				b = new Bit { t = go.transform, f = go.AddComponent<MeshFilter>(), r = go.AddComponent<MeshRenderer>() };
				b.f.sharedMesh = MeshFor(key.StartsWith("glint") ? "glint" + key.Substring(5) : key, c);
				b.r.sharedMaterial = mat;
				b.r.shadowCastingMode = UnityEngine.Rendering.ShadowCastingMode.Off;
				b.r.receiveShadows = false;
			}
			b.kind = key;
			b.age = 0f;
			b.t.gameObject.SetActive(true);
			live.Add(b);
			return b;
		}

		void Update()
		{
			float dt = Time.deltaTime;
			for (int i = live.Count - 1; i >= 0; i--)
			{
				var b = live[i];
				b.age += dt;
				float k = b.age / b.life;
				if (k >= 1f)
				{
					b.t.gameObject.SetActive(false);
					idle[b.kind].Push(b);
					live.RemoveAt(i);
					continue;
				}
				b.vel += Vector3.down * b.gravity * dt;
				b.t.position += b.vel * dt;
				if (b.spin != Vector3.zero)
					b.t.Rotate(b.spin * dt, Space.Self);
				else if (b.vel.sqrMagnitude > 0.0001f && b.kind == "spark")
					b.t.rotation = Quaternion.LookRotation(b.vel);
				float s = b.size * (1f + b.grow * k) * (b.kind == "token" ? 1f : Mathf.Sin(Mathf.Min(1f, k * 1.3f + 0.15f) * Mathf.PI) * 1.2f);
				b.t.localScale = new Vector3(s, s, s);
			}
		}

		/// Steam rising (white), or smoke (dark) when something is spoiled.
		public static void Steam(Vector3 at, int n = 5, float size = 0.06f, bool smoke = false)
		{
			if (ink == null) return;
			for (int i = 0; i < n; i++)
			{
				var b = I.Get(smoke ? "smoke" : "steam", Color.white, ink);
				b.t.position = at + Random.insideUnitSphere * size * 0.6f;
				b.vel = new Vector3(Random.Range(-0.06f, 0.06f), Random.Range(0.18f, 0.32f), Random.Range(-0.06f, 0.06f));
				b.spin = Vector3.zero;
				b.size = size * Random.Range(0.6f, 1.1f);
				b.grow = 1.6f;
				b.life = Random.Range(0.9f, 1.5f);
				b.gravity = -0.05f;
			}
		}

		public static void Sparks(Vector3 at, int n = 10, float speed = 0.9f)
		{
			if (living == null) return;
			for (int i = 0; i < n; i++)
			{
				var b = I.Get("spark", Color.white, living);
				b.t.position = at;
				var d = Random.onUnitSphere;
				d.y = Mathf.Abs(d.y) + 0.3f;
				b.vel = d.normalized * speed * Random.Range(0.5f, 1.2f);
				b.spin = Vector3.zero;
				b.size = 0.008f;
				b.grow = -0.6f;
				b.life = Random.Range(0.3f, 0.6f);
				b.gravity = 2.5f;
			}
		}

		/// Drops thrown up from a surface: a splash, or paste flicked out of a mortar.
		public static void Splash(Vector3 at, Color c, int n = 8, float speed = 0.6f, float size = 0.012f)
		{
			if (living == null) return;
			c = new Color(Mathf.Round(c.r * 8f) / 8f, Mathf.Round(c.g * 8f) / 8f, Mathf.Round(c.b * 8f) / 8f);
			for (int i = 0; i < n; i++)
			{
				var b = I.Get("drop", c, living);
				b.t.position = at;
				var d = Random.insideUnitCircle;
				b.vel = new Vector3(d.x * 0.4f, 1f, d.y * 0.4f).normalized * speed * Random.Range(0.6f, 1.1f);
				b.spin = Vector3.zero;
				b.size = size * Random.Range(0.7f, 1.2f);
				b.grow = -0.4f;
				b.life = Random.Range(0.4f, 0.7f);
				b.gravity = 3.2f;
			}
		}

		/// Glints of a colour rising slowly and turning: a potion found for the first time.
		public static void Glints(Vector3 at, Color c, int n = 24, float spread = 0.3f)
		{
			if (living == null) return;
			c = new Color(Mathf.Round(c.r * 8f) / 8f, Mathf.Round(c.g * 8f) / 8f, Mathf.Round(c.b * 8f) / 8f);
			for (int i = 0; i < n; i++)
			{
				var b = I.Get("glint", c, living);
				var d = Random.insideUnitCircle * spread;
				b.t.position = at + new Vector3(d.x, 0f, d.y);
				b.vel = new Vector3(d.x * 0.3f, Random.Range(0.25f, 0.6f), d.y * 0.3f);
				b.spin = new Vector3(Random.Range(-200f, 200f), Random.Range(-200f, 200f), 0f);
				b.size = Random.Range(0.012f, 0.022f);
				b.grow = -0.5f;
				b.life = Random.Range(1.2f, 2.2f);
				b.gravity = -0.05f;
			}
		}

		/// The station strikes a brass token: it jumps up spinning, hangs, and is gone to the Table's tray.
		public static void Token(Vector3 at)
		{
			if (metal == null) return;
			var b = I.Get("token", Color.white, metal);
			b.t.position = at;
			b.t.rotation = Quaternion.identity;
			b.vel = new Vector3(0f, 0.75f, 0f);
			b.spin = new Vector3(0f, 540f, 0f);
			b.size = 0.06f;
			b.grow = -0.7f;
			b.life = 1.1f;
			b.gravity = 1.1f;
		}
	}
}
