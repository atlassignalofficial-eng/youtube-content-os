# Workflow B — Script, voice, editing, QC, packaging, publishing, after-post (agent spec)

Input: the hand-off from Workflow A (brief, claims table, comparisons, hook fact). Output: a finished MP4, a cover frame, a package, and — only after the owner's go — a scheduled upload and a post check.

Hardware note: the agent usually has 2 CPUs and no GPU. Render at the output size, 30 fps, two halves in parallel. Heavy per-pixel work goes through OpenCV/numpy on uint8, vector shapes through cairo, text through Pillow. Check stills before any full render.

---

## B1. Script
1. Write the narration as short segments, one beat each (`A`, `B`, `C`…). Shorts: 12–14 segments, 55–70 words, target 24–28 s.
2. Shape: hook (claim + open loop) → 3 escalating comparisons as "X?" + punch ("More than twice.") → twist (group together? "still wins" + exact gap) → finale ("And Y? Almost eight times.") → loop line ("Which proves…" that flows back into the hook).
3. Rules: numbers as words for TTS ("fifty-two square kilometers"); one idea per segment; no "here's how", no "before we start", no upload-schedule promises; humour from timing (a pause before the punchline), not jokes.
4. Score 5 hook options with `yt-script` (`hookscore.py`), keep the best. Run `humanizer` on the final text.
- **Output:** `script.md` with segments, on-screen text per segment, and the words to highlight in captions.
- **Gate:** every number traces to `claims.md`.

## B2. Voice
1. Generate each segment separately with the profile's TTS (default Edge TTS `en-US-BrianNeural`, rate +6%). Add a pause before comparison questions (≈0.85 s) and between segments (≈0.30 s).
2. Join segments; save `vo.mp3`, word timings `vo.json` ([word, start, end]) and segment starts `segs.json` ({A: t, B: t, …}).
3. Run speech-to-text on `vo.mp3` and compare with the script word for word.
- **Gate:** transcript matches; total length within target. Every visual event below is keyed to a segment or word start, never to a guessed second.

## B3. Assets
- **Map base:** NASA Blue Marble tiles (GIBS) graded dark-natural (or vivid, per profile), navy sea, faint white borders (30%). A low-res world mosaic plus high-res regional tiles where the camera goes close.
- **Shapes:** Natural Earth 10m admin-0 (countries) and admin-1 (states). Pick rings by area, not by vertex count, for archipelagos (keep the largest ~60 islands).
- **Flags:** a flag image per subject; fill the shape with it at 0.72–0.78 alpha with a thin white outline. Optional cloth texture.
- **Fonts:** heavy sans (Poppins Black/ExtraBold, OFL). Check the glyphs exist (×, ², →, ≈) before using them; replace missing ones with words.
- **Brand:** watermark (≈35% opacity), subscribe card, end card (`shorts-end-card` skill).
- **Gate:** every asset has a licence note in `CREDITS.md`.

## B4. Scene design (size-comparison Short, 1080×1920)
- **Camera:** orthographic globe; keyframes (time, lon, lat, R) eased between; zoom out (low R) only for long flights; hold on each comparison. Subject should be ~400–600 px tall on screen.
- **True-size move:** move the subject on the sphere with a rotation that carries its centroid to the target **and twists about the target so local north stays up**. A plain great-circle rotation turns the shape sideways — always check orientation on a still.
- **Comparison overlay:** the comparison region drawn with a coloured outline (5 px) and 30% white fill, fading in 0.25 s after its name is spoken.
- **Text:** top title (y≈250) = region name in its colour; second line (y≈350) = result in yellow ("TURKEY 2.2× BIGGER") appearing on the punch word. Bottom caption (y≈1560) = the spoken phrase in caps with the key word in a yellow box. One caption at a time.
- **Finale tiling:** place N copies of the small country inside the subject with a greedy search (shapely: maximise area inside, penalise overlap), pop one in every 0.19 s with a counter "FITS n×", end on the exact ratio.
- **Hook:** title "X IS / WAY BIGGER / THAN YOU THINK" on frame 0; subject already on screen; motion from frame 1.
- **Subscribe card:** just after the hook (from segment B − 0.2 s to segment F), button flips to "SUBSCRIBED" after a tap.
- **Ending + loop:** "Which country next?" on the last line, then crossfade the last 0.5 s into frame 0 so the Short loops seamlessly.
- **Forbidden regions:** if the profile says a region must never appear, compute for every frame whether any of its vertices project into the frame and change keyframes until the count is 0 (e.g. tighter zoom on the home view, crossfade ending instead of a globe pull-out).
- **Sources line:** tiny text at the bottom (map, borders, areas sources, "shapes rotated, not stretched").

## B5. Stills and contact sheet (before the full render)
- Render 12–18 stills at key times (each comparison, each text change, finale, last frame, first frame) into one contact sheet. Look at every tile.
- Check: orientation, size, overlap, text inside safe areas (top 250 px and bottom 380 px are covered by YouTube UI on Shorts), no forbidden region, readable captions, nothing off-centre.
- **Gate:** fix and re-check until the sheet is clean. Only then render.

## B6. Render
- Split frames into two halves, render both in parallel (`video f0 f1 out.mp4`, libx264 crf 18, yuv420p, 30 fps), then concat with `-c copy`.
- Never render the whole video to check one fix; re-render stills.

## B7. Sound
- Music from frame 0 (never late), soft, ducked under the voice (about −10 dB, extra −40% while speaking). No noise beds or heavy grain under the voice.
- SFX keyed to events: whoosh on each move, click on each punch line, glock/vibes accents on comparison names, pop on each tiled copy, tap on the subscribe button.
- Master: two-pass loudnorm to −14 LUFS, −1 dBTP (`scripts/master_audio.sh`).
- **Gate:** integrated loudness −14 ±0.5, peak ≤ −0.9.

## B8. QC (all must pass)
1. Contact sheet of the final file at 1–2 fps; every scene looked at.
2. Speech-to-text of the final audio vs script.
3. Every on-screen number vs `claims.md`.
4. `ffprobe`: 1080×1920 (Shorts) / 1920×1080 (long), 30 fps, duration as planned.
5. `blackdetect`: 0 black segments; loudness as above.
6. Hard rules from the profile (forbidden regions: per-frame check = 0).
7. `preflight.py <mp4> [srt]` if available.

## B9. Package
- Cover frame (the clearest comparison, ~4–9 s in).
- `templates/package.md`: title ("X Is WAY Bigger Than You Think 🇽🇽 #shorts" style, series-consistent), description (hook lines, all figures with units, sources, AI-voice disclosure, 3–5 hashtags), 15–25 tags, pinned comment (question + "most-liked answer becomes the next video"), thumbnail prompt.
- Save the script and figures to the project/notes so the video can be rebuilt.

## B10. Publish — owner's go required
1. Show the file, cover and package. Wait for the owner's yes **and a time** (owner's time zone).
2. Upload (vidIQ: request upload → run the transfer command → poll until `ready` → create draft with title, description, tags, category, `privacyStatus: public`, `publishAt` in ISO with offset).
3. Show the draft; publish only after the owner approves that draft. If the requested time has passed by then, ask for a new time or "post now"; never pick one yourself.
4. Report the link, the scheduled time, the daily upload quota left, and the Studio steps the owner must do by hand (AI label, playlist, pinned comment, related video).

## B11. After post
- +24–48 h: `templates/post_check.md` (views, stayed-to-watch, average viewed, subscribers, comments themes, biggest drop-off with what was on screen).
- Weekly: `write-weekly-report`.
- Write lessons to `channel/notes/lessons.md` (dated, one line each) and update the playbook they change. Reply to the winning "next country" comment when that video goes out.

---

## Failure patterns already seen (avoid)
| Symptom | Cause | Fix |
|---|---|---|
| Shape turns sideways when moved | great-circle rotation only | add the north-preserving twist about the target |
| Forbidden region visible at start/end | wide home view or globe pull-out | tighter home zoom; crossfade loop |
| "Background feels noisy" | noise beds + grain | remove beds, grain ≤ 1.6 |
| "Music started late" | music cued to first comparison | start music at 0 s |
| Upload refused | publish time already past | ask the owner for a new time |
| Captions split mid-sentence | built from ASR | build from script segments |
| Glyph shows as box | font lacks ×, →, ≈ | check cmap; use words |
| Sandbox file missing after reset | workspace replaced | save code and scripts to the project after each video |
