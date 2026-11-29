# Cinematic Deck

A single-file WebGL2 presentation engine: GPU shader scenes, physical transitions (tear, ink, split-flap, zoom), beat-by-beat reveals, speaker notes, synthesized sound. No build step, no dependencies. Open `index.html` in a browser.

一个单文件的电影感演示引擎：每页是实时 GPU 场景，转场是撕纸、墨水、翻牌、推镜，按节拍推进，带演讲备注和合成音效。无需构建，浏览器直接打开 `index.html`。

**Live demo:** https://claude.ai/artifact/4XHqyLEaaTC5brFN65vPGY

GitHub Pages (once enabled in Settings → Pages): https://misszmissz499-png.github.io/cinematic-deck/

## Controls

| Key | Action |
|---|---|
| → · space · click | next beat |
| ← | back |
| N | speaker notes and timer |
| O | overview of all slides |
| F | fullscreen |
| B or . | black screen |
| M | sound on / off |
| 1–9 | jump to slide |
| H | help |

## Make a new deck

Everything topic-specific lives in the `DECK CONFIG` script block at the top of `index.html`. The `ENGINE` block stays the same.

1. Verify every number you will put on screen and note its source.
2. Write 6–9 slides with 2–4 beats each. Structure that works: boring template opening → it cracks → one idea per slide, one number per beat → back to the plain template for the final question.
3. Fill `window.DECK.slides`. See `docs/CONFIG.md`.
4. Run `python3 tools/shoot.py` to screenshot every beat and transition, fix overlaps, then publish.

## Library

- **Scenes:** `template`, `field`, `ladder` (log-scale drop), `blocks` (ray-marched container fleet), `landscape` (terrain, noon to night, glowing grid), `curve` (glowing line chart), or any custom fragment shader via `scene:{glsl, scale}`.
- **Transitions:** `fade`, `tear`, `ink`, `flaps`, `zoom`.
- **Post effects:** `crack`, `tilt`.

## Files

- `index.html` – engine and the demo deck (European battery storage, data verified Nov 2026).
- `docs/CONFIG.md` – config reference.
- `docs/NOTES.md` – design log: method, decisions, what changed and why.
- `docs/teardown/` – full teardown of *The Last Boring Slide* (Chinese): narrative, numbers, typing, every slide, transitions, colour, audio, reuse playbook.
- `SKILL.md` – instructions an AI assistant follows to produce a new deck from a topic.
- `tools/shoot.py` – headless Chrome walkthrough for visual checks.

## Demo deck sources

- SolarPower Europe, *European Battery Market Outlook 2026–2030* (June 2026).
- BloombergNEF, *Lithium-Ion Battery Price Survey* (Dec 2025).

## License

MIT
