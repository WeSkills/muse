# 出图 prompt · 师徒合图（四角色同框）

> ⚠️ **成图已删除（2026-09-27 · 用户清理旧素材）**：`refs/师徒合图.png` 已随旧素材手动清理移除；本文档保留为**方法档案**（§9 站位骨架与实测对策的来源）。后续四角色同框请走 `_prompt-合影.md` 的「统一比例参考图」路线。

> **归属**：`shingvisual/characters/_group/`（**非角色包**目录，四大角色包之外）
> **规格正本**：`shingvisual/references/character-sheet-spec.md` **§9**（同框比例与站位权威表 + 写法要点）
> **产出**：`refs/师徒合图.png`
> **版本**：**v1**（2026-09-26）—— 首次实出

## 参数

| 项 | 值 |
|---|---|
| 工具 / 尺寸 / 质量 | `ImageGen` · `1536×1024` · `quality=high` |
| `footnote` | **不传** |
| 并发 | ⛔ 一次一张 |
| 出图后（**必做**） | `demini/scripts/watermark.py`：**先量足迹区** —— 本图框内左缘有鞋的内容（x[1305,1379] y[931,944]），故必须走 `--method bright`（只抹亮笔画、保留鞋）；用过 `flat` 会把鞋切掉 |

## prompt（v1 · 直接复制）

```text
A GROUP PORTRAIT of one family of FOUR Chinese men — a master and his lineage (three generations) — standing and sitting together in ONE single consistent scene. Photorealistic 3D render, cinematic film-grade lighting, realistic skin / cloth / leather / metal materials, extremely high detail. All four must share the SAME rendering, the SAME lighting and the SAME framing — one world, one style, no stylistic drift between them.

COMPOSITION — four figures, arranged as a depth-layered family group, all facing the viewer, full body, every figure completely inside the frame:
• BACK CENTRE, the highest position: CHARACTER 1, SEATED upright on a simple low stone (or a plain low stool), the patriarchal centre of the picture. He is a dignified man of about 68: COMPLETELY BALD head, smooth clean scalp, ROUND FULL cranium with one clean arc of highlight; SHOULDER-DROOPING EARS, large and thick with the earlobes hanging distinctly toward the collarbones — deliberately exaggerated; white longevity eyebrows with the tips sweeping WELL PAST the outer eye corners and flaring up-and-outward; eyes half-closed looking down, compassionate; a LONG WHITE BEARD past the chest. His deep night-purple robe is worn, washed, matt natural fabric with visible weave; GOLD appears in exactly three places: the collar as TWO CLEARLY PARALLEL WIDE V-STRIPES, a single gold band on each cuff and a single gold band on the hem; a line of deep classic purple shows at the inner collar; simple flat dark cloth shoes. He rests a worn folded manuscript on his knee and keeps one hand lightly upon it, calm and still.
• VIEWER'S LEFT, standing, the tallest of the four: CHARACTER 2, a solid middle-aged man of about 51. Dark ink short neat hair with SILVER-GREY temples forming a sharp boundary against the dark top. VERY broad thick back and shoulders so that he reads like a tree stump; compact working build. VERY LARGE weathered HANDS with prominent knuckles, thick palms and visible calluses, sleeves rolled up at the wrists. Mouth closed, a calm grounded smile, steady gaze. His deep pine-green workrobe is washed matt fabric; GOLD appears ONLY as ONE single ring at the waist sash; leather short boots with a slanted wear mark at the heel; a PRONOUNCED old keyring with several old keys hangs at his waist. A portable paperback booklet sticks out of a side pocket. He stands with his weight settled, leaning very slightly forward, one hand resting on the shoulder of the youngest — a protective, grounding gesture.
• VIEWER'S RIGHT, standing half a step back, the shortest of the four: CHARACTER 3, a scholarly man reading as early thirties. Clean neat short dark hair, tidy and smooth; THIN-FRAMED ROUND GLASSES with a fine scratch on the upper-right lens; slender observant eyes behind them; thin long eyebrows; a CLEAN-SHAVEN face with smooth full cheeks and NO beard, NO stubble; light rice-white skin. He wears a grey-brown knit cardigan over an open light shirt that is not buttoned, sleeves rolled up; GOLD appears ONLY as a single fountain-pen cap clipped at his chest; soft green cloth shoes. He holds a fat, well-worn loose-leaf notebook against his chest with both hands, a fountain pen tucked into it, and looks up from it towards the viewer with an attentive half-smile.
• FRONT CENTRE-LEFT, the youngest, half a head shorter than the green-robed master's disciple: CHARACTER 4, a boy of about 17. Youthful East-Asian face, rounded cheeks, soft jawline; VERY LARGE ROUND eyes with warm brown pupils and clearly visible white sclera, gaze lifted slightly upward; short black hair in an ASYMMETRIC CHOPPY FRINGE — right bangs sweeping past the eyebrow, left stopping just above it, an irregular parting between, top voluminous and flowing to one side with an uneven edge, several sharp separated strands, nape tapered; one small tuft of hair behind the ear that never lies flat; a faint bluish shadow under the eyes. He wears a plain GREEN long-sleeve crew-neck t-shirt with a single pale-green gridded square print on the chest containing the dark-green letters D G & (the only text in the whole image besides the four name labels), slim dark grey-navy jeans, grey low-top sneakers. A slim guitar case is slung on his BACK — his hands are EMPTY: no guitar in hand, no bag in hand, no phone.

GUITAR BRIEF: the boy has a slim hard case for a guitar strapped on his back. No guitar is held or played by anyone.

HEIGHT RELATIONS — strict: the green-robed master on the left (CHARACTER 2) is the tallest standing figure; the seated patriarch (CHARACTER 1) is seated on a raised position so that his head sits highest in the picture; the scholar (CHARACTER 3) is the shortest standing figure; the boy (CHARACTER 4) is clearly shorter than the green-robed master by about one head. Keep these relations exactly as described.

NAME LABELS: each figure has its own small clean label ABOVE its head, in these exact Chinese characters and nothing else — 神坦 above the seated patriarch, 悟为行 above the green-robed master, 百小生 above the scholar, 悟小宝 above the boy. All four labels sit INSIDE THE TOP 8% BAND of the image, centred above their own figure, and must NOT be at the bottom.

BACKGROUND — ABSOLUTE REQUIREMENT: one COMPLETELY FLAT, UNIFORM, PURE WHITE (#FFFFFF) field covering the whole frame. FORBIDDEN: any gradient, vignette, studio falloff, floor, ground plane, horizon, backdrop edge, texture, AND any shadow whatsoever (no cast shadow under the feet, no contact shadow, no reflection). Perfectly even from edge to edge and corner to corner. All four pairs of feet and shoes fully visible and clearly outlined so they do NOT disappear into the white. The bottom 12% of the image must be COMPLETELY EMPTY plain background — no text, no divider, no artwork — and the bottom-right corner must stay empty.

Clean orderly reference-group layout, minimal and calm, no logo, no watermark, no decorative frame, no extra text beyond the four name labels and the three letters on the boy's shirt.

NEGATIVE: no extra people, no duplicated figure, no children besides the one teenage boy, no beard on the scholar, no hair on the bald patriarch, no satin or glossy silk, no gold except where specified, no saturated or off-palette colour, no individual portrait panels or grid, no colour swatches, no scenery, no props in anyone's hands except the manuscript on the patriarch's knee and the notebook the scholar holds, no watermark.
```

## 实测结果与已知缺陷（2026-09-26）

- ✅ **画风统一成功**：四人同一渲染、同一光影 —— `RENDER_S` 让「3D vs 平涂」的撕裂前提彻底消除。
- ✅ **四个招牌都立住**：神坦（圆颅／白眉／垂耳／宽双 V 金线）· 悟为行（厚桩／大手／腰间钥匙串）· 百小生（圆眼镜／无须／开衫卷袖／胸口金钢笔）· 悟小宝（碎刘海／大圆眼／背后琴袋、双手空）。
- ✅ **比例与站位符合 §9**：神坦端坐最高、悟为行最高站立、悟小宝最矮且在最前。
- ❌ **姓名标签错位（本版主要缺陷）**：实际输出把 `神坦` 标到了绿袍的悟为行头上、`悟为行` 标到了端坐的神坦头上、`百小生` 写成 `悟小生`、悟小宝**无标签**。
  **重出时的对策**：① 首选**不打姓名标签**；② 必须打则**按位置绑死**（`the LEFTMOST figure's label reads 悟为行` …）。详见规格 §9.3 第 3 条。
