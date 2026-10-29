using UnityEngine;

namespace Simples.Alchemy
{
	/// A path's station by the hearth or on a bench, viewed from its front (-z).
	/// The six path minigames (docs/MINIGAMES.md) are its subclasses; each builds its
	/// apparatus at its station's marker, whose origin is the surface it stands on.
	public abstract class HearthStation : Station
	{
		/// Where the view settles: it looks at lookAt (in the station's space) from
		/// viewDistance out toward the player's side (the station's -z) and viewHeight up.
		public Vector3 lookAt = new Vector3(0f, 0.12f, 0f);
		public float viewDistance = 0.85f, viewHeight = 0.6f;
		protected override Vector3 ViewAt => transform.TransformPoint(lookAt);
		protected override Vector3 ViewEye => ViewAt - transform.forward * viewDistance + Vector3.up * viewHeight;

		protected static Color Glow(Color c) => new Color(c.r, c.g, c.b, 1f);
		protected static Color Tint(Color c) => new Color(c.r, c.g, c.b, 0.5f);
	}
}
