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
	public static class Capture
	{
		public static void Run()
		{
			string scene = Arg("-scene", "Assets/Scenes/SampleScene.unity");
			string outPath = Arg("-out", "capture.png");
			int w = int.Parse(Arg("-w", "1600"));
			int h = int.Parse(Arg("-h", "1000"));
			string poses = Arg("-poses", "");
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
			if (string.IsNullOrEmpty(poses))
				Shoot(cam, w, h, outPath);
			else
			{
				string[] list = poses.Split(';');
				for (int i = 0; i < list.Length; i++)
				{
					string[] p = list[i].Split(',');
					float F(int k) => float.Parse(p[k], CultureInfo.InvariantCulture);
					cam.transform.position = new Vector3(F(0), F(1), F(2));
					cam.transform.rotation = Quaternion.Euler(F(4), F(3), 0f);
					if (globals != null)
						globals.Apply();
					string path = Path.Combine(Path.GetDirectoryName(outPath), Path.GetFileNameWithoutExtension(outPath) + "_" + i + ".png");
					Shoot(cam, w, h, path);
				}
			}
			EditorApplication.Exit(0);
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
