using System.Collections;
using UnityEngine;

namespace Simples.Alchemy
{
	/// For checking the Lab with nobody at the keyboard: run with -tour <prefix>
	/// and it photographs the room from a few places (<prefix>_N.png), then quits.
	/// Places are in Blender metres (as in lab_room.py): eye x, y, z and the point looked at.
	public class Tour : MonoBehaviour
	{
		static readonly float[][] Places =
		{
			new[] { 0f, -3.2f, 1.6f, 0f, 0.6f, 1.1f },          // in the door, toward the hearth
			new[] { -0.6f, -1.6f, 1.5f, 0f, 0.6f, 3.2f },       // under the hood, looking up the chimney
			new[] { -3.0f, -2.4f, 1.6f, 4.3f, 0.6f, 0.9f },     // across the room to the east bench
			new[] { 0.6f, -1.6f, 1.7f, 2.35f, -2.35f, 0.7f },   // the Alchemy Table
			new[] { 3.6f, 2.8f, 1.6f, -2.5f, 3.5f, 0.9f },      // from the north-east corner to the plant bench
			new[] { -1.0f, 0.5f, 1.6f, -4.3f, 0.2f, 0.9f },     // the west worktable
		};

		static Vector3 B(float x, float y, float z) => new Vector3(-x, z, -y);

		IEnumerator Start()
		{
			string prefix = null;
			string[] a = System.Environment.GetCommandLineArgs();
			for (int i = 0; i < a.Length - 1; i++)
				if (a[i] == "-tour")
					prefix = a[i + 1];
			if (prefix == null)
				yield break;
			var walker = GetComponent<FirstPersonWalker>();
			if (walker != null)
				walker.enabled = false;
			var cam = GetComponentInChildren<Camera>();
			yield return new WaitForSeconds(2f);
			for (int k = 0; k < Places.Length; k++)
			{
				var p = Places[k];
				cam.transform.position = B(p[0], p[1], p[2]);
				cam.transform.rotation = Quaternion.LookRotation(B(p[3], p[4], p[5]) - cam.transform.position);
				yield return new WaitForSeconds(0.6f);
				yield return new WaitForEndOfFrame();
				ScreenCapture.CaptureScreenshot(prefix + "_" + (k + 1) + ".png");
				yield return new WaitForSeconds(0.3f);
			}
			Application.Quit();
		}
	}
}
