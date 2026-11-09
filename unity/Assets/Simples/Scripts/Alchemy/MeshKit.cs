using System.Collections.Generic;
using UnityEngine;

namespace Simples.Alchemy
{
	/// Builds meshes in code with the data the print shaders read, as the Blender
	/// export bakes it (tools/blender/unity/unity_export.py):
	/// - Ink parts: colour = (tone, tone, tone, class / 16), UV0 = line coordinates
	///   in world metres (across, along the grain), so the carved lines match the room.
	/// - Metal and living parts: colour = the tint; UV0 = texture coordinates where
	///   a face shows the engraving, else (0, 0).
	/// UV1.x flags outside the house (always 0 here).
	public class MeshKit
	{
		public const int Wood = 1, Iron = 4, Cloth = 10;
		public enum Uv { Lines, TopPlanar, None }

		readonly List<Vector3> pos = new List<Vector3>();
		readonly List<Vector3> nrm = new List<Vector3>();
		readonly List<Color> col = new List<Color>();
		readonly List<Vector2> uv0 = new List<Vector2>();
		readonly List<int> tri = new List<int>();
		readonly Matrix4x4 toWorld;

		bool outside;

		/// toWorld places the finished mesh in the world, for the line coordinates.
		public MeshKit(Matrix4x4 toWorld) { this.toWorld = toWorld; }

		/// For things out of doors: they print in the night's ink, not the house's.
		public MeshKit Outside() { outside = true; return this; }

		public static Color Ink(float tone, int cls) => new Color(tone, tone, tone, (cls + 0.5f) / 16f);

		struct Style { public Color c; public Uv uv; public Vector3 grain; public Vector2 planarSize; public Vector3 planarCentre; }
		Style style;

		public MeshKit Paint(Color c, Uv uv = Uv.Lines, Vector3? grain = null)
		{
			style = new Style { c = c, uv = uv, grain = (grain ?? Vector3.right).normalized };
			return this;
		}

		/// Faces pointing up get texture coordinates spanning size (x, z) around centre.
		public MeshKit Planar(Vector3 centre, Vector2 size)
		{
			style.uv = Uv.TopPlanar;
			style.planarCentre = centre;
			style.planarSize = size;
			return this;
		}

		void Quad(Vector3 a, Vector3 b, Vector3 c, Vector3 d, Vector3 n)
		{
			int i = pos.Count;
			foreach (var p in new[] { a, b, c, d })
			{
				pos.Add(p);
				nrm.Add(n);
				col.Add(style.c);
				uv0.Add(UvFor(p, n));
			}
			tri.AddRange(new[] { i, i + 1, i + 2, i, i + 2, i + 3 });
		}

		void Tri(Vector3 a, Vector3 b, Vector3 c, Vector3 n)
		{
			int i = pos.Count;
			foreach (var p in new[] { a, b, c })
			{
				pos.Add(p);
				nrm.Add(n);
				col.Add(style.c);
				uv0.Add(UvFor(p, n));
			}
			tri.AddRange(new[] { i, i + 1, i + 2 });
		}

		Vector2 UvFor(Vector3 p, Vector3 n)
		{
			switch (style.uv)
			{
				case Uv.TopPlanar:
					if (n.y < 0.5f)
						return new Vector2(0.002f, 0.002f);
					return new Vector2((p.x - style.planarCentre.x) / style.planarSize.x + 0.5f, (p.z - style.planarCentre.z) / style.planarSize.y + 0.5f);
				case Uv.Lines:
					Vector3 w = toWorld.MultiplyPoint3x4(p);
					Vector3 wn = toWorld.MultiplyVector(n).normalized;
					Vector3 g = toWorld.MultiplyVector(style.grain).normalized;
					Vector3 a1 = Vector3.Cross(g, Vector3.up);
					if (a1.sqrMagnitude < 1e-6f)
						a1 = Vector3.Cross(g, Vector3.right);
					a1.Normalize();
					Vector3 a2 = Vector3.Cross(g, a1).normalized;
					Vector3 ax = Mathf.Abs(Vector3.Dot(a1, wn)) < Mathf.Abs(Vector3.Dot(a2, wn)) ? a1 : a2;
					return new Vector2(Vector3.Dot(w, ax), Vector3.Dot(w, g));
				default:
					return Vector2.zero;
			}
		}

		/// An axis-aligned box (in this mesh's space), optionally turned about its centre.
		public MeshKit Box(Vector3 centre, Vector3 size, Quaternion? turn = null)
		{
			var q = turn ?? Quaternion.identity;
			Vector3 h = size * 0.5f;
			Vector3 P(float x, float y, float z) => centre + q * new Vector3(x * h.x, y * h.y, z * h.z);
			Vector3 N(float x, float y, float z) => q * new Vector3(x, y, z);
			Quad(P(-1, 1, -1), P(-1, 1, 1), P(1, 1, 1), P(1, 1, -1), N(0, 1, 0));
			Quad(P(-1, -1, 1), P(-1, -1, -1), P(1, -1, -1), P(1, -1, 1), N(0, -1, 0));
			Quad(P(-1, -1, -1), P(-1, 1, -1), P(1, 1, -1), P(1, -1, -1), N(0, 0, -1));
			Quad(P(1, -1, 1), P(1, 1, 1), P(-1, 1, 1), P(-1, -1, 1), N(0, 0, 1));
			Quad(P(-1, -1, 1), P(-1, 1, 1), P(-1, 1, -1), P(-1, -1, -1), N(-1, 0, 0));
			Quad(P(1, -1, -1), P(1, 1, -1), P(1, 1, 1), P(1, -1, 1), N(1, 0, 0));
			return this;
		}

		/// An upright cylinder (or a cone, with two radii) standing on its base centre.
		public MeshKit Cylinder(Vector3 baseCentre, float radius, float height, int seg = 32, float topRadius = -1f, bool caps = true, Quaternion? turn = null)
		{
			var q = turn ?? Quaternion.identity;
			float rt = topRadius < 0 ? radius : topRadius;
			Vector3 up = q * Vector3.up;
			for (int s = 0; s < seg; s++)
			{
				float a0 = s * Mathf.PI * 2 / seg, a1 = (s + 1) * Mathf.PI * 2 / seg;
				Vector3 d0 = q * new Vector3(Mathf.Cos(a0), 0, Mathf.Sin(a0)), d1 = q * new Vector3(Mathf.Cos(a1), 0, Mathf.Sin(a1));
				Vector3 b0 = baseCentre + d0 * radius, b1 = baseCentre + d1 * radius;
				Vector3 t0 = baseCentre + up * height + d0 * rt, t1 = baseCentre + up * height + d1 * rt;
				Vector3 n = ((d0 + d1) * 0.5f).normalized;
				Quad(b0, t0, t1, b1, n);
				if (caps)
				{
					Tri(baseCentre + up * height, t1, t0, up);
					Tri(baseCentre, b0, b1, -up);
				}
			}
			return this;
		}

		/// A sphere (or, scaled, an egg or a berry) of rings x segments faces.
		public MeshKit Sphere(Vector3 centre, float radius, int rings = 8, int segs = 12, Vector3? scale = null)
		{
			Vector3 sc = scale ?? Vector3.one;
			Vector3 P(int r, int s)
			{
				float th = Mathf.PI * r / rings, ph = 2 * Mathf.PI * s / segs;
				return new Vector3(Mathf.Sin(th) * Mathf.Cos(ph), Mathf.Cos(th), Mathf.Sin(th) * Mathf.Sin(ph));
			}
			for (int r = 0; r < rings; r++)
				for (int s = 0; s < segs; s++)
				{
					Vector3 a = P(r, s), b = P(r, s + 1), c = P(r + 1, s + 1), d = P(r + 1, s);
					Vector3 n = (a + b + c + d).normalized;
					Vector3 W(Vector3 v) => centre + Vector3.Scale(v * radius, sc);
					if (r == 0)
						Tri(W(a), W(c), W(d), n);
					else if (r == rings - 1)
						Tri(W(a), W(b), W(d), n);
					else
						Quad(W(a), W(b), W(c), W(d), n);
				}
			return this;
		}

		/// A rod between two points, square in section: legs of instruments, threads.
		public MeshKit Rod(Vector3 a, Vector3 b, float thick, int seg = 6)
		{
			Vector3 d = b - a;
			if (d.sqrMagnitude < 1e-8f)
				return this;
			var q = Quaternion.FromToRotation(Vector3.up, d.normalized);
			return Cylinder(a, thick * 0.5f, d.magnitude, seg, -1f, true, q);
		}

		public Mesh Build(string name)
		{
			var m = new Mesh { name = name };
			if (pos.Count > 65000)
				m.indexFormat = UnityEngine.Rendering.IndexFormat.UInt32;
			m.SetVertices(pos);
			m.SetNormals(nrm);
			m.SetColors(col);
			m.SetUVs(0, uv0);
			var place = new Vector2[pos.Count];
			if (outside)
				for (int i = 0; i < place.Length; i++)
					place[i] = new Vector2(1f, 0f);
			m.SetUVs(1, place);
			m.SetTriangles(tri, 0);
			m.RecalculateBounds();
			return m;
		}

		/// A child object showing the mesh with the given material.
		public GameObject Make(string name, Transform parent, Material mat, bool castShadows = true)
		{
			var go = new GameObject(name);
			go.transform.SetParent(parent, false);
			go.AddComponent<MeshFilter>().sharedMesh = Build(name);
			var r = go.AddComponent<MeshRenderer>();
			r.sharedMaterial = mat;
			r.shadowCastingMode = castShadows ? UnityEngine.Rendering.ShadowCastingMode.On : UnityEngine.Rendering.ShadowCastingMode.Off;
			return go;
		}
	}
}
