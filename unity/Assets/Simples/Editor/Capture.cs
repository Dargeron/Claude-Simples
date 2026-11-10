using System.Globalization;
using System.IO;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;

namespace Simples.EditorTools
{
	/// Renders the scene's main camera to PNGs from the command line, so the look
	/// can be checked without a window:
	///   Unity -batchmode -projectPath unity -executeMethod Simples.EditorTools.Capture.Run
	///         -scene Assets/Scenes/X.unity -out shot.png [-w 1600 -h 1000]
	///         [-poses "x,y,z,yaw,pitch;x,y,z,yaw,pitch"]   (one PNG per pose: shot_0.png ...)
	///         [-palettes "name=#indoor,#outdoor;name2=#indoor"]  (inks to try: shot_name_0.png ...)
	///         [-tones "name=exposure,paperAbove,ambient,solidBelow;..."]  (tone settings to try)
	///         [-lights 1.5]   (every point light's strength times this)
	public static class Capture
	{
		public static void Run()
		{
			string scene = Arg("-scene", "Assets/Scenes/SampleScene.unity");
			string outPath = Arg("-out", "capture.png");
			int w = int.Parse(Arg("-w", "1600"));
			int h = int.Parse(Arg("-h", "1000"));
			string poses = Arg("-poses", "");
			string palettes = Arg("-palettes", "");
			EditorSceneManager.OpenScene(scene);
			Camera cam = Camera.main;
			if (cam == null)
			{
				Debug.LogError("Capture: no main camera in " + scene);
				EditorApplication.Exit(1);
				return;
			}
			var globals = Object.FindFirstObjectByType<Simples.PrintGlobals>();
			if (globals != null)
				globals.Apply();
			string dir = Path.GetDirectoryName(outPath);
			string stem = Path.GetFileNameWithoutExtension(outPath);
			string tones = Arg("-tones", "");
			float lights = float.Parse(Arg("-lights", "1"), CultureInfo.InvariantCulture);
			if (lights != 1f)
				foreach (var l in Object.FindObjectsByType<Light>(FindObjectsSortMode.None))
					if (l.type == LightType.Point)
						l.intensity *= lights;
			if (!string.IsNullOrEmpty(tones) && globals != null)
			{
				// tone settings to try: name=exposure,paperAbove[,ambient[,solidBelow]]
				foreach (string entry in tones.Split(';'))
				{
					string[] kv = entry.Split('=');
					string[] v = kv[1].Split(',');
					globals.exposure = float.Parse(v[0], CultureInfo.InvariantCulture);
					globals.paperAbove = float.Parse(v[1], CultureInfo.InvariantCulture);
					if (v.Length > 2) globals.ambient = float.Parse(v[2], CultureInfo.InvariantCulture);
					if (v.Length > 3) globals.solidBelow = float.Parse(v[3], CultureInfo.InvariantCulture);
					globals.Apply();
					ShootPoses(cam, globals, poses, w, h, dir, stem + "_" + kv[0], Path.Combine(dir, stem + "_" + kv[0] + ".png"));
				}
			}
			else if (string.IsNullOrEmpty(palettes) || globals == null)
				ShootPoses(cam, globals, poses, w, h, dir, stem, outPath);
			else
			{
				foreach (string entry in palettes.Split(';'))
				{
					string[] kv = entry.Split('=');
					string[] inks = kv[1].Split(',');
					globals.inkInside = Hex(inks[0]);
					if (inks.Length > 1)
						globals.ink = Hex(inks[1]);
					globals.Apply();
					ShootPoses(cam, globals, poses, w, h, dir, stem + "_" + kv[0], Path.Combine(dir, stem + "_" + kv[0] + ".png"));
				}
			}
			EditorApplication.Exit(0);
		}

		static void ShootPoses(Camera cam, Simples.PrintGlobals globals, string poses, int w, int h, string dir, string stem, string single)
		{
			if (string.IsNullOrEmpty(poses))
			{
				Shoot(cam, w, h, single);
				return;
			}
			string[] list = poses.Split(';');
			for (int i = 0; i < list.Length; i++)
			{
				string[] p = list[i].Split(',');
				float F(int k) => float.Parse(p[k], CultureInfo.InvariantCulture);
				cam.transform.position = new Vector3(F(0), F(1), F(2));
				cam.transform.rotation = Quaternion.Euler(F(4), F(3), 0f);
				if (globals != null)
					globals.Apply();
				Shoot(cam, w, h, Path.Combine(dir, stem + "_" + i + ".png"));
			}
		}

		static Color Hex(string s)
		{
			if (!ColorUtility.TryParseHtmlString(s.Trim(), out Color c))
				Debug.LogError("Capture: not a colour: " + s);
			return c;
		}

		static void Shoot(Camera cam, int w, int h, string path)
		{
			var rt = new RenderTexture(w, h, 24, RenderTextureFormat.ARGB32);
			rt.antiAliasing = 1;
			cam.targetTexture = rt;
			cam.Render();
			RenderTexture.active = rt;
			var tex = new Texture2D(w, h, TextureFormat.RGB24, false);
			tex.ReadPixels(new Rect(0, 0, w, h), 0, 0);
			tex.Apply();
			File.WriteAllBytes(path, tex.EncodeToPNG());
			cam.targetTexture = null;
			RenderTexture.active = null;
			Object.DestroyImmediate(rt);
			Debug.Log("Capture: wrote " + path);
		}

		static string Arg(string name, string fallback)
		{
			string[] a = System.Environment.GetCommandLineArgs();
			for (int i = 0; i < a.Length - 1; i++)
				if (a[i] == name)
					return a[i + 1];
			return fallback;
		}
	}
}
