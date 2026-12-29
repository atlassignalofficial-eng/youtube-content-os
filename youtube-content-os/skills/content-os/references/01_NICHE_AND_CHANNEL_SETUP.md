# 1. Niche & channel setup

## Choosing the niche (do this research first)
1. List 5–8 candidate niches that suit faceless, map/graphic/footage-based video.
2. For each, on YouTube (Data API search or vidIQ outliers): find videos from the last 30–90 days, sorted by views, and note **views ÷ channel subscribers**. Ratios above 1× on small channels = room for new entrants.
3. Check demand (keyword volume, rising searches) and competition (how many polished channels already own it).
4. Check monetisation risk: YouTube won't monetise templated mass-produced content, shock-only content, or AI personas posing as human experts on health/finance/law/politics. Pick a niche where original research and explanation add real value.
5. Check footage/imagery availability under free commercial licences.
6. Pick ONE clear premise: "X explained through Y" (e.g. "history explained on maps", "science explained with 3D").

## Branding
- Name: short, searchable, not tied to one topic forever.
- Palette: 1 dark base, 1 accent, 1 danger colour. Fonts: one display, one mono/label.
- Logo + banner (2560×1440, safe area 1546×423 centre) + a 30–60 s channel trailer.
- Handle, description with keywords, links, country, default upload settings (category, language, "altered/synthetic content" if AI voice).

## Channel setup
- Create it as a **brand channel** under your Google account (lets you switch channels in the app).
- Verify the phone number (custom thumbnails, longer videos, live).
- Connect it for API uploads: Google Cloud project → enable YouTube Data API v3 + YouTube Analytics API → OAuth client (Desktop) → sign in once.
  Scopes to request: `youtube`, `youtube.upload`, **`youtube.force-ssl`** (needed for captions/comments), `yt-analytics.readonly`.
- Playlists per series from day one.
