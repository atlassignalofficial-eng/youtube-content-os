# 3. Script writing

## Long video (8–12 min)
1. **Cold open (0:00–0:35)** — one concrete, human, current story. Shocking number. End on the tension.
2. **Hook (0:35–1:10)** — name the subject, the big stat, what happened *this week*, the question the video answers, a blunt teaser. Title sting.
3. **5–7 chapters**, each with a card (CHAPTER N + 2–4 words). Pattern: what/where → why it matters → history ("it happened before") → current crisis → the obvious fix and why it fails → what it means for you.
4. **Close** — one-line takeaway, a two-way question for comments ("A or B?"), tease the next video, subscribe, 9 s end screen.

## Rules
- Short spoken sentences, one idea each. Fragments OK.
- Open loops: "Here's the part most people get wrong", "But here's the thing".
- Attribute every number in narration or on screen.
- Never present the AI voice as a named human expert. Disclose AI narration.
- TTS-friendly: numbers as words, acronyms spaced if needed; use a separate `tts` field for pronunciation fixes.
- `script.json`: list of paragraphs `{"id": "p01", "text": "...", "tts": "optional override"}` — one paragraph ≈ one audio file ≈ one rendered section.

## Shorts (45–90 s, own script — not a cut-down)
- Line 1 = the payoff number or claim. No intro.
- 3–6 beats, each with a visual change.
- Last line = a two-way question.
