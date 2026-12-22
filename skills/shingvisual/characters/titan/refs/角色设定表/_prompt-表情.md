# 出图 prompt · 表情表（神坦祖师 titan）

> **归属**：`shingvisual/characters/titan/` 角色包 · 设定表模块 **「02-表情」**（character.md 元信息表 5 张式既定模块）
> **规格正本**：`character.md`「表情/动作随内容情绪变化」表 ＋ `references/character-sheet-spec.md` §12 五段骨架
> **参数**：`ImageGen` 图生图 · `image1` = 现行 `01-主身份展示.png` · `input_fidelity=high` · `1536×1024`（横版）· `quality=high`
> **版式**：2 行 × 4 列**头胸像**网格（每格约 380×430px，远大于旧密集版 100–150px——表情肌肉细节可读）；每格下方英文标签；顶部双行标题
> **八格来源**：character.md 情绪表 5 行（TEACHING/POINTING/STILLNESS/SOLEMN/KINDNESS）＋ 补 3 个基础展示格（WARM LAUGH/GENTLE SURPRISE/DEEP THOUGHT，**非 character.md 新定义**，如需入档待用户拍板）
> **产出**：`02-表情.png`（v1，2026-09-27 一次成）

## 实出 prompt 原文

```text
RENDERING: cinematic film-grade lighting, realistic cloth materials, soft matte shading, extremely high detail. CHARACTER DESIGN: STYLISED, in the manner of a warm high-end CG ANIMATED FILM — softly rounded volumes, gently simplified smooth planes, matte softly shaded surfaces; a semi-realistic 3D animated-film character render, NOT anime, NOT illustration, NOT flat 2D — exactly the rendering style of the reference image.

EXPRESSION SHEET for the EXACT SAME character from the reference image, copied FAITHFULLY: the same smiling elderly Chinese master — BALD crown with white hair exactly as in the reference, full long WHITE beard, thick outward-sweeping WHITE eyebrows, LONG EARLOBES reaching the shoulders, warm elderly face with gentle eye folds. The face must match the reference image's face as closely as possible — same person, same head shape, same beard.

All EIGHT cells show the SAME old master, head-and-shoulders BUST ONLY, front-facing, same angle, same bald head and white beard, the deep-violet robe collar visible at the bottom of each cell — ONLY the facial expression changes from cell to cell.

EIGHT EXPRESSIONS, each must follow its definition EXACTLY — expressions differ clearly cell to cell:
Row 1: 1. "TEACHING" — eyes lifted slightly open, calm and unhurried, mouth relaxed. 2. "POINTING" — gaze settled on one spot, mouth corners slightly lifted. 3. "STILLNESS" — eyelids half-closed further, head slightly bowed, utterly at rest. 4. "SOLEMN" — eyes opened a little more, quiet commanding gravity, mouth firm.
Row 2: 5. "KINDNESS" — kind eyes looking gently DOWN, soft level smile. 6. "WARM LAUGH" — deep smile lines, eyes nearly closed with joy, mouth open in a silent warm laugh. 7. "GENTLE SURPRISE" — white eyebrows raised slightly, eyes open, mouth slightly open. 8. "DEEP THOUGHT" — eyes lowered, brows faintly gathered, lips pressed.

LAYOUT (professional expression reference sheet): a clean 2-row × 4-column grid of head-and-shoulders busts, evenly sized cells with thin light dividers, each cell labelled BELOW with its small English capital label exactly as spelled above (TEACHING, POINTING, STILLNESS, SOLEMN, KINDNESS, WARM LAUGH, GENTLE SURPRISE, DEEP THOUGHT); a small two-line title at the top: "TITAN" over "EXPRESSION SHEET". No extra text anywhere else.

BACKGROUND: one COMPLETELY FLAT, UNIFORM, PURE WHITE (#FFFFFF) field; no shadow, no scenery, no watermark; the bottom 8% of the image stays completely empty. NEGATIVE: no anime, no manga, no cel shading, no flat 2D illustration, no line art, no watercolour, no photo realism, no hair on the crown, no beard change, no hat, no face change between cells, no duplicate expression, no missing cell, no extra cell, no full-body views, no hands, no props, no misspelled labels, no extra text, no Japanese characters, no logo, no watermark.
```

**实测**：一次成 ✓；八格差异清晰（STILLNESS 半闭 / SOLEMN 沉 / WARM LAUGH 开怀 / DEEP THOUGHT 聚眉可辨）✓；标签 8/8 全对 ✓；紫袍金线领每格一致 ✓；光头白发状态与底图一致 ✓。
