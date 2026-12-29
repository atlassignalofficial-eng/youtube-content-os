# Cinematic Countryballs · Three.js r170

A real 3D reconstruction of the supplied concept: five countries, two expressions each, glossy flag materials, independent facial meshes, accessories, neon-edged display tiers, golden world-map backdrop and animated camera. No reference-image billboard is used.

## Launch

1. Open `index.html` in a recent Chrome, Edge or Firefox browser with WebGL 2 support and internet access (the pinned Three.js modules load from jsDelivr).
2. If the browser restricts local module loading, open a terminal in this folder, run `python -m http.server 8080` (or `python3 -m http.server 8080`), then visit `http://localhost:8080`.
3. Drag to orbit, scroll/pinch to zoom. Select a country for an individual character view, choose an emotion, toggle animation or cinematic camera, and use Save PNG for a clean canvas capture.

No paid services or API keys. A local HTTP server is recommended for development.

## Source

`index.html` is the self-contained scene document (apart from its pinned Three.js module imports). `scene.mjs` is an editable copy of the JavaScript source. Changes to the latter do not automatically propagate to the HTML; to use it as the live source, replace the inline `<script type="module">...</script>` in `index.html` with `<script type="module" src="./scene.mjs"></script>` and serve the folder over HTTP.

Key functions:
- `flagTexture(code)`: procedural CanvasTexture for each flag.
- `makeFace(parent, emotion, code)`: rebuildable geometric facial rig.
- `topHat`, `roseHat`, `monocle`, `pharaoh`, `ankh`, `bowtie`, `cape`: accessory construction.
- `specifications`: countries, expressions and accessories for the lineup.
- `animate()`: idle bounce, tilt, squash/stretch, blinks and camera movement.
- `setEmotion(value)` and `selectCountry(value)`: interaction controls.

## Visual and verification notes

This is a procedural interpretation of the generated reference, not an exact mesh conversion or a photorealistic offline render. Coats of arms and cultural accessories are simplified, and the environment provides studio reflections rather than true planar mirror reflections. The globe-map geometry is derived from public-domain Natural Earth low-resolution country outlines; it is a decorative backdrop, not an authoritative political boundary map. JavaScript syntax was checked with Node.js. Live WebGL rendering could not be verified in the authoring environment because the CDN could not be reached. A device with WebGL 2 and access to jsDelivr is required for the provided HTML.

Three.js is MIT licensed; https://github.com/mrdoob/three.js/tree/r170 . Natural Earth data: https://www.naturalearthdata.com/about/terms-of-use/ .

## V2 balanced lighting
Default exposure .87 in lineup and .78 in solo mode (old 1.15). Reduced all direct lights, softened flag clearcoat and lowered bloom. Added Cinematic, Soft studio and Brighter studio presets, each with dedicated lineup and solo profiles. Brightness slider scales exposure from 45–125% of the preset; reset restores Cinematic at 100%. Source and inline HTML are synchronized. Visual tuning is provisional until browser rendering is checked.
