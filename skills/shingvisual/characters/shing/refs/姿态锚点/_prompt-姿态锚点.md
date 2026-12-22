# 出图 prompt · 姿态锚点图（悟小宝 shing）

> **归属**：`shingvisual/characters/shing/refs/姿态锚点/`
> **规格正本**：`shingvisual/references/character-sheet-spec.md` §8.6（画风双段）+ §8.7（成对留档）+ §8.8 骨架（KEEP/CHANGE 模式）
> **参考图**：`refs/角色设定表/01-主身份展示.png`（现行版）—— `image1` + `input_fidelity=high`，⛔ 一次一张
> **输出**：单张全身（1024×1536）；表情固定默认（困惑好问），**只换姿态**；「坐下」允许一张木凳
> **纪律**：成图与本文件 prompt 成对（§8.7）；成图过 `demini/scripts/watermark.py` + 剥 eXIf
> **作用**：姿态模板——正文配图按动作挑用；表情变化走 `../演技锚点/`

### 站立 → `姿态锚点-站立.png`

```text
IMAGE-TO-IMAGE EDIT. REFERENCE 1 is a character reference sheet of ONE boy shown in four views on pure white. Reproduce THE SAME BOY — copy his FACE, HAIR, HEAD SHAPE, BODY PROPORTION and CLOTHING exactly from REFERENCE 1 (high input fidelity). Do NOT redesign, beautify, de-age or age-up the face.

OUTPUT LAYOUT: a SINGLE full-body figure, front view, centred, head-to-toe fully inside the frame, in the pose described below. Do NOT reproduce the four-view sheet layout, do NOT draw multiple views, do NOT draw any labels or text.

RENDERING: cinematic film-grade lighting, realistic cloth and metal materials, soft matte shading, extremely high detail.
CHARACTER DESIGN: STYLISED, in the manner of a warm high-end CG ANIMATED FILM — softly rounded volumes, gently simplified smooth planes (NOT photographic), smooth curving smile lines, matte softly shaded surfaces with NO photographic pore or micro-wrinkle detail. This is an animated-film character, not a documentary portrait — but PROPORTIONS stay true to REFERENCE 1 (ONE SIXTH storybook proportion) and EYES and EARS stay true to life.

KEEP UNCHANGED from REFERENCE 1: the teenage boy's youthful face with VERY LARGE ROUND eyes and warm brown pupils; the short black hair in an ASYMMETRIC CHOPPY FRINGE; the classic purple crew-neck sweatshirt with the small white guitar-pick-shaped patch on the LEFT chest; charcoal cargo trousers; brocade-purple canvas sneakers; NOTHING slung on his back; clear smooth cheeks with no freckles
ONLY THE POSE changes as described below. The facial expression stays his DEFAULT (curious, eyes slightly up, mouth slightly open). Everything else — clothing, colours, hair, proportions, plain pure-white background — stays exactly the same.

POSE — standing upright, front view, weight even on both feet, arms hanging naturally at his sides, relaxed and lively:

BACKGROUND — ABSOLUTE REQUIREMENT: one completely flat, uniform, PURE WHITE (#FFFFFF) field. No gradient, no vignette, no floor, no shadow whatsoever (no cast shadow, no contact shadow, no reflection). Feet fully visible and clearly outlined. The bottom 10% of the image stays completely empty; the bottom-right corner remains empty.

NO NAME LABELS: no text anywhere — no Chinese characters, no letters, no numbers, no captions.

NEGATIVE: no name labels, no text or lettering anywhere, no extra people, no duplicated figure, no second figure, no beard on the scholar, no hair on the bald patriarch, no gold except where specified, no saturated or off-palette colour, no swoosh, no brand logo, no brand stripe, no print, no necklace, no chain, no bag, no book, no notebook, no manuscript, no scroll, no papers, no guitar, no guitar case, no instrument case, no prop in hands, no freckles, no spots, no furniture, no scenery, no colour swatches, no anime, no manga, no cel shading, no flat 2D illustration, no line art, no documentary realism, no photographic pore detail, no shadow, no watermark.
```

### 行走 → `姿态锚点-行走.png`

```text
IMAGE-TO-IMAGE EDIT. REFERENCE 1 is a character reference sheet of ONE boy shown in four views on pure white. Reproduce THE SAME BOY — copy his FACE, HAIR, HEAD SHAPE, BODY PROPORTION and CLOTHING exactly from REFERENCE 1 (high input fidelity). Do NOT redesign, beautify, de-age or age-up the face.

OUTPUT LAYOUT: a SINGLE full-body figure, front view, centred, head-to-toe fully inside the frame, in the pose described below. Do NOT reproduce the four-view sheet layout, do NOT draw multiple views, do NOT draw any labels or text.

RENDERING: cinematic film-grade lighting, realistic cloth and metal materials, soft matte shading, extremely high detail.
CHARACTER DESIGN: STYLISED, in the manner of a warm high-end CG ANIMATED FILM — softly rounded volumes, gently simplified smooth planes (NOT photographic), smooth curving smile lines, matte softly shaded surfaces with NO photographic pore or micro-wrinkle detail. This is an animated-film character, not a documentary portrait — but PROPORTIONS stay true to REFERENCE 1 (ONE SIXTH storybook proportion) and EYES and EARS stay true to life.

KEEP UNCHANGED from REFERENCE 1: the teenage boy's youthful face with VERY LARGE ROUND eyes and warm brown pupils; the short black hair in an ASYMMETRIC CHOPPY FRINGE; the classic purple crew-neck sweatshirt with the small white guitar-pick-shaped patch on the LEFT chest; charcoal cargo trousers; brocade-purple canvas sneakers; NOTHING slung on his back; clear smooth cheeks with no freckles
ONLY THE POSE changes as described below. The facial expression stays his DEFAULT (curious, eyes slightly up, mouth slightly open). Everything else — clothing, colours, hair, proportions, plain pure-white background — stays exactly the same.

POSE — walking forward mid-stride, left foot forward right foot pushing off, arms swinging naturally with the stride, moving toward the viewer:

BACKGROUND — ABSOLUTE REQUIREMENT: one completely flat, uniform, PURE WHITE (#FFFFFF) field. No gradient, no vignette, no floor, no shadow whatsoever (no cast shadow, no contact shadow, no reflection). Feet fully visible and clearly outlined. The bottom 10% of the image stays completely empty; the bottom-right corner remains empty.

NO NAME LABELS: no text anywhere — no Chinese characters, no letters, no numbers, no captions.

NEGATIVE: no name labels, no text or lettering anywhere, no extra people, no duplicated figure, no second figure, no beard on the scholar, no hair on the bald patriarch, no gold except where specified, no saturated or off-palette colour, no swoosh, no brand logo, no brand stripe, no print, no necklace, no chain, no bag, no book, no notebook, no manuscript, no scroll, no papers, no guitar, no guitar case, no instrument case, no prop in hands, no freckles, no spots, no furniture, no scenery, no colour swatches, no anime, no manga, no cel shading, no flat 2D illustration, no line art, no documentary realism, no photographic pore detail, no shadow, no watermark.
```

### 奔跑 → `姿态锚点-奔跑.png`

```text
IMAGE-TO-IMAGE EDIT. REFERENCE 1 is a character reference sheet of ONE boy shown in four views on pure white. Reproduce THE SAME BOY — copy his FACE, HAIR, HEAD SHAPE, BODY PROPORTION and CLOTHING exactly from REFERENCE 1 (high input fidelity). Do NOT redesign, beautify, de-age or age-up the face.

OUTPUT LAYOUT: a SINGLE full-body figure, front view, centred, head-to-toe fully inside the frame, in the pose described below. Do NOT reproduce the four-view sheet layout, do NOT draw multiple views, do NOT draw any labels or text.

RENDERING: cinematic film-grade lighting, realistic cloth and metal materials, soft matte shading, extremely high detail.
CHARACTER DESIGN: STYLISED, in the manner of a warm high-end CG ANIMATED FILM — softly rounded volumes, gently simplified smooth planes (NOT photographic), smooth curving smile lines, matte softly shaded surfaces with NO photographic pore or micro-wrinkle detail. This is an animated-film character, not a documentary portrait — but PROPORTIONS stay true to REFERENCE 1 (ONE SIXTH storybook proportion) and EYES and EARS stay true to life.

KEEP UNCHANGED from REFERENCE 1: the teenage boy's youthful face with VERY LARGE ROUND eyes and warm brown pupils; the short black hair in an ASYMMETRIC CHOPPY FRINGE; the classic purple crew-neck sweatshirt with the small white guitar-pick-shaped patch on the LEFT chest; charcoal cargo trousers; brocade-purple canvas sneakers; NOTHING slung on his back; clear smooth cheeks with no freckles
ONLY THE POSE changes as described below. The facial expression stays his DEFAULT (curious, eyes slightly up, mouth slightly open). Everything else — clothing, colours, hair, proportions, plain pure-white background — stays exactly the same.

POSE — running energetically toward the viewer, mid-air stride with both feet off the ground, arms pumping in a running rhythm, hair and clothes showing light motion:

BACKGROUND — ABSOLUTE REQUIREMENT: one completely flat, uniform, PURE WHITE (#FFFFFF) field. No gradient, no vignette, no floor, no shadow whatsoever (no cast shadow, no contact shadow, no reflection). Feet fully visible and clearly outlined. The bottom 10% of the image stays completely empty; the bottom-right corner remains empty.

NO NAME LABELS: no text anywhere — no Chinese characters, no letters, no numbers, no captions.

NEGATIVE: no name labels, no text or lettering anywhere, no extra people, no duplicated figure, no second figure, no beard on the scholar, no hair on the bald patriarch, no gold except where specified, no saturated or off-palette colour, no swoosh, no brand logo, no brand stripe, no print, no necklace, no chain, no bag, no book, no notebook, no manuscript, no scroll, no papers, no guitar, no guitar case, no instrument case, no prop in hands, no freckles, no spots, no furniture, no scenery, no colour swatches, no anime, no manga, no cel shading, no flat 2D illustration, no line art, no documentary realism, no photographic pore detail, no shadow, no watermark.
```

### 坐下 → `姿态锚点-坐下.png`

```text
IMAGE-TO-IMAGE EDIT. REFERENCE 1 is a character reference sheet of ONE boy shown in four views on pure white. Reproduce THE SAME BOY — copy his FACE, HAIR, HEAD SHAPE, BODY PROPORTION and CLOTHING exactly from REFERENCE 1 (high input fidelity). Do NOT redesign, beautify, de-age or age-up the face.

OUTPUT LAYOUT: a SINGLE full-body figure, front view, centred, head-to-toe fully inside the frame, in the pose described below. Do NOT reproduce the four-view sheet layout, do NOT draw multiple views, do NOT draw any labels or text.

RENDERING: cinematic film-grade lighting, realistic cloth and metal materials, soft matte shading, extremely high detail.
CHARACTER DESIGN: STYLISED, in the manner of a warm high-end CG ANIMATED FILM — softly rounded volumes, gently simplified smooth planes (NOT photographic), smooth curving smile lines, matte softly shaded surfaces with NO photographic pore or micro-wrinkle detail. This is an animated-film character, not a documentary portrait — but PROPORTIONS stay true to REFERENCE 1 (ONE SIXTH storybook proportion) and EYES and EARS stay true to life.

KEEP UNCHANGED from REFERENCE 1: the teenage boy's youthful face with VERY LARGE ROUND eyes and warm brown pupils; the short black hair in an ASYMMETRIC CHOPPY FRINGE; the classic purple crew-neck sweatshirt with the small white guitar-pick-shaped patch on the LEFT chest; charcoal cargo trousers; brocade-purple canvas sneakers; NOTHING slung on his back; clear smooth cheeks with no freckles
ONLY THE POSE changes as described below. The facial expression stays his DEFAULT (curious, eyes slightly up, mouth slightly open). Everything else — clothing, colours, hair, proportions, plain pure-white background — stays exactly the same.

POSE — seated upright on ONE simple plain wooden stool, knees together, hands resting on his knees, back straight, feet flat on the ground:

BACKGROUND — ABSOLUTE REQUIREMENT: one completely flat, uniform, PURE WHITE (#FFFFFF) field. No gradient, no vignette, no floor, no shadow whatsoever (no cast shadow, no contact shadow, no reflection). Feet fully visible and clearly outlined. The bottom 10% of the image stays completely empty; the bottom-right corner remains empty.

NO NAME LABELS: no text anywhere — no Chinese characters, no letters, no numbers, no captions.

NEGATIVE: no name labels, no text or lettering anywhere, no extra people, no duplicated figure, no second figure, no beard on the scholar, no hair on the bald patriarch, no gold except where specified, no saturated or off-palette colour, no swoosh, no brand logo, no brand stripe, no print, no necklace, no chain, no bag, no book, no notebook, no manuscript, no scroll, no papers, no guitar, no guitar case, no instrument case, no prop in hands, no freckles, no spots, no furniture except one plain wooden stool, no second stool, no scenery, no colour swatches, no anime, no manga, no cel shading, no flat 2D illustration, no line art, no documentary realism, no photographic pore detail, no shadow, no watermark.
```

### 跳跃 → `姿态锚点-跳跃.png`

```text
IMAGE-TO-IMAGE EDIT. REFERENCE 1 is a character reference sheet of ONE boy shown in four views on pure white. Reproduce THE SAME BOY — copy his FACE, HAIR, HEAD SHAPE, BODY PROPORTION and CLOTHING exactly from REFERENCE 1 (high input fidelity). Do NOT redesign, beautify, de-age or age-up the face.

OUTPUT LAYOUT: a SINGLE full-body figure, front view, centred, head-to-toe fully inside the frame, in the pose described below. Do NOT reproduce the four-view sheet layout, do NOT draw multiple views, do NOT draw any labels or text.

RENDERING: cinematic film-grade lighting, realistic cloth and metal materials, soft matte shading, extremely high detail.
CHARACTER DESIGN: STYLISED, in the manner of a warm high-end CG ANIMATED FILM — softly rounded volumes, gently simplified smooth planes (NOT photographic), smooth curving smile lines, matte softly shaded surfaces with NO photographic pore or micro-wrinkle detail. This is an animated-film character, not a documentary portrait — but PROPORTIONS stay true to REFERENCE 1 (ONE SIXTH storybook proportion) and EYES and EARS stay true to life.

KEEP UNCHANGED from REFERENCE 1: the teenage boy's youthful face with VERY LARGE ROUND eyes and warm brown pupils; the short black hair in an ASYMMETRIC CHOPPY FRINGE; the classic purple crew-neck sweatshirt with the small white guitar-pick-shaped patch on the LEFT chest; charcoal cargo trousers; brocade-purple canvas sneakers; NOTHING slung on his back; clear smooth cheeks with no freckles
ONLY THE POSE changes as described below. The facial expression stays his DEFAULT (curious, eyes slightly up, mouth slightly open). Everything else — clothing, colours, hair, proportions, plain pure-white background — stays exactly the same.

POSE — jumping straight up in mid-air, both feet off the ground, knees slightly bent, one fist raised in excitement, the other arm swung back:

BACKGROUND — ABSOLUTE REQUIREMENT: one completely flat, uniform, PURE WHITE (#FFFFFF) field. No gradient, no vignette, no floor, no shadow whatsoever (no cast shadow, no contact shadow, no reflection). Feet fully visible and clearly outlined. The bottom 10% of the image stays completely empty; the bottom-right corner remains empty.

NO NAME LABELS: no text anywhere — no Chinese characters, no letters, no numbers, no captions.

NEGATIVE: no name labels, no text or lettering anywhere, no extra people, no duplicated figure, no second figure, no beard on the scholar, no hair on the bald patriarch, no gold except where specified, no saturated or off-palette colour, no swoosh, no brand logo, no brand stripe, no print, no necklace, no chain, no bag, no book, no notebook, no manuscript, no scroll, no papers, no guitar, no guitar case, no instrument case, no prop in hands, no freckles, no spots, no furniture, no scenery, no colour swatches, no anime, no manga, no cel shading, no flat 2D illustration, no line art, no documentary realism, no photographic pore detail, no shadow, no watermark.
```

### 挥手 → `姿态锚点-挥手.png`

```text
IMAGE-TO-IMAGE EDIT. REFERENCE 1 is a character reference sheet of ONE boy shown in four views on pure white. Reproduce THE SAME BOY — copy his FACE, HAIR, HEAD SHAPE, BODY PROPORTION and CLOTHING exactly from REFERENCE 1 (high input fidelity). Do NOT redesign, beautify, de-age or age-up the face.

OUTPUT LAYOUT: a SINGLE full-body figure, front view, centred, head-to-toe fully inside the frame, in the pose described below. Do NOT reproduce the four-view sheet layout, do NOT draw multiple views, do NOT draw any labels or text.

RENDERING: cinematic film-grade lighting, realistic cloth and metal materials, soft matte shading, extremely high detail.
CHARACTER DESIGN: STYLISED, in the manner of a warm high-end CG ANIMATED FILM — softly rounded volumes, gently simplified smooth planes (NOT photographic), smooth curving smile lines, matte softly shaded surfaces with NO photographic pore or micro-wrinkle detail. This is an animated-film character, not a documentary portrait — but PROPORTIONS stay true to REFERENCE 1 (ONE SIXTH storybook proportion) and EYES and EARS stay true to life.

KEEP UNCHANGED from REFERENCE 1: the teenage boy's youthful face with VERY LARGE ROUND eyes and warm brown pupils; the short black hair in an ASYMMETRIC CHOPPY FRINGE; the classic purple crew-neck sweatshirt with the small white guitar-pick-shaped patch on the LEFT chest; charcoal cargo trousers; brocade-purple canvas sneakers; NOTHING slung on his back; clear smooth cheeks with no freckles
ONLY THE POSE changes as described below. The facial expression stays his DEFAULT (curious, eyes slightly up, mouth slightly open). Everything else — clothing, colours, hair, proportions, plain pure-white background — stays exactly the same.

POSE — standing and waving hello with his right hand raised high, palm open toward the viewer, left arm relaxed at his side, a lively greeting:

BACKGROUND — ABSOLUTE REQUIREMENT: one completely flat, uniform, PURE WHITE (#FFFFFF) field. No gradient, no vignette, no floor, no shadow whatsoever (no cast shadow, no contact shadow, no reflection). Feet fully visible and clearly outlined. The bottom 10% of the image stays completely empty; the bottom-right corner remains empty.

NO NAME LABELS: no text anywhere — no Chinese characters, no letters, no numbers, no captions.

NEGATIVE: no name labels, no text or lettering anywhere, no extra people, no duplicated figure, no second figure, no beard on the scholar, no hair on the bald patriarch, no gold except where specified, no saturated or off-palette colour, no swoosh, no brand logo, no brand stripe, no print, no necklace, no chain, no bag, no book, no notebook, no manuscript, no scroll, no papers, no guitar, no guitar case, no instrument case, no prop in hands, no freckles, no spots, no furniture, no scenery, no colour swatches, no anime, no manga, no cel shading, no flat 2D illustration, no line art, no documentary realism, no photographic pore detail, no shadow, no watermark.
```

### 指向 → `姿态锚点-指向.png`

```text
IMAGE-TO-IMAGE EDIT. REFERENCE 1 is a character reference sheet of ONE boy shown in four views on pure white. Reproduce THE SAME BOY — copy his FACE, HAIR, HEAD SHAPE, BODY PROPORTION and CLOTHING exactly from REFERENCE 1 (high input fidelity). Do NOT redesign, beautify, de-age or age-up the face.

OUTPUT LAYOUT: a SINGLE full-body figure, front view, centred, head-to-toe fully inside the frame, in the pose described below. Do NOT reproduce the four-view sheet layout, do NOT draw multiple views, do NOT draw any labels or text.

RENDERING: cinematic film-grade lighting, realistic cloth and metal materials, soft matte shading, extremely high detail.
CHARACTER DESIGN: STYLISED, in the manner of a warm high-end CG ANIMATED FILM — softly rounded volumes, gently simplified smooth planes (NOT photographic), smooth curving smile lines, matte softly shaded surfaces with NO photographic pore or micro-wrinkle detail. This is an animated-film character, not a documentary portrait — but PROPORTIONS stay true to REFERENCE 1 (ONE SIXTH storybook proportion) and EYES and EARS stay true to life.

KEEP UNCHANGED from REFERENCE 1: the teenage boy's youthful face with VERY LARGE ROUND eyes and warm brown pupils; the short black hair in an ASYMMETRIC CHOPPY FRINGE; the classic purple crew-neck sweatshirt with the small white guitar-pick-shaped patch on the LEFT chest; charcoal cargo trousers; brocade-purple canvas sneakers; NOTHING slung on his back; clear smooth cheeks with no freckles
ONLY THE POSE changes as described below. The facial expression stays his DEFAULT (curious, eyes slightly up, mouth slightly open). Everything else — clothing, colours, hair, proportions, plain pure-white background — stays exactly the same.

POSE — standing and pointing forward-up with his right index finger extended, arm straight, eyes following the pointing direction, left arm relaxed:

BACKGROUND — ABSOLUTE REQUIREMENT: one completely flat, uniform, PURE WHITE (#FFFFFF) field. No gradient, no vignette, no floor, no shadow whatsoever (no cast shadow, no contact shadow, no reflection). Feet fully visible and clearly outlined. The bottom 10% of the image stays completely empty; the bottom-right corner remains empty.

NO NAME LABELS: no text anywhere — no Chinese characters, no letters, no numbers, no captions.

NEGATIVE: no name labels, no text or lettering anywhere, no extra people, no duplicated figure, no second figure, no beard on the scholar, no hair on the bald patriarch, no gold except where specified, no saturated or off-palette colour, no swoosh, no brand logo, no brand stripe, no print, no necklace, no chain, no bag, no book, no notebook, no manuscript, no scroll, no papers, no guitar, no guitar case, no instrument case, no prop in hands, no freckles, no spots, no furniture, no scenery, no colour swatches, no anime, no manga, no cel shading, no flat 2D illustration, no line art, no documentary realism, no photographic pore detail, no shadow, no watermark.
```

### 思考 → `姿态锚点-思考.png`

```text
IMAGE-TO-IMAGE EDIT. REFERENCE 1 is a character reference sheet of ONE boy shown in four views on pure white. Reproduce THE SAME BOY — copy his FACE, HAIR, HEAD SHAPE, BODY PROPORTION and CLOTHING exactly from REFERENCE 1 (high input fidelity). Do NOT redesign, beautify, de-age or age-up the face.

OUTPUT LAYOUT: a SINGLE full-body figure, front view, centred, head-to-toe fully inside the frame, in the pose described below. Do NOT reproduce the four-view sheet layout, do NOT draw multiple views, do NOT draw any labels or text.

RENDERING: cinematic film-grade lighting, realistic cloth and metal materials, soft matte shading, extremely high detail.
CHARACTER DESIGN: STYLISED, in the manner of a warm high-end CG ANIMATED FILM — softly rounded volumes, gently simplified smooth planes (NOT photographic), smooth curving smile lines, matte softly shaded surfaces with NO photographic pore or micro-wrinkle detail. This is an animated-film character, not a documentary portrait — but PROPORTIONS stay true to REFERENCE 1 (ONE SIXTH storybook proportion) and EYES and EARS stay true to life.

KEEP UNCHANGED from REFERENCE 1: the teenage boy's youthful face with VERY LARGE ROUND eyes and warm brown pupils; the short black hair in an ASYMMETRIC CHOPPY FRINGE; the classic purple crew-neck sweatshirt with the small white guitar-pick-shaped patch on the LEFT chest; charcoal cargo trousers; brocade-purple canvas sneakers; NOTHING slung on his back; clear smooth cheeks with no freckles
ONLY THE POSE changes as described below. The facial expression stays his DEFAULT (curious, eyes slightly up, mouth slightly open). Everything else — clothing, colours, hair, proportions, plain pure-white background — stays exactly the same.

POSE — standing in a thinking pose, head tilted slightly down, right hand touching his chin, eyes looking lower-left, left arm crossed under the right elbow:

BACKGROUND — ABSOLUTE REQUIREMENT: one completely flat, uniform, PURE WHITE (#FFFFFF) field. No gradient, no vignette, no floor, no shadow whatsoever (no cast shadow, no contact shadow, no reflection). Feet fully visible and clearly outlined. The bottom 10% of the image stays completely empty; the bottom-right corner remains empty.

NO NAME LABELS: no text anywhere — no Chinese characters, no letters, no numbers, no captions.

NEGATIVE: no name labels, no text or lettering anywhere, no extra people, no duplicated figure, no second figure, no beard on the scholar, no hair on the bald patriarch, no gold except where specified, no saturated or off-palette colour, no swoosh, no brand logo, no brand stripe, no print, no necklace, no chain, no bag, no book, no notebook, no manuscript, no scroll, no papers, no guitar, no guitar case, no instrument case, no prop in hands, no freckles, no spots, no furniture, no scenery, no colour swatches, no anime, no manga, no cel shading, no flat 2D illustration, no line art, no documentary realism, no photographic pore detail, no shadow, no watermark.
```



---

## 实测记录

（出图后逐张补：姿态是否到位 / ID / 残留）

