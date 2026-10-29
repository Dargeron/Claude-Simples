using UnityEngine;

namespace Simples.Alchemy
{
	/// A finished potion on the dresser: a glass bottle of the branch's colour, a
	/// cork and a paper label. Look at it to read the label. An unknown potion's
	/// label says "?" (what it really is stays the game's secret, for now).
	public class Bottle : MonoBehaviour
	{
		public string label, secret;
		public Color tint;
		public Material ink, living;
		bool looking;

		void Start()
		{
			var g = new MeshKit(Matrix4x4.identity).Paint(new Color(tint.r, tint.g, tint.b, 0.5f), MeshKit.Uv.None);
			g.Sphere(new Vector3(0, 0.055f, 0), 0.045f, 8, 14, new Vector3(1f, 1.15f, 1f));
			g.Cylinder(new Vector3(0, 0.1f, 0), 0.016f, 0.045f, 12);
			g.Make("Glass", transform, living);
			var w = transform.localToWorldMatrix;
			var cork = new MeshKit(w).Paint(MeshKit.Ink(0.55f, MeshKit.Wood), MeshKit.Uv.Lines, Vector3.up);
			cork.Cylinder(new Vector3(0, 0.14f, 0), 0.018f, 0.025f, 10, 0.021f);
			cork.Make("Cork", transform, ink);
			var paper = new MeshKit(w).Paint(MeshKit.Ink(0.95f, 14), MeshKit.Uv.Lines, Vector3.right);
			paper.Box(new Vector3(0, 0.06f, 0.044f), new Vector3(0.05f, 0.035f, 0.004f));
			paper.Make("Label", transform, ink);
			var c = gameObject.AddComponent<BoxCollider>();
			c.center = new Vector3(0, 0.08f, 0);
			c.size = new Vector3(0.1f, 0.17f, 0.1f);
		}

		void Update()
		{
			looking = false;
			var cam = Workplace.Cam;
			if (cam == null || Workplace.Busy)
				return;
			var ray = new Ray(cam.transform.position, cam.transform.forward);
			looking = Physics.Raycast(ray, out var hit, 2.4f) && hit.collider.GetComponentInParent<Bottle>() == this;
		}

		void OnGUI()
		{
			if (!looking)
				return;
			var st = new GUIStyle(GUI.skin.label) { alignment = TextAnchor.MiddleCenter, fontSize = Mathf.Max(13, Screen.height / 52), normal = { textColor = new Color(0.21f, 0.15f, 0.11f) } };
			var r = new Rect(Screen.width * 0.3f, Screen.height * 0.62f, Screen.width * 0.4f, Screen.height * 0.06f);
			GUI.color = new Color(0.95f, 0.92f, 0.85f, 0.93f);
			GUI.DrawTexture(r, Texture2D.whiteTexture);
			GUI.color = Color.white;
			GUI.Label(r, label == "?" ? "A bottle: its label says only \"?\"" : "A bottle of " + label, st);
		}
	}
}
