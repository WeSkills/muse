# 出图 prompt · 单张密集设定表（悟小宝 shing）

> **归属**：`shingvisual/characters/shing/` 角色包
> **规格正本**：`shingvisual/references/character-sheet-spec.md` **§10**（9 区版面与生成句式）+ **§8.2**（七段骨架）+ **§7**（去水印）+ **§8.3**（四条实测纪律）
> **产出**：`refs/角色设定表/00-角色设定表.png`
> **参数**：见 `character.md`「参数总表（出图用）」—— **本 prompt 的取值全部照抄那张表**
> ⛔ **本模块已退役（2026-09-27 用户决策）**：9 区密集版与 01/02/03 独立模块大量重复（THREE-VIEW↔01、EXPRESSIONS↔02、POSES↔03），且密集小格是「表情同质化／格数缩水／标签拼错」三类错误的高发区。其中**不重复的区块**（MICRO-EXPRESSIONS / HEAD ANGLES / HANDS / CLOSE-UP）放大为独立模块 **`04-细节.png`**（见 `_prompt-细节.md`）。本文件保留作历史档案，勿再按此出图。

> **版本**：**v11**（2026-09-27）—— 对齐角色现行 v13 口径重出：§8.6 皮克斯双段替代 photorealistic、比例四头身→**六头身（ONE SIXTH）**、**全面删琴袋**（含 POSE 区）。v10 及以前为旧口径历史（v8 实出交付版曾归档 `00-角色设定表-v8旧口径（写实四头身带琴袋）.png`——⛔ 该归档图**已随 2026-09-27 用户清理删除**，仅存本条记载）
> **定稿指纹（v11 · 实出原文）**：主 prompt 代码块 **10 段 / 8444 字符**，`md5` = `d7f1c7ade42ec9580e9c142a1a86a326`

## 〇、v11 prompt（2026-09-27 · 直接复制 · 当前定稿）

```text
RENDERING: cinematic film-grade lighting, realistic cloth materials, soft matte shading, extremely high detail. CHARACTER DESIGN: STYLISED, in the manner of a warm high-end CG ANIMATED FILM — softly rounded volumes, gently simplified smooth planes, matte softly shaded surfaces; a semi-realistic 3D animated-film character render, NOT anime, NOT illustration, NOT flat 2D, NOT watercolour — exactly the rendering style of the reference image.

CHARACTER SHEET — dense nine-block version: ONE single character shown across nine blocks on one page. Every cell on the sheet must show the SAME character — same face, same hair, same proportions, same clothing — one single person throughout, NO stylistic drift.

CHARACTER — a youthful East-Asian boy of about 17 years old. Rounded cheeks, soft jawline, slightly pointed chin; NOT an adult face, NOT a child face. VERY LARGE ROUND eyes (eye width about 24% of face width) with warm brown pupils and clearly visible white sclera. Straight dark eyebrows with a soft natural arch. Small minimal nose. Small mouth with relaxed corners, slightly open. Warm light skin, a faint bluish shadow under the eyes. EARS normal in size, flat against the head, NOT protruding. HAIR — SHORT DARK-INK hair in an ASYMMETRIC CHOPPY FRINGE: on the RIGHT the bangs sweep long, past the eyebrow; on the LEFT they stop just above the eyebrow; an irregular parting between them. The sides are trimmed short with the RIGHT ear fully exposed. The TOP is voluminous and flows toward ONE side with an irregular uneven edge — NEVER a smooth glossy helmet. The fringe breaks into several SHARP SEPARATED strands. The nape is tapered into a short undercut edge. His single most recognisable silhouette feature: the lopsided choppy fringe, plus one small tuft of hair behind the ear that never lies flat.

BODY — a slim teenage boy. PROPORTION LOCK (the most important line in this prompt): the head, measured from the crown of the hair to the chin, must be about ONE SIXTH of his total standing height — a SIX-HEAD youth figure. The torso is COMPACT. The legs are about half the total height, not longer. The shoulders are only slightly wider than the head, and the arms are slim. Slightly big-headed storybook proportions, but a SIX-HEAD figure — NOT a four-head or five-head chibi figure, do NOT enlarge the head beyond one sixth, do NOT shorten the body. He reads as a YOUTH, not a child and not an adult. In the THREE-VIEW block the four figures must all keep this same proportion. Both feet and both shoes fully visible.

OUTFIT — a LOOSE CLASSIC-VIOLET #3B2575 oversized plain crew-neck sweatshirt with drop shoulders, NO print and NO lettering of any kind other than the single emblem described below; worn over a plain WARM-WHITE #FAF8FF crew-neck t-shirt whose collar shows as one narrow line; ONE THIN GOLD #C9A96E line WOVEN INTO the collar rib itself — his only gold. Deep charcoal #4b4a46 straight work trousers, slightly loose, with a small break at the ankle. VIOLET low-top canvas sneakers #7B4FA0, worn at one heel — the violet shoes answer the violet sweatshirt as the SAME colour family in two depths, and must be clearly visible in the three-view block and in the costume-detail cell. On the LEFT CHEST of the sweatshirt, ONE small FLAT SOLID PICK emblem — a rounded triangle (guitar-pick shape, point up), warm white #FAF8FF, single colour, flat, no outline, no lettering, no detail, about one-sixth of a palm wide, always in exactly the same spot. He carries ABSOLUTELY NOTHING anywhere on this sheet: NO guitar case, NO bag, NO strap, NO prop of any kind — hands EMPTY and relaxed in every cell.

LAYOUT: nine blocks fitted into a TIGHT THREE-BAND GRID that DENSELY FILLS THE SHEET. The sheet is 91% content and 9% empty margin: the CONTENT AREA runs from the very top down to the 91% line of the sheet height. The strip from the 91% line to the bottom edge — the bottom 9% of the sheet, across its FULL WIDTH — must stay COMPLETELY EMPTY pure white: no block, no artwork, no panel outline, no divider and no text anywhere in that strip.
BAND 1 — TOP BAND, full width, about the top 38% of the sheet:
  A. The THREE-VIEW TURNAROUND — FRONT, 3/4, SIDE, BACK, four full-body views of the SAME character at identical scale, identical pose and identical expression. This block is the LARGEST element on the sheet. It must contain ONLY those four full-body views — do NOT place a close-up or a head study inside it.
  B. At the RIGHT END of the same top band: TWO SILHOUETTES of this same character, one front and one side, filled with FLAT SOLID BLACK and no internal detail.
BAND 2 — MIDDLE BAND, from about 38% to about 62% of the height:
  C. LEFT TWO THIRDS: an EXPRESSION SHEET of 8 head-and-shoulders cells arranged in two rows of four: 1 puzzled-curious, 2 thinking, 3 sudden realisation, 4 respectful, 5 pleased, 6 excited, 7 discouraged, 8 focused.
  D. Directly BELOW C, still in the left two thirds: a MICRO-EXPRESSION SHEET with its own separate label, of 5 tight cells in one row, each cropped close on the eyes and mouth: 1 tension around the eyes, 2 the beginning of a smile, 3 mouth working, 4 a flicker of fear, 5 a controlled breath.
  E. RIGHT THIRD, filling the full height of this middle band: a HEAD-STRUCTURE SHEET of 4 cells in two rows of two: 3/4 view, profile, looking up, looking down. The asymmetric fringe must match in all four.
BAND 3 — BOTTOM BAND, from about 62% down to the 91% LINE and NOT lower, full width, packed LEFT TO RIGHT with NO gaps:
  F. a COSTUME-DETAIL SHEET — a labelled block of EXACTLY 4 square cells in ONE single row: 1 the hair and its strand structure, 2 the violet sweatshirt cotton with the thin gold collar line, 3 a tight close-up of the WARM-WHITE GUITAR-PICK EMBLEM on the left chest (NOT the guitar case), 4 the VIOLET canvas sneakers with the worn heel.
  G. a POSE SHEET of 3 cells: relaxed, tense, confident — all three cells carry nothing.
  H. a HAND SHEET — a labelled block of EXACTLY 5 cells in ONE SINGLE ROW: relaxed, tense, pointing, gripping, touching his own face. Every hand must have exactly five correct, well-formed fingers — no fused fingers, no extra fingers, no missing fingers.
  I. ONE CLOSE-UP, chest and above, strong emotion — the moment of realisation. It MUST be present; place it in the LEFT or MIDDLE part of this bottom band, well away from the right edge. It must NOT touch, overlap or approach the bottom-right corner of the sheet — that corner and the whole bottom 9% strip must stay plain white.

Every block is titled with a small clean label ABOVE it. ALL NINE blocks must exist and ALL NINE labels must appear EXACTLY ONCE each, spelled EXACTLY as given, and only these nine: THREE-VIEW, SILHOUETTES, EXPRESSIONS 1-8, MICRO-EXPRESSIONS 1-5, HEAD ANGLES 1-4, COSTUME DETAILS 1-4, POSES 1-3, HANDS 1-5, CLOSE-UP. Labels are module names and numbers only; do NOT print the character's name anywhere.

BACKGROUND — ABSOLUTE REQUIREMENT: one COMPLETELY FLAT, UNIFORM, PURE WHITE (#FFFFFF) field covering the whole sheet between and around the blocks. FORBIDDEN: any gradient, vignette, studio falloff, floor, ground plane, horizon, backdrop edge, texture, AND any shadow whatsoever (no cast shadow, no contact shadow, no reflection). The bottom 9% of the sheet — a full-width strip from the 91% line down to the bottom edge — must be left as EMPTY PLAIN WHITE SPACE: no block, no artwork, no panel outline and no text of any kind there.

Clean, orderly, technical reference-sheet layout, thin light dividers allowed between blocks, minimal and calm, no logo, no watermark, no decorative frame, no text beyond the nine module labels.

NEGATIVE: all nine blocks MUST be present — no missing block, no missing CLOSE-UP; no block, artwork or text inside the bottom 9% strip of the sheet; no adult face, no mature features, no plastic skin, no glossy helmet hair, no hair colour change, no eyewear, no beard, no anime, no manga, no cel shading, no flat 2D illustration, no line art, no watercolour, no guitar case, no bag, no strap anywhere on the sheet, no extra text or logo anywhere, no saturated or off-palette colour (the violet shoes, the warm-white emblem and the thin gold collar line are the only accents), no four-head or five-head chibi proportions, no tall slender fashion figure, no child proportions, no deformed hands, no fused fingers, no extra fingers, no duplicated character, no scenery, no watermark.
```

> **v11 三处升级（对 v8）**：① 抬头行 photorealistic → §8.6 皮克斯双段；② BODY 段四头身 → 六头身（ONE SIXTH，与 v13/02-表情/03-动作同口径）；③ OUTFIT/POSE/NEG 全面删琴袋（v8 起「主身份展示无道具」定案）。EXPECTED 风险（v8-v10 五版史）：密集版面每版随机漏一区/标签拼错/比例回飘——出图后按「九区齐 / 标签拼对 / 比例六头 / 画风 3D」四查再收。
> **定稿指纹（本次实出所用 · 勿手改）**：主 prompt 代码块 **9 段 / 8563 字符**，`md5` = `f89a02c5e1e9996b4c8daeb8ba3e79d6`。若被改动，md5 会变。

## 一、七段骨架（中文标题 · 顺序固定）

> 段名与顺序取自规格正本 **§8.2**；「本角色在该段写死的东西」＝ 悟小宝的实际取值。
> ⚠️ **中文标题只用于本规格的段名与下文对照**，**不写进 prompt 代码块** —— 实测代码块里混入中文会被模型当成要渲染的文字。

| 段 | 中文标题 | 本角色在该段写死的东西 | prompt 里的实际首词 |
|---|---|---|---|
| 1 | **抬头行** | 产物类型（九区密集表）＋ 渲染档 `photorealistic 3D render` ＋ 材质精度 ＋ 一句「全表同一人、零漂移」 | `CHARACTER SHEET — dense nine-block version …` |
| 2 | **角色（头部）** | 脸型 / 五官 / 耳相 / 发 ＋ **最不可替代的剪影特征**一句（不对称碎刘海 ＋ 耳后翘发） | `CHARACTER — …` |
| 3 | **身体（比例）** | 体型 ＋ **比例锁（几何约束）** ＋ **「四头身」形象表述** ＋ `Both feet and both shoes fully visible` | `BODY — …` |
| 4 | **服装（含标志）** | 紫卫衣 ＋ 领口金线 ＋ **左胸实心小拨片** ＋ 深炭灰工装裤 ＋ 锦紫帆布鞋 ＋ 深墨琴袋 ＋ `Hands EMPTY and relaxed` | `OUTFIT — …` |
| 5 | **版面** | **三带网格（上 / 中 / 下）** ＋ 九区 A–I 逐区写死 ＋ **底部 9% 全宽留空** | `LAYOUT: …` |
| 6 | **背景** | 纯白平坦底 ＋ 零阴影 ＋ **底部 9% 空白条** | `BACKGROUND — ABSOLUTE REQUIREMENT: …` |
| 7 | **排版与否定** | 排版纪律 ＋ 否定项（含「九区不得缺」「不得写实头身比」） | `Clean … layout …` ＋ `NEGATIVE: …` |

**顺序不可换**：①–③ 定「人」，④ 定「穿」、⑤–⑥ 定「画面」、⑦ 收口。实测把 ④ 提到 ② 前面会让模型把服装当主体、脸先崩。

## 二、本版要点（对 §10 的取值）

| 项 | 本角色取值 |
|---|---|
| 鞋 | **锦紫 `#7B4FA0` 低帮帆布鞋**（画进服装细节区的「鞋」格与三视图里，**必须看得见**） |
| 服装 | **经典紫宽松卫衣**（仅左胸一枚**实心小拨片**标志，无其它印花）＋ 暖白内搭 ＋ 深炭灰工装裤 ＋ **深墨吉他琴袋**（背身后）—— 见 `_prompt-主身份展示.md`「v3 服装」表 |
| 道具 | 三视图/剪影/表情/微表情/头部/服装细节/手部/特写 **全部无道具**；**只有姿态变化区**允许背琴袋 |
| 比例 | **几何锁（PROPORTION LOCK）** ＋ **「四头身」形象表述**：头（发顶到下巴）≈ 全身高的四分之一；躯干紧凑短；腿短于半身；肩仅略宽于头 —— 见「三、prompt」第 3 段。⛔ 不写「写实比例」，也 ⛔ 不再只用形容词 |
| 识别符 | 非对称碎刘海 · 大圆眼 · 锦紫帆布鞋 · 场景里的琴袋 |
| **版面三带** | **上带**＝主区三视图 ＋ 剪影；**中带**＝左 2/3 表情＋微表情、右 1/3 头部结构；**下带**＝服装细节＋姿态＋手部＋特写 |
| **底部 9% 全宽留空（v8 改）** | 下带**止于 91% 线**，**91%→底边** 这一整条（**全宽**）必须纯白 —— 覆盖生成端水印足迹区。⛔ v7 只写「右下角留空」，实测模型把**特写**放进了右下角 → 足迹区非背景占比 **42.6%**、16 子块通道极差 **R160/G183**，任何重建法都会留补丁 |
| **CLOSE-UP 不得缺、不得落右下** | v6 实测整区消失；v7 实测出现但**落在右下角** → v8 明确 `It must NOT touch the bottom-right corner`，并置于下带**左部或中部** |
| **手部五指** | `exactly five correct, well-formed fingers`（v6 实测手指黏连） |
| **服装细节第 3 格＝拨片** | v7 实测该格被画成**琴袋**特写 → v8 写 `(NOT the guitar case)` |
| **主区不混特写** | 顶部三视图区**只含四个全身视角**，⛔ 不得塞进大头特写（v1/v2 实测都塞了，挤掉一个视角） |
| **标签词** | 只给**短标签 + 区间**并要求**逐字照拼**：`THREE-VIEW` / `SILHOUETTES` / `EXPRESSIONS 1-8` / `MICRO-EXPRESSIONS 1-5` / `HEAD ANGLES 1-4` / `COSTUME DETAILS 1-4` / `POSES 1-3` / `HANDS 1-5` / `CLOSE-UP` |

## 三、prompt（v8 · 直接复制）

```text
CHARACTER SHEET — dense nine-block version: ONE single character shown across nine blocks on one page, photorealistic 3D render, cinematic film-grade lighting, realistic skin and cotton-fabric materials, extremely high detail. Every cell on the sheet must show the SAME character — same face, same hair, same proportions, same clothing — one single person throughout, NO stylistic drift.

CHARACTER — a youthful East-Asian boy in his late teens. Rounded cheeks, soft jawline, slightly pointed chin; NOT an adult face, NOT a child face. VERY LARGE ROUND eyes (eye width about 24% of face width) with warm brown pupils and clearly visible white sclera. Straight dark eyebrows with a soft natural arch. Small minimal nose. Small mouth with relaxed corners, slightly open. Warm light skin, a faint bluish shadow under the eyes. EARS normal in size, flat against the head, NOT protruding. HAIR — SHORT DARK-INK hair in an ASYMMETRIC CHOPPY FRINGE: on the RIGHT the bangs sweep long, past the eyebrow; on the LEFT they stop just above the eyebrow; an irregular parting between them. The sides are trimmed short with the RIGHT ear fully exposed. The TOP is voluminous and flows toward ONE side with an irregular uneven edge — NEVER a smooth glossy helmet. The fringe breaks into several SHARP SEPARATED strands. The nape is tapered into a short undercut edge. His single most recognisable silhouette feature: the lopsided choppy fringe, plus one small tuft of hair behind the ear that never lies flat.

BODY — a slim, compact teenage boy, deliberately drawn as a FOUR-HEADS-TALL storybook figure: count the head four times from the crown of the hair down to the soles, no more. PROPORTION LOCK (the most important line in this prompt): the head, measured from the crown of the hair to the chin, must be about ONE QUARTER of his total standing height (a roughly 1:4 head-to-body ratio). The torso is COMPACT and SHORT. The legs are SHORTER than half the total height. The shoulders are barely wider than the head. The arms are slim and short. This is a deliberate, EXAGGERATED stylised proportion, NOT a realistic one. In the THREE-VIEW block the four figures must read SHORT and COMPACT — a BIG head, a short torso and short legs — NOT a tall slender boy, NOT fashion proportions. If in doubt, make the head LARGER and the legs SHORTER, never the opposite. He reads as a YOUTH, not a child and not an adult. Both feet and both shoes fully visible.

OUTFIT — a LOOSE CLASSIC-VIOLET #3B2575 oversized plain crew-neck sweatshirt with drop shoulders, NO print and NO lettering of any kind other than the single emblem described below; worn over a plain WARM-WHITE #FAF8FF crew-neck t-shirt whose collar shows as one narrow line; ONE THIN GOLD #C9A96E line at the collar — his only gold. Deep charcoal #4b4a46 straight work trousers, slightly loose, with a small break at the ankle. VIOLET low-top canvas sneakers #7B4FA0, worn at one heel — the violet shoes answer the violet sweatshirt as the SAME colour family in two depths, and must be clearly visible in the three-view block and in the costume-detail cell. On the LEFT CHEST of the sweatshirt, ONE small FLAT SOLID PICK emblem — a rounded triangle (guitar-pick shape, point up), warm white #FAF8FF, single colour, flat, no outline, no lettering, no detail, about one-sixth of a palm wide, always in exactly the same spot. A slim dark-ink #1C1335 GUITAR CASE may appear slung on his back with the strap crossing his chest — in the POSE block only. Hands EMPTY and relaxed; NO guitar, NO bag and NO prop of any kind held in the hands anywhere on this sheet.

LAYOUT: nine blocks fitted into a TIGHT THREE-BAND GRID that DENSELY FILLS THE SHEET. The sheet is 91% content and 9% empty margin: the CONTENT AREA runs from the very top down to the 91% line of the sheet height. The strip from the 91% line to the bottom edge — the bottom 9% of the sheet, across its FULL WIDTH — must stay COMPLETELY EMPTY pure white: no block, no artwork, no panel outline, no divider and no text anywhere in that strip.
BAND 1 — TOP BAND, full width, about the top 38% of the sheet:
  A. The THREE-VIEW TURNAROUND — FRONT, 3/4, SIDE, BACK, four full-body views of the SAME character at identical scale, identical pose and identical expression. This block is the LARGEST element on the sheet. It must contain ONLY those four full-body views — do NOT place a close-up or a head study inside it.
  B. At the RIGHT END of the same top band: TWO SILHOUETTES of this same character, one front and one side, filled with FLAT SOLID BLACK and no internal detail.
BAND 2 — MIDDLE BAND, from about 38% to about 62% of the height:
  C. LEFT TWO THIRDS: an EXPRESSION SHEET of 8 head-and-shoulders cells arranged in two rows of four: 1 puzzled-curious, 2 thinking, 3 sudden realisation, 4 respectful, 5 pleased, 6 excited, 7 discouraged, 8 focused.
  D. Directly BELOW C, still in the left two thirds: a MICRO-EXPRESSION SHEET with its own separate label, of 5 tight cells in one row, each cropped close on the eyes and mouth: 1 tension around the eyes, 2 the beginning of a smile, 3 mouth working, 4 a flicker of fear, 5 a controlled breath.
  E. RIGHT THIRD, filling the full height of this middle band: a HEAD-STRUCTURE SHEET of 4 cells in two rows of two: 3/4 view, profile, looking up, looking down. The asymmetric fringe must match in all four.
BAND 3 — BOTTOM BAND, from about 62% down to the 91% LINE and NOT lower, full width, packed LEFT TO RIGHT with NO gaps:
  F. a COSTUME-DETAIL SHEET — a labelled block of EXACTLY 4 square cells in ONE single row: 1 the hair and its strand structure, 2 the violet sweatshirt cotton with the thin gold collar line, 3 a tight close-up of the WARM-WHITE GUITAR-PICK EMBLEM on the left chest (NOT the guitar case), 4 the VIOLET canvas sneakers with the worn heel.
  G. a POSE SHEET of 3 cells: relaxed, tense, confident. In the RELAXED cell only, the slim guitar case is slung on his back; in the other two cells he carries nothing.
  H. a HAND SHEET — a labelled block of EXACTLY 5 cells in ONE SINGLE ROW: relaxed, tense, pointing, gripping, touching his own face. Every hand must have exactly five correct, well-formed fingers — no fused fingers, no extra fingers, no missing fingers.
  I. ONE CLOSE-UP, chest and above, strong emotion — the moment of realisation. It MUST be present; place it in the LEFT or MIDDLE part of this bottom band, well away from the right edge. It must NOT touch, overlap or approach the bottom-right corner of the sheet — that corner and the whole bottom 9% strip must stay plain white.

Every block is titled with a small clean label ABOVE it. ALL NINE blocks must exist and ALL NINE labels must appear EXACTLY ONCE each, spelled EXACTLY as given, and only these nine: THREE-VIEW, SILHOUETTES, EXPRESSIONS 1-8, MICRO-EXPRESSIONS 1-5, HEAD ANGLES 1-4, COSTUME DETAILS 1-4, POSES 1-3, HANDS 1-5, CLOSE-UP. Labels are module names and numbers only; do NOT print the character's name anywhere.

BACKGROUND — ABSOLUTE REQUIREMENT: one COMPLETELY FLAT, UNIFORM, PURE WHITE (#FFFFFF) field covering the whole sheet between and around the blocks. FORBIDDEN: any gradient, vignette, studio falloff, floor, ground plane, horizon, backdrop edge, texture, AND any shadow whatsoever (no cast shadow, no contact shadow, no reflection). The bottom 9% of the sheet — a full-width strip from the 91% line down to the bottom edge — must be left as EMPTY PLAIN WHITE SPACE: no block, no artwork, no panel outline and no text of any kind there.

Clean, orderly, technical reference-sheet layout, thin light dividers allowed between blocks, minimal and calm, no logo, no watermark, no decorative frame, no text beyond the nine module labels.

NEGATIVE: all nine blocks MUST be present — no missing block, no missing CLOSE-UP; no block, artwork or text inside the bottom 9% strip of the sheet; no adult face, no mature features, no plastic skin, no glossy helmet hair, no hair colour change, no eyewear, no beard, no guitar held in both hands, no guitar case in the turnaround, silhouette, expression, micro-expression, head-angle, costume-detail or hand cells (only in the relaxed POSE cell), no extra text or logo anywhere, no saturated or off-palette colour (the violet shoes, the warm-white emblem and the thin gold collar line are the only accents), no realistic five-head, six-head or seven-head proportions, no tall slender fashion figure, no child proportions, no fashion proportions, no deformed hands, no fused fingers, no extra fingers, no duplicated character, no scenery, no watermark.
```

## 四、v10 变更（2026-09-26 · 依 v9 实出结果）

v9 实出后**比 v8 更差**，三项同时退化：

| 缺陷 | 现象 | 归因 |
|---|---|---|
| **画风漂移** | 出图变成**日式动漫平涂插画**（黑色描边、平涂色块），完全脱离 `RENDER_S` 照片级写实档 | v9 在 BAND 2 里**三次**重复 `SEPARATE LABELLED BLOCK`，把任务语义从「角色渲染」带向「图表 / 版面设计」 |
| **比例回飘** | 三视图人物瘦长、头小（约 1:6），v8 的四头身没有保住 | 同上 —— 画风一漂，模型就退回默认人形比例 |
| **缺 HEAD ANGLES 区** | 图上仅 7 个标签（`HEAD ANGLES 1-4` 整区消失） | 每版随机漏一区，本版轮到它 |

**结论与对策**：**回退到 v8 的 BAND 2 措辞**（简洁陈述，不加「独立块」强调），**只保留一处最小补丁** —— D 区补 `a MICRO-EXPRESSION SHEET with its own separate label`。F / H 的 `EXACTLY 4 / 5 … in ONE single row` 与标签句 `ALL NINE labels must appear EXACTLY ONCE each` 属无副作用改动，保留。

**v10 实出结果（2026-09-26 · 第 5 次）**：画风回到写实 3D ✓、底部留空 ✓，但 **标签拼错**（`SILHOUWF` / `MICROW EXPRESSIONS`）、**剪影区重复出现两组**、**比例回飘**（约 1:6）→ 归档。

### 最终交付判定（五版对比）

| 版次 | prompt | 画风 | 比例 | 区数 | 结论 |
|---|---|---|---|---|---|
| v1 | 绿 T 恤旧版 | — | — | — | 废止（旧服装） |
| v2 | v6 | 写实 ✓ | 约 1:5 | **7**（缺 CLOSE-UP） | 归档 |
| v3 | v7 | 写实 ✓ | 约 1:5 | 9 ✓ | 归档（特写压足迹区，不可去水印） |
| **v4** | **v8** | **写实 ✓** | **四头身 ✓** | **8**（缺 MICRO） | ✅ **交付** → `00-角色设定表.png` |
| v5 | v9 | ✗ 动漫平涂 | ✗ 1:6 | 7（缺 HEAD ANGLES） | 归档 |
| v6 | v10 | 写实 ✓ | ✗ 1:6 | 9（标签拼错） | 归档 |

**已知残留瑕疵（已交付版）**：
1. **`MICRO-EXPRESSIONS 1-5` 整区缺失**（图上 8 个标签）—— 五版里每版随机漏一区，属**生成端随机性**，非 prompt 表述问题；微表情的细节查看仍建议走**拆解版**（§10.3）。
2. `HANDS` 实出 4 格（要求 5）。
3. `COSTUME DETAILS` 实出 6 格（要求 4），多出的两格是鞋特写。

**去水印实测（交付版）**：`--method bright` → `mask_px 16429`、**水印区亮笔画 = 0**、`meta_stripped = True`、四角 245/246/247；裁图放大对照确认右下角「AI生成 WORKBUDDY」水印**踪影全无**，且 CLOSE-UP 格未被破坏。框内残余 790 个 `<244` 像素 ＝ 该格自身的深色边框，**非水印残留**。

> **教训（写入评估）**：在「密集设定表」这类**强图式化**任务里，重复强调版面结构词（`SEPARATE … BLOCK`）会**挤掉渲染档约束**，触发画风漂移。**版面约束要一次说清，不重复加码**；渲染档与比例锁则必须在 prompt 前 3 段「站在最前面」。

## 五、v9 变更（2026-09-26 · 依 v8 实出结果 · 已废止）

v8 实出后，**比例终于达标**（主区第 1 人高 408 px、明显四头身矮壮）、**底部留空生效**（足迹区非背景 **7.39%**、`min(RGB)` 中位 **247**；残余只是 CLOSE-UP 格的细边框线 —— 走 `--method bright` 只替换「亮于背景」的水印笔画、可保住深色框线），但**漏区**：

| # | 实测现象（v8 出图） | 证据 | v9 对策 |
|---|---|---|---|
| 1 | **MICRO-EXPRESSIONS 整区缺失** | 图上仅 **8 个标签**（缺 `MICRO-EXPRESSIONS 1-5`）—— 模型把 8 格表情表当成了「表情＋微表情」的全部 | C / D 改为**显式「两个独立带标签的块」**；D 区写 `a SINGLE row of 5 EXTREME CLOSE-UP cells, cropped so tight that only the EYES and the MOUTH are visible and NO shoulders at all` ＋ `must have its OWN label … must NOT be merged into the expression sheet above it` |
| 2 | **HANDS 只画 4 格**（要求 5） | H 区实测少一格 | `EXACTLY 5 cells in ONE SINGLE ROW` |
| 3 | **COSTUME DETAILS 画成 6 格**（要求 4） | F 区实测排成两行 | `EXACTLY 4 square cells in ONE single row` |
| 4 | 标签句不够硬 | 漏区未被阻止 | 改为 `ALL NINE blocks must exist and ALL NINE labels must appear EXACTLY ONCE each` |

> 另记：v8 出图**行占用 37.0 / 41.2 / 52.3 / 47.8 %**（底面不再空）、**列占用 54.1 / 46.7 / 37.0 / 40.6 %** —— 版面填满与底部留空同时达成，v9 保留三带网格与「底部 9% 全宽留空」不动。

## 六、v8 变更（2026-09-26 · 依 v7 实出结果）

v7 实出后，**九区已齐、版面已填满、手部已正常**，但暴露两项：

| # | 实测现象（v7 出图） | 量测证据 | v8 对策 |
|---|---|---|---|
| 1 | **CLOSE-UP 落在右下角**（＝水印足迹区） | 足迹区 `x[1305,1536) y[931,1024)` **非背景占比 42.6%**；16 子块各通道均值极差 **R 160.6 / G 183.3 / B 151.4** → 框内**跨越「深色衣料＋白底」边界**，`flat`（整框电平）与 `bright`（亮笔画）都会留下明显补丁 | ❶ 留空范围由「右下角」改为 **「底部 9% 全宽条」**（下带止于 91% 线）—— 模型对「整条底边留白」的执行力远高于「某个角留白」；❷ `I.` 区加 `must NOT touch, overlap or approach the bottom-right corner` |
| 2 | **比例仍偏瘦长** | 主区第 1 人 `y 6→459`（高 453 px），头约 91 px → 约 **1:5.0**（目标 1:4） | 几何锁之外加**形象表述**：`deliberately drawn as a FOUR-HEADS-TALL storybook figure: count the head four times from the crown down to the soles`；并加兜底句 `If in doubt, make the head LARGER and the legs SHORTER, never the opposite`；NEGATIVE 加 `no realistic five-head, six-head or seven-head proportions` |
| 3 | **服装细节第 3 格画成琴袋** | F 区第 3 格应为「左胸拨片」，实测为琴袋特写 | `F.3` 改写为 `a tight close-up of the WARM-WHITE GUITAR-PICK EMBLEM on the left chest (NOT the guitar case)` |

> 另记：v7 出图**背景 246–247 稳定、四列占用 94.8 / 94.2 / 94.6 / 82.9 %** —— 版面填满这条已达标，v8 保留三带网格不动。

## 七、v7 变更（2026-09-26 · 依 v6 实出结果）

v6 首次实出 `1536×1024` 一张，**服装 / 配色 / 道具 / 底色 / 足迹区全部达标**，但脚本量测 + 看图暴露三处版面级缺陷：

| # | 实测现象（v6 出图） | 量测证据 | v7 对策 |
|---|---|---|---|
| 1 | **右侧约 1/4 整片空白** | 画面切 4 列，第 4 列 `x[1152,1536)` 占用仅 **0.7%** | 版面改为**三带网格**并写死各带百分比；加「除留空处外不得有空白列／空白角」 |
| 2 | **CLOSE-UP 区整区消失** | 图上只有 **8 个标签**，缺 `CLOSE-UP` | 版面 `I.` 区写 `It MUST be present`；NEGATIVE 首条写 `no missing CLOSE-UP` |
| 3 | **手部手指黏连畸形** | HANDS 区第 2 格手指融合 | `H.` 区写 `exactly five correct, well-formed fingers — no fused fingers…` |
| 4 | 主区比例可再「头大」 | 主区人高 459 px、头约 1/4.5 | BODY 段补 `must read SHORT and COMPACT — a BIG head…NOT a tall slender boy` |

## 八、v6 变更（2026-09-26）

1. **骨架对齐 §8.2 的七段**：v5 的段落是「抬头 / CHARACTER / HAIR / OUTFIT / SHEET LAYOUT / BACKGROUND / NEGATIVE」——`CHARACTER` 与 `HAIR` 被拆成两段（§8.2 视为**一段**「角色（头部）」），而「身体（比例）」在 v5 里**混在 OUTFIT 段末尾**。v6 按七段重排：**角色（头部）合并、身体独立成段**。
2. **比例升级为几何锁**：v5 在 OUTFIT 段里写 `head-to-body ratio about 1:7 (head roughly 14% of total height)` —— 这正是**被实测证明会飘成瘦长**的写法。v6 改为独立的 `BODY — … PROPORTION LOCK …`，并把 `no big-head` 从 NEGATIVE 里**删掉**（v5 的自相矛盾：一边要求头略大、一边禁止大头）。
3. **修三处自相矛盾**（v5 遗留）：① 特写位置（v5 正文说改左下、prompt 里仍写 BOTTOM RIGHT → 改 BOTTOM-LEFT，规格 §10.1 表格同步）；② `no big-head` → `no oversized head beyond the stated proportion lock`；③ 右下留空未给范围 → 写死**右下角 15% 宽 × 9% 高**。
4. **主区不混特写**（§10.2 硬约束，v5 未写进 prompt）：`A.` 区补 `must contain ONLY those four full-body views`。
5. **九个标签词写全**：v5 只在文档正文列了短标签，prompt 里仍是长标签且 `A.` 区缺标签 → v6 把九个标签词**写进 prompt** 并加 `spelled EXACTLY as given`。
6. **道具口径统一**：`G.` 区由「RELAXED cell only, **may** be slung」改为 `the slim guitar case **is** slung`（与 `character.md`「吉他尽量跟随」定稿一致）。

## 九、v5 / v4 / v3 / v2 变更（沿革）

- **v5** —— 紫卫衣**左胸上方**加一枚 **实心小拨片**（圆角三角形、暖白 `#FAF8FF`、单色实心、无描边、约掌心 1/6）。选它的理由与四条判据见规格正本 **§11**。
- **v4** —— **斜挎书包 → 吉他**：琴袋（深墨 `#1C1335`）**背在身后、斜挎带横过胸前**（书包废止）；比例口径改为「用户喜欢 `_archived-v1/01-主身份展示-v1.png` 的观感」＝ 头略大、身紧凑、腿较短、四肢细。
- **v3** —— 服装整套重设计，**全部落锁定色板**（紫卫衣 / 暖白内搭 / 深炭灰工装裤 / 锦紫帆布鞋 / 领口一线金 / 深墨发）。**废止绿色 T 恤 ＋ `D G &` 字母印花**（既与紫鞋撞色，又属「设计感装饰」、写实档显成贴图）。
- **v2** —— ① **右下留空**：v1 把「特写」放右下，而**生成端水印恒定在右下角** —— 实测足迹区 x[1305,1536) y[931,1024) 内 **43% 是画面**（bg 中位数 122），任何重建法都会在特写上留补丁 → 特写改左下。② **标签词简化**：v1 的长句标签被拼成乱码（`A. MIGLEET` / `E. EIGHT EIGHT: GEHSTOSSHEET`…）→ 只给短词 + 区间并要求逐字照拼。

## 十、实测与验收

**出图参数**：`ImageGen` · `1536×1024` · `quality=high` · `footnote` **不传** · ⛔ **一次一张**（并行会让 `output_dir` 串目录）。

**出图后（必做）**：
1. 去水印 —— 走仓内正本 `demini/scripts/watermark.py`：框内干净走 `--method flat`、框内含标签走 `--method bright`；再 `--scan-only` 复查无 `eXIf`。
2. 抠底阈值取 **`<244`**（实测背景均一 247，不是 255）。

**验收判据**：
- 九区齐全（**九格标签一个不少**）、主区最大 ｜ 剪影为纯黑无内部细节 ｜ 四视图比例一致（**约四头身**）｜ **紫色帆布鞋看得见** ｜ 左胸拨片在（且只在左胸）｜ 九格一致性（同脸/同发/同衣）｜ **底部 9% 整条全宽纯白** ｜ 特写在下带左／中部且不碰右下角 ｜ 手部五指正常 ｜ 九个标签逐字正确 ｜ 去水印三项复查（§7）。

**量测脚本口径**：把画面切 4×4 网格，逐格统计「非背景（`min(RGB) < 244`）占比」。**底行四格**应全部接近 0（底部留空生效）；**其余各列**应 > 5%（版面填满）。

**图层一览（本角色）**：

| 文件 | 来源 | 状态 |
|---|---|---|
| **`00-角色设定表.png`** | **v8 prompt 实出（已去水印）** | ✅ **交付**：写实 3D ／ 四头身 ／ 八区 ／ 底部留空 |
| `_archived-v1/00-角色设定表（绿T恤版·已废止）.png` | v5 之前 | 旧服装，废止 |
| `_archived-v1/00-角色设定表-v1（右侧大片空白·缺CLOSE-UP·手部畸形）.png` | v6 prompt | 右侧 1/4 空白 ＋ 缺 CLOSE-UP |
| `_archived-v1/00-角色设定表-v2（特写落右下角·不可去水印）.png` | v7 prompt | 特写压住水印足迹区 |
| `_archived-v1/00-角色设定表-v3（画风漂成动漫·缺HEAD ANGLES）.png` | v9 prompt | 画风漂成动漫平涂 |
| `_archived-v1/00-角色设定表-v4（标签拼错·剪影重复·比例回飘）.png` | v10 prompt | 标签拼错 ＋ 剪影重复 |

> **归档图元数据**：本轮新出的 4 张归档图（v1–v4）均已 `png_strip()` 剥除 `eXIf`（实测各 1901 / 1993 / 1991 / 1995 B，含 `TC260PG`），复查 `有eXIf: False`。
