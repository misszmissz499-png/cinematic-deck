# Config reference

Stage is 1920 × 1080, y grows downward. It is contained in any window; scenes bleed to every edge. Text `y` is the first baseline.

```js
window.DECK = {
  title: 'Deck title',
  theme: { bg, accent, warm, ink, dim },   // hex colours
  images: { key: 'data:image/jpeg;base64,…' },  // optional, embedded so the file stays offline-safe
  fonts: ['900 64px "Noto Sans SC"', …],      // optional, faces to preload (loaded with the deck's own text, so CJK subsets come down)
  slides: [ /* slide objects */ ]
};
```

## Slide

| Field | Meaning |
|---|---|
| `id`, `title` | id and overview label |
| `scene` | `template · field · ladder · blocks · landscape · curve`, or `{glsl:'void main(){...}', scale:.6}` |
| `enter` | transition into this slide: `fade · tear · ink · flaps · zoom` |
| `bg · accent · warm` | per-slide palette (uniforms `uC0 · uC1 · uC2`) |
| `grade` | 0–1 vignette, grain, chromatic aberration. 0 for flat template slides |
| `hud` | page counter colour |
| `anim` | `{name:[valuePerBeat, ...]}` smoothed values; first four go to `uA.xyzw` |
| `animFrom` | `{name:startValue}` initial value on entering |
| `animRate` | smoothing speed, default 2 |
| `params` | scene parameters (see below) |
| `post` | `{type:'crack', amt:'animName', origin:[x,y] or s=>[x,y]}` or `{type:'tilt', amt:'animName'}` |
| `beats` | `[{notes, sfx}]`; `sfx`: `tick · shimmer · sub · drop · crack · whoosh` |
| `items` | text and rectangles (below) |
| `bind` | optional `(gl, uniforms, slide) => {}` to set extra uniforms for a custom scene |

## Items

Text: `{t, x, y, size, font, weight, color, align, at, until, delay, dur, stagger, style, glow, shadow, leading, id, rate}`

- `font`: `display · text · serif · mono · arial`
- `style`: `rise` (word by word), `fade`, `blur`, `type` (typewriter, `rate` chars/s), `none`
- `at` beat it appears, `until` beat it leaves
- `t`, `x`, `y` may be functions of state `s`: `s.t`, `s.beat`, `s.bt`, `s.a` (anim values), `s.v` (anim velocities), `s.box[id]` (measured bounds of items with `id`)

Rectangle: `{rect:[x,y,w,h], color, radius, alpha, at, until, style}` — `rect` may be a function of `s`, for bars that grow or shrink with an anim value.

Image: `{img:'key', box:[x,y,w,h], radius, shadow, at, until, delay, dur, style:'rise|fade|none'}` — `key` from `DECK.images`; `box` may be a function of `s`.

Chinese / Japanese text animates per character (numbers and Latin runs stay whole) with a shorter default stagger. Font stacks fall back to Noto Sans SC / PingFang / Microsoft YaHei, so a venue without internet still renders CJK.

## Scene parameters

- `ladder`: `params:{x, y0, y1, lo, hi}` vertical log axis; `anim:{lv:[log10(value) per beat]}`
- `curve`: `params:{plot:{x,y,w,h,x0,x1,y1}, data:[[x,y],...], dashFrom}`; `anim:{draw, dim}`
- `blocks`: `anim:{fill (0–1 share of field built), cam (0 ground, 1 aerial)}`
- `landscape`: `anim:{sun}` 0 noon, 1 sunset, 2 night

## Custom scene uniforms

`uRes, uT, uBeat, uBT, uEnter, uA, uK, uL, uBox, uMouse, uC0, uC1, uC2` and helpers `h12, h22, vn, fbm, kb(beat, start, dur), stage(gl_FragCoord.xy), spx()`. Write to `o`.
