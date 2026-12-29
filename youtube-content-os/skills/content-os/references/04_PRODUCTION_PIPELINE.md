# 4. Production pipeline (all free, runs in a Linux workspace)

```
script.json ──kokoro_tts.py──▶ vo/pXX.mp3 ──words.py──▶ words.json (word timings)
      edl.py (shot list per paragraph, cue words) ──hfgen/hf25d──▶ hf/pXX/index.html ──render──▶ build/pXX_v.mp4
      assemble.py ──▶ final.mp4 (voice + ducked music + SFX, −14 LUFS)      captions.py ──▶ captions.srt + chapter times
```

## Setup
- `pip install kokoro-onnx soundfile faster-whisper rasterio pystac-client global_land_mask scipy pillow numpy requests`
- Kokoro model files (`kokoro-v1.0.onnx`, `voices-v1.0.bin`) in `tts/kokoro/`.
- Node + `npx hyperframes` (HTML→video renderer); Chromium/Playwright.
- `music/` (royalty-free tracks) and `sfx/` (CC0 sounds: whoosh, pop, typing, stamp, impact).
- Env var `PROJ=<project folder>` points every tool at the current video's folder.

## Tools (a reference design; these scripts are not included in this plugin)
| Tool | Job |
|---|---|
| `kokoro_tts.py SCRIPT OUT [voice] [speed]` | Narration per paragraph (voice bm_fable, speed 0.87, tempo ×1.09 worked well) |
| `words.py OUT.json files…` | Word timestamps (faster-whisper small.en). Cues in the EDL must match these words (numerals!) |
| `hfgen.py` | Core shot engine: footage, stills, news cards, tags, kinetic text, stats, bars, maps, pins, routes, credits |
| `hf25d.py` | 2.5D tilted satellite-map camera (MapT) + overlays, quote cards, stamps, VHS flashback, timelines, choice banners. Auto-fits zoom and uses a "skirt" so no empty sky shows |
| `gcstyle.py` | Bright Shorts kit: flag-filled countries, glossy display text, ribbons, calendars, portrait/news stickers, map icons |
| `maps/bake2d.py` | Bake a basemap (Blue Marble or Sentinel-2) + hillshade. `VERT=1` for 9:16 |
| `maps/vivid.py` | Bright map look (blue seas, saturated land) |
| `maps/skirt.py` | Wide low-res surround so tilted maps never show sky |
| `maps/shot2.py` | Article screenshots with phrase positions (Playwright) |
| `maps/review.sh` | Contact sheets per section for visual QC |
| `assemble.py OUT p01 p02…` | Final mix & encode (`NOVIG=1` = no vignette, for Shorts) |
| `captions.py OUT.srt p01…` | SRT aligned to script + chapter start times |
| `shorts_finish.py s01…` | Mix + burned word-chunk captions for Shorts |
| `yt_upload.py`, `yt_shorts.py` | Upload/schedule examples (reads tokens from the private workspace) |
| `example_shorts_edl.py`, `example_thumbnails.py` | Worked examples to copy |

## Rendering tips
- Render ≈ 9–20 s of compute per second of video on 2 CPUs; run in background chunks (≤2 h per job).
- Never run two assemblies writing the same temp file (fixed: per-output temp).
- Build → snapshot contact sheet → fix → render. Don't render before checking frames.
