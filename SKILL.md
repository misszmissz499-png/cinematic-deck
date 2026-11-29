---
name: cinematic-deck
description: Build a cinematic WebGL keynote deck (shader scenes, physical transitions, beats, speaker notes) on any topic Gail gives, from her engine template artifact.
---

# Cinematic deck

Use when Gail asks for a "stunning", "cinematic" or "like The Last Boring Slide" presentation on a topic. Output is one self-contained HTML artifact, not a Slides-type deck (that type cannot run custom shaders). If she needs an editable deck or a .pptx, say so and use the Slides type instead.

## Source of truth

- Repository (the source of truth): https://github.com/misszmissz499-png/cinematic-deck (`index.html` is the engine plus the demo deck). Every change to the engine, the method or this skill is committed and pushed here, with an entry in `docs/NOTES.md`. Clone it and start from its `index.html`.
- Template artifact (a mirror of the repo's `index.html`; republish it whenever the engine changes): https://claude.ai/artifact/4XHqyLEaaTC5brFN65vPGY (slug 1c861c19-c438-4a11-8184-a6f197d17285).
- Scenes written for one deck (for example the lamp, tide or relay scenes of her APEX Studio deck) stay in that deck's file. Add a scene to the engine library only when Gail asks.

`index.html` has two script blocks:
- `DECK CONFIG` – the only part you rewrite per topic.
- `ENGINE` – leave as is unless you are adding a scene, post effect or transition to the library.

## Method reference

`docs/teardown/` is a full teardown of *The Last Boring Slide* (in Chinese): architecture, narrative arc (boring opening → rising scale → ∞ → back to the template), 15 number techniques, typing/backspace/selection-box timing, all 13 slides (structure, world, palette, camera, sound, grade), 10 transitions, colour/grade table, audio design, and a playbook with a per-slide design card and a feasibility map for this engine. Read `02-narrative.md`, `03-numbers.md` and `09-playbook.md` before writing a storyline; fill the design card in `09-playbook.md` for each slide.

## Steps

1. **Facts first.** Search for every number that will appear on screen. Record the source per slide. If a number cannot be verified, leave it out or label it as an estimate in the speaker notes. Never invent data points between two real ones; use a dashed line or two separate markers instead.
2. **Storyline (6–9 slides, 2–4 beats each).** The shape that works:
   - Open on a deliberately boring template slide (`scene:'template'`, Arial, white, bullets). Beat 2–3 breaks it (`post:{type:'crack'}`) from the most surprising number.
   - Escalate: one idea per slide, one number per beat, each slide its own world (price drop, scale, mechanism, future). Give each number a physical scale (see `docs/teardown/03-numbers.md`), go small → big inside a slide and drop back to human scale between slides.
   - Pick one motif that appears in every slide (the original uses the PowerPoint selection box and the 16:9 rectangle).
   - Second-to-last slide: put the whole talk back on one structure so the audience sees where "today" is.
   - End back on the plain template (`Any questions?`), type one last question with `style:'type'`, and tilt the slide (`post:{type:'tilt'}`).
   - Speaker notes per beat: what to say, in her voice, plus the source on the last beat.
3. **Write the config** (full reference: `docs/CONFIG.md`). Stage is 1920×1080, y down, text y = first baseline. Per slide:
   - `scene`: `template | field | ladder | blocks | landscape | curve`, or a custom `{glsl:'void main(){...}', scale:.6}` using the header uniforms (uT time, uBeat, uBT time since beat, uA = first four anim values, uC0/uC1/uC2 colours, `stage()` for stage coords, `kb(beat,start,dur)` easing, `fbm/vn` noise). Write at least one custom scene per topic so the deck doesn't look generic.
   - `enter`: transition `fade | tear | ink | flaps | zoom`. Never repeat one back to back.
   - `anim:{name:[valuePerBeat...]}`, `animRate`, `animFrom` – smoothed values driving the scene (ladder needs `lv` = log10 value; curve needs `draw`, `dim`; blocks: `fill`, `cam`; landscape: `sun` 0 noon, 1 sunset, 2 night).
   - `params` for `ladder` (x, y0, y1, lo, hi) and `curve` (plot box, data, dashFrom).
   - `items`: text `{t, x, y, size, font:'display|text|serif|mono|arial', color, align, at, until, delay, style:'rise|fade|blur|type|none', glow, shadow, id}` or `{rect:[x,y,w,h] or s=>[...], color, radius}`, or `{img:'key', box, radius, shadow}` with images in `DECK.images` as data URIs. Chinese text works: CJK fallbacks and per-character reveal are built in. `t/x/y` can be functions of state `s` (`s.a`, `s.beat`, `s.box[id]`), for live counters and labels that follow the scene.
   - `beats:[{notes, sfx}]`, `sfx`: `tick | shimmer | sub | drop | crack | whoosh`.
   - `bg`, `accent`, `warm`, `grade` (0 for flat template slides), `hud` colour.
4. **Check it.** Save to a file and run `python3 tools/shoot.py` (headless Chrome via playwright, flags `--use-gl=angle --use-angle=swiftshader --enable-unsafe-swiftshader`). It presses ArrowRight through every beat and screenshots each beat and the middle of each transition; look at a contact sheet. Fix overlaps (text on chart lines, labels under big numbers – use `until`), readability on bright scenes (`shadow`), console errors. Google Fonts fail in the sandbox, so fallback fonts in screenshots are expected.
5. **Publish** as a new artifact (publish_files, icon `slides`). Don't overwrite the template.
6. **Sync.** If the engine, the method or this skill changed, commit and push to the repository, add a dated entry to `docs/NOTES.md` (what changed and why), and republish the template artifact from the new `index.html`.

## Reply

In Chinese if she wrote in Chinese. One line on what the deck is, the controls (→/click next, ← back, N notes, O overview, F fullscreen, B black screen, M sound), sources, and what she'd need to change if she presents in another language. Deck text in English unless she asks otherwise.
