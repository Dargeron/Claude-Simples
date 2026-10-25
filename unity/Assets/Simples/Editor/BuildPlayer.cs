using UnityEditor;
using UnityEditor.Build.Reporting;
using UnityEngine;

namespace Simples.EditorTools
{
	/// Builds the look test for Windows or Android:
	///   Unity -batchmode -projectPath unity -executeMethod Simples.EditorTools.BuildPlayer.Windows [-out Builds/Windows/Simples.exe]
	///   Unity -batchmode -buildTarget Android -projectPath unity -executeMethod Simples.EditorTools.BuildPlayer.Android [-out Builds/Android/Simples.apk]
	public static class BuildPlayer
	{
		/// An APK signed with Unity's debug key. Its package differs from the
		/// Godot game's (org.karoteno.simples), so the two install side by side.
		[MenuItem("Simples/Build for Android")]
		public static void Android()
		{
			string outPath = Arg("-out", "Builds/Android/Simples-LookTest.apk");
			var android = UnityEditor.Build.NamedBuildTarget.Android;
			PlayerSettings.companyName = "Karoteno";
			PlayerSettings.productName = "Simples";
			PlayerSettings.bundleVersion = "0.3-look-test";
			PlayerSettings.Android.bundleVersionCode = 3;     // +1 for every APK given out
			PlayerSettings.SetApplicationIdentifier(android, "org.karoteno.simples3d");
			PlayerSettings.SetScriptingBackend(android, ScriptingImplementation.IL2CPP);
			PlayerSettings.Android.targetArchitectures = AndroidArchitecture.ARM64;
			PlayerSettings.Android.useCustomKeystore = false;
			PlayerSettings.defaultInterfaceOrientation = UIOrientation.AutoRotation;
			PlayerSettings.allowedAutorotateToLandscapeLeft = true;
			PlayerSettings.allowedAutorotateToLandscapeRight = true;
			PlayerSettings.allowedAutorotateToPortrait = false;
			PlayerSettings.allowedAutorotateToPortraitUpsideDown = false;
			PlayerSettings.runInBackground = false;
			EditorUserBuildSettings.buildAppBundle = false;
			var report = BuildPipeline.BuildPlayer(new BuildPlayerOptions
			{
				scenes = new[] { "Assets/Scenes/LabCorner.unity" },
				locationPathName = outPath,
				target = BuildTarget.Android,
				options = BuildOptions.None,
			});
			Debug.Log("BuildPlayer: Android " + report.summary.result + ", " + report.summary.totalSize / (1024 * 1024) + " MB, " + report.summary.totalErrors + " errors -> " + outPath);
			if (Application.isBatchMode)
				EditorApplication.Exit(report.summary.result == BuildResult.Succeeded ? 0 : 1);
		}

		static string Arg(string name, string fallback)
		{
			string[] a = System.Environment.GetCommandLineArgs();
			for (int i = 0; i < a.Length - 1; i++)
				if (a[i] == name)
					return a[i + 1];
			return fallback;
		}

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
			string outPath = Arg("-out", "Builds/Windows/Simples.exe");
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
