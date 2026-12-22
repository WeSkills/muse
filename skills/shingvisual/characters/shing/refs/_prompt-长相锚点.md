# 出图 prompt · 长相锚点图（悟小宝）

> **归属**：`shingvisual/characters/shing/refs/`
> **规格正本**：`shingvisual/references/character-sheet-spec.md` §8.6（画风双段）+ §8.7（成对留档）
> **参考图**：`refs/角色设定表/01-主身份展示.png`（现行版）—— `image1` + `input_fidelity=high`，⛔ 一次一张
> **产出**：`refs/shing-ip-标准像.png`（胸像）· `refs/shing-ip-半身.png`（腰上半身）—— 1024×1536，纯白底零影
> **纪律**：成图与本文件 prompt 成对（§8.7）；成图过 `demini/scripts/watermark.py` + 剥 eXIf
> **作用**：表情以外的**长相唯一锚点**——后续图生图传 `image1` 锁形象用；表情变化走 `演技锚点/`

### 标准像 → `refs/shing-ip-标准像.png`

```text
IMAGE-TO-IMAGE EDIT. REFERENCE 1 is a character reference sheet of ONE boy shown in four views on pure white. Reproduce THE SAME BOY — copy his FACE, HAIR, HEAD SHAPE and CLOTHING exactly from REFERENCE 1 (high input fidelity). Do NOT redesign, beautify, de-age or age-up the face.

OUTPUT LAYOUT: a SINGLE head-and-shoulders BUST PORTRAIT, framed from mid-chest up — front view, eye level, centred, subject fully inside the frame. Do NOT reproduce the four-view sheet layout, do NOT draw multiple views, do NOT draw any labels or text.

RENDERING: cinematic film-grade lighting, realistic cloth and metal materials, soft matte shading, extremely high detail.
CHARACTER DESIGN: STYLISED, in the manner of a warm high-end CG ANIMATED FILM — softly rounded volumes, gently simplified smooth planes (NOT photographic), smooth curving smile lines, matte softly shaded surfaces with NO photographic pore or micro-wrinkle detail. This is an animated-film character, not a documentary portrait — but PROPORTIONS and EYES and EARS stay true to life.

KEEP UNCHANGED from REFERENCE 1: the teenage boy's youthful face with VERY LARGE ROUND eyes and warm brown pupils; the short black hair in an ASYMMETRIC CHOPPY FRINGE; the classic purple crew-neck sweatshirt with the small white guitar-pick-shaped patch on the LEFT chest; NOTHING slung on his back; the boy's compact storybook proportion (ONE SIXTH)
ONLY the framing (how much of the body is shown) changes as described above; the expression stays the character's DEFAULT expression as described below. Everything else — colours, hair, plain pure-white background — stays exactly the same.

POSE & EXPRESSION — default: 困惑好问（眼神上瞟、嘴微张）— curious upward glance, mouth slightly open, brow arching at the centre

BACKGROUND — ABSOLUTE REQUIREMENT: one completely flat, uniform, PURE WHITE (#FFFFFF) field. No gradient, no vignette, no floor, no shadow whatsoever (no cast shadow, no contact shadow, no reflection).The figure is shown from mid-chest up. The bottom 15% of the image stays completely empty.

NO NAME LABELS: no text anywhere — no Chinese characters, no letters, no numbers, no captions.

NEGATIVE: no name labels, no text or lettering anywhere, no extra people, no duplicated figure, no second figure, no beard on the scholar, no hair on the bald patriarch, no gold except where specified, no saturated or off-palette colour, no swoosh, no brand logo, no brand stripe, no print, no necklace, no chain, no bag, no book, no notebook, no manuscript, no scroll, no papers, no guitar, no guitar case, no instrument case, no prop in hands, no scenery, no furniture, no colour swatches, no anime, no manga, no cel shading, no flat 2D illustration, no line art, no documentary realism, no photographic pore detail, no shadow, no watermark.
```

### 半身 → `refs/shing-ip-半身.png`

```text
IMAGE-TO-IMAGE EDIT. REFERENCE 1 is a character reference sheet of ONE boy shown in four views on pure white. Reproduce THE SAME BOY — copy his FACE, HAIR, HEAD SHAPE and CLOTHING exactly from REFERENCE 1 (high input fidelity). Do NOT redesign, beautify, de-age or age-up the face.

OUTPUT LAYOUT: a SINGLE HALF-BODY PORTRAIT framed at the WAIST-UP — front view, eye level, centred, subject fully inside the frame. Do NOT reproduce the four-view sheet layout, do NOT draw multiple views, do NOT draw any labels or text.

RENDERING: cinematic film-grade lighting, realistic cloth and metal materials, soft matte shading, extremely high detail.
CHARACTER DESIGN: STYLISED, in the manner of a warm high-end CG ANIMATED FILM — softly rounded volumes, gently simplified smooth planes (NOT photographic), smooth curving smile lines, matte softly shaded surfaces with NO photographic pore or micro-wrinkle detail. This is an animated-film character, not a documentary portrait — but PROPORTIONS and EYES and EARS stay true to life.

KEEP UNCHANGED from REFERENCE 1: the teenage boy's youthful face with VERY LARGE ROUND eyes and warm brown pupils; the short black hair in an ASYMMETRIC CHOPPY FRINGE; the classic purple crew-neck sweatshirt with the small white guitar-pick-shaped patch on the LEFT chest; NOTHING slung on his back; the boy's compact storybook proportion (ONE SIXTH)
ONLY the framing (how much of the body is shown) changes as described above; the expression stays the character's DEFAULT expression as described below. Everything else — colours, hair, plain pure-white background — stays exactly the same.

POSE & EXPRESSION — default: 困惑好问（眼神上瞟、嘴微张）— curious upward glance, mouth slightly open, brow arching at the centre

BACKGROUND — ABSOLUTE REQUIREMENT: one completely flat, uniform, PURE WHITE (#FFFFFF) field. No gradient, no vignette, no floor, no shadow whatsoever (no cast shadow, no contact shadow, no reflection).The figure is shown from the waist up. The bottom 10% of the image stays completely empty.

NO NAME LABELS: no text anywhere — no Chinese characters, no letters, no numbers, no captions.

NEGATIVE: no name labels, no text or lettering anywhere, no extra people, no duplicated figure, no second figure, no beard on the scholar, no hair on the bald patriarch, no gold except where specified, no saturated or off-palette colour, no swoosh, no brand logo, no brand stripe, no print, no necklace, no chain, no bag, no book, no notebook, no manuscript, no scroll, no papers, no guitar, no guitar case, no instrument case, no prop in hands, no scenery, no furniture, no colour swatches, no anime, no manga, no cel shading, no flat 2D illustration, no line art, no documentary realism, no photographic pore detail, no shadow, no watermark.
```

---

## 实测记录

（出图后逐张补：ID / 取景 / 残留）
