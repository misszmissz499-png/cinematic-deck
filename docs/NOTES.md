# Design log

Newest first. Every change to the engine, the method or the demo gets an entry: what changed and why.

## 2026-11-29 · teardown of The Last Boring Slide

Read the reference artifact end to end and wrote `docs/teardown/` (Chinese): how it is built, the narrative arc, number techniques, typing and selection-box timing, every slide, every transition, colour/grade, audio, and a reuse playbook.

Main findings:
- The cinema comes from four things together: a narrative arc (boring → broken → one order of magnitude per slide → ∞ → back to the template), one motif in every world (selection box, 16:9 rectangle, caret, page number), numbers given physical scale, and production discipline (per-slide palette/grade, physical transitions, sound per concept, timed speaker notes).
- "Rise to space and come back" is a pattern, not one slide: small → big inside each slide, a drop to human scale between slides, and one big return (every slide laid on one curve, ride down to "today", page number back to 1).
- Page numbers are themselves an exponential: 1, 2, 3 → Fibonacci with growing skips → scientific notation → ∞ → 1.
- Our engine covers about half of the techniques; the playbook lists five small extensions (beat page strings, selection box item, type/erase/caret sequence, portal transition, fuller grade params) that would cover most of the signature feel. Photoreal 3D worlds are out of scope for the single-file engine.

Facts and figures quoted in the teardown are the original deck's claims and are not verified. Speaker notes are paraphrased; the raw reading notes stay local and are not committed.

## 2026-11-29 · source of truth

The repository is now the single source of truth; the template artifact is republished from `index.html` whenever the engine changes (it had fallen behind at v0.1). Scenes written for one deck stay in that deck — Gail decided the APEX lamp, tide and relay scenes are not added to the library for now.

## 2026-11-29 · v0.2 · images, live bars, CJK, blackout

Came out of building a Chinese 12-slide competition deck on the engine.

- **Image items** (`img` + `DECK.images`): posters and logos as embedded data URIs, rounded, drop shadow, rise-in. Preloaded with fonts so the first frame isn't missing pictures.
- **Rect as a function** + `radius`/`alpha`: a before/after bar can shrink live with an anim value (25 → 5 minutes) instead of swapping two static shapes.
- **CJK**: per-character reveal, CJK fallbacks in every stack, `fonts.load` is called with the deck's own text so Google Fonts serves the needed CJK subsets. `serif` with a weight gives an upright serif (Chinese has no italic).
- **B / . → black screen** (fades through the grade pass), standard presenter-clicker behaviour for Q&A.
- Lessons: one custom shader per idea still matters most — a desk lamp + window skyline that reappears in the finale with every light on carries more emotion than any transition. Put headlines away from bright scene features (sun, glow); check contact sheets at every beat.

## 2026-11-29 · skill synced

`SKILL.md` now holds the full cinematic-deck skill as saved in Claude, plus a sync step: every change to the engine, method or skill is committed here with a NOTES entry.

## 2026-11-29 · v0.1 · first release

**Starting point.** Reverse-engineered *The Last Boring Slide* (a public artifact): one ~7,000-line HTML file, three.js and six fonts inlined, 13 hand-written GLSL scenes, 10 custom transitions, synthesized audio, beat timelines with speaker notes.

**What is reusable and what is not.** The original's 3D worlds are bespoke per topic and cannot be generated generically. What generalizes:
1. The engine: slides × beats, text composited into the frame so transitions carry it, presenter tools.
2. A scene and transition library that covers common business stories (price drop, scale, mechanism, forecast).
3. The storyline: boring template opening → it breaks → one idea per slide, one number per beat → back to the plain template for one last question.

Each new topic should still get one or two custom shader scenes, otherwise every deck looks alike.

**Decisions.**
- Raw WebGL2, no three.js: full-screen fragment shaders cover everything here and keep the file small (~60 KB vs several MB).
- Text drawn to a 2D canvas, uploaded only while animating, composited per slide before the transition, so a tear rips the words too.
- Config holds functions (`t: s => ...`) so labels can follow scene values (live counters, markers).
- Adaptive quality: render scale drops when frames exceed 28 ms, so older laptops still run, with softer scenes.
- Sound is synthesized with WebAudio; nothing to download. Starts on first key or click (browser rule).

**Verified in headless Chrome (software GL).** All 6 slides, 18 beats, 5 transitions render with no console errors. Fixed in testing: sun glare leaking into terrain fog, town lights rendering as squares, containers too brown, chart labels under the closing number.

**Known limits.**
- Not tested on a real GPU, projector or phone yet.
- Google Fonts needed for the intended type; offline it falls back to system fonts.
- No export to PPTX or PDF; it is a web page.
