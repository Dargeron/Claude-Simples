using System.Collections.Generic;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;
using UnityEngine.Rendering;
using UnityEngine.Rendering.Universal;
using UnityEngine.SceneManagement;
using Simples.Alchemy;

namespace Simples.EditorTools
{
	/// Builds the Lab corner look test from the FBX exported by
	/// tools/blender/unity/lab_corner.py: renderer settings, materials, lights at
	/// the exported markers, the player, invisible walls and the sky.
	///   Unity -batchmode -projectPath unity -executeMethod Simples.EditorTools.LabSceneBuilder.Build
	public static class LabSceneBuilder
	{
		const string ModelPath = "Assets/Simples/Models/LabCorner.fbx";
		const string MaterialDir = "Assets/Simples/Materials";
		const string ScenePath = "Assets/Scenes/LabCorner.unity";
		const string RpAssetPath = "Assets/Settings/PC_RPAsset.asset";
		const string RendererPath = "Assets/Settings/PC_Renderer.asset";

		[MenuItem("Simples/Build Lab Corner Scene")]
		public static void Build()
		{
			AssetDatabase.Refresh();
			var mats = MakeMaterials();
			ConfigureRendering(mats["Post"]);

			var scene = EditorSceneManager.NewScene(NewSceneSetup.EmptyScene, NewSceneMode.Single);
			var prefab = AssetDatabase.LoadAssetAtPath<GameObject>(ModelPath);
			var model = (GameObject)PrefabUtility.InstantiatePrefab(prefab, scene);
			model.name = "LabCorner";

			var marks = new Dictionary<string, Transform>();
			foreach (var t in model.GetComponentsInChildren<Transform>())
				marks[t.name] = t;

			foreach (var r in model.GetComponentsInChildren<MeshRenderer>())
			{
				string kind = r.gameObject.name.Split('_')[0];
				r.sharedMaterial = mats.TryGetValue(kind, out var m) ? m : mats["Ink"];
				bool casts = kind == "Ink" || kind == "Living";
				r.shadowCastingMode = casts ? ShadowCastingMode.On : ShadowCastingMode.Off;
				r.receiveShadows = true;
				GameObjectUtility.SetStaticEditorFlags(r.gameObject, kind == "Flame" ? 0 : StaticEditorFlags.BatchingStatic);
			}

			MakeLights(marks);
			MakeWalls();
			var cam = MakePlayer(marks);
			MakeAlchemyTable(mats, cam);

			var globals = new GameObject("Print").AddComponent<PrintGlobals>();
			globals.gameObject.AddComponent<Hint>();
			globals.gameObject.AddComponent<AutoCapture>();
			globals.moon = marks.TryGetValue("Moon", out var moon) ? moon : null;

			RenderSettings.skybox = mats["Sky"];
			RenderSettings.ambientMode = AmbientMode.Flat;
			RenderSettings.ambientLight = new Color(0.02f, 0.02f, 0.025f);
			RenderSettings.fog = false;
			RenderSettings.defaultReflectionMode = DefaultReflectionMode.Custom;

			EditorSceneManager.SaveScene(scene, ScenePath);
			EditorBuildSettings.scenes = new[] { new EditorBuildSettingsScene(ScenePath, true) };
			AssetDatabase.SaveAssets();
			Debug.Log("LabSceneBuilder: built " + ScenePath);
			if (Application.isBatchMode)
				EditorApplication.Exit(0);
		}

		// Blender (x, y, z) metres, Z up -> Unity (x, y, z), Y up
		static Vector3 B(float x, float y, float z) => new Vector3(-x, z, -y);
		static Vector3 BSize(float x, float y, float z) => new Vector3(x, z, y);

		static Dictionary<string, Material> MakeMaterials()
		{
			if (!AssetDatabase.IsValidFolder(MaterialDir))
				AssetDatabase.CreateFolder("Assets/Simples", "Materials");
			var shaders = new Dictionary<string, string>
			{
				{ "Ink", "Simples/Print Ink" },
				{ "Living", "Simples/Print Living" },
				{ "Glass", "Simples/Print Glass" },
				{ "Flame", "Simples/Print Flame" },
				{ "Bright", "Simples/Print Bright" },
				{ "Sky", "Simples/Print Sky" },
				{ "Post", "Simples/Print Post" },
				{ "Metal", "Simples/Print Metal" },
				{ "MetalPlate", "Simples/Print Metal" },
				{ "MetalDisk", "Simples/Print Metal" },
			};
			var mats = new Dictionary<string, Material>();
			foreach (var kv in shaders)
			{
				string path = MaterialDir + "/Print" + kv.Key + ".mat";
				var shader = Shader.Find(kv.Value);
				if (shader == null)
					Debug.LogError("LabSceneBuilder: shader not found: " + kv.Value);
				var m = AssetDatabase.LoadAssetAtPath<Material>(path);
				if (m == null)
				{
					m = new Material(shader);
					AssetDatabase.CreateAsset(m, path);
				}
				else
					m.shader = shader;
				m.enableInstancing = false;
				EditorUtility.SetDirty(m);
				mats[kv.Key] = m;
			}
			return mats;
		}

		static void ConfigureRendering(Material post)
		{
			var rp = AssetDatabase.LoadAssetAtPath<UniversalRenderPipelineAsset>(RpAssetPath);
			GraphicsSettings.defaultRenderPipeline = rp;
			for (int i = 0; i < QualitySettings.names.Length; i++)
			{
				QualitySettings.SetQualityLevel(i, false);
				QualitySettings.renderPipeline = rp;
			}
			var so = new SerializedObject(rp);
			so.FindProperty("m_RequireDepthTexture").boolValue = true;
			so.FindProperty("m_RequireOpaqueTexture").boolValue = false;
			so.FindProperty("m_MSAA").intValue = 4;
			so.FindProperty("m_MainLightShadowsSupported").boolValue = true;
			so.FindProperty("m_MainLightShadowmapResolution").intValue = 2048;
			so.FindProperty("m_AdditionalLightsRenderingMode").intValue = 1;   // per pixel
			so.FindProperty("m_AdditionalLightsPerObjectLimit").intValue = 8;
			so.FindProperty("m_AdditionalLightShadowsSupported").boolValue = true;
			so.FindProperty("m_AdditionalLightsShadowmapResolution").intValue = 4096;
			so.FindProperty("m_ShadowDistance").floatValue = 30f;
			so.FindProperty("m_ShadowCascadeCount").intValue = 2;
			so.FindProperty("m_SoftShadowsSupported").boolValue = true;
			so.ApplyModifiedPropertiesWithoutUndo();
			EditorUtility.SetDirty(rp);

			var data = AssetDatabase.LoadAssetAtPath<UniversalRendererData>(RendererPath);
			var rso = new SerializedObject(data);
			rso.FindProperty("m_RenderingMode").intValue = 0;                  // Forward
			// replace any features (the template's ambient occlusion) with the print pass
			var features = rso.FindProperty("m_RendererFeatures");
			var map = rso.FindProperty("m_RendererFeatureMap");
			for (int i = 0; i < features.arraySize; i++)
			{
				var f = features.GetArrayElementAtIndex(i).objectReferenceValue;
				if (f != null)
					AssetDatabase.RemoveObjectFromAsset(f);
			}
			features.ClearArray();
			map.ClearArray();
			rso.ApplyModifiedPropertiesWithoutUndo();

			var pass = ScriptableObject.CreateInstance<FullScreenPassRendererFeature>();
			pass.name = "PrintPost";
			pass.injectionPoint = FullScreenPassRendererFeature.InjectionPoint.BeforeRenderingPostProcessing;
			pass.fetchColorBuffer = true;
			pass.requirements = ScriptableRenderPassInput.Depth | ScriptableRenderPassInput.Normal | ScriptableRenderPassInput.Color;
			pass.passMaterial = post;
			pass.passIndex = 0;
			AssetDatabase.AddObjectToAsset(pass, data);
			AssetDatabase.TryGetGUIDAndLocalFileIdentifier(pass, out string _, out long localId);
			rso.Update();
			features.InsertArrayElementAtIndex(0);
			features.GetArrayElementAtIndex(0).objectReferenceValue = pass;
			map.InsertArrayElementAtIndex(0);
			map.GetArrayElementAtIndex(0).longValue = localId;
			rso.ApplyModifiedPropertiesWithoutUndo();
			EditorUtility.SetDirty(data);
			AssetDatabase.SaveAssets();
		}

		static void MakeLights(Dictionary<string, Transform> marks)
		{
			var root = new GameObject("Lights").transform;
			foreach (var kv in marks)
			{
				string n = kv.Key;
				if (!n.StartsWith("Light_") || n.EndsWith("_target"))
					continue;
				var go = new GameObject(n);
				go.transform.SetParent(root);
				go.transform.position = kv.Value.position;
				var l = go.AddComponent<Light>();
				if (n == "Light_moon")
				{
					l.type = LightType.Directional;
					var target = marks[n + "_target"].position;
					go.transform.rotation = Quaternion.LookRotation(target - kv.Value.position);
					l.color = new Color(0.82f, 0.88f, 1f);
					l.intensity = 1.1f;
					l.shadows = LightShadows.Soft;
					l.shadowStrength = 1f;
					continue;
				}
				l.type = LightType.Point;
				l.color = new Color(1f, 0.72f, 0.42f);
				var flicker = go.AddComponent<Flicker>();
				if (n == "Light_fire")
				{
					l.intensity = 3.4f;
					l.range = 7.5f;
					l.shadows = LightShadows.Soft;
					flicker.amount = 0.22f;
				}
				else if (n == "Light_lantern")
				{
					l.intensity = 2.0f;
					l.range = 3.8f;
					l.shadows = LightShadows.Soft;
					flicker.amount = 0.08f;
				}
				else
				{
					l.intensity = 0.9f;
					l.range = 1.8f;
					l.shadows = LightShadows.None;
					flicker.amount = 0.18f;
					flicker.speed = 11f;
				}
			}
		}

		static void MakeWalls()
		{
			var root = new GameObject("Walls (invisible)").transform;
			void Box(string name, Vector3 centreB, Vector3 sizeB)
			{
				var go = new GameObject(name);
				go.transform.SetParent(root);
				go.transform.position = B(centreB.x, centreB.y, centreB.z);
				var c = go.AddComponent<BoxCollider>();
				c.size = BSize(sizeB.x, sizeB.y, sizeB.z);
			}
			Box("floor", new Vector3(0, 0.2f, -0.1f), new Vector3(5.6f, 4.8f, 0.2f));
			Box("ceiling", new Vector3(0, 0.2f, 2.7f), new Vector3(5.6f, 4.8f, 0.2f));
			Box("back wall", new Vector3(0, 2.5f, 1.45f), new Vector3(5.6f, 0.3f, 2.9f));
			Box("front wall", new Vector3(0, -2.1f, 1.45f), new Vector3(5.6f, 0.3f, 2.9f));
			Box("hearth wall", new Vector3(-2.7f, 0.2f, 1.45f), new Vector3(0.3f, 4.8f, 2.9f));
			Box("right wall", new Vector3(2.7f, 0.2f, 1.45f), new Vector3(0.3f, 4.8f, 2.9f));
			Box("hearth", new Vector3(-2.25f, 1.35f, 1.25f), new Vector3(0.7f, 2.0f, 2.5f));
			Box("worktable", new Vector3(-0.05f, 0.84f, 0.45f), new Vector3(2.05f, 0.85f, 0.9f));
			Box("dresser", new Vector3(2.33f, 1.85f, 0.65f), new Vector3(0.5f, 0.75f, 1.3f));
			Box("shelves", new Vector3(-1.1f, 2.25f, 1.2f), new Vector3(1.8f, 0.3f, 2.4f));
			Box("woodpile", new Vector3(-2.2f, 0.2f, 0.25f), new Vector3(0.5f, 0.5f, 0.5f));
		}

		const string TextureDir = "Assets/Simples/Textures";
		const string DataDir = "Assets/Simples/Data";

		/// The Alchemy Table, in the free floor between the player and the hearth, its
		/// near side (where the tray is) toward the player.
		static void MakeAlchemyTable(Dictionary<string, Material> mats, Camera cam)
		{
			Texture2D Tex(string name)
			{
				string path = TextureDir + "/" + name + ".png";
				var imp = (TextureImporter)AssetImporter.GetAtPath(path);
				if (imp != null && (imp.anisoLevel != 8 || imp.maxTextureSize != 2048))
				{
					imp.anisoLevel = 8;
					imp.maxTextureSize = 2048;
					imp.mipmapEnabled = true;
					imp.SaveAndReimport();
				}
				return AssetDatabase.LoadAssetAtPath<Texture2D>(path);
			}
			mats["MetalPlate"].SetTexture("_MainTex", Tex("TablePlate"));
			mats["MetalDisk"].SetTexture("_MainTex", Tex("TableDisk"));
			EditorUtility.SetDirty(mats["MetalPlate"]);
			EditorUtility.SetDirty(mats["MetalDisk"]);

			var go = new GameObject("Alchemy Table");
			go.transform.position = B(-0.85f, -1.1f, 0f);
			go.transform.rotation = Quaternion.LookRotation(new Vector3(1f, 0f, 0.06f));
			var table = go.AddComponent<AlchemyTable>();
			table.ink = mats["Ink"];
			table.metal = mats["Metal"];
			table.plateMetal = mats["MetalPlate"];
			table.diskMetal = mats["MetalDisk"];
			table.living = mats["Living"];
			table.plantsJson = AssetDatabase.LoadAssetAtPath<TextAsset>(DataDir + "/plants.json");
			table.potionsJson = AssetDatabase.LoadAssetAtPath<TextAsset>(DataDir + "/potions.json");
			table.regionsJson = AssetDatabase.LoadAssetAtPath<TextAsset>(DataDir + "/regions.json");

			var player = cam.GetComponentInParent<FirstPersonWalker>();
			var view = player.gameObject.AddComponent<TableView>();
			view.table = table;
			view.walker = player;
			view.cam = cam;
			player.gameObject.AddComponent<TableDemo>().view = view;
			// face the Table from the spawn point
			Vector3 to = go.transform.position - player.transform.position;
			to.y = 0;
			player.transform.rotation = Quaternion.LookRotation(to);
			cam.transform.localEulerAngles = new Vector3(28f, 0, 0);
		}

		static Camera MakePlayer(Dictionary<string, Transform> marks)
		{
			var player = new GameObject("Player");
			Vector3 spawn = marks["Spawn"].position;
			Vector3 look = marks["Spawn_target"].position;
			player.transform.position = spawn + Vector3.up * 0.9f;
			Vector3 flat = look - spawn;
			flat.y = 0;
			player.transform.rotation = Quaternion.LookRotation(flat);
			var cc = player.AddComponent<CharacterController>();
			cc.height = 1.75f;
			cc.radius = 0.22f;
			cc.center = Vector3.zero;
			var head = new GameObject("Main Camera");
			head.tag = "MainCamera";
			head.transform.SetParent(player.transform, false);
			head.transform.localPosition = new Vector3(0, 0.7f, 0);
			Vector3 eye = spawn + Vector3.up * 1.6f;
			float pitch = -Mathf.Atan2(look.y - eye.y, new Vector2(look.x - eye.x, look.z - eye.z).magnitude) * Mathf.Rad2Deg;
			head.transform.localEulerAngles = new Vector3(pitch, 0, 0);
			var cam = head.AddComponent<Camera>();
			cam.fieldOfView = 62f;
			cam.nearClipPlane = 0.04f;
			cam.farClipPlane = 400f;
			cam.clearFlags = CameraClearFlags.Skybox;
			var data = head.AddComponent<UniversalAdditionalCameraData>();
			data.renderPostProcessing = false;
			data.antialiasing = AntialiasingMode.None;
			head.AddComponent<AudioListener>();
			var walker = player.AddComponent<FirstPersonWalker>();
			walker.head = head.transform;
			return cam;
		}
	}
}
