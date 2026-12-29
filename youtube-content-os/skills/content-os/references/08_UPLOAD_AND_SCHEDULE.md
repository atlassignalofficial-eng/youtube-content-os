# 8. Upload & schedule

## Via API
- Resumable upload with `privacyStatus: private` + `publishAt` (UTC) to schedule; `containsSyntheticMedia: true` for AI voice; `selfDeclaredMadeForKids: false`; category; default language; `localizations`.
- Then: `thumbnails.set` (1280×720 JPG), `captions.insert` (SRT), create/add to playlist.
- **Always re-read the video after scheduling** and confirm `status.publishAt` is set — we had Shorts silently stay private.
- Quota: 10,000 units/day; an upload ≈ 1,600.

## Timing
- Publish at the main audience's evening peak (e.g. 7–8 PM local).
- Ride news windows: publish within 24–72 h of the news peg. Teaser Short a few hours before the long video; second Short the next day.

## Studio-only steps (no API)
- Related video on Shorts · Test & Compare thumbnails/titles · auto-dubbing toggle/review · end screen elements.

## After publishing
- Reply to every comment in the first hour; pin a comment with the link on the related Short.
- Check at +1 h, +48 h (Studio → Reach: impressions, CTR; Engagement: retention). Analytics API data lags 2–3 days.
