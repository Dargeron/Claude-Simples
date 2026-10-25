// Flames, embers and lit lantern panes: the only amber in the world, with a
// bare-paper heart where the fire is hottest. Unlit, casting no shadow, and
// licking upward a little.
Shader "Simples/Print Flame"
{
	Properties
	{
		_Glow ("Unused", Float) = 0
	}
	SubShader
	{
		Tags { "RenderType" = "Opaque" "RenderPipeline" = "UniversalPipeline" "Queue" = "Geometry" }

		HLSLINCLUDE
		#include "Packages/com.unity.render-pipelines.universal/ShaderLibrary/Core.hlsl"
		#include "PrintCommon.hlsl"

		CBUFFER_START(UnityPerMaterial)
			float _Glow;
		CBUFFER_END

		struct Attributes
		{
			float4 positionOS : POSITION;
			float3 normalOS : NORMAL;
		};

		struct Varyings
		{
			float4 positionCS : SV_POSITION;
			float3 positionWS : TEXCOORD0;
			float3 normalWS : TEXCOORD1;
		};

		float3 Lick(float3 positionOS)
		{
			// flames sway and lick: more at the tips (higher in the object)
			float h = saturate(positionOS.y * 4.0);
			float t = _Time.y;
			float3 p = positionOS;
			p.x += sin(t * 7.0 + positionOS.y * 18.0) * 0.012 * h;
			p.z += cos(t * 5.3 + positionOS.y * 14.0) * 0.012 * h;
			p.y *= 1.0 + 0.08 * sin(t * 9.0 + positionOS.x * 30.0);
			return p;
		}
		ENDHLSL

		Pass
		{
			Name "ForwardLit"
			Tags { "LightMode" = "UniversalForward" }
			HLSLPROGRAM
			#pragma vertex Vert
			#pragma fragment Frag

			Varyings Vert(Attributes v)
			{
				Varyings o;
				float3 p = Lick(v.positionOS.xyz);
				o.positionWS = TransformObjectToWorld(p);
				o.positionCS = TransformWorldToHClip(o.positionWS);
				o.normalWS = TransformObjectToWorldNormal(v.normalOS);
				return o;
			}

			half4 Frag(Varyings i) : SV_Target
			{
				float3 v = normalize(GetWorldSpaceViewDir(i.positionWS));
				float facing = abs(dot(normalize(i.normalWS), v));
				float flicker = PrintNoise(float2(_Time.y * 6.0, i.positionWS.y * 9.0));
				float heart = step(0.86 - 0.06 * flicker, facing);
				return half4(lerp(_PrintAmber.rgb, _PrintPaper.rgb, heart), 1.0);
			}
			ENDHLSL
		}

		Pass
		{
			Name "DepthOnly"
			Tags { "LightMode" = "DepthOnly" }
			ZWrite On ColorMask R
			HLSLPROGRAM
			#pragma vertex VertDepth
			#pragma fragment FragDepth
			float4 VertDepth(Attributes v) : SV_POSITION
			{
				return TransformObjectToHClip(Lick(v.positionOS.xyz));
			}
			half4 FragDepth() : SV_Target { return 0; }
			ENDHLSL
		}

		Pass
		{
			Name "DepthNormals"
			Tags { "LightMode" = "DepthNormals" }
			ZWrite On
			HLSLPROGRAM
			#pragma vertex VertN
			#pragma fragment FragN
			#pragma multi_compile_fragment _ _GBUFFER_NORMALS_OCT
			Varyings VertN(Attributes v)
			{
				Varyings o;
				o.positionWS = TransformObjectToWorld(Lick(v.positionOS.xyz));
				o.positionCS = TransformWorldToHClip(o.positionWS);
				o.normalWS = TransformObjectToWorldNormal(v.normalOS);
				return o;
			}
			half4 FragN(Varyings i) : SV_Target
			{
			#if defined(_GBUFFER_NORMALS_OCT)
				float2 oct = PackNormalOctQuadEncode(normalize(i.normalWS));
				return half4(PackFloat2To888(saturate(oct * 0.5 + 0.5)), 0.0);
			#else
				return half4(NormalizeNormalPerPixel(i.normalWS), 0.0);
			#endif
			}
			ENDHLSL
		}
	}
}
