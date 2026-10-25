using UnityEditor;
using UnityEditor.Build.Reporting;
using UnityEngine;

namespace Simples.EditorTools
{
	/// Builds the look test for Windows:
	///   Unity -batchmode -projectPath unity -executeMethod Simples.EditorTools.BuildPlayer.Windows [-out Builds/Windows/Simples.exe]
	public static class BuildPlayer
	{
		/// A Linux build, only for testing the player here (it has no window system).
		public static void Linux()
		{
			PlayerSettings.runInBackground = true;   // xvfb has no window manager to give focus
			var report = BuildPipeline.BuildPlayer(new BuildPlayerOptions
			{
				scenes = new[] { "Assets/Scenes/LabCorner.unity" },
				locationPathName = "Builds/Linux/Simples.x86_64",
				target = BuildTarget.StandaloneLinux64,
				options = BuildOptions.None,
			});
			Debug.Log("BuildPlayer: Linux " + report.summary.result);
			if (Application.isBatchMode)
				EditorApplication.Exit(report.summary.result == BuildResult.Succeeded ? 0 : 1);
		}

		[MenuItem("Simples/Build for Windows")]
		public static void Windows()
		{
			string outPath = "Builds/Windows/Simples.exe";
			string[] a = System.Environment.GetCommandLineArgs();
			for (int i = 0; i < a.Length - 1; i++)
				if (a[i] == "-out")
					outPath = a[i + 1];
			PlayerSettings.companyName = "Karoteno";
			PlayerSettings.productName = "Simples";
			PlayerSettings.bundleVersion = "0.1-look-test";
			PlayerSettings.fullScreenMode = FullScreenMode.FullScreenWindow;
			PlayerSettings.resizableWindow = true;
			PlayerSettings.runInBackground = false;
			PlayerSettings.SetScriptingBackend(UnityEditor.Build.NamedBuildTarget.Standalone, ScriptingImplementation.Mono2x);
			var options = new BuildPlayerOptions
			{
				scenes = new[] { "Assets/Scenes/LabCorner.unity" },
				locationPathName = outPath,
				target = BuildTarget.StandaloneWindows64,
				options = BuildOptions.None,
			};
			BuildReport report = BuildPipeline.BuildPlayer(options);
			Debug.Log("BuildPlayer: " + report.summary.result + ", " + report.summary.totalSize / (1024 * 1024) + " MB, " + report.summary.totalErrors + " errors -> " + outPath);
			if (Application.isBatchMode)
				EditorApplication.Exit(report.summary.result == BuildResult.Succeeded ? 0 : 1);
		}
	}
}
