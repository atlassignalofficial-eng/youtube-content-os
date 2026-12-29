---
name: shorts-end-card
description: Makes a branded 1.5-second animated end card for any YouTube channel (channel name, headline, button, colours, optional logo) and adds it to the end of a Short with a crossfade and loudness master. Use when the user wants an end card, an outro, or a "watch the full video" call to action on Shorts.
---

# Shorts end card

1. Read the channel's name, colours and fonts from `channel/CHANNEL_PROFILE.md` (ask if missing).
2. Make the card (needs Pillow, numpy, ffmpeg):
   `python3 scripts/make_end_card.py --name "CHANNEL" --line1 "SEE THE" --line2 "FULL VIDEO" --sub "Watch the whole story" --button "TAP BELOW" --bg "#111A30" --accent "#DDB55C" [--icon logo.png] --out end_card`
   It writes `end_card.png` (still) and `end_card.mp4` (1.5 s: two signal pings, button pop and nudge, sound).
3. Look at a frame at 0.6 s. Button and text must sit above 70% of the height (YouTube covers the bottom of Shorts).
4. Add it: `sh scripts/add_end_card.sh short.mp4 short_with_card.mp4 end_card.mp4` (0.25 s crossfade, −14 LUFS).
5. Tell the owner: "TAP BELOW" only works if a related video is set on the Short in Studio, and the card breaks a seamless loop — use it on Shorts that have a long video to point to.
