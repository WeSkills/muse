# 出图 prompt · 动作表（悟小宝 shing）

> **归属**：`shingvisual/characters/shing/` 角色包 · 设定表模块 **「03-动作」**
> **规格正本**：`character.md`「表情/动作随内容情绪变化」表 ＋ `references/character-sheet-spec.md` §12/§13 五段骨架
> **参数**：`ImageGen` 图生图 · `image1` = 现行 `01-主身份展示.png` · `input_fidelity=high` · `1536×1024`（横版）· `quality=high`
> **四动作来源**：character.md 情绪表动作列（顿悟比划 / 思考挠头摸耳 / 欣慰展示 / 泄气垮肩）；⛔ 无道具
> **产出**：`03-动作.png`（v1，2026-09-27；两版收第一版）

## 实出 prompt 原文（v1 收用版）

```text
RENDERING: cinematic film-grade lighting, realistic cloth materials, soft matte shading, extremely high detail. CHARACTER DESIGN: STYLISED, in the manner of a warm high-end CG ANIMATED FILM — softly rounded volumes, gently simplified smooth planes, matte softly shaded surfaces; a semi-realistic 3D animated-film character render, NOT anime, NOT illustration, NOT flat 2D — exactly the rendering style of the reference image.

POSE SHEET for the EXACT SAME character from the reference image: the same youthful East-Asian boy of about 17 — rounded cheeks, soft jawline, slightly pointed chin, NOT an adult face; VERY LARGE ROUND eyes with warm brown pupils; SHORT DARK-INK hair in an ASYMMETRIC CHOPPY FRINGE exactly as in the reference (RIGHT bangs sweep long, LEFT above the eyebrow, RIGHT ear exposed, nape tapered undercut). PROPORTION LOCK: the head is about ONE SIXTH of total standing height — a SIX-HEAD youth figure, NOT a chibi.

All FOUR cells show the SAME boy, FULL BODY head-to-shoes, same CLASSIC-VIOLET #3B2575 oversized sweatshirt + deep charcoal trousers + violet canvas sneakers, same default curious expression (eyes wide looking slightly up, mouth slightly open) in every cell — ONLY the pose changes.

FOUR POSES, left to right:
1. "GESTURING" — leaning slightly forward, one hand raised mid-gesture explaining something. 2. "SCRATCHING HEAD" — right hand lightly touching the right ear/head, eyes glancing up to the side. 3. "SHOWING" — both hands open presenting toward the viewer, standing straight. 4. "SLOUCHING" — shoulders slumped and dropped, arms hanging limp, head drooping slightly, deflated posture.

LAYOUT (professional pose reference sheet): a clean 1-row × 4-column grid of FULL-BODY standing figures, evenly sized cells with thin light dividers, each figure centred in its cell at the SAME scale, each cell labelled BELOW with its small English capital label exactly as spelled above (GESTURING, SCRATCHING HEAD, SHOWING, SLOUCHING); a small two-line title at the top: "SHING" over "POSE SHEET". No extra text anywhere else.

BACKGROUND: one COMPLETELY FLAT, UNIFORM, PURE WHITE (#FFFFFF) field; no shadow, no scenery, no watermark; the bottom 8% of the image stays completely empty. NEGATIVE: no anime, no manga, no cel shading, no flat 2D illustration, no line art, no watercolour, no photo realism, no face change, no hairstyle change between cells, no adult face, no chibi, no oversized head, no props, no bag, no guitar, no pen, no duplicate figure, no missing cell, no extra cell, no sitting, no running, no misspelled labels, no extra text, no Japanese characters, no logo, no watermark.
```

**实测（两版择优）**：v1 标签 4/4 ✓、四动作清晰 ✓；v2（加码 BODY COPY 比例锁后）**标签全丢** + ID 更幼 → 收 v1。**残留**：ID 幼化（同表情表，少年角色网格版式系统性倾向，见 §13）；SLOUCHING 格鞋底伸入水印框 → 小框 `(955,960,1024,1024)` flat 处理。
