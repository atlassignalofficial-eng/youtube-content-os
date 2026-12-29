---
name: cinematic-countryball-creator
description: Build, extend, animate and render premium cinematic 3D countryballs in Three.js for geography explainers, using the user-approved V2 balanced lighting, real geometry, flag textures, facial rigs and interactive controls. Use for countryball creation, new countries, reactions, map integration or countryball HTML scenes.
---

# Cinematic Countryball Creator

## Canonical baseline
The user approved V2 after finding the original lineup and individual characters too bright. Use `assets/template/index.html` and `scene.mjs` as the starting point. Preserve the satin ceramic appearance and independent lighting profiles. Do not revert to V1 unless explicitly asked. The references are visual direction, not textures to paste over the scene.

## Workflow
1. Determine countries, expressions, accessories, shot framing and output format. Default to a working interactive HTML plus editable source. Keep work free of paid services. Never upload or publish a video without approval.
2. Copy the approved template into a new project. Use pinned Three.js r170, real WebGL geometry and the existing camera, renderer, environment and postprocessing setup. Preserve the original template separately.
3. Add country identifiers to `codes`, implement the flag in `flagTexture(code)`, and extend `specifications` and country selection options. For new official flags, verify proportions, color, symbol placement and emblem accuracy from authoritative references before claiming accuracy. The existing emblems are stylized. Keep the face centered on the visible hemisphere and check texture seam/orientation using an orbit test.
4. Use `SphereGeometry(1,64,48)` and `MeshPhysicalMaterial`; map a 1024x1024 sRGB canvas texture. Maintain real independent geometry for eyes, irises, pupils, highlights, brows, mouth and tears. Use `surf`, `curveFace`, `facePatch`, `ell`, and `makeFace` to keep parts attached to the curved surface. Avoid baking expressions into the flag. Add optional 3D accessories using the accessory helpers; do not obscure national symbols unnecessarily.
5. Keep neutral, happy, angry, sad, surprised, and cool expressions. Rebuild the face using `setEmotion`; keep accessories distinct. Animate subtle bounce, tilt, squash/stretch and blink with `animate()`. For story scenes use explicit shot timing and independent per-character animation rather than moving a flat image. Existing UI changes expressions globally; implement a per-character API if requested.
6. Apply the lighting profiles below, using a softer solo profile automatically. Keep mobile legibility, clean white flag areas, deep black bands and controlled highlights. Adjust exposure first, then light intensity, then reflection and bloom. Preserve brightness controls and reset.
7. Compose with a dark world-map backdrop and glowing stage only when appropriate; support isolated character view. Frame 9:16 for Shorts, 16:9 for long videos when requested. Use camera movement, not excessive brightness, for cinematic impact. Avoid clutter.
8. Keep HTML inline JavaScript and `scene.mjs` synchronized. Run `python scripts/validate.py <project-directory>` from the skill root. Serve with `python -m http.server 8080` and test WebGL in a real browser. Check lineup, solo, all six emotions, camera, lighting presets, reset, brightness extremes, PNG export, mobile portrait and console errors. If browser test is unavailable, report that explicitly, not a visual pass.
9. Deliver a ZIP with HTML, editable source, map data, README, dependencies and verification notes. For video/GLB/transparency, implement and test those features separately; the baseline exports PNG frames, not video or GLB. Do not claim unsupported exports.

## Approved lighting settings
`lightingProfiles` arrays are [exposure, hemisphere, key, cool rim, warm rim, fill, environment, bloom].

| Preset | Lineup | Solo |
|---|---|---|
| Cinematic | .87,.85,2.05,1.35,1.50,.35,.70,.12 | .78,.72,1.65,1.05,1.10,.28,.60,.06 |
| Soft | .76,.74,1.65,.85,.85,.32,.58,.05 | .68,.65,1.35,.70,.65,.25,.50,.025 |
| Bright | 1.02,1.0,2.40,1.60,1.70,.45,.80,.16 | .93,.86,1.95,1.25,1.30,.35,.72,.09 |

Flag material: roughness .38, metalness .025, clearcoat .62, clearcoatRoughness .30, initial envMapIntensity .68. Stage emissive intensity 1.30. ACES filmic tone mapping, sRGB output, PCF soft shadows. Bloom radius .40, threshold 1.55. Brightness slider 45–125% multiplies preset exposure; default 100%. Keep shadows and highlights readable on a mobile screen.

## Assets
- `assets/template/`: original approved V2 code and launch README.
- `references/`: five AI-generated design references; `glossy_countryball_collection_lineup.jpg` is the selected cinematic concept, `neon_countryballs_world_showcase.jpg` is the subsequent scene direction.
- `scripts/validate.py`: source synchronization, JS syntax and map JSON checks (not visual rendering).

## Limitations and licenses
The approved V2 uses CDN-hosted Three.js modules and requires WebGL 2 and internet access. The decorative map uses Natural Earth public-domain outlines; it is not an authoritative boundary map. Three.js is MIT licensed. The user's approval is visual feedback; independent live WebGL validation in the authoring environment was unavailable. Maintain this distinction. See template README for provenance and launch instructions.
