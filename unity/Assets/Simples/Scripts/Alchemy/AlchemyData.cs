using System;
using System.Collections.Generic;
using UnityEngine;

namespace Simples.Alchemy
{
	/// The rules of the Alchemy Table, as in docs/ALCHEMY.md and docs/REGIONS.md:
	/// a plant part carries four element values; a path (process) keeps two of
	/// them and places the Ingredient on the map (x = Air - Earth, y = Fire - Water);
	/// a potion lands on the average of three Ingredients. The map is 25 x 25
	/// squares, x and y from -12.5 to 12.5; squares are named A1 to Y25.
	public static class AlchemyData
	{
		public const string Columns = "ABCDEFGHIJKLMNOPQRSTUVWXY";

		[Serializable] public class Plant { public string name; public string part; public float fire, water, air, earth; }
		[Serializable] class PlantFile { public Plant[] plants; }
		[Serializable] public class Potion { public string name, effect, branch, depth, square; public int ring, col, row, doubledNeeded, plainBrews; }
		[Serializable] class PotionFile { public Potion[] potions; }
		[Serializable] public class Region { public string name, gist, squares; public int x, y, ring; }
		[Serializable] class RegionFile { public Region[] regions; }

		public enum Path { Calcination, Fermentation, Distillation, Trituration, Decoction, Sublimation }
		public static readonly Path[] Paths = (Path[])Enum.GetValues(typeof(Path));
		public static readonly string[] PathPast = { "calcined", "fermented", "distilled", "triturated", "decocted", "sublimed" };
		public static readonly string[] PathKeeps = { "Fire and Earth", "Fire and Air", "Water and Air", "Water and Earth", "Fire against Water", "Air against Earth" };

		public static Plant[] Plants { get; private set; }
		public static Potion[] Potions { get; private set; }
		public static Region[] Regions { get; private set; }
		static Dictionary<(int, int), Potion> bySquare;

		public static void Load(TextAsset plants, TextAsset potions, TextAsset regions)
		{
			Plants = JsonUtility.FromJson<PlantFile>(plants.text).plants;
			Potions = JsonUtility.FromJson<PotionFile>(potions.text).potions;
			Regions = JsonUtility.FromJson<RegionFile>(regions.text).regions;
			bySquare = new Dictionary<(int, int), Potion>();
			foreach (var p in Potions)
				bySquare[(p.col, p.row)] = p;
		}

		/// Where an Ingredient lies: the two elements the path keeps; opposites cancel.
		public static Vector2 Place(Plant p, Path path)
		{
			switch (path)
			{
				case Path.Calcination: return new Vector2(-p.earth, p.fire);
				case Path.Fermentation: return new Vector2(p.air, p.fire);
				case Path.Distillation: return new Vector2(p.air, -p.water);
				case Path.Trituration: return new Vector2(-p.earth, -p.water);
				case Path.Decoction: return new Vector2(0f, p.fire - p.water);
				default: return new Vector2(p.air - p.earth, 0f);
			}
		}

		static readonly string[] Words = { "very low", "low", "average", "strong", "very strong" };
		public static string Word(float v) => Words[Mathf.Clamp((int)((v - 1f) / 1.8f), 0, 4)];

		/// The square a point lies in. A point exactly on a line belongs to the lower square (toward
		/// Water, toward Earth): about one brew in twenty lands on a line, and float rounding must not
		/// decide it. The small shift does that; tools/alchemy/exact.py does the same in whole tenths.
		public static Vector2Int SquareOf(Vector2 map) => new Vector2Int(Mathf.FloorToInt(map.x + 12.5f - OnTheLine), Mathf.FloorToInt(map.y + 12.5f - OnTheLine));
		const float OnTheLine = 0.0005f;
		public static bool OnGrid(Vector2Int sq) => sq.x >= 0 && sq.x < 25 && sq.y >= 0 && sq.y < 25;
		public static string SquareName(Vector2Int sq) => OnGrid(sq) ? Columns[sq.x] + "·" + (sq.y + 1) : "off the grid";
		public static Vector2 SquareCentre(Vector2Int sq) => new Vector2(sq.x - 12f, sq.y - 12f);

		public static Region RegionOf(Vector2Int sq)
		{
			if (!OnGrid(sq) || Regions == null)
				return null;
			int i = Mathf.FloorToInt(sq.x / 5f) - 2, j = Mathf.FloorToInt(sq.y / 5f) - 2;
			foreach (var r in Regions)
				if (r.x == i && r.y == j)
					return r;
			return null;
		}

		public static Potion PotionAt(Vector2Int sq) => bySquare != null && bySquare.TryGetValue((sq.x, sq.y), out var p) ? p : null;

		/// A branch's colour for its enamel inlays: warm toward Fire, cool toward Water,
		/// green toward Earth, pale toward Air.
		public static Color BranchColour(Region r)
		{
			if (r == null)
				return new Color(0.85f, 0.8f, 0.7f);
			float fire = Mathf.Max(0, r.y) / 2f, water = Mathf.Max(0, -r.y) / 2f, air = Mathf.Max(0, r.x) / 2f, earth = Mathf.Max(0, -r.x) / 2f;
			var c = new Color(0.86f, 0.82f, 0.72f);
			c = Color.Lerp(c, new Color(0.9f, 0.42f, 0.25f), fire * 0.85f);
			c = Color.Lerp(c, new Color(0.3f, 0.5f, 0.85f), water * 0.85f);
			c = Color.Lerp(c, new Color(0.45f, 0.65f, 0.35f), earth * 0.75f);
			c = Color.Lerp(c, new Color(0.88f, 0.9f, 0.98f), air * 0.6f);
			return c;
		}
	}

	/// One made Ingredient: a plant part prepared by one path, with its exact place
	/// and the square stamped on its token.
	public class Ingredient
	{
		public AlchemyData.Plant plant;
		public AlchemyData.Path path;
		public Vector2 map;
		public bool doubled;
		public Vector2 Point => doubled ? map * 2f : map;
		public string Stamp
		{
			get
			{
				var sq = AlchemyData.SquareOf(Point);
				return AlchemyData.OnGrid(sq) ? AlchemyData.SquareName(sq) : $"{Point.x:0.0}, {Point.y:0.0}";
			}
		}
		public string Name => plant.name + ", " + AlchemyData.PathPast[(int)path] + (doubled ? " (doubled)" : "");
		public Ingredient(AlchemyData.Plant p, AlchemyData.Path k) { plant = p; path = k; map = AlchemyData.Place(p, k); }
	}
}
