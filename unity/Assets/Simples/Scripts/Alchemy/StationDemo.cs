using System.Collections;
using UnityEngine;

namespace Simples.Alchemy
{
	/// For testing builds with nobody at the keyboard: run with -stationdemo <prefix>
	/// and it harvests the six plants, plays each path's minigame and then the
	/// cauldron as a perfect hand would, photographing each step (<prefix>_N_*.png)
	/// and logging how each went; then quits. Add -only <path, or Cauldron> for one.
	public class StationDemo : MonoBehaviour
	{
		static Vector3 B(float x, float y, float z) => new Vector3(-x, z, -y);

		IEnumerator Start()
		{
			string prefix = null, only = null;     // -only <a path's name, or Cauldron>: just that one
			string[] a = System.Environment.GetCommandLineArgs();
			for (int i = 0; i < a.Length - 1; i++)
			{
				if (a[i] == "-stationdemo")
					prefix = a[i + 1];
				if (a[i] == "-only")
					only = a[i + 1];
			}
			if (prefix == null)
				yield break;
			var walker = GetComponent<FirstPersonWalker>();
			var cam = GetComponentInChildren<Camera>();
			yield return new WaitForSeconds(2f);

			// the plant bench, then every plant harvested
			walker.enabled = false;
			cam.transform.position = B(-2.5f, 2.2f, 1.55f);
			cam.transform.rotation = Quaternion.LookRotation(B(-2.5f, 3.5f, 0.9f) - cam.transform.position);
			yield return new WaitForSeconds(0.6f);
			yield return Shot(prefix + "_0_plants.png");
			foreach (var p in FindObjectsByType<Plant>(FindObjectsSortMode.None))
				p.Harvest();
			cam.transform.localPosition = new Vector3(0, 0.7f, 0);
			cam.transform.localRotation = Quaternion.identity;
			walker.enabled = true;
			yield return new WaitForSeconds(0.6f);
			yield return Shot(prefix + "_0b_pouch.png");

			string[] plantFor = { "Wolfsbane", "Yarrow", "Vervain", "Mandrake", "Belladonna", "Fern" };
			var stations = FindObjectsByType<Station>(FindObjectsSortMode.None);
			System.Array.Sort(stations, (x, y) => x.path.CompareTo(y.path));
			for (int k = 0; k < stations.Length; k++)
			{
				var st = stations[k];
				if (only != null && st.path.ToString() != only)
					continue;
				st.Enter();
				yield return new WaitForSeconds(0.9f);
				if (k == 0)
					yield return Shot(prefix + "_" + (k + 1) + "_choose.png");
				st.PlayAsBot(plantFor[k % plantFor.Length], Station.Level.Medium);
				float t0 = Time.time;
				yield return new WaitForSeconds(3.2f);
				yield return Shot(prefix + "_" + (k + 1) + "_play.png");
				while (!st.Finished && Time.time - t0 < 25f)
					yield return null;
				yield return new WaitForSeconds(0.3f);
				yield return Shot(prefix + "_" + (k + 1) + "_done.png");
				Debug.Log("StationDemo: " + st.path + (st.Finished ? ": " + st.Outcome.Replace("\n", " / ") : ": did not finish"));
				st.Exit();
				yield return new WaitForSeconds(0.9f);
			}
			if (only != null && only != "Cauldron")
			{
				Application.Quit();
				yield break;
			}
			var table = AlchemyTable.Instance;
			Debug.Log("StationDemo: tokens on the tray: " + table.tokens.Count);

			// the cauldron: three tokens on the map that land on Boldness, brewed by a perfect hand
			AlchemyTable.Token T(string plant, AlchemyData.Path path)
			{
				var p = System.Array.Find(AlchemyData.Plants, x => x.name == plant);
				var t = table.AddToken(new Ingredient(p, path));
				table.SetOnPlate(t, true);
				return t;
			}
			T("Wolfsbane", AlchemyData.Path.Calcination);
			T("Yarrow", AlchemyData.Path.Fermentation);
			T("Fern", AlchemyData.Path.Fermentation);
			var cauldron = FindAnyObjectByType<CauldronGame>();
			cauldron.Enter();
			yield return new WaitForSeconds(1f);
			yield return Shot(prefix + "_7_cauldron.png");
			cauldron.BrewAsBot();
			yield return new WaitForSeconds(2.5f);
			yield return Shot(prefix + "_7b_raising.png");
			float c0 = Time.time;
			while (!cauldron.Setting && Time.time - c0 < 30f)
				yield return null;
			yield return new WaitForSeconds(3f);
			yield return Shot(prefix + "_7c_setting.png");
			while (!cauldron.Finished && Time.time - c0 < 45f)
				yield return null;
			yield return new WaitForSeconds(0.3f);
			yield return Shot(prefix + "_7d_done.png");
			Debug.Log("StationDemo: cauldron: " + (cauldron.Finished ? cauldron.Result.Replace("\n", " / ") : "did not finish"));
			cauldron.Exit();
			yield return new WaitForSeconds(0.9f);
			walker.enabled = false;
			cam.transform.position = B(0.5f, -2.75f, 1.55f);
			cam.transform.rotation = Quaternion.LookRotation(B(0.3f, -3.6f, 1.2f) - cam.transform.position);
			yield return new WaitForSeconds(0.5f);
			yield return Shot(prefix + "_8_bottle.png");
			Application.Quit();
		}

		static IEnumerator Shot(string path)
		{
			yield return new WaitForEndOfFrame();
			ScreenCapture.CaptureScreenshot(path);
			yield return new WaitForSeconds(0.4f);
		}
	}
}
