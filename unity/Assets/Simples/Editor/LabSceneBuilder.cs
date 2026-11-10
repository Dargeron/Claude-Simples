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
	/// Builds the Lab from the FBX exported by tools/blender/unity/lab_room.py:
	/// renderer settings, materials, lights at the exported markers, the player,
	/// invisible walls, the sky, and the things that are worked in code at their
	/// markers: the Alchemy Table, the cauldron, the stations, the plants, the door,
	/// the night candle, the lectern, and the Night object that runs the game. (The first look test,
	/// lab_corner.py and LabCorner.unity, is kept as it was.)
	///   Unity -batchmode -projectPath unity -executeMethod Simples.EditorTools.LabSceneBuilder.Build
	public static class LabSceneBuilder
	{
		const string ModelPath = "Assets/Simples/Models/LabRoom.fbx";
		const string MaterialDir = "Assets/Simples/Materials";
		const string ScenePath = "Assets/Scenes/Lab.unity";
		const string RpAssetPath = "Assets/Settings/PC_RPAsset.asset";
		const string RendererPath = "Assets/Settings/PC_Renderer.asset";

		[MenuItem("Simples/Build Lab Scene")]
		public static void Build()
		{
			AssetDatabase.Refresh();
			var mats = MakeMaterials();
			ConfigureRendering(mats["Post"]);

			var scene = EditorSceneManager.NewScene(NewSceneSetup.EmptyScene, NewSceneMode.Single);
			var prefab = AssetDatabase.LoadAssetAtPath<GameObject>(ModelPath);
			var model = (GameObject)PrefabUtility.InstantiatePrefab(prefab, scene);
			model.name = "Lab";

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
			MakeAlchemyTable(mats, cam, marks);
			MakeBrew(mats, marks);
			MakeWorkplaces(mats, cam, marks);
			MakeNight(mats, cam, marks);

			var globals = new GameObject("Print").AddComponent<PrintGlobals>();
			var hint = globals.gameObject.AddComponent<Hint>();
			hint.showFor = 16f;
			hint.text = "WASD or arrows to walk  ·  mouse to look  ·  E or click: use or harvest  ·  Esc to step back\n" +
				"Harvest the plants under the window, make Ingredients at the six stations, set three on the Alchemy Table's map, brew at the cauldron.";
			hint.touchText = "Drag on the left to walk  ·  drag on the right to look  ·  tap a thing to use it\n" +
				"Harvest the plants under the window, make Ingredients at the six stations, set three on the Alchemy Table's map, brew at the cauldron.";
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
					l.intensity = 4.6f;
					l.range = 11f;
					l.shadows = LightShadows.Soft;
					flicker.amount = 0.22f;
				}
				else if (n.StartsWith("Light_lantern"))
				{
					l.intensity = 2.2f;
					l.range = 5f;
					l.shadows = LightShadows.None;      // only the hearth casts shadows among the point lights (six maps each)
					flicker.amount = 0.08f;
				}
				else if (n == "Light_furnace")
				{
					l.intensity = 1.6f;
					l.range = 2.6f;
					l.shadows = LightShadows.None;
					flicker.amount = 0.3f;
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
				// they stop the walker, but not the eye: what you look at and click is behind them
				go.layer = 2;   // Ignore Raycast
				var c = go.AddComponent<BoxCollider>();
				c.size = BSize(sizeB.x, sizeB.y, sizeB.z);
			}
			// the room (lab_room.py: inside faces at x = -5..5, y = -4..4, ceiling 3.42)
			Box("floor", new Vector3(0, 0, -0.1f), new Vector3(10.6f, 8.6f, 0.2f));
			Box("ceiling", new Vector3(0, 0, 3.55f), new Vector3(10.6f, 8.6f, 0.2f));
			Box("back wall", new Vector3(0, 4.15f, 1.7f), new Vector3(10.6f, 0.3f, 3.4f));
			Box("front wall", new Vector3(0, -4.15f, 1.7f), new Vector3(10.6f, 0.3f, 3.4f));
			Box("west wall", new Vector3(-5.15f, 0, 1.7f), new Vector3(0.3f, 8.6f, 3.4f));
			Box("east wall", new Vector3(5.15f, 0, 1.7f), new Vector3(0.3f, 8.6f, 3.4f));
			// the hearth: the fire and the cauldron, the hood's four posts, the furnace and the brazier
			Box("cauldron", new Vector3(0, 0.6f, 0.6f), new Vector3(1.3f, 1.3f, 1.2f));
			foreach (var p in new[] { new Vector2(-1.3f, -0.7f), new Vector2(1.3f, -0.7f), new Vector2(-1.3f, 1.9f), new Vector2(1.3f, 1.9f) })
				Box("hood post", new Vector3(p.x, p.y, 1.3f), new Vector3(0.22f, 0.22f, 2.6f));
			Box("furnace", new Vector3(-1.75f, 0.5f, 0.35f), new Vector3(0.6f, 0.6f, 0.7f));
			Box("brazier", new Vector3(1.75f, 0.5f, 0.3f), new Vector3(0.55f, 0.55f, 0.6f));
			Box("crock stand", new Vector3(-1.6f, -1.25f, 0.25f), new Vector3(0.5f, 0.5f, 0.5f));
			Box("woodpile", new Vector3(-0.35f, 2.35f, 0.25f), new Vector3(1.0f, 0.7f, 0.5f));
			// furniture along the walls
			Box("worktable", new Vector3(-4.35f, 0.2f, 0.45f), new Vector3(1.0f, 3.2f, 0.9f));
			Box("stove bench", new Vector3(4.35f, 0.35f, 0.45f), new Vector3(1.0f, 3.7f, 0.9f));
			Box("plant bench", new Vector3(-2.5f, 3.5f, 0.4f), new Vector3(3.0f, 0.6f, 0.85f));
			Box("dresser", new Vector3(0.6f, -3.72f, 0.6f), new Vector3(1.4f, 0.5f, 1.2f));
			Box("lectern", new Vector3(4.35f, -3.0f, 0.6f), new Vector3(0.6f, 0.6f, 1.2f));
		}

		const string TextureDir = "Assets/Simples/Textures";
		const string DataDir = "Assets/Simples/Data";

		/// The Alchemy Table, in the free floor between the player and the hearth, its
		/// near side (where the tray is) toward the player.
		static void MakeAlchemyTable(Dictionary<string, Material> mats, Camera cam, Dictionary<string, Transform> marks)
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
			go.transform.position = marks["Table"].position;
			go.transform.rotation = Quaternion.LookRotation(new Vector3(-1f, 0f, 0f));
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
			player.gameObject.AddComponent<Tour>();
		}

		/// The brew in the great cauldron, a glowing surface and its bubbles, and the
		/// cauldron game that makes potions in it.
		static void MakeBrew(Dictionary<string, Material> mats, Dictionary<string, Transform> marks)
		{
			var go = new GameObject("Brew");
			go.transform.position = marks["Cauldron"].position;
			var brew = go.AddComponent<Brew>();
			brew.living = mats["Living"];
			brew.radius = 0.43f;
			var game = go.AddComponent<CauldronGame>();
			game.brew = brew;
			game.ink = mats["Ink"];
			game.metal = mats["Metal"];
			game.living = mats["Living"];
			// finished bottles line up on the dresser by the door
			game.shelfStart = B(0.02f, -3.56f, 1.2f);
			game.shelfStep = B(0.13f, 0f, 0f);
		}

		static readonly string[] Apparatus = { "the furnace", "the crock", "the still", "the mortar", "the simmering pot", "the aludel" };

		/// The six paths' stations at their markers, each turned so its front (-z)
		/// faces the open floor, and the six plants on the bench under the window.
		static void MakeWorkplaces(Dictionary<string, Material> mats, Camera cam, Dictionary<string, Transform> marks)
		{
			var player = cam.GetComponentInParent<FirstPersonWalker>();
			var rig = player.gameObject.AddComponent<WorkplaceRig>();
			rig.cam = cam;
			rig.walker = player;
			player.gameObject.AddComponent<Hud>();
			player.gameObject.AddComponent<StationDemo>();
			player.gameObject.AddComponent<TestKeys>();
			player.gameObject.AddComponent<InputProbe>();

			// (station, toward the open floor in Blender x/y, what to look at, distance, height)
			void Station<T>(string name, Vector2 openB, Vector3 look, float dist, float height) where T : HearthStation
			{
				var go = new GameObject(name);
				go.transform.position = marks["Station_" + name].position;
				Vector3 open = B(openB.x, openB.y, 0f).normalized;
				go.transform.rotation = Quaternion.LookRotation(-open);
				var st = go.AddComponent<T>();
				st.path = (AlchemyData.Path)System.Enum.Parse(typeof(AlchemyData.Path), name);
				st.title = Apparatus[(int)st.path] + " (" + name + ")";
				st.ink = mats["Ink"];
				st.metal = mats["Metal"];
				st.living = mats["Living"];
				st.glass = mats["Glass"];
				st.lookAt = look;
				st.viewDistance = dist;
				st.viewHeight = height;
			}
			Station<Calcination>("Calcination", new Vector2(-0.35f, -1f), new Vector3(0, 0.06f, 0), 0.8f, 0.5f);
			Station<Fermentation>("Fermentation", new Vector2(0.2f, -1f), new Vector3(0, 0.2f, 0), 0.95f, 0.7f);
			Station<Distillation>("Distillation", new Vector2(-1f, 0f), new Vector3(0.16f, 0.16f, 0), 0.95f, 0.45f);
			Station<Trituration>("Trituration", new Vector2(1f, 0f), new Vector3(0, 0.1f, 0), 0.7f, 0.6f);
			Station<Decoction>("Decoction", new Vector2(0.35f, -1f), new Vector3(0, 0.1f, 0), 0.8f, 0.62f);
			Station<Sublimation>("Sublimation", new Vector2(-1f, 0f), new Vector3(0, 0.2f, 0), 0.9f, 0.4f);

			// the garden: ten pots on the bench under the west window (Garden.Start says what grows in each).
			// E.W.'s six stand at the markers; four empty ones between them, a hand nearer the room.
			for (int i = 0; i < 10; i++)
			{
				var go = new GameObject("Pot " + i);
				bool between = i % 2 == 1 && i < 8;
				int m = between ? (i - 1) / 2 : i < 8 ? i / 2 : i - 4;
				go.transform.position = between ? (marks["Plant_" + m].position + marks["Plant_" + (m + 1)].position) * 0.5f + B(0f, -0.17f, 0f) : marks["Plant_" + m].position;
				go.transform.rotation = Quaternion.Euler(0, i * 47f, 0);
				var pot = go.AddComponent<Pot>();
				pot.index = i;
				pot.ink = mats["Ink"];
				pot.living = mats["Living"];
			}
			// the water butt by the bench's east end, and the watering can on the floor beside it
			var butt = new GameObject("Water butt");
			butt.transform.position = B(-0.62f, 3.52f, 0f);
			var bk = new MeshKit(butt.transform.localToWorldMatrix).Paint(MeshKit.Ink(0.4f, MeshKit.Wood), MeshKit.Uv.Lines, Vector3.up);
			bk.Cylinder(Vector3.zero, 0.24f, 0.62f, 22, 0.27f);
			bk.Paint(MeshKit.Ink(0.15f, MeshKit.Iron), MeshKit.Uv.Lines, Vector3.right);
			bk.Cylinder(new Vector3(0, 0.1f, 0), 0.245f, 0.03f, 22);
			bk.Cylinder(new Vector3(0, 0.5f, 0), 0.262f, 0.03f, 22);
			bk.Make("Butt", butt.transform, mats["Ink"]);
			var wk = new MeshKit(Matrix4x4.identity).Paint(new Color(0.3f, 0.42f, 0.55f, 0.5f), MeshKit.Uv.None);
			wk.Cylinder(new Vector3(0, 0.55f, 0), 0.25f, 0.01f, 22);
			wk.Make("Water", butt.transform, mats["Living"]);
			var bc = butt.AddComponent<BoxCollider>();
			bc.center = new Vector3(0, 0.33f, 0);
			bc.size = new Vector3(0.56f, 0.66f, 0.56f);
			var canGo = new GameObject("Watering can");
			canGo.transform.position = B(-0.95f, 3.05f, 0f);
			canGo.transform.rotation = Quaternion.Euler(0, 200f, 0);
			var can = canGo.AddComponent<WateringCan>();
			can.ink = mats["Ink"];
			can.living = mats["Living"];
			can.butt = butt.transform;
		}

		/// The game round the room: the nights and their callers, the door with its hatch, the night
		/// candle, E.W.'s book on its lectern, and the room's sounds.
		static void MakeNight(Dictionary<string, Material> mats, Camera cam, Dictionary<string, Transform> marks)
		{
			var player = cam.GetComponentInParent<FirstPersonWalker>();
			var go = new GameObject("Night");
			var night = go.AddComponent<Night>();
			go.AddComponent<Lesson>().ink = mats["Ink"];
			night.walker = player;
			var files = new List<TextAsset>();
			foreach (var guid in AssetDatabase.FindAssets("callers_ t:TextAsset", new[] { DataDir + "/Callers" }))
				files.Add(AssetDatabase.LoadAssetAtPath<TextAsset>(AssetDatabase.GUIDToAssetPath(guid)));
			files.Sort((a, b) => string.CompareOrdinal(a.name, b.name));
			night.callerFiles = files.ToArray();
			go.AddComponent<Ambience>().fire = marks["Light_fire"];
			player.gameObject.AddComponent<NightDemo>();

			var door = new GameObject("Door");
			door.transform.position = marks["Door"].position;
			door.transform.rotation = Quaternion.LookRotation(B(0f, -1f, 0f));     // +z out of the house
			var d = door.AddComponent<Door>();
			d.ink = mats["Ink"];
			d.flame = mats["Flame"];
			d.callerSpot = marks["Caller"].position;

			var candle = new GameObject("Night candle");
			candle.transform.position = marks["Candle"].position;
			candle.transform.rotation = Quaternion.LookRotation(B(0f, 1f, 0f));    // +z into the room
			var c = candle.AddComponent<Candle>();
			c.ink = mats["Ink"];
			c.flame = mats["Flame"];

			var lectern = new GameObject("Lectern");
			lectern.transform.position = marks["Lectern"].position;
			lectern.transform.rotation = Quaternion.LookRotation(B(-1f, 0.35f, 0f));   // +z toward the reader
			lectern.AddComponent<Grimoire>().ink = mats["Ink"];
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
