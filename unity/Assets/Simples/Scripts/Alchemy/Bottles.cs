using System.Collections.Generic;
using UnityEngine;

namespace Simples.Alchemy
{
	/// The shelf of finished potions: what the player can hand to a caller. The list
	/// is the truth; the bottles standing on the dresser are drawn from it.
	public static class Bottles
	{
		public class Item { public string potion; public bool unknown; public GameObject go; }
		public static readonly List<Item> List = new List<Item>();
		static Vector3 start, step;
		static Material ink, living;

		public static void Init(Vector3 shelfStart, Vector3 shelfStep, Material inkMat, Material livingMat)
		{
			start = shelfStart;
			step = shelfStep;
			ink = inkMat;
			living = livingMat;
			foreach (var b in List)
				b.go = null;      // a new scene: the old bottles went with the old one
			Stand();
		}

		public static bool Full => List.Count >= Rules.ShelfBottles;
		public static string Label(Item b) => b.unknown ? "?" : b.potion;

		public static void Add(string potion, bool unknown, bool announce = true)
		{
			List.Add(new Item { potion = potion, unknown = unknown });
			Stand();
			if (announce)
				Sfx.Play("cork", 0.7f);
			Game.Touch();
		}

		public static void RemoveAt(int i)
		{
			if (List[i].go != null)
				Object.Destroy(List[i].go);
			List.RemoveAt(i);
			Stand();
			Game.Touch();
		}

		public static void Clear()
		{
			foreach (var b in List)
				if (b.go != null)
					Object.Destroy(b.go);
			List.Clear();
		}

		/// Stand every bottle in its place on the dresser, front row first.
		static void Stand()
		{
			if (ink == null)
				return;
			for (int i = 0; i < List.Count; i++)
			{
				var b = List[i];
				Vector3 at = start + step * (i % 10) + Vector3.Cross(step.normalized, Vector3.up) * 0.125f * (i / 10);
				if (b.go == null)
				{
					var p = System.Array.Find(AlchemyData.Potions, x => x.name == b.potion);
					b.go = new GameObject("Bottle " + Label(b));
					var bottle = b.go.AddComponent<Bottle>();
					bottle.label = Label(b);
					bottle.tint = AlchemyData.BranchColour(p != null ? AlchemyData.RegionOf(new Vector2Int(p.col, p.row)) : null);
					bottle.ink = ink;
					bottle.living = living;
				}
				b.go.transform.position = at;
			}
		}
	}
}
