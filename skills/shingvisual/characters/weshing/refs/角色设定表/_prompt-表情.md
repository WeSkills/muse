# 出图 prompt · 表情表（悟为行师父 weshing）

> **归属**：`shingvisual/characters/weshing/` 角色包 · 设定表模块 **「02-表情」**
> **规格正本**：`character.md`「表情/动作随内容情绪变化」表 ＋ `references/character-sheet-spec.md` §12 五段骨架
> **参数**：`ImageGen` 图生图 · `image1` = 现行 `01-主身份展示.png` · `input_fidelity=high` · `1536×1024`（横版）· `quality=high`
> **八格来源**：character.md 情绪表 5 行（STEADY 身教 / PROTECTIVE 兜底 / REMINISCING 沉吟 / STERN 威 / CONFIDENT 笃定）＋ 补 3 个基础展示格（HEARTY LAUGH / MILD SURPRISE / THOUGHTFUL，非 character.md 新定义）
> **产出**：`02-表情.png`（v1，2026-09-27 一次成）

## 实出 prompt 原文

```text
RENDERING: cinematic film-grade lighting, realistic cloth materials, soft matte shading, extremely high detail. CHARACTER DESIGN: STYLISED, in the manner of a warm high-end CG ANIMATED FILM — softly rounded volumes, gently simplified smooth planes, matte softly shaded surfaces; a semi-realistic 3D animated-film character render, NOT anime, NOT illustration, NOT flat 2D — exactly the rendering style of the reference image.

EXPRESSION SHEET for the EXACT SAME character from the reference image, copied FAITHFULLY: the same cheerful middle-aged Chinese craftsman — SILVER-WHITE temples against dark-ink short hair, broad honest face, warm steady eyes, thick neck and solid build. The face must match the reference image's face as closely as possible — same person, same head shape, same hair.

All EIGHT cells show the SAME man, head-and-shoulders BUST ONLY, front-facing, same angle, same hairstyle, the deep pine-green robe collar visible at the bottom of each cell — ONLY the facial expression changes from cell to cell.

EIGHT EXPRESSIONS, each must follow its definition EXACTLY — expressions differ clearly cell to cell:
Row 1: 1. "STEADY" — gaze locked steady, level calm smile, the default look. 2. "PROTECTIVE" — warmer softer eyes, reassuring slight smile. 3. "REMINISCING" — head slightly lowered, eyes soft and distant, faint smile. 4. "STERN" — NOT angry: eyes more fixed, brows firm, mouth set, quiet authority.
Row 2: 5. "CONFIDENT" — chin slightly up, chest-feeling of certainty, firm warm smile. 6. "HEARTY LAUGH" — eyes crinkled nearly shut, mouth open in a big hearty laugh. 7. "MILD SURPRISE" — brows raised, eyes open, mouth slightly open. 8. "THOUGHTFUL" — eyes lowered, brows faintly gathered, lips pressed.

LAYOUT (professional expression reference sheet): a clean 2-row × 4-column grid of head-and-shoulders busts, evenly sized cells with thin light dividers, each cell labelled BELOW with its small English capital label exactly as spelled above (STEADY, PROTECTIVE, REMINISCING, STERN, CONFIDENT, HEARTY LAUGH, MILD SURPRISE, THOUGHTFUL); a small two-line title at the top: "WESHING" over "EXPRESSION SHEET". No extra text anywhere else.

BACKGROUND: one COMPLETELY FLAT, UNIFORM, PURE WHITE (#FFFFFF) field; no shadow, no scenery, no watermark; the bottom 8% of the image stays completely empty. NEGATIVE: no anime, no manga, no cel shading, no flat 2D illustration, no line art, no watercolour, no photo realism, no hair colour change, no hat, no face change between cells, no angry shout, no duplicate expression, no missing cell, no extra cell, no full-body views, no hands, no props, no misspelled labels, no extra text, no Japanese characters, no logo, no watermark.
```

**实测**：一次成 ✓；八格差异清晰（STERN 非怒而是沉、REMINISCING 眼神放远可辨）✓；标签 8/8 全对 ✓；鬓白/墨发/绿袍领一致 ✓。
