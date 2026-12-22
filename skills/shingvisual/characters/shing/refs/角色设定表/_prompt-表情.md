# 出图 prompt · 表情拆解版（悟小宝）

> **归属**：`shingvisual/characters/shing/` 角色包
> **规格正本**：`character.md`「表情／动作」表的**八格肌肉级定义** ＋ `references/character-sheet-spec.md` §10.3（为何要出拆解版）、§11（左胸标志）
> **产出**：`refs/角色设定表/02-表情.png`　**版本**：v2（2026-09-26，补左胸拨片标志）
> **为什么单独出这张**：用户 2026-09-26 指出「这一版人物的表情不行」—— 密集版里每格仅约 100–150 px，八格表情几乎同质化。
> **解法**：改为**大格拆解版**，并逐格写死**眉／眼／嘴**三项的肌肉级差异（⛔ 严禁八格同一个浅笑）。

## 参数

| 项 | 值 |
|---|---|
| 工具／尺寸／质量 | `ImageGen` · `1536×1024` · `quality=high`（2 行 × 4 列，每格约 380×500 px） |
| 布局硬约束 | 网格占**上部 84%**；**底部 14% 整条留空**（水印恒定在右下） |
| 标签 | 八格各一个短标签、**逐字照拼**：`PUZZLED` `THINKING` `REALISATION` `AWE` `PLEASED` `EXCITED` `DISCOURAGED` `FOCUSED` |
| 出图后 | `demini/scripts/watermark.py`（本图足迹区干净 → `--method flat`）＋ `--scan-only` 复查 |

## prompt（v2 · 直接复制）

```text
An EXPRESSION SHEET of ONE single character: eight head-and-shoulders portraits of the SAME East-Asian boy, arranged in a clean grid of two rows of four, photorealistic 3D render, cinematic film-grade lighting, extremely high detail. Every cell must be the SAME face, the SAME hair, the SAME age and the SAME clothing — one single person, no drift.

CHARACTER — a youthful East-Asian boy in his late teens: rounded cheeks, soft jawline, slightly pointed chin; NOT an adult face, NOT a child face. VERY LARGE ROUND eyes with warm brown pupils and clearly visible white sclera. Straight dark eyebrows with a soft natural arch. Small minimal nose. Warm light skin, a faint bluish shadow under the eyes. PROPORTION LOCK: the head, crown of hair to chin, is about ONE QUARTER of the total standing height (≈1:4); the torso is COMPACT and short; the shoulders are barely wider than the head. Do NOT use fashion proportions, do NOT shrink the head — he is a COMPACT, slightly big-headed storybook boy. HAIR: short DARK-INK hair in an ASYMMETRIC CHOPPY FRINGE — right bangs sweeping past the eyebrow, left stopping just above it, an irregular parting, top voluminous flowing to one side with an uneven edge, several sharp separated strands, RIGHT ear fully exposed, nape tapered. NEVER a smooth glossy helmet. CLOTHING: a plain CLASSIC-VIOLET #3B2575 loose crew-neck sweatshirt with NO print and NO lettering, over a plain warm-white crew-neck tee; ONE thin gold line at the collar, and ONE small flat solid WARM-WHITE guitar-pick emblem on the left chest (rounded triangle, single colour, flat, no outline) — it must appear identically in every cell where the chest is visible.

THE EIGHT EXPRESSIONS — they must be OBVIOUSLY DIFFERENT from each other. Do NOT repeat the same mild smile. For each one, change the EYEBROW SHAPE, the EYELID POSITION and the MOUTH SHAPE:
1. PUZZLED — eyebrows lifted at the inner ends, eyes wide round, mouth slightly open into a small circle.
2. THINKING — inner ends of the eyebrows pressed down, eyes looking down and to one side, mouth pressed into a thin closed line.
3. REALISATION — both eyebrows raised high, eyes WIDE OPEN with a bright catchlight, mouth open into an O shape.
4. AWE — eyebrows flat, EYELIDS HALF CLOSED, mouth closed, chin tucked slightly in.
5. PLEASED — eyebrows relaxed and level, small crow's-foot creases at the eye corners, corners of the mouth lifted WITHOUT showing teeth.
6. EXCITED — both eyebrows raised high, eyes bright and wide, mouth WIDE OPEN showing teeth.
7. DISCOURAGED — eyebrow tails drooping down, eyelids half lowered, gaze dropped, corners of the mouth turned DOWN, shoulders slightly slumped.
8. FOCUSED — eyebrows pressed low and flat, gaze locked straight ahead and steady, mouth firmly closed, jaw slightly set.

LABELS: each cell has its own small clean capital label ABOVE it, spelled EXACTLY like this and nothing else: PUZZLED, THINKING, REALISATION, AWE, PLEASED, EXCITED, DISCOURAGED, FOCUSED. No other text anywhere.

LAYOUT AND SPACE RULE — the two-by-four grid occupies the UPPER 84% of the image. The BOTTOM 14% of the image must be COMPLETELY EMPTY PLAIN WHITE — no cell, no artwork, no text of any kind may enter it, and the bottom-right corner must stay empty.

BACKGROUND — ABSOLUTE REQUIREMENT: one COMPLETELY FLAT, UNIFORM, PURE WHITE (#FFFFFF) field covering the whole sheet between and around the cells, and the whole bottom strip. FORBIDDEN: any gradient, vignette, studio falloff, backdrop edge, texture, AND any shadow whatsoever (no cast shadow, no contact shadow, no reflection).

Clean orderly technical reference layout, thin light dividers between cells allowed, no logo, no watermark, no decorative frame.

NEGATIVE: no adult face, no mature features, no plastic skin, no glossy helmet hair, no hair colour change, no eyewear, no beard, no print or lettering on the clothing beyond the single left-chest pick emblem, no green clothing, no repeated identical smile, no two cells with the same expression, no artwork or text in the bottom strip, no extra text or logo anywhere, no saturated or off-palette colour, no tall fashion proportion, no deformed hands, no duplicated character, no scenery, no watermark.
```

> **定稿指纹（本次实出所用 · 勿手改）**：主 prompt 代码块 **8 段 / 4215 字符**，`md5` = `6076716cea19caada4d8b9f11b6ac6ae`。若被改动，md5 会变。


## 实测（2026-09-26）

- **v1**：✅ 八个表情明显拉开、八个标签全部拼对、底线留空、同脸同发同衣跨格一致 —— 用户反馈的「表情不行」已解决。
- **v2 待跑**：补左胸拨片标志（v1 无）；一并复核「头略大身紧凑」的新比例口径。

---

## v3 · 重制（2026-09-27 · 图生图头胸像八格表）

> **背景**：旧 02-表情.png（v2 密集设定表版）已被用户删除；本轮按 character.md「八格不得同质化」肌肉级定义**重制**为独立表情表。
> **参数**：`ImageGen` 图生图 · `image1` = 现行 `01-主身份展示.png` · `input_fidelity=high` · `1536×1024`（横版）· `quality=high`
> **版式**：2 行 × 4 列头胸像网格，每格下方英文标签，顶部双行标题「SHING / EXPRESSION SHEET」；八格 = 八格肌肉级定义逐格翻译（CURIOUS / THINKING / EUREKA / AWED / CONTENT / EXCITED / DEFLATED / FOCUSED）。
> **产出**：`02-表情.png`（v3）

### v3 实出 prompt 原文

```text
RENDERING: cinematic film-grade lighting, realistic cloth materials, soft matte shading, extremely high detail. CHARACTER DESIGN: STYLISED, in the manner of a warm high-end CG ANIMATED FILM — softly rounded volumes, gently simplified smooth planes, matte softly shaded surfaces; a semi-realistic 3D animated-film character render, NOT anime, NOT illustration, NOT flat 2D — exactly the rendering style of the reference image.

EXPRESSION SHEET for the EXACT SAME character from the reference image, copied FAITHFULLY: a youthful East-Asian boy of about SEVENTEEN — a TEENAGER, NOT a little kid: normal-size ears close to the head (NOT big sticking-out ears), NO freckles, clean warm light skin #E9C6A9 with only a faint bluish shadow under the eyes, softly rounded cheeks, soft jawline with a slightly pointed chin, small minimal nose (NOT a round button nose), small mouth. VERY LARGE ROUND eyes with warm brown pupils. HAIR — SHORT DARK-INK hair in an ASYMMETRIC CHOPPY FRINGE exactly as in the reference: on the RIGHT the bangs sweep long past the eyebrow, on the LEFT they stop just above the eyebrow, sides trimmed short with the RIGHT ear fully exposed, top voluminous flowing toward ONE side, nape tapered into a short undercut. The face must match the reference image's face as closely as possible — same person, same age feel, same head shape.

All EIGHT cells show the SAME boy, head-and-shoulders BUST ONLY, front-facing, same angle, same hairstyle, same CLASSIC-VIOLET #3B2575 crew-neck collar at the bottom of each cell — ONLY the facial expression changes from cell to cell.

EIGHT EXPRESSIONS, each must follow its muscle-level definition EXACTLY (eyebrow shape, eyelid, mouth must differ per cell — never eight copies of the same smile):
Row 1: 1. "CURIOUS" — inner brows lifted, eyes wide open, mouth slightly open in a small O. 2. "THINKING" — inner brows pressed down, eyes glancing to the lower-left, lips pressed into a thin line. 3. "EUREKA" — both brows raised high, eyes opened to the MAXIMUM with bright pupil highlights, mouth open in a round O. 4. "AWED" — brows level, eyelids HALF-CLOSED, mouth closed with chin tucked slightly down.
Row 2: 5. "CONTENT" — brows relaxed and even, smile lines at the eye corners, mouth corners lifted WITHOUT showing teeth. 6. "EXCITED" — both brows high, eyes glowing bright, mouth WIDE OPEN showing teeth in a big grin. 7. "DEFLATED" — outer brow tails DROOPING, eyes half-closed gazing downward, mouth corners pulled DOWN. 8. "FOCUSED" — brows pressed LOW, gaze locked steady, mouth firmly closed, jaw slightly tightened.

LAYOUT (professional expression reference sheet): a clean 2-row × 4-column grid of head-and-shoulders busts, evenly sized cells with thin light dividers, each cell labelled BELOW with its small English capital label exactly as spelled above (CURIOUS, THINKING, EUREKA, AWED, CONTENT, EXCITED, DEFLATED, FOCUSED); a small two-line title at the top: "SHING" over "EXPRESSION SHEET". No extra text anywhere else.

BACKGROUND: one COMPLETELY FLAT, UNIFORM, PURE WHITE (#FFFFFF) field; no shadow, no scenery, no watermark; the bottom 8% of the image stays completely empty. NEGATIVE: no anime, no manga, no cel shading, no flat 2D illustration, no line art, no watercolour, no photo realism, no freckles, no big ears, no button nose, no child face, no face change, no hairstyle change between cells, no adult face, no chibi, no duplicate expression, no missing cell, no extra cell, no full-body views, no hands, no props, no misspelled labels, no extra text, no Japanese characters, no logo, no watermark.
```

**实测（v3）**：八格肌肉级差异清晰达成（遮格可辨）✓、标签 8/8 拼写全对 ✓、每格紫领口一致 ✓；**残留**：ID 略幼化（年龄感约 13-14 vs 底图 17）+ 雀斑仍出现（NEG 已含 no freckles 未压住）——重出 1 次后收，表情参考价值优先。⚠️ 教训：「同脸多格」任务下 ID 会向模型幼态先验漂，年龄/五官锁要逐项写进正向段（仅 NEG 不够）。
