# Workflow A — Content search and research (agent spec)

Goal: pick a topic that people already watch, make sure every claim is true and sourced, and hand a locked fact sheet to the script stage. Run the steps in order. Each step has an input, an action, an output and a gate. Do not move on until the gate passes.

Inputs you always have: `channel/CHANNEL_PROFILE.md` (niche, audience, formats, trusted sources, hard rules) and `channel/notes/lessons.md` (owner's past likes and rejections). Read both first. The owner's notes win over this file.

---

## A1. Define the search
- **Input:** the owner's request ("next Short on Turkey", "10 ideas", "something like this reference video").
- **Action:** write one line each: format (Short / long), series (e.g. "True Size #NN"), subject (if given), reference videos (if given), deadline / publish time (if given).
- **Output:** `videos/NN-slug/brief.md`.
- **Gate:** if the subject AND the series are both missing, generate ideas (A2). If the subject is given, skip to A3.

## A2. Find ideas with evidence (only when no subject is given)
Use what is connected, in this order:
1. **Outliers:** videos in the niche that beat their own channel's median views by 3x or more in the last 90 days (vidIQ `outliers`, Manifold `find-youtube-video-ideas`).
2. **Demand:** search volume and competition for the same question (vidIQ `keyword_research`, Semrush).
3. **Trends:** what is rising this week (vidIQ `trend-radar`, `find-tiktok-trends`).
4. **Own data:** the channel's best performers and audience geography (vidIQ / YouTube Analytics). A topic about a country that already sends views (e.g. 16% of views from Nepal) is a strong pick.
5. **Comments:** viewer requests in the last 3 videos' comments (`mine-youtube-comments`). "Most-liked answer becomes the next video" requests go first.

Score each idea 1–5 on: proof it gets watched, gap (what existing videos miss), fit with the series, ease of sourcing, safety (no hard-rule conflict). Keep the top 5.
- **Output:** a ranked table: idea, working title, evidence (links + numbers), angle, score.
- **Gate:** at least 3 ideas with real evidence (a link and a number each). Never invent view counts.

## A3. Study the format (when a reference video is given or the format is new)
- Watch or transcribe the reference (vidIQ `video_watch` / `video_transcript`, Manifold `youtube_get_transcript`). If the file is attached, extract frames every 1–2 s with ffmpeg and read the audio with speech-to-text.
- Write a teardown: total length, hook (first 3 s: text, motion, sound), beat list with times, caption style (position, font weight, highlight colour), map/visual style, sound design (music start, SFX per action), ending and loop, CTA placement.
- **Output:** `videos/NN-slug/reference_teardown.md`.
- **Gate:** the teardown lists every beat with a timestamp. Copy the structure, never the creator's words, logo, watermark or channel name.

## A4. Build the fact sheet
For every number or claim the script will use:
1. Look it up now, even if you "know" it. Use the profile's trusted sources first (for country areas: CIA World Factbook total area; US states: US Census; heights: CIA highest point).
2. Record: claim, value, unit, source name, URL, date checked.
3. Compute derived figures in code (ratios, sums, gaps), not in your head. Round only at the end; write the rounding rule ("1.126 → 1.13×").
4. Check every comparison is true in the direction claimed ("X is bigger than Y" must hold with the sourced numbers).
- **Output:** `videos/NN-slug/claims.md` (table) and a one-line summary of the hook fact.
- **Gate:** no claim without a source row. If two sources disagree, use the profile's preferred source and note the other in the description.

## A5. Design the comparisons (size / ranking formats)
- Choose 3 single comparisons that escalate (smallest ratio first, e.g. 1.07× → 1.27× → 2.16×), then one **twist** (a group of 3–5 neighbouring regions that together still fall short, with the gap in km²), then one **finale** (a small famous country tiled inside N times).
- Prefer contiguous groups so they read as one shape on the map. Search combinations in code to get a gap that sounds surprising (tight: "by just 52 km²", or big: "by over 12,000 km²").
- Order comparisons so camera moves between them are short; avoid paths that pass over regions the profile forbids.
- **Gate:** every ratio and gap recomputed from `claims.md`.

## A6. Safety and neutrality check
- Compare against the profile's hard rules (regions never shown, disputed areas never filled, topics to avoid).
- Disputed borders: use a neutral dataset (Natural Earth default view) and say in the description that the video takes no position.
- Politics or conflict: present each side's position with sources; no verdict.
- **Gate:** written yes/no for each hard rule in `brief.md`.

## A7. Hand-off to script
Pass: brief, teardown (if any), claims table, chosen comparisons, hook fact, CTA/next-video options. The script stage may only use facts from `claims.md`.

---

## Quick reference — tools for search
| Need | First choice | Fallback |
|---|---|---|
| Outliers / keywords / trends | vidIQ | Manifold, Semrush |
| A video's transcript | vidIQ `video_transcript` | Manifold `youtube_get_transcript`, speech-to-text on the file |
| Comments | `mine-youtube-comments` | vidIQ `video_comments` |
| Facts | official statistics (CIA, census, UN, World Bank) | peer-reviewed, reputable press |
| Borders / shapes | Natural Earth 10m (public domain) | — |
| Satellite imagery | NASA Blue Marble / GIBS (public domain) | — |
