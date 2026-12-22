# 出图 prompt · 极简形态（悟小宝 · RENDER_D 最简档）

> **归属**：`shingvisual/characters/shing/refs/`
> **规格正本**：`shingvisual/references/character-sheet-spec.md` §8.7（成对留档）；形态定义见本角色 `character.md`「两档形态」表
> **参考图**：`refs/角色设定表/01-主身份展示.png`（现行版 RENDER_S）—— `image1` + `input_fidelity=high`（保轮廓）＋ **强风格转换段**（RENDER_S → RENDER_D 白描淡彩最简档），⛔ 一次一张
> **产出**：`refs/shing-极简形态.png`（1024×1536，纯白底零影）
> **用途**：人小物大 / 极简留白场景——能缩小、能陷进场景
> ⚠️ **画风转换类出图**：与换装/换表情不同，本图的核心是**主动丢细节**——若出图仍带 3D 质感/纹理，属失败，须提高风格转换段权重或重抽
> ⛔ **NEG 特例**：本图 NEG **不含** `no flat 2D illustration / no line art`（写实类 NEG 的残留会压死白描目标）——只保留 no anime / no manga / no cel shading 防跑成日漫

### 极简形态 → `refs/shing-极简形态.png`

```text
IMAGE-TO-IMAGE EDIT. REFERENCE 1 is a character reference sheet of ONE boy shown in four views, rendered as a polished 3D animated-film character. Reproduce THE SAME BOY — keep his FACE structure, HAIR silhouette, HEAD SHAPE, BODY PROPORTION and POSE recognizably identical to REFERENCE 1 — but RE-RENDER him in a completely different, much simpler art style as described below.

OUTPUT LAYOUT: a SINGLE full-body standing figure, front view, centred, head-to-toe fully inside the frame. Do NOT reproduce the four-view sheet layout, do NOT draw multiple views, do NOT draw any labels or text.

RENDERING — STYLE CONVERSION (this is the whole point of this image): RENDER_D minimal flat-colour line art (白描淡彩最简档) — clean confident ink outlines, flat single-colour fills with NO gradients, NO texture, NO fabric weave, NO glossy highlights, NO photographic shading of any kind. Extremely simplified: throw away all small details and keep ONLY the 大圆眼 + 深黑短发 + 紫色卫衣轮廓（含锦紫鞋一点） as the strongest recognisable features. The overall look is a clean minimalist ink-and-flat-colour illustration.

KEEP RECOGNIZABLE (silhouette-level): the VERY LARGE ROUND eyes; the short black hair in an asymmetric choppy fringe as one flat black shape; the classic purple crew-neck sweatshirt in ONE flat purple fill; one touch of brocade-purple at the shoes; the small white pick patch on the LEFT chest; the boy's compact ONE SIXTH proportion
POSE: standing upright, front view, relaxed, arms at his sides — identical pose logic to REFERENCE 1.

BACKGROUND — ABSOLUTE REQUIREMENT: one completely flat, uniform, PURE WHITE (#FFFFFF) field. No gradient, no vignette, no floor, no shadow whatsoever (no cast shadow, no contact shadow, no reflection). Feet fully visible and clearly outlined. The bottom 10% of the image stays completely empty; the bottom-right corner remains empty.

NO NAME LABELS: no text anywhere — no Chinese characters, no letters, no numbers, no captions.

NEGATIVE: no name labels, no text or lettering anywhere, no extra people, no duplicated figure, no second figure, no gradients, no texture, no fabric weave, no glossy highlights, no photographic shading, no realistic rendering, no 3D render, no cinematic lighting, no detailed clothing folds, no small details, no beard on the scholar, no hair on the bald patriarch, no saturated or off-palette colour, no swoosh, no brand logo, no brand stripe, no print, no necklace, no chain, no bag, no book, no notebook, no manuscript, no scroll, no papers, no guitar, no guitar case, no instrument case, no prop in hands, no scenery, no furniture, no colour swatches, no anime, no manga, no cel shading, no documentary realism, no photographic pore detail, no shadow, no watermark.
```



---

## 实测记录

（出图后逐张补：风格是否到位（白描单色）/ 招牌是否保留 / ID / 残留）

