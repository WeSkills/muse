# 出图 prompt · 细节表（悟小宝 shing）

> **归属**：`shingvisual/characters/shing/` 角色包 · 设定表模块 **「04-细节」**（character.md 5 张式既定模块）
> **来历**：2026-09-27 用户决策「密集 00 删掉与 01/02/03 重复的区块保质量」——九区中不重复的四块（MICRO-EXPRESSIONS / HEAD ANGLES / HANDS / CLOSE-UP）放大为本模块；00 九区密集版**退役**（见 `_archived-v1/_prompt-设定表.md` 顶部声明）
> **规格正本**：`references/character-sheet-spec.md` §12 五段骨架 + §13
> **参数**：`ImageGen` 图生图 · `image1` = 现行 `01-主身份展示.png` · `input_fidelity=high` · `1536×1024`（横版）· `quality=high`
> **产出**：`04-细节.png`（v1，2026-09-27；两版择优收 v2）

## 实出 prompt 原文（v2 收用版）

```text
RENDERING: cinematic film-grade lighting, realistic cloth materials, soft matte shading, extremely high detail. CHARACTER DESIGN: STYLISED, in the manner of a warm high-end CG ANIMATED FILM — softly rounded volumes, gently simplified smooth planes, matte softly shaded surfaces; a semi-realistic 3D animated-film character render, NOT anime, NOT illustration, NOT flat 2D, NOT watercolour — exactly the rendering style of the reference image.

DETAIL SHEET for the EXACT SAME character from the reference image: the same youthful East-Asian boy of about SEVENTEEN — a TEENAGER not a child: normal-size ears, NO freckles, small minimal nose; VERY LARGE ROUND eyes with warm brown pupils; SHORT DARK-INK hair in an ASYMMETRIC CHOPPY FRINGE exactly as in the reference (RIGHT bangs sweep long past the eyebrow, LEFT above the eyebrow, RIGHT ear exposed, nape tapered undercut). Same CLASSIC-VIOLET #3B2575 sweatshirt in every cell. Every cell shows the SAME character — NO stylistic drift.

FOUR BLOCKS only (a spacious detail sheet — every cell is LARGE):
BLOCK 1 (top-left, half width) — "HEAD ANGLES 1-4": EXACTLY 4 head-and-shoulders cells in two rows of two: 1 three-quarter view, 2 true profile, 3 looking up, 4 looking down. The asymmetric fringe must match in all four.
BLOCK 2 (top-right, half width) — "CLOSE-UP": ONE large chest-and-above close-up with strong emotion — the moment of sudden realisation, eyes huge with bright highlights, mouth open in a round O.
BLOCK 3 (bottom-left) — "MICRO-EXPRESSIONS 1-5": a labelled row of EXACTLY FIVE tight cells side by side, COUNT THEM: five. Each cropped close on the eyes and mouth only: 1 tension around the eyes, 2 the beginning of a smile, 3 mouth working mid-word, 4 a flicker of fear (brows twitching), 5 a controlled calm breath (lips pressed). Five separate cells, evenly spaced.
BLOCK 4 (bottom-right) — "HANDS 1-5": a labelled row of EXACTLY FIVE cells side by side, COUNT THEM: five. Each ONE single hand emerging from a short violet sleeve cuff: 1 relaxed open hand, 2 tense half-curled hand, 3 pointing index finger, 4 gripping fist, 5 hand touching his own cheek. Five separate cells, evenly spaced. Every hand has exactly five correct well-formed fingers — no fused fingers, no extra fingers.

Every block is titled with a small clean label ABOVE it, spelled EXACTLY as given, each appearing EXACTLY ONCE: HEAD ANGLES 1-4, CLOSE-UP, MICRO-EXPRESSIONS 1-5, HANDS 1-5. No other text anywhere.

BACKGROUND — ABSOLUTE REQUIREMENT: one COMPLETELY FLAT, UNIFORM, PURE WHITE (#FFFFFF) field; no shadow, no gradient, no scenery; the bottom 8% of the image stays COMPLETELY EMPTY plain white — no block, no artwork, no text there; the bottom-right corner must stay empty.

Clean, orderly, technical reference-sheet layout, thin light dividers allowed, minimal and calm, no logo, no watermark, no decorative frame.

NEGATIVE: EXACTLY 4 head-angle cells, EXACTLY 5 micro-expression cells, EXACTLY 5 hand cells, ONE close-up; no missing cell, no missing block, no extra block, no full-body figure anywhere (NO three-view, NO silhouette, NO expression grid, NO costume cells, NO pose cells), no adult face, no child face, no freckles, no anime, no manga, no cel shading, no flat 2D illustration, no line art, no watercolour, no props, no guitar, no bag, no shadow, no deformed hands, no fused fingers, no extra fingers, no duplicate character, no misspelled labels, no extra text, no Japanese characters, no logo, no watermark.
```

**v2d 版式强化（2026-09-27 晚 · 四角色 HANDS 系统性指型问题后统一升级）**：① **HANDS 升全宽一行大格**（原半宽 5 小格每格仅 ~150px，手指没空间画对——根因修复）；② **每格逐指点名** `thumb, index, middle, ring and little finger, all clearly separated`；③ NEG 加 `NO four-fingered hand / NO six-fingered hand / NO merged fingertips`；④ **⛔ 禁侧面手** `NO side view of any hand, palm or back facing the viewer`——侧面手天然遮挡只能数出 4 指（v2c 第 5 格即此问题，观感=「少一根手指」）；⑤ MICRO 同步升全宽（首次 5/5）。v2d 收为现行：**HANDS 5/5 全部五指可数 ✓**、MICRO 5/5 ✓；残留 = HEAD ANGLES 缺 looking up（3/4，覆盖不全非错误）。

**v2b 重出（2026-09-27 晚 · 用户指出 HANDS 缺指）**：同 prompt 原样重跑一次即得 **HANDS 5/5 且五指清晰**（张开/半卷/指/拳/捏五态全对）✓ —— 收 v2b 为现行 `04-细节.png`；v2a（缺指）归档 `_archived-v1/`。MICRO 4/5 持平。水印小框 `(1420,975,1536,1024)`（HANDS 袖口伸入默认框，preview 后定框）。

**实测（两版择优）**：v2 收——HEAD ANGLES 4/4 全齐且差异清晰 ✓、CLOSE-UP 大格质量高 ✓、MICRO 4/5、HANDS 4/5（「COUNT THEM」也压不住半宽区 5 格缩水，4 格参考已够用）；ID 幼化+雀斑残留（§13 已知）；水印框 min=248 干净 → flat 默认框一次过。
