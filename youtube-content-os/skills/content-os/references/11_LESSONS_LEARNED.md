# 11. Lessons learned (from channel #1)

- **Dark, moody visuals underperform on Shorts.** The bright flag-map/sticker style was far more attractive. Test the look on 3 style frames before rendering.
- **Tilted maps showed an empty sky band** at the top → fixed with auto-zoom + a wide "skirt" image. Check every tilted shot.
- **Labels too big for close zooms** ran off screen → shrink label size/dot radius on close zooms.
- **A low click-through rate on the first video** → packaging is the biggest early lever; A/B from day one.
- **Shorts didn't convert to long-form** → set Related video on every Short immediately.
- **Scheduled Shorts silently stayed private** → always re-read `publishAt` after scheduling.
- **Two mixes shared one temp audio file** and corrupted each other → per-output temp files.
- **Captions upload failed** without the `youtube.force-ssl` OAuth scope → request it at setup.
- **Cue words must match the transcript** (numerals like "1 .4", misheard names) or shots mistime.
- **Background jobs stop at 2 h** → render in chunks.
- **A brand-new channel gets almost no reach on day 1**; growth comes from Shorts bridges, search, consistency and early outside sharing.
- **Gemini/other AI research contains errors** → verify every claim; keep a "not used" list.
