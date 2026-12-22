# 出图 prompt · 动作表（百小生 byshing）

> **归属**：`shingvisual/characters/byshing/` 角色包 · 设定表模块 **「03-动作」**
> **规格正本**：`character.md`「表情/动作随内容情绪变化」表 ＋ `references/character-sheet-spec.md` §12 五段骨架
> **参数**：`ImageGen` 图生图 · `image1` = 现行 `01-主身份展示.png` · `input_fidelity=high` · `1536×1024`（横版）· `quality=high`
> **四动作来源**：character.md 情绪表动作列改无大道具版（记相 → 空中记事手势 / 补证 → 金笔点指 / 圆滑 → 背手含笑 / 考据 → 垂眼凝思）；金钢笔 = 随身识别符保留
> **产出**：`03-动作.png`（v1，2026-09-27 一次成）

## 实出 prompt 原文

```text
RENDERING: cinematic film-grade lighting, realistic cloth materials, soft matte shading, extremely high detail. CHARACTER DESIGN: STYLISED, in the manner of a warm high-end CG ANIMATED FILM — softly rounded volumes, gently simplified smooth planes, matte softly shaded surfaces; a semi-realistic 3D animated-film character render, NOT anime, NOT illustration, NOT flat 2D — exactly the rendering style of the reference image.

POSE SHEET for the EXACT SAME character from the reference image, copied FAITHFULLY: the same scholarly middle-aged Chinese man of about 34 — THIN ROUND-FRAMED EYEGLASSES, neatly combed black hair, slightly chubby friendly build. The face must match the reference image's face as closely as possible — same person, same glasses.

All FOUR cells show the SAME man, FULL BODY head-to-shoes, same GREY-TAUPE #8C8B82 knit sweater with shirt collar and charcoal trousers, a small GOLD PEN clipped at the chest in every cell, same default observing expression (eyes narrowed slightly, subtle knowing smile) — ONLY the pose changes.

FOUR POSES, left to right:
1. "NOTING" — standing, one hand raised at chest height making a quick note-writing gesture in the air. 2. "PEN POINT" — standing, one hand holding the gold pen, pointing it forward slightly like making a point. 3. "SMILING ASIDE" — standing, both hands clasped behind his back, head turned slightly with a knowing smile. 4. "LOOKING DOWN" — standing, head lowered in thought, eyes down, arms relaxed at his sides.

LAYOUT (professional pose reference sheet): a clean 1-row × 4-column grid of FULL-BODY standing figures, evenly sized cells with thin light dividers, each figure centred in its cell at the SAME scale, each cell labelled BELOW with its small English capital label exactly as spelled above (NOTING, PEN POINT, SMILING ASIDE, LOOKING DOWN); a small two-line title at the top: "BYSHING" over "POSE SHEET". No extra text anywhere else.

BACKGROUND: one COMPLETELY FLAT, UNIFORM, PURE WHITE (#FFFFFF) field; no shadow, no scenery, no watermark; the bottom 8% of the image stays completely empty. NEGATIVE: no anime, no manga, no cel shading, no flat 2D illustration, no line art, no watercolour, no photo realism, no glasses removal, no hair colour change, no hat, no notebook, no book, no bag, no computer, no props besides the gold pen, no sitting, no duplicate figure, no missing cell, no extra cell, no misspelled labels, no extra text, no Japanese characters, no logo, no watermark.
```

**实测**：一次成 ✓；四动作清晰（SMILING ASIDE 侧身视角附送侧向展示）✓；标签 4/4 全对 ✓；眼镜/金笔/微胖一致 ✓；**残留**：NOTING 格模型给了一张小便签本（NEG 有 no notebook 未压住）——作为「记录者」动作演绎视觉合理，暂留。
