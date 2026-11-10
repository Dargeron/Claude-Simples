using System.Collections.Generic;
using UnityEngine;

namespace Simples.Alchemy
{
	/// The modelled bodies of the apparatus: Resources/Models/Apparatus, made by
	/// tools/blender/unity/apparatus.py (its README is the contract). Each piece is an empty named
	/// <Piece> whose origin is its station's origin, holding one mesh per material kind
	/// (<Piece>__Ink, __Glass, __Flame, __Living) and anchors (<Piece>__Anchor_<What>). The parts that
	/// move or change colour stay built in code; a station asks for its body here and, if there is no
	/// model, builds its old simple shapes instead.
	public static class ApparatusKit
	{
		public static Material ink, glass, living, flame;
		static readonly Dictionary<string, GameObject> models = new Dictionary<string, GameObject>();

		/// Give the kit the print materials (the first station or pot to start does).
		public static void Use(Material inkMat, Material glassMat, Material livingMat, Material flameMat)
		{
			if (ink == null) ink = inkMat;
			if (glass == null) glass = glassMat;
			if (living == null) living = livingMat;
			if (flame == null) flame = flameMat;
		}

		/// A model file under Resources/Models (Apparatus, Bottles...), loaded once.
		static GameObject Model(string file)
		{
			if (!models.TryGetValue(file, out var m))
			{
				m = Resources.Load<GameObject>("Models/" + file);
				models[file] = m;
			}
			return m;
		}

		static Transform Find(Transform t, string name)
		{
			if (t.name == name)
				return t;
			foreach (Transform c in t)
			{
				var f = Find(c, name);
				if (f != null)
					return f;
			}
			return null;
		}

		public static bool Has(string piece, string file = "Apparatus") => Model(file) != null && Find(Model(file).transform, piece) != null;

		static Material For(string kind)
		{
			switch (kind)
			{
				case "Glass": return glass != null ? glass : living;
				case "Flame": return flame != null ? flame : living;
				case "Living": case "Contents": case "Silk": return living;
				default: return ink;
			}
		}

		/// Put a piece's meshes under parent (the piece's origin is parent's origin). Its anchors, in
		/// parent's space, go into anchors if given. Returns the piece's root, or null if there is no model.
		public static Transform Attach(string piece, Transform parent, Dictionary<string, Vector3> anchors = null, bool shadows = true, string file = "Apparatus")
		{
			var m = Model(file);
			if (m == null)
				return null;
			var src = Find(m.transform, piece);
			if (src == null)
				return null;
			var root = new GameObject(piece).transform;
			root.SetParent(parent, false);
			foreach (Transform child in src)
			{
				string n = child.name;
				int k = n.LastIndexOf("__");
				string what = k >= 0 ? n.Substring(k + 2) : n;
				var mf = child.GetComponent<MeshFilter>();
				if (mf != null)
				{
					var go = new GameObject(n);
					go.transform.SetParent(root, false);
					go.transform.localPosition = src.InverseTransformPoint(child.position);
					go.transform.localRotation = Quaternion.Inverse(src.rotation) * child.rotation;
					go.transform.localScale = child.lossyScale;
					go.AddComponent<MeshFilter>().sharedMesh = mf.sharedMesh;
					var r = go.AddComponent<MeshRenderer>();
					r.sharedMaterial = For(what);
					r.shadowCastingMode = shadows && what != "Flame" ? UnityEngine.Rendering.ShadowCastingMode.On : UnityEngine.Rendering.ShadowCastingMode.Off;
				}
				else if (anchors != null && what.StartsWith("Anchor_"))
					anchors[what.Substring(7)] = src.InverseTransformPoint(child.position);
			}
			return root;
		}

		/// A moving piece, hinged: a pivot at the anchor, the piece under it as it stood. Turn the pivot.
		public static Transform Hinged(string piece, Transform parent, string anchor)
		{
			var anchors = new Dictionary<string, Vector3>();
			var root = Attach(piece, parent, anchors);
			if (root == null)
				return null;
			var pivot = new GameObject(piece + " pivot").transform;
			pivot.SetParent(parent, false);
			pivot.localPosition = anchors.TryGetValue(anchor, out var at) ? at : Vector3.zero;
			root.SetParent(pivot, true);
			return pivot;
		}

		/// The first mesh of a piece's root (to repaint it).
		public static MeshFilter MeshOf(Transform root) => root != null ? root.GetComponentInChildren<MeshFilter>() : null;
	}
}
