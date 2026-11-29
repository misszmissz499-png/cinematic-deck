---
name: cinematic-deck
description: Build a cinematic WebGL keynote deck (shader scenes, physical transitions, beats, speaker notes) on any topic, from this repository's engine.
---

# Cinematic deck

Use when asked for a "stunning", "cinematic" presentation on a topic. Output is one self-contained HTML file built on `index.html` in this repo.

## Steps

1. **Facts first.** Search for every number that will appear on screen and record the source per slide. Unverifiable numbers stay out, or are marked as estimates in the speaker notes. Never invent data points between real ones; use a dashed line or separate markers.
2. **Storyline: 6–9 slides, 2–4 beats each.**
   - Open on a deliberately boring template slide (`scene:'template'`, Arial, white, bullets); beat 2–3 breaks it with `post:{type:'crack'}` from the most surprising number.
   - Escalate: one idea per slide, one number per beat, each slide its own world.
   - End on the plain template (`Any questions?`), type one last question (`style:'type'`), tilt it (`post:{type:'tilt'}`).
   - Speaker notes per beat in the presenter's voice; source on the last beat.
3. **Write `window.DECK`** in the `DECK CONFIG` block only (reference: `docs/CONFIG.md`). Write at least one custom `{glsl}` scene per topic. Never repeat a transition back to back.
4. **Check:** `python3 tools/shoot.py`, read the screenshots of every beat and mid-transition, fix overlaps (`until`), legibility on bright scenes (`shadow`), console errors.
5. **Log** the change in `docs/NOTES.md` (what and why), commit, push.
