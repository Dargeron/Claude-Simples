using System.Collections;
using UnityEngine;

namespace Simples.Alchemy
{
	/// For testing builds with nobody at the keyboard: run with -tabledemo <prefix>
	/// and it plays one brew on the Alchemy Table, taking a screenshot at each step
	/// (<prefix>_1_walk.png ... <prefix>_5_brewed.png), then quits.
	public class TableDemo : MonoBehaviour
	{
		public TableView view;

		IEnumerator Start()
		{
			string prefix = null;
			string[] a = System.Environment.GetCommandLineArgs();
			for (int i = 0; i < a.Length - 1; i++)
				if (a[i] == "-tabledemo")
					prefix = a[i + 1];
			if (prefix == null || view == null)
				yield break;
			var table = view.table;
			yield return new WaitForSeconds(3f);
			yield return Shot(prefix + "_1_walk.png");
			view.Enter();
			yield return new WaitForSeconds(1.2f);
			AlchemyTable.Token T(string plant, AlchemyData.Path path)
			{
				var p = System.Array.Find(AlchemyData.Plants, x => x.name == plant);
				return table.AddToken(new Ingredient(p, path));
			}
			// a wide triangle that lands on Boldness, in Fire
			var a1 = T("Wolfsbane", AlchemyData.Path.Calcination);
			var a2 = T("Yarrow", AlchemyData.Path.Fermentation);
			var a3 = T("Fern", AlchemyData.Path.Fermentation);
			T("Mugwort", AlchemyData.Path.Distillation);
			yield return new WaitForSeconds(0.6f);
			yield return Shot(prefix + "_2_tray.png");
			foreach (var t in new[] { a1, a2, a3 })
			{
				table.SetOnPlate(t, true);
				yield return new WaitForSeconds(0.35f);
			}
			yield return new WaitForSeconds(0.5f);
			yield return Shot(prefix + "_3_placed.png");
			var n1 = table.Halve(a2, a3);
			var n2 = table.Halve(a1, a3);
			table.Tie(a1, n1);
			table.Tie(a2, n2);
			yield return new WaitForSeconds(0.5f);
			yield return Shot(prefix + "_4_threads.png");
			view.ZoomTo(1f, (a1.ing.Point + a2.ing.Point + a3.ing.Point) / 3f);
			yield return new WaitForSeconds(0.6f);
			yield return Shot(prefix + "_4b_closer.png");
			view.ZoomTo(0f, Vector2.zero);
			view.SendMessage("Brew");
			yield return new WaitForSeconds(0.8f);
			yield return Shot(prefix + "_5_brewed.png");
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
