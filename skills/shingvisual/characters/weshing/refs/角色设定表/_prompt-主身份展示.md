# 出图 prompt · 主身份展示（悟为行师父 weshing）

> **归属**：`shingvisual/characters/weshing/` 角色包 · 设定表**模块 3「主身份展示」**
> **规格正本**：`shingvisual/references/character-sheet-spec.md` §8（共享模板 + 参数 + 实测纪律 + **§8.5 以已有成图为蓝本重出**）
> **产出**：`refs/角色设定表/01-主身份展示.png`
> **版本**：**v4**（2026-09-26）—— 用户要求「显出师徒合图那种**偏卡通**的气质」；v3 已归档
> **定稿指纹（本次实出所用 · 勿手改）**：prompt 代码块 **10 段 / 5555 字符**，`md5` = `c7e02e485e456d226be7a55de5ea9e99`。此段即 2026-09-26 实出满意版的原文；若被改动，md5 会变。

## 服装套系（2026-09-27 · 图生图换装 · 共享法见 spec §8.8）

> **方法**：图生图换装 —— `ImageGen` `image1` ＝ 本角色现行 `01-主身份展示.png`，`input_fidelity=high`，`1536×1024`，`quality=high`，一次一张。KEEP/NEG 骨架按 spec §8.8；**本角色 KEEP 专属：两鬓霜白、虎背厚肩、粗大双手、腰间钥匙串（换装后仍外露挂腰间）**。

| 套名 | 文件 | 服装 | 状态 |
|---|---|---|---|
| 基础款 | `01-主身份展示.png` | 深松墨绿交领袍 + 腰束带（金线）+ 钥匙串皮袋 + 深色裤 + 牛皮短靴 | ✅ 现行（v4 文生图） |
| 运动款 | `01-主身份展示-运动款.png` | 深松墨绿拉链运动夹克（重磅棉感）+ 暖白内领一线 + 炭灰束脚运动裤 + 棕色皮面训练鞋 + 钥匙串外露 | ✅ 2026-09-27 实出（图生图） |
| 冬季款 | `01-主身份展示-冬季款.png` | 深松墨绿短款羽绒服 + 暖白高领毛衣 + 炭灰冬裤 + 棕色皮靴 + 钥匙串外露 | ✅ 2026-09-27 实出（图生图） |

**实测**：两套鬓白/厚肩/粗手/钥匙串全部锁住 ✓，双手空、无工具 ✓，无品牌勾 ✓，足迹区 `flat` 一次过、eXIf 剥净 ✓。
**服装段原文**（拼进 §8.8 骨架即可复现）：

```text
[运动款 TOP] DEEP PINE-GREEN #123A2E zip-up athletic TRACK JACKET in heavyweight cotton, broad relaxed fit through the shoulders, sleeves pushed up to the forearms; WARM-WHITE #FAF8FF crew-neck undershirt shows as one narrow line at the collar.
[运动款 TROUSERS] DEEP CHARCOAL #4b4a46 athletic JOGGER sweatpants, relaxed thigh, tapered lower leg with ribbed ankle cuffs.
[运动款 SHOES] DARK BROWN #4A3B2A leather LOW-TOP athletic TRAINERS, sturdy soles, flat laces; COMPLETELY UNBRANDED. The key ring stays hanging at his waist over the trousers waistband.
[冬季款 OUTER] DEEP PINE-GREEN #123A2E thick quilted winter JACKET, short padded coat ending at the hip, stand collar, front zipper (NO hood, NO fur).
[冬季款 UNDER] WARM-WHITE #FAF8FF ribbed TURTLENECK sweater showing above the jacket collar.
[冬季款 TROUSERS] DEEP CHARCOAL #4b4a46 straight winter trousers in thicker fabric, gently tapered, plain hems.
[冬季款 SHOES] DARK BROWN #4A3B2A leather winter BOOTS with sturdy soles; COMPLETELY UNBRANDED. The key ring stays hanging at his waist outside the jacket.
```

## 参数

| 项 | 值 |
|---|---|
| 工具 / 尺寸 / 质量 | `ImageGen` · `1536×1024` · `quality=high` |
| `footnote` | **不传**（⛔ 不额外加水印） |
| 并发 | ⛔ **一次一张** —— 实测并行调用时 `output_dir` **会串目录** |
| **图生图（重要）** | ⛔ **当前不可用**：传 `image1` 走 `hunyuan-image-v2.0-general-edit-ioa`，实测报 **`only available for authorized users`**。故一律走「文生图 ＋ 以成图为蓝本的措辞」（见 §8.5）。> **2026-09-27 更正**：图生图**已恢复可用**（悟小宝运动款/冬季款两次实测成功，`image1` + `input_fidelity=high`，见 spec §8.8）——上行记录过时，升版轮改为「服装套系优先走图生图」。
| 出图后（**必做**） | `demini/scripts/watermark.py`：**先量足迹区** —— 本版框内干净 → `--method flat`（残留恒 0）；再 `--scan-only` 复查无 `eXIf` |
| 背景电平 | 实测 246–252 不稳定 → 抠底阈值取 **`<244`** |

## prompt（v4 · 直接复制）

```text
CHARACTER SHEET — module 3 "main identity display": a FOUR-VIEW FULL-BODY TURNAROUND of ONE single character.

RENDERING: cinematic film-grade lighting, clean believable cloth / leather / metal materials, soft matte shading, extremely high detail.
CHARACTER DESIGN: STYLISED, in the manner of a warm high-end CG ANIMATED FILM — softly rounded volumes, gently simplified smooth planes (NOT photographic), smooth curving smile lines, matte softly shaded surfaces with NO photographic pore or micro-wrinkle detail. The surfaces are SMOOTH and SIMPLIFIED the way an animated-film character is modelled. This is an animated-film character, not a documentary portrait — but its PROPORTIONS remain those of a normal adult human, and its EYES and EARS stay true to life.

CRITICAL — PROPORTIONS STAY REALISTIC: the head is about ONE SIXTH of the total standing height. Count it on the scale bar: the bar beside him has 6.2 ticks from the ground to the top of his head, so his head must occupy about ONE of those ticks. Do NOT enlarge the head, do NOT enlarge the ears, do NOT enlarge the eyes, do NOT shorten the body, do NOT make a big-headed doll.

CHARACTER — a solidly built middle-aged Chinese man, a dependable craftsman-teacher with a genial, warm, slightly sheepish grin — kind and approachable, NOT stern, NOT fierce, NOT fat. Dark ink short neat hair, clean and not frizzy, NOT bald; the temples are silver-grey with a soft boundary against the dark top. Thick straight eyebrows, relaxed, never angry. Medium eyes, warm and open with a calm kind gaze — small to medium in size, absolutely NOT big round wide-open cartoon eyes. A fairly lean weathered face with a firm square jaw and hollow cheeks — NOT round, NOT chubby, NOT a plump friendly-uncle face. A soft rounded nose. Mouth closed with the corners turned up in a warm smile. No beard, or only very short stubble. Thick ears close against the head, NOT sticking out. Warm white skin, sun-weathered, smooth and softly shaded in the animated-film way. VERY LARGE hands with prominent knuckles, thick palms and visible calluses.

BODY — a VERY broad, thick back and shoulders so that from the front he reads like a tree stump; he is BROAD and THICK-BONED and quite heavy in the shoulders and arms, but he is NOT fat — NO pot belly, NO round torso, NO soft middle; a compact, hard, middle-aged working build. Both feet and both shoes fully visible.

COSTUME — a deep pine-green workrobe of washed, matt natural fabric with visible weave and creases, cut in the traditional CROSS-COLLAR (left-over-right) style with WIDE loose sleeves; the two collar edges are trimmed in PALE WARM-WHITE fabric — they are NOT gold, there is NO gold anywhere on the collar or the cuffs or the hem; the inner collar shows one line of the same pale warm-white. GOLD appears ONLY as ONE single ring on the waist sash and NOWHERE else. A WIDE woven cloth sash is wound twice around the waist with a hanging knot; a small worn leather pouch hangs on the sash at his side; a PRONOUNCED bunch of old keys on a metal ring hangs from the sash — slightly oversized, the metal glinting. The sleeves are rolled up at the forearms showing a pale inner lining and an old scar across the webbing of the left thumb. The robe falls below the knee; dark trousers below; worn dark leather short boots with a slanted wear mark at the heel. His hands are EMPTY and relaxed at his sides — NO tool, NO bag, NO prop of any kind.

LAYOUT: four full-body views of the SAME character at the SAME scale, evenly spaced left to right, in this exact order: FRONT, THREE-QUARTER, SIDE, BACK. All four labels must sit INSIDE THE TOP 8% BAND of the image, in clean small English capitals, each centred above its own figure — labels must NOT be at the bottom. Identical pose, identical expression, identical proportions in all four views. To the left of the FRONT view, a thin vertical scale bar with tick marks, each tick equal to one head height, 6.2 ticks total — the top of his head must reach the top tick.

BACKGROUND — ABSOLUTE REQUIREMENT: one COMPLETELY FLAT, UNIFORM, PURE WHITE (#FFFFFF) field covering the whole frame. FORBIDDEN: any gradient, vignette, studio falloff, floor, ground plane, horizon, backdrop edge, texture, AND any shadow whatsoever (no cast shadow under the feet, no contact shadow, no reflection). Perfectly even from edge to edge and corner to corner. Both feet and both shoes fully visible and clearly outlined so they do NOT disappear into the white. The bottom 12% of the image must be COMPLETELY EMPTY plain background — no text, no divider, no artwork — and the bottom-right corner must stay empty.

Clean technical reference-sheet layout, minimal and orderly, no logo, no watermark, no decorative frame, no extra text beyond the four view labels.

NEGATIVE: no oversized head, no big-head, no chibi, no doll proportions, no big round wide-open eyes, no cartoon saucer eyes, no enlarged or flaring ears, no fat body, no pot belly, no round chubby face, no plump cheeks, no double chin, no bald head, no stern or fierce face, no beard, no photographic pore detail, no fine micro-wrinkles, no flat 2D illustration, no cel shading, no anime, no modern clothing, no gold on the collar, no gold on the cuffs, no gold on the hem, no gold except the single waist-sash ring, no narrow or short sleeves, no sleeveless, no tool or object of any kind in the hands, no other people, no saturated or off-palette colour, no child proportions, no deformed hands, no extra fingers, no duplicated character, no scenery, no watermark.
```

## v4 变更（2026-09-26 · 用户要求「偏卡通」）

**用户原话**：「悟为行要能显出师徒合图那种偏卡通的气质才好呢」。

改法与神坦**同配方**（详见 `titan/refs/角色设定表/_prompt-主身份展示.md` 的 v4 段与规格 §8.5）：

1. **渲染与造型拆两段** —— `RENDERING:`（材质光影）＋ `CHARACTER DESIGN: STYLISED … CG ANIMATED FILM`（造型）分开声明；中间插 `CRITICAL — PROPORTIONS STAY REALISTIC`。直接写 `stylised animated-film character` 会把**比例一起带走**。
2. **刻度自一致** —— `the bar beside him has 6.2 ticks … his head must occupy about ONE of those ticks`。
3. **逐项点名收小五官** —— `do NOT enlarge the head / the ears / the eyes`；眼睛写 `small to medium … NOT big round wide-open cartoon eyes`；耳朵写 `close against the head, NOT sticking out`。
4. **保温和憨厚** —— 保留 v3 的 `genial, warm, slightly sheepish grin — kind and approachable, NOT stern, NOT fierce, NOT fat`（去硬汉凶相是 v3 的成果）。

**实测结果**：✅ 圆润卡通的憨厚笑容（与合图气质一致）、比例正常、不胖而厚实、鬓角霜白、交领宽袖绿袍 ＋ **暖白内领**（无金）、**金仅腰间一圈**、皮袋 ＋ 铜环钥匙串、卷袖露暖白内衬与虎口旧疤、旧皮靴后跟斜口、四视图一致、**四个标签全对**、足迹区干净（`flat` 一次过）。
**残留瑕疵**：额头皱纹略多（中年感偏足）、体型比合图略瘦一档。

## v3 变更（2026-09-26 · 用户指定「以师徒合图中的悟为行（绿袍者）为准」）

**共出 3 版择优**：v3a 气质对了但**体型偏胖** → v3b 体型修好但**领口误加金 V 滚边**（与「金仅腰间一圈」冲突）＋ 标签拼错（`THHEE`／两个 `SIDE`）→ **v3 采用**。

| v2 的病症 | 证据 | v3 对策 |
|---|---|---|
| **气质不对：硬汉凶相** | v2 出图是"严厉硬汉"，而合图里是**憨厚温和**的中年师父 | 首句改为 `a dependable craftsman-teacher with a genial, faintly sheepish smile — NOT a stern, tough or fierce-looking man` |
| 脸偏胖／偏瘦长不稳 | v3a 偏胖 | `a fairly LEAN, weathered face with a firm square jaw and hollow cheeks` ＋ `BROAD and THICK-BONED … but NOT fat — NO pot belly` |
| **服装款式错**：v2 为窄袖短打 | 与合图的**交领宽袖长袍**不符 | 改为 `CROSS-COLLAR (left-over-right) style with WIDE loose sleeves` ＋ `The robe falls below the knee` |
| **误加金边（v3b 踩到）** | 合图领口那道浅色是**暖白内领**，不是金 | `the two collar edges are trimmed in PALE WARM-WHITE fabric — they are NOT gold` ＋ NEG 逐项堵漏 |
| 腰间细节不足 | 合图里有**皮袋**与放大版钥匙串 | 补 `a small worn leather pouch hangs on the sash at his side`（⚠️ **皮袋是 v3 新增元素，`character.md` 尚未登记，待用户确认是否入册**） |

## v2 变更（2026-09-26）

1. **虎背厚肩**：`VERY broad thick back and shoulders … reads like a tree stump`
2. **粗大双手 + 手腕旧疤**
3. **钥匙串升为标志物**：`PROMINENT … slightly oversized with the metal glinting`
4. **鬓角霜白分界** ＋ **标签硬化**（`INSIDE THE TOP 8% BAND`）

## 实测要点（本角色）

- 比例锚点写在 `character.md`（数值出处见 `shingip`）；出图靠**几何形象 + 刻度自一致**。
- 本角色的「厚实」要写成 `BROAD and THICK-BONED … NOT fat` —— **「厚」与「胖」在生成端只差一个否定项**。
- 配色一律取 `character.md`「色值锁定」行；金线位次以 `shingip` 速查表为准（本角色：**仅腰间**）。
- 主身份展示**一律无手持道具**（道具归设定表模块 10）。

> ⚠️ **2026-09-27 用户清理**：下表所列 `_archived-v1/` 归档图**已全部实际删除**、不可回退；
> 现存归档以 `_archived-v1/_README.md` 为准。

## 图层一览

| 文件 | 来源 | 状态 |
|---|---|---|
| **`01-主身份展示.png`** | **v4（文生图；已去水印）** | ✅ 当前 |
| `_archived-v1/01-主身份展示-v1.png` | v1 | 归档 |
| `_archived-v1/01-主身份展示-v2（硬汉凶相·窄袖短打）.png` | v2 | 归档 |
| `_archived-v1/01-主身份展示-v3a（体型偏胖·弃用）.png` | v3 候选 | 归档 |
| `_archived-v1/01-主身份展示-v3b（领口误加金边·标签错）.png` | v3 候选 | 归档 |
| `_archived-v1/01-主身份展示-v3（写实·卡通弱）.png` | v3 | 归档 |
