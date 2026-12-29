![YouTube Content OS: Claude takes your video from idea to finished file. Ideas, facts, script, voice, edit, check, package, your yes, publish, review.](assets/banner.png)

# YouTube Content OS

**A free Claude Code plugin that turns one idea into a finished YouTube Short or long video.** It finds ideas with proof behind them, checks the facts, scores your hooks, writes the script, edits in code and gets the upload ready. Nothing is published until you say yes and pick a time.

![Demo: a weak hook scores 33 out of 100, a rewritten hook scores 84, then the plugin makes an animated end card.](assets/demo.gif)

*Both scores and the end card are real output from the scripts in this plugin.*

## Install

Paste this into your terminal:

```bash
claude plugin marketplace add atlassignalofficial-eng/youtube-content-os && claude plugin install youtube-content-os@youtube-content-os-marketplace
```

Already inside Claude Code? Run these two:

```
/plugin marketplace add atlassignalofficial-eng/youtube-content-os
/plugin install youtube-content-os@youtube-content-os-marketplace
```

Then set up your channel once and make your first Short:

```
/youtube-content-os:new-channel My Channel
/youtube-content-os:next-short why one Dutch town has 22 pieces of Belgium
```

## How it works

![Find: ideas, format, facts. Make: script, voice, edit, check, package. You say yes: publish, review.](assets/how-it-works.png)

Your channel's name, colours, voice and rules live in one profile file, so the same plugin works for any niche. Every video gets its own folder with the brief, sources, script, voice, final video, cover and upload text.

## Commands

Each one starts with `/youtube-content-os:`

| Command | What you get | Example |
|---|---|---|
| `new-channel` | A channel profile, after a few questions | `new-channel Atlas Signal` |
| `ideas` | Five ranked ideas with links and numbers | `ideas strange borders` |
| `research` | A fact sheet with a source for every claim | `research how Baarle got its border` |
| `next-short` | A Short from idea to finished file, not uploaded | `next-short true size of Greenland` |
| `next-video` | A long video with chapters and sources | `next-video why borders are straight` |
| `package` | Title, description, tags, pinned comment, thumbnail prompt | `package videos/03-baarle` |
| `end-card` | A 1.5 second animated end card in your colours | `end-card SEE THE FULL VIDEO` |
| `publish` | An upload, only after your yes and a time | `publish videos/03-baarle Friday 6 PM` |
| `post-check` | How the video did, and what to change next time | `post-check videos/03-baarle` |

## What you need

- **Claude Code**, or a Claude app that accepts custom plugins.
- **For editing:** ffmpeg and Python. They're free, and you don't need a graphics card.
- **vidIQ connector, optional:** adds keyword and trend data, and it's what uploads and schedules. Without it, you upload the finished file yourself.
- **Manifold connector, for nine of the skills:** the ones that read YouTube, TikTok and comment data need it, and its lookups use paid credits.

Two things go online while you work: the default voice sends your script to Microsoft's Edge text to speech, and `lemo-opuscar` downloads its style library from GitHub the first time you use it.

Script writing, hook scoring, end cards and file checks work with neither connector.

## The 15 skills

| Stage | Skills |
|---|---|
| Runs the whole thing | `content-os` |
| Ideas and research | `find-youtube-video-ideas`, `analyze-viral-youtube-video`, `audit-youtube-channel`, `tear-down-competitor`, `find-tiktok-trends`, `create-content-calendar` |
| Script | `yt-script`, `humanizer` |
| Video | `lemo-opuscar`, `cinematic-countryball-creator`, `shorts-end-card` |
| After posting | `mine-youtube-comments`, `write-weekly-report`, `repurpose-content` |

## FAQ

**How do I run a faceless YouTube channel with Claude?**
Install the plugin, run `new-channel` once, then `next-short` with a topic. The visuals are made in code and the voice is text to speech, so you never need to be on camera.

**Can Claude Code make and edit YouTube Shorts?**
Yes. It writes the code that draws each scene, renders the video, adds captions and sound, and checks the file. Rendering takes a while on a normal computer.

**Does it upload to YouTube by itself?**
No. It shows you the video and the upload text, then waits for your yes and a time.

**Can I use it on a channel that earns money?**
Yes, apart from one skill. Everything else here is MIT, but `lemo-opuscar` is for non-commercial use only, so leave it out on a channel that earns money unless its makers agree. YouTube decides who gets paid under its own rules.

**Is it free?**
The plugin is. Your Claude plan, and the connectors if you use them, have their own prices.

**Will it make my video go viral?**
Nobody can promise that. The hook score helps you spot a weak opening. It can't predict views.

## Credits and licences

- Atlas Signal's own parts are under the [MIT licence](LICENSE).
- The hook scorer comes from [Jake Schincariol's youtube-agent-skill](https://github.com/Jakeschincariol/youtube-agent-skill), and the text editor is [humanizer by Siqi Chen](https://github.com/blader/humanizer). Both are MIT.
- Nine research and reporting skills are by Manifold, and the upload file check is by Channelroom Studio. Both are MIT.
- **`lemo-opuscar`** is by [Lemomo](https://github.com/lemomo-ai/lemo-opuscar) under CC BY-NC 4.0. You may share it with credit, and only for non-commercial purposes.
- The full list is in [THIRD_PARTY_NOTICES.md](youtube-content-os/THIRD_PARTY_NOTICES.md).

Made by [Atlas Signal](https://www.youtube.com/@AtlasSignalWorld), a YouTube channel that answers map questions in 3D. If the plugin saves you time, a star helps other creators find it. Found a problem? [Open an issue](https://github.com/atlassignalofficial-eng/youtube-content-os/issues).
