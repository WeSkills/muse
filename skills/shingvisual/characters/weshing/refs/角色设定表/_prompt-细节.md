# 出图 prompt · 细节表（悟为行师父 weshing）

> **归属**：`shingvisual/characters/weshing/` 角色包 · 设定表模块 **「04-细节」**
> **来历**：2026-09-27 用户决策「密集 00 删重复区块保质量」——九区不重复四块放大为本模块（00 九区密集版退役）
> **规格正本**：`references/character-sheet-spec.md` §12 五段骨架 + §13；表情清单取 `character.md` 情绪表
> **参数**：`ImageGen` 图生图 · `image1` = 现行 `01-主身份展示.png` · `input_fidelity=high` · `1536×1024`（横版）· `quality=high`
> **产出**：`04-细节.png`（v1，2026-09-27 一次成）

## 实出 prompt 原文

```text
RENDERING: cinematic film-grade lighting, realistic cloth materials, soft matte shading, extremely high detail. CHARACTER DESIGN: STYLISED, in the manner of a warm high-end CG ANIMATED FILM — softly rounded volumes, gently simplified smooth planes, matte softly shaded surfaces; a semi-realistic 3D animated-film character render, NOT anime, NOT illustration, NOT flat 2D, NOT watercolour — exactly the rendering style of the reference image.

DETAIL SHEET for the EXACT SAME character from the reference image: the same cheerful middle-aged Chinese craftsman — SILVER-WHITE temples against dark-ink short hair, broad honest face, warm steady eyes, thick neck. Same DEEP PINE-GREEN #123A2E robe collar in every cell. Every cell shows the SAME character — NO stylistic drift.

FOUR BLOCKS only (a spacious detail sheet — every cell is LARGE):
BLOCK 1 (top-left, half width) — "HEAD ANGLES 1-4": EXACTLY 4 head-and-shoulders cells in two rows of two: 1 three-quarter view, 2 true profile, 3 looking up, 4 looking down. The silver-white temples must match in all four.
BLOCK 2 (top-right, half width) — "CLOSE-UP": ONE large chest-and-above close-up — the moment of steady reassuring certainty: warm locked gaze, firm level smile, the tree-like reliability made visible.
BLOCK 3 (bottom-left) — "MICRO-EXPRESSIONS 1-5": a labelled row of EXACTLY FIVE tight cells side by side, COUNT THEM: five. Each cropped close on the eyes and mouth only: 1 steady teaching gaze, 2 warm protective softening, 3 reminiscing distant look, 4 firm quiet gravity, 5 confident firm warm smile. Five separate cells, evenly spaced.
BLOCK 4 (bottom-right) — "HANDS 1-5": a labelled row of EXACTLY FIVE cells side by side, COUNT THEM: five. Each ONE thick craftsman hand emerging from a deep-pine-green sleeve: 1 relaxed open hand, 2 steady half-curled hand, 3 pointing gesture, 4 hand fingering the leather key ring at his waist, 5 fist patted on his own chest. Five separate cells, evenly spaced. Every hand has exactly five correct well-formed fingers — no fused fingers, no extra fingers.

Every block is titled with a small clean label ABOVE it, spelled EXACTLY as given, each appearing EXACTLY ONCE: HEAD ANGLES 1-4, CLOSE-UP, MICRO-EXPRESSIONS 1-5, HANDS 1-5. No other text anywhere.

BACKGROUND — ABSOLUTE REQUIREMENT: one COMPLETELY FLAT, UNIFORM, PURE WHITE (#FFFFFF) field; no shadow, no gradient, no scenery; the bottom 8% of the image stays COMPLETELY EMPTY plain white — no block, no artwork, no text there; the bottom-right corner must stay empty.

Clean, orderly, technical reference-sheet layout, thin light dividers allowed, minimal and calm, no logo, no watermark, no decorative frame.

NEGATIVE: EXACTLY 4 head-angle cells, EXACTLY 5 micro-expression cells, EXACTLY 5 hand cells, ONE close-up; no missing cell, no missing block, no extra block, no full-body figure anywhere (NO three-view, NO silhouette, NO expression grid, NO costume cells, NO pose cells), no hair colour change, no hat, no anime, no manga, no cel shading, no flat 2D illustration, no line art, no watercolour, no tools, no bag, no props besides the key ring, no shadow, no deformed hands, no fused fingers, no extra fingers, no duplicate character, no misspelled labels, no extra text, no Japanese characters, no logo, no watermark.
```

**v3 重出（2026-09-27 晚 · 用户指出 HANDS 指型乱）**：三版择优收 **v3**（现行 `04-细节.png`）——**HANDS 5/5 全对**（open 五指 / half-curled / INDEX FINGER ONLY 单指 ✓ / 拎钥匙串 ✓ / 拳），且标签零污染（BLOCK 4 描述压成短句 + NEG 加 `no long sentences as labels`）。v1（指型乱·钥匙串格在）与 v2（指对·标签污染）均归档。MICRO 4/5 持平。**两条新纪律**：① 指向手势必写 `INDEX FINGER ONLY`（与 titan 同）；② HANDS 区描述句过长会被模型印成图内文字——压成短名词。

**v3 重出（2026-09-27 晚 · 同四角色 HANDS 强化轮）**：三版择优收 **v3**（现行 `04-细节.png`）——**HANDS 5/5 全对**（open 五指 / half-curled / INDEX 单指 ✓ / 拎钥匙串 ✓ / 拳）、MICRO 5/5（IMPORTANT 留白约束生效，带内净）、HEAD ANGLES 4/4——四模块全满。v2 水印压 MICRO 第 5 格脸（区域性处理必伤主体）→ 重出规避；v1 指型乱。**指型修复三件套**同 titan/shing。

**实测**：一次成 ✓；HEAD ANGLES 4/4 ✓、CLOSE-UP ✓、MICRO 4/5、HANDS 4/5（第 3 格「手抓钥匙串」清晰可辨 ✓，缺 chest pat）；ID 贴底图 ✓；格数缩水为该版式已知（§13）。
