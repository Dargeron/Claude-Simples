using System.IO;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;

namespace Simples.EditorTools
{
	/// Renders the scene's main camera to a PNG from the command line, so the look
	/// can be checked without a window:
	///   Unity -batchmode -projectPath unity -executeMethod Simples.EditorTools.Capture.Run
	///         -scene Assets/Scenes/X.unity -out shot.png [-w 1600 -h 1000]
	public static class Capture
	{
		public static void Run()
		{
			string scene = Arg("-scene", "Assets/Scenes/SampleScene.unity");
			string outPath = Arg("-out", "capture.png");
			int w = int.Parse(Arg("-w", "1600"));
			int h = int.Parse(Arg("-h", "1000"));
			EditorSceneManager.OpenScene(scene);
			Camera cam = Camera.main;
			if (cam == null)
			{
				Debug.LogError("Capture: no main camera in " + scene);
				EditorApplication.Exit(1);
				return;
			}
			var rt = new RenderTexture(w, h, 24, RenderTextureFormat.ARGB32);
			rt.antiAliasing = 1;
			cam.targetTexture = rt;
			cam.Render();
			RenderTexture.active = rt;
			var tex = new Texture2D(w, h, TextureFormat.RGB24, false);
			tex.ReadPixels(new Rect(0, 0, w, h), 0, 0);
			tex.Apply();
			File.WriteAllBytes(outPath, tex.EncodeToPNG());
			cam.targetTexture = null;
			RenderTexture.active = null;
			Debug.Log("Capture: wrote " + outPath);
			EditorApplication.Exit(0);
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
