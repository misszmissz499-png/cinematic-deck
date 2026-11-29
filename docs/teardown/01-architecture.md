# 01 · 用了什么：技术架构

## 文件结构

一个 HTML 文件，离线可放映：

| 部分 | 内容 |
|---|---|
| `<head>` + CSS | 一个全屏 `canvas#stage`，一个 `#ui` 层（讲者备注面板、缩略图总览、帮助、提示、加载条） |
| 字体 | 全部 base64 内嵌（woff2），用 `FontFace` 加载：Unbounded 300/800、Geist 400/500/650、Geist Mono、Newsreader 正体/斜体、Anton、JetBrains Mono 700、一款像素字体。没网也能放 |
| three.js | 打包进文件（r187，MIT）。只当作底层 WebGL 封装用，绝大部分画面是手写 shader |
| 应用代码 | esbuild 压缩过；数学/缓动/噪声库 → 渲染器 → 文字引擎 → UI 组件 → 13 个场景 → 10 个转场 → 合成音频 → 启动 |
| 素材 | 没有图片和音频文件（除了一组场景缩略图兜底）。地形、云、海、月球、太阳、字体距离场、音乐全部在加载时程序生成 |

## 渲染器（自写的一层薄封装）

- 浮点渲染目标（half-float），全屏三角形 `pass()`，`target({scale, samples, depth})`。
- **离屏场景"停车"**：距离当前页超过 1 页的场景，把渲染目标缩到 2×2，省显存。
- **预热**：开场显示一个 Windows 2000 风格的 "Opening presentation" 进度条，期间把每个场景的每个 beat、每个转场的 20%/50%/80% 都渲染一遍，编译 shader、填缓存。正式放映时不卡。
- **自适应分辨率**：帧时间均值 >21 ms 时按 `[1, .84, .7, .58]` 降档，顺畅 5 秒后升回。像素上限 2560×1600，DPR 上限 2。
- **重型场景单独降采样**：云、拱门峡谷用 40% 分辨率光线步进 + TAA（Halton 抖动 + 邻域裁剪）累积。

### 后期（每页都过一遍）

`post(rt, out, {exposure, bloom, threshold, radius, tone, contrast, saturation, vignette, grain, ca, halation, lift, gain, fade})`

- Bloom：6 级 dual-filter 下采样（13 tap，第一级软阈值，抑制萤火虫像素）+ 3×3 tent 上采样。
- Tone mapping：默认 AgX（真 AgX 多项式），可选 ACES，平面模板页用 `none`。
- 色差（径向 R/B 分离）、Halation（偏红的 bloom，模拟胶片）、lift/gain（暗部偏蓝绿、高光偏暖）、暗角、**只加在中间调**的颗粒。
- 最终输出加 ±1/255 三角抖动，防止渐变出现色带；黑屏键做阻尼淡出。

## 舞台坐标

固定 1920×1080 设计坐标，正交相机。窗口不是 16:9 时，**舞台内容不缩放，场景向四边延伸**（x0/x1/y0/y1 扩出去），文字仍在安全区里。

## 文字引擎（TextBlock）

每个字形是一个实例化四边形，字形来自 canvas 生成的图集。每个字形有独立属性：位移 dx/dy、缩放、旋转、透明度、模糊、裁切、斜切、颜色。

- 模糊在 shader 里做（28 tap 黄金角圆盘），所以"由虚到实"是真模糊，不是透明度。
- `clip` 把字形裁在自己的行框里，于是 "rise" 是从一条看不见的基线后面升上来。
- 支持富文本 runs、换行宽度、对齐、字距、行距。
- `show(p, {style, q, stagger, by})`：p 入场进度，q 退场进度；按字形 / 单词 / 行分组错开。
- `in3D()`：同一套字形放进 3D 场景（线性色、深度测试），所以文字可以印在纸上、跟着物体走。

风格和参数见 [04-typing-and-text.md](04-typing-and-text.md)。

## 选择框（SelectBox）——全片的签名道具

PowerPoint/Figma 的选中框，完全用 shader 画：#2b5cff 蓝色描边、8 个手柄、旋转把手、蚂蚁线、外发光；出现时 outBack 弹一下（过冲 2.2）。

- `around(textBlock)`：框住一段文字。
- `rectOf(points3D)`：把 3D 物体的若干点投影到屏幕，算出包围矩形 → **在照片级 3D 世界里框住一节锚链、一个日期、整个地球、太阳**。

## Deck 运行时

```text
scene = { id, title, enterWith: '转场名', hud: {color, font, alpha},
          beats: [{dur, delay, hold, page}], notes: [], create(ctx) }
```

- 每个 beat 有自己的进度 `p[i]`（0→1，用 dur 秒走完）。已过去的 beat 以 3 倍速补完，往回翻时未来 beat 以 2.4 倍速倒带——**前进后退都连续，不跳帧**。
- `k(beat, t0, t1, ease)`：在某个 beat 内第 t0~t1 秒的缓动进度。所有动画都用它写，等于一条按秒排的时间线。
- 转场：前一场景渲染到 A，后一场景渲染到 B，转场 shader 混合；两个场景在转场期间**都在动**（s.enter / s.exit）。倒退时转场用 0.55 倍时长。转场中再按 → 会把转场加速 3.5 倍。
- `page`：每个 beat 自带页码字符串，右下角显示（见叙事篇的页码设计）。
- 交互：点击/空格/→ 前进，右键/← 后退，F 全屏，A 自动播放，M 静音，N 备注，P 备注弹窗，O 总览，B 或 . 黑屏，`#场景-beat` 直达，`?quick` 跳过预热。
- 部分场景接受鼠标：轻微视差；futures 页的分屏线可以拖。

## 每个场景内部的常见结构

```text
create(ctx) → { init()  预计算（地形、纹理、粒子）
               enter() / exit()
               update(s)  算相机、文字进度、音频参数、触发音效
               render(s, out)  多 pass 渲染 → post() → 文字层 }
```

几乎每个场景都有：自己的天空函数、自己的相机关键帧（Hermite，"停"关键帧速度为 0，镜头正好停在 beat 边界）、手持感漂移（几个慢正弦相加）、鼠标视差、粒子系统（GPU 实例化）、一个暴露给转场用的 `anchor()` 或 `portal`。
