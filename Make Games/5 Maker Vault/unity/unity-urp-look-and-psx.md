---
description: 'Building the moody low-res PSX-style 3D look in Unity 6 URP: low-resolution point-filtered render, vertex snapping and affine texture shader sketches, dither, fog, volumes, renderer features, baked vs realtime lighting, existing open-source PSX packs. Read before art-directing or porting a moody low-res look to Unity.'
tags: [unity, urp, shaders, art-direction]
updated: 2026-12-03
---
# Unity URP look and PSX style

Godot version of the same look: [[moody-3d-look-godot]]. Unity-side values below are **sketches I did not run**; test each in a scratch URP scene (tag **[sketch]**). Facts from docs/searches are tagged **[doc]**.

## Recommendations
- Same five levers as Godot, in order: one dominant light with hard falloff, low render resolution, short dark fog, limited palette (dither/posterize), grain. Add vertex wobble/affine only if wanted.
- **URP only** (see [[unity-6-project-setup]]). URP renders Lit and Unlit, Shader Graph, Volumes, and Renderer Features; that is the whole toolbox here.
- **Low-res by render texture, not by the URP Render Scale alone.** Render Scale upscales with bilinear filtering and looks blurry; the crisp look comes from a camera rendering into a small **point-filtered RenderTexture** shown full screen. [doc: forum thread via search summary; confirm on your version]
- Keep UI on a separate screen-space overlay canvas so text stays sharp, as in Godot. Only the 3D scene is low-res.
- Use existing tools before writing: see Packs below. Daniel Ilett's PSX Shaders Pro (paid, URP) and Kodrin's URP-PSX (free) both exist; decide whether handwriting earns its place.

## How-to / examples
**1. Low-res output (simplest robust route) [sketch]**
```csharp
// on a bootstrap object; Main Camera has targetTexture = lowRes, a second UI camera/canvas shows the RawImage
public class LowRes : MonoBehaviour {
    [SerializeField] Camera cam; [SerializeField] RawImage view; [SerializeField] int h = 240;
    RenderTexture rt;
    void Start() {
        int w = Mathf.RoundToInt(h * 16f / 9f);
        rt = new RenderTexture(w, h, 24) { filterMode = FilterMode.Point, antiAliasing = 1 };
        cam.targetTexture = rt; view.texture = rt;
    }
    void OnDestroy() { if (rt) rt.Release(); }
}
```
Pick a height (240, 270, 360) and keep 16:9; letterbox other aspects. Post effects (dither, grain) go on the low-res camera so they are chunky.
Alternative: a URP Renderer Feature that allocates a small point-filtered target and blits; PixelationFx (NullTale) is a ready one with a Render Graph/Unity 6 version, driven by a Volume. [doc: search summary]
Caveat: pixelating a perspective 3D scene shimmers when the camera moves; world-space-locked pixels are generally not possible with perspective cameras. [doc: Depth-Based Pixelator notes]

**2. Vertex snapping [sketch, HLSL; Shader Graph equivalent: Position node -> custom function]**
```hlsl
// after computing clip-space position
float2 res = float2(160, 120);                 // snap grid, lower = wobblier
float4 c = TransformObjectToHClip(positionOS);
c.xy = round(c.xy / c.w * res) / res * c.w;
```
Clip-space snap, then output `c`. In Shader Graph the vertex stage wants object-space position, so snap in a Custom Function using `TransformObjectToHClip` and back-transform, or snap in view space instead. [sketch]

**3. Affine texture mapping.** PS1 textures swim because UVs are interpolated without perspective correction. In HLSL: pass UV pre-multiplied by `w`, plus `w`, and divide in the fragment; or declare the interpolant `noperspective`. [map, general HLSL knowledge, [sketch]] A Unity forum thread (via search) says Shader Graph cannot alter the interpolation or vertex UV this way, so expect a hand-written URP HLSL shader or a package. [unverified: not tested]

**4. Ordered dither + posterize (fullscreen, on the low-res camera) [sketch]**
```hlsl
static const float bayer4[16] = {0,8,2,10, 12,4,14,6, 3,11,1,9, 15,7,13,5};
float3 DitherPosterize(float3 col, float2 pix, float levels) {
    float t = (bayer4[(int)pix.x % 4 + ((int)pix.y % 4) * 4] / 16.0 - 0.5) / levels;
    return floor((col + t) * levels + 0.5) / levels;
}
```
Use `levels` 4-8 per channel. Add noise grain as another full-screen pass or a tiling noise texture offset per frame.

**5. Post-processing:** URP uses **Volumes** (Global Volume + a Volume Profile) for Bloom, Vignette, Color Adjustments, Film Grain, etc.; add custom effects as **Full Screen Pass Renderer Feature** (choose an injection point and a fullscreen Shader Graph material). [doc: URP docs listed in search] The Full Screen Pass does not create the low-res target for you. [doc: search summary] Unity 6 URP uses Render Graph for custom passes (`RecordRenderGraph`); older `Execute`-style feature tutorials are out of date. [doc: search summary]

**6. Fog:** Window > Rendering > Lighting > Environment > Fog (exponential squared, short density), dark fog color matching the clear color. [map, verify menu path] Use black ambient/skybox (Environment: Source=Color, near black) so the key light carries the room.

**7. Lighting: baked vs realtime**
- Casino interiors are mostly static: bake Mixed/Baked lights and use **Adaptive Probe Volumes** (URP, baked indirect via probe grid; lights contribute only if Mixed or Baked; geometry marked as contributing to GI). [doc: 6.x probe-volume pages]
- Keep **one realtime shadowed key light** (spot) for hard moody shadows; shadows are the main GPU cost. See [[unity-performance]].
- Mixed lights in Subtractive mode with main-light shadows off can hide APV results: use Shadowmask and enable main-light shadows in the URP asset. [doc: Unity issue-tracker summary]
- 6.6 adds the Unity Compute Light Baker (GPU-compute/ray tracing lightmaps). [doc] Lightmap-bake times and GPU baker choice on a given GPU: untested.
- Prefer Unlit or Simple Lit shaders with vertex lighting for the PSX feel; Lit with a low-res texture also works.

**Packs to read or borrow (check licenses):**
| Pack | Notes |
|---|---|
| Kodrin/URP-PSX (GitHub) | Shader Graph based, vertex snap/jitter; affine not clearly present [doc: search] |
| dsoft20/psx_retroshader (GitHub) | Affine + snap, Built-In HLSL, a port target [doc: search] |
| BurningNorth/Flashback94 (GitHub) | shader pack, affine mapping on all object shaders [doc: search] |
| Daniel Ilett PSX Shaders Pro (itch.io) | paid, URP, v1.22 added affine options [doc: devlog title] |
| NullTale/PixelationFx (GitHub/itch) | URP pixelation render feature, Volume-driven [doc: search] |

## Gotchas
- URP Render Scale alone gives blurry pixels; point filtering only applies when you show a render texture. [doc]
- A point-filtered low-res target shown on a non-integer scale causes uneven pixels: choose a height that divides the window height cleanly or letterbox.
- Shader Graph and hand-written HLSL shaders must stay SRP Batcher compatible ([[unity-performance]]).
- Godot shaders do not port; rebuild the effects (fog, dither, snap, grain) from [[moody-3d-look-godot]] by behavior.
- Mixed lighting plus APV needs the URP asset's lighting features turned on; missing results are usually a setting, not a bug.
- Verify every sketch by screenshot. None of this was run here.

## Related
- [[moody-3d-look-godot]] — the target look and parameters in Godot
- [[blender-lowpoly-and-psx-modeling]] — mesh and texture constraints that make the shaders read right
- [[moody-game-art]] — palette, texture and lighting rules
- [[unity-performance]] — low-res as a perf lever, shadows and batching
- [[blender-export-to-engines]] — getting meshes into Unity cleanly
- [[gl-visual-by-engine]] — Cinemachine shake and post next to other engines
- [[godot-shaders-and-vfx]] — the same effects in Godot shaders

## Sources (checked 2026-12-03)
- https://docs.unity.com/en-us/engine/6000.3/manual/render-pipelines/choose-a-render-pipeline/pipeline
- https://unity.com/blog/engine-platform/new-ways-of-applying-global-illumination-in-unity-6 (APV, via search summary)
- https://docs.unity3d.com/Manual/urp/probevolumes-use.html (via search summary)
- https://discussions.unity.com/t/render-scale-point-filtering/765897 and https://discussions.unity.com/t/pixelize-effect-in-urp/925213 (via search summary)
- https://github.com/NullTale/PixelationFx ; https://hackmd.io/@greedjesse/Depth-Based-Pixelator-Doc (via search summary)
- https://github.com/Kodrin/URP-PSX ; https://github.com/dsoft20/psx_retroshader ; https://github.com/BurningNorth/Flashback94 ; https://danielilett.itch.io/psx-shaders-pro-for-unity-urp (listed in search; repos not opened)
- https://discussions.unity.com/t/unity-6-6-is-now-available/1735357 (Compute Light Baker)
