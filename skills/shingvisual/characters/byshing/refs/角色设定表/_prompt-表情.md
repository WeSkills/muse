# 出图 prompt · 表情表（百小生 byshing）

> **归属**：`shingvisual/characters/byshing/` 角色包 · 设定表模块 **「02-表情」**
> **规格正本**：`character.md`「表情/动作随内容情绪变化」表 ＋ `references/character-sheet-spec.md` §12 五段骨架
> **参数**：`ImageGen` 图生图 · `image1` = 现行 `01-主身份展示.png` · `input_fidelity=high` · `1536×1024`（横版）· `quality=high`
> **八格来源**：character.md 情绪表 6 行（OBSERVING 记相 / INSIGHT 补证 / DIPLOMATIC 圆滑 / STUDYING 考据 / ENGAGED 整理 / COMPOSED 道眼）＋ 补 2 个基础展示格（GENUINE LAUGH / PUZZLED，非 character.md 新定义）
> **产出**：`02-表情.png`（v1，2026-09-27 一次成）

## 实出 prompt 原文

```text
RENDERING: cinematic film-grade lighting, realistic cloth materials, soft matte shading, extremely high detail. CHARACTER DESIGN: STYLISED, in the manner of a warm high-end CG ANIMATED FILM — softly rounded volumes, gently simplified smooth planes, matte softly shaded surfaces; a semi-realistic 3D animated-film character render, NOT anime, NOT illustration, NOT flat 2D — exactly the rendering style of the reference image.

EXPRESSION SHEET for the EXACT SAME character from the reference image, copied FAITHFULLY: the same scholarly middle-aged Chinese man of about 34 — THIN ROUND-FRAMED EYEGLASSES (keep the glasses in EVERY cell), neatly combed black hair, slightly chubby friendly face, clean-shaven. The face must match the reference image's face as closely as possible — same person, same head shape, same glasses.

All EIGHT cells show the SAME man, head-and-shoulders BUST ONLY, front-facing, same angle, same hairstyle, same glasses, the grey-taupe knit collar visible at the bottom of each cell — ONLY the facial expression changes from cell to cell.

EIGHT EXPRESSIONS, each must follow its definition EXACTLY — expressions differ clearly cell to cell:
Row 1: 1. "OBSERVING" — eyes narrowed slightly into thin slits behind the glasses, subtle knowing smile, the default look. 2. "INSIGHT" — eyes lifted, mouth corners slightly lifted, a finishing-touch smile. 3. "DIPLOMATIC" — smiling without answering, eyes glancing aside, noncommittal. 4. "STUDYING" — eyes lowered in focus, brows level, mouth neutral, reading look.
Row 2: 5. "ENGAGED" — focused with a spark of excitement, brows slightly raised, mouth small open smile. 6. "COMPOSED" — calm dignified certainty, even gaze, faint smile. 7. "GENUINE LAUGH" — eyes crinkled nearly shut behind glasses, mouth open in a real laugh. 8. "PUZZLED" — one brow raised, eyes narrowed, mouth corner pulled to one side.

LAYOUT (professional expression reference sheet): a clean 2-row × 4-column grid of head-and-shoulders busts, evenly sized cells with thin light dividers, each cell labelled BELOW with its small English capital label exactly as spelled above (OBSERVING, INSIGHT, DIPLOMATIC, STUDYING, ENGAGED, COMPOSED, GENUINE LAUGH, PUZZLED); a small two-line title at the top: "BYSHING" over "EXPRESSION SHEET". No extra text anywhere else.

BACKGROUND: one COMPLETELY FLAT, UNIFORM, PURE WHITE (#FFFFFF) field; no shadow, no scenery, no watermark; the bottom 8% of the image stays completely empty. NEGATIVE: no anime, no manga, no cel shading, no flat 2D illustration, no line art, no watercolour, no photo realism, no glasses removal, no glasses change between cells, no hair colour change, no hat, no face change between cells, no duplicate expression, no missing cell, no extra cell, no full-body views, no hands, no props, no misspelled labels, no extra text, no Japanese characters, no logo, no watermark.
```

**实测**：一次成 ✓；八格差异清晰（DIPLOMATIC 目光旁移 / PUZZLED 单眉挑歪嘴可辨）✓；标签 8/8 全对 ✓；**眼镜 8/8 在位** ✓；灰褐针织领一致 ✓。
