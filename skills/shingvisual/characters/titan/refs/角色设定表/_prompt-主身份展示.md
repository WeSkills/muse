# 出图 prompt · 主身份展示（神坦祖师 titan）

> **归属**：`shingvisual/characters/titan/` 角色包 · 设定表**模块 3「主身份展示」**
> **规格正本**：`shingvisual/references/character-sheet-spec.md` §8（共享模板 + 参数 + 实测纪律 + **§8.5 以已有成图为蓝本重出**）
> **产出**：`refs/角色设定表/01-主身份展示.png`
> **版本**：**v5**（2026-09-26）—— 鞋回归「白色云履（金边）」（用户拍板方案 A；根因＝shingip 色板唯独缺神坦鞋色条目，prompt 自 v2 合图起误用深色布鞋）。v4 已归档
> **定稿指纹（本次实出所用 · 勿手改）**：主 prompt 代码块 **10 段 / 5099 字符**，`md5` = `9d6281cc0e5895f3d4157f5c7c805287`。此段即当前版实出原文；若被改动，md5 会变。

## 服装套系（2026-09-27 · 图生图换装 · 共享法见 spec §8.8）

> **方法**：图生图换装 —— `ImageGen` `image1` ＝ 本角色现行 `01-主身份展示.png`，`input_fidelity=high`，`1536×1024`，`quality=high`，一次一张。KEEP/NEG 骨架按 spec §8.8；**本角色 KEEP 专属：光头（白发状态随底图）、长白须、白眉外扬、垂肩耳**。

| 套名 | 文件 | 服装 | 状态 |
|---|---|---|---|
| 基础款 | `01-主身份展示.png` | 深夜紫道袍（领口双 V 金线 + 袖口/下摆金线）+ 白云履金边 | ✅ 现行（v5 文生图） |
| 运动款 | `01-主身份展示-运动款.png` | 经典紫立领拉链练功外套（领口双金线）+ 炭灰灯笼练功裤 + 白鞋金边 | ✅ 2026-09-27 实出（图生图） |
| 冬季款 | `01-主身份展示-冬季款.png` | 深夜紫长款棉袍外套（立领双金线 + 袖口金线）+ 经典紫高领内搭 + 炭灰冬裤 + 白棉鞋金边 | ✅ 2026-09-27 实出（图生图） |

**实测**：两套光头/白须/白眉/垂肩耳全部锁住 ✓，双手空、无禅杖佛珠 ✓，无品牌勾 ✓，足迹区 `flat` 一次过、eXIf 剥净 ✓。
**服装段原文**（拼进 §8.8 骨架即可复现）：

```text
[运动款 TOP] CLASSIC-VIOLET #3B2575 stand-collar zip-up PRACTICE JACKET (martial-arts morning-exercise style), relaxed fit, ribbed cuffs and hem; TWO PARALLEL thin GOLD #C9A96E stitch lines along the stand collar.
[运动款 TROUSERS] DEEP CHARCOAL #4b4a46 loose practice trousers with gathered ankle cuffs.
[运动款 SHOES] WHITE #FAF8FF flat cloth-style SNEAKERS with a thin GOLD #C9A96E trim line; COMPLETELY UNBRANDED.
[冬季款 OUTER] long DEEP NIGHT-PURPLE #0F0B2C quilted winter ROBE-COAT, mid-calf, mandarin collar with TWO PARALLEL thin GOLD #C9A96E stitch lines; thin GOLD trim at each cuff; front fastening.
[冬季款 UNDER] CLASSIC-VIOLET #3B2575 ribbed TURTLENECK sweater showing above the coat collar.
[冬季款 TROUSERS] DEEP CHARCOAL #4b4a46 loose winter trousers.
[冬季款 SHOES] WHITE #FAF8FF padded winter SHOES with a thin GOLD #C9A96E trim line; COMPLETELY UNBRANDED.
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

## prompt（**v5** · 直接复制 · 当前定稿）

```text
CHARACTER SHEET — module 3 "main identity display": a FOUR-VIEW FULL-BODY TURNAROUND of ONE single character.

RENDERING: cinematic film-grade lighting, clean believable cloth and metal materials, soft matte shading, extremely high detail.
CHARACTER DESIGN: STYLISED, in the manner of a warm high-end CG ANIMATED FILM — softly rounded volumes, gently simplified smooth planes (NOT photographic), smooth curving smile lines, matte softly shaded surfaces with NO photographic pore or micro-wrinkle detail. The surfaces are SMOOTH and SIMPLIFIED the way an animated-film character is modelled. This is an animated-film character, not a documentary portrait — but its PROPORTIONS remain those of a normal adult human, and its EYES and EARS stay true to life.

CRITICAL — PROPORTIONS STAY REALISTIC: the head is about ONE SIXTH of the total standing height. Count it on the scale bar: the bar beside him has 6.5 ticks from the ground to the top of his head, so his head must occupy about ONE of those ticks. Do NOT enlarge the head, do NOT enlarge the ears, do NOT enlarge the eyes, do NOT shorten the body, do NOT make a big-headed doll.

CHARACTER — an ANCIENT Chinese master, a very old man, warm and gentle, with a serene and kindly smile. COMPLETELY BALD head with a smooth domed scalp and one soft arc of highlight; short white stubble remains around the sides and the nape. Long white eyebrows, wispy, overhanging slightly at the outer ends. WARM EYES GENTLY NARROWED AND HALF-CLOSED in a kindly smile, with softly curved lids and smooth curving smile lines at the corners — SMALL to MEDIUM in size, absolutely NOT big round wide-open cartoon eyes. A soft rounded nose. Mouth closed in a gentle smile, framed by a FULL, thick, well-kept WHITE BEARD and moustache that reaches past the chest, soft and slightly flaring outward. Rounded cheeks with a gentle sag under the jaw. He reads as OLD through FORM and SILHOUETTE — the bald crown, the white brows and beard, the soft sagging contour, a faint forward stoop of the shoulders — not through photographic wrinkle detail. Ears SMALL to normal in size, close against the head, softly rounded, with long earlobes — NOT enlarged, NOT sticking out.

BODY — a sturdy, dignified old man, broad but not heavy; his back is still straight, upright like a bell; aged but NOT frail. Both feet and both shoes fully visible.

COSTUME — a muted WARM VIOLET-PURPLE robe of soft, worn, matt natural fabric with visible weave and creases; GOLD appears in exactly three places and must read at a glance: (1) the cross-over collar as TWO CLEARLY PARALLEL WIDE V-STRIPES, (2) a single gold band on each cuff, (3) a single gold band on the hem; the collar crosses left-over-right in the traditional way; a matching soft cloth sash tied at the waist with a simple knot; the sleeves are WIDE and loose, not narrow. White cloth cloud-shoes with a THIN GOLD trim along the edges — clearly outlined against the white background so they do not disappear. His hands are EMPTY and relaxed, held naturally — NO scroll, NO book, NO staff, NO rosary, NO fan, NO prop of any kind.

LAYOUT: four full-body views of the SAME character at the SAME scale, evenly spaced left to right: FRONT, 3/4, SIDE, BACK. All four labels must sit INSIDE THE TOP 8% BAND of the image, in clean small English capitals, each centred above its own figure — labels must NOT be at the bottom. Identical pose, identical expression, identical proportions in all four views. To the left of the FRONT view, a thin vertical scale bar with tick marks, each tick equal to one head height, 6.5 ticks total — the top of his head must reach the top tick.

BACKGROUND — ABSOLUTE REQUIREMENT: one COMPLETELY FLAT, UNIFORM, PURE WHITE (#FFFFFF) field covering the whole frame. FORBIDDEN: any gradient, vignette, studio falloff, floor, ground plane, horizon, backdrop edge, texture, AND any shadow whatsoever (no cast shadow under the feet, no contact shadow, no reflection). Perfectly even from edge to edge and corner to corner. Both feet and both shoes fully visible and clearly outlined so they do NOT disappear into the white. The bottom 12% of the image must be COMPLETELY EMPTY plain background — no text, no divider, no artwork — and the bottom-right corner must stay empty.

Clean technical reference-sheet layout, minimal and orderly, no logo, no watermark, no decorative frame, no extra text beyond the four view labels.

NEGATIVE: no oversized head, no big-head, no chibi, no doll proportions, no big round wide-open eyes, no cartoon saucer eyes, no enlarged or flaring ears, no hollow gaunt cheeks, no sunken face, no age spots, no photographic pore detail, no fine micro-wrinkles, no flat 2D illustration, no cel shading, no anime, no young face, no hair on top of the head, no wig, no thin scraggly beard, no short beard, no modern clothing, no gold except collar / cuffs / hem, no prop or object of any kind in the hands, no stone seat, no chair, no furniture, no other people, no saturated or off-palette colour, no deformed hands, no extra fingers, no duplicated character, no scenery, no watermark.
```

## v5 变更（2026-09-26 · 鞋回归「白色云履（金边）」＋ 左下杂字抹白）

**用户**：「神坦 为啥会穿个皮鞋呢，查看 shingip 设定」。查证：**shingip 色板唯独没有神坦的鞋色条目**（其它三角色都有）——权威缺位；`character.md` 三处写「白色云履 `#FAF8FF`（金边）」而 prompt 自 v2 合图起一直 `simple flat dark cloth shoes`；v4 皮克斯材质把「深色布鞋」渲染成**深棕厚底皮革鞋**（用户看到的就是它）。**用户拍板方案 A**：回归原设定。
- prompt 鞋句 → `White cloth cloud-shoes with a THIN GOLD trim along the edges — clearly outlined against the white background`；NEG 补 `no dark shoes / no leather shoes`
- shingip 色板补一行「云履白（金边）＝暖白，用途：神坦鞋色」（色值以 shingip 色板为准，此处不复述）
**实测**：白履金边四视图清晰可见 ✓（金边解决了白底可见性）；比例稳定 ✓；**左下角两行杂散灰字**（NEG 未拦住的生成噪点，y[900,984] x[27,376]）→ 定位后整矩形填 247 抹白（残留 0）。
**⚠️ 事故与重出（同日）**：v5 首次实出后做「脚底清影」时发生**误伤**——清影脚本用「深色(<200)像素」定位人物最低点，而白履不是深色，整双鞋落在清扫区，FRONT 视图鞋底被整块抹成背景白（用户发现）。损伤图已归档 `01-主身份展示-v5（清影误伤·FRONT鞋残）.png`。**修复＝同 prompt 重出**（指纹 `9d6281cc…` 未变），且本次**放弃清影**——量测确认脚底以下最暗仅比背景深 7 级（背景自然渐变，非接触影，视觉不可见），白履不可清也不需清。**教训（并入 §8.7 第 4 条执行链）**：清影的"人物最低点"必须用**与背景的色差**检测（任何非背景，含浅色鞋），绝不能用"深色"检测；清影后必须**放大逐一目测每个视图的鞋部**——缩略拼图看不出来。

## v4 变更（2026-09-26 · 用户要求「偏卡通」＋「更老」）

**用户原话**：「悟为行要能显出师徒合图那种偏卡通的气质才好呢，神坦也一样（看着有点年轻），再重做这两个」。

v4 **连出 5 版**才定稿，过程本身就是结论 —— **「卡通气质」与「比例正确」在生成端是一对张力**：

| 版 | 做法 | 结果 |
|---|---|---|
| v4a | 整段改成 `STYLISED 3D ANIMATED-FILM ... Pixar/DreamWorks` | 卡通味最足，但**头变大、耳朵张开、全部闭眼** → 归档 |
| v4b | 在 v4a 基础加强「更老」：`hollow sunken cheeks / age spots / papery skin` | **老过头**（干瘪老农），且头更大、标签拼错 `3IDE` → 归档 |
| v4c | 改混合措辞：`RENDERING: photorealistic` ＋ `DESIGN: STYLISED`，加比例段 | **比例对了、年龄够了**，但卡通味偏弱 → 归档 |
| v4d | 在 v4c 基础上再加强 `STRONGLY STYLISED` | 卡通味回来了，但**头又变大、耳朵张开、眼睛瞪成卡通大眼** → 归档 |
| **v4（采用）** | v4d 的卡通强度 ＋ **对眼睛／耳朵逐项点名收小** ＋ 半闭慈祥眼 | ✅ 全部达标 |

**三条可复用规律（已写入 `character-sheet-spec.md` §8.5）**：

1. **把「渲染」与「造型」拆成两段写**：`RENDERING:`（材质/光影）与 `CHARACTER DESIGN:`（造型风格）各起一段，中间插一段 `CRITICAL — PROPORTIONS STAY REALISTIC`。直接写 `stylised animated-film character` 会把**比例一起带走**（模型把 stylised 理解为"大卡通头"）。
2. **用刻度尺做「自一致约束」**：`the bar beside him has 6.5 ticks … his head must occupy about ONE of those ticks` —— 让模型对**自己画出来的比例尺**负责，比单纯写比例数字有效。
3. **`stylised` 会顺带放大五官**，必须**逐个点名并给尺寸**：`do NOT enlarge the head / the ears / the eyes`，并在 CHARACTER 段把眼睛写成 `SMALL to MEDIUM … absolutely NOT big round wide-open cartoon eyes`、耳朵写成 `SMALL to normal … close against the head, NOT sticking out`。
4. **「老」要靠 FORM 与 SILHOUETTE，不靠皱纹**：写 `he reads as OLD through FORM and SILHOUETTE — the bald crown, the white brows and beard, the soft sagging contour — not through photographic wrinkle detail`。否则模型会走"干瘪 + 老年斑"那条路（v4b 的教训），既显老又失去卡通的血色感。

## v3 变更（2026-09-26 · 用户指定「以师徒合图中的神坦为准」）

| v2 的病症 | 证据 | v3 对策 |
|---|---|---|
| **头过大、成卡通** | v2 出图头约占全身 **1/3** | 加 `the head is about ONE SIXTH … NOT a big head, NOT chibi, NOT a stylised caricature` |
| **耳朵夸张到畸形** | v2 那句 `EXAGGERATE beyond a real person's` 是根因 —— 出图成了**巨型招风耳** | 改为 `fairly large with clearly DROOPING earlobes, but wholly NATURAL and anatomically believable`；NEG 增 `no huge or flaring ears` |
| 神情偏怪诞 | 脸庞偏"古装卡通老头" | 首句加 `WARM and GENTLE, with a faint benevolent smile` |
| 袍色偏冷 | v2 措辞 `deep night-purple`（渲染偏蓝紫） | 改为 `muted WARM VIOLET-PURPLE … soft, worn`（对齐合图的暖紫观感）；**注**：`character.md` 的固有色仍为深夜紫 `#0F0B2C`，此处只描述渲染观感 |
| 袖型未定 | 合图为宽袖 | 补 `the sleeves are WIDE and loose, not narrow` |

## v2 变更（2026-09-26）

1. **圆颅**：`ROUND FULL cranium carrying one clean arc of highlight`
2. **白眉外扬**：眉梢 `WELL PAST the outer eye corners and flaring up-and-outward`
3. **耳垂垂肩**：`earlobes hanging distinctly toward the collarbones` + `EXAGGERATE beyond a real person's`（**该句在 v3 已判定为"耳朵畸形"的根因，已删除**）
4. **双 V 金线** ＋ **标签硬化**（`INSIDE THE TOP 8% BAND`）

## 实测要点（本角色）

- 比例锚点写在 `character.md`（数值出处见 `shingip`）；但出图靠**几何形象 + 刻度自一致**，不靠数字。
- **`EXAGGERATE` 这类"整脸尺度"的夸张词会连带放大比例与结构** —— 夸张必须限定在"某一部位"，并用 `NATURAL and anatomically believable` 兜底。
- 配色一律取 `character.md`「色值锁定」行；金线位次以 `shingip` 速查表为准（本角色：领 / 袖 / 口 三处）。
- 主身份展示**一律无手持道具**（道具归设定表模块 10）。

## 残留瑕疵与待拍板

- **耳朵仍偏大**（侧／背视图明显）—— 是 `character.md`「耳垂垂肩」这一招牌与"比例正确"之间的取舍，本轮取后者，已收敛到可接受。
- **鞋的既存分叉（2026-09-26 用户已实际注意到「穿皮鞋」）**：`character.md` 三处写的是**白色云履 `#FAF8FF`（金边）**，而 prompt 从 v2 师徒合图起就写的 `simple flat dark cloth shoes`，一路沿用——**根因是 shingip 色板缺位**：其它三角色的鞋色都有条目（悟小宝锦紫／悟为行牛皮靴／百小生青帆布），**唯独神坦没有**。v4 换皮克斯配方后，"dark cloth shoes" 被材质先验渲染成**深棕厚底皮革鞋**（放大图确认为皮鞋观感）——又一个「换画风改变执行」的实例。**修法两选**：A（推荐，尊重 character.md 原设定）＝ prompt 改 `white cloth cloud-shoes with a thin gold trim, clearly outlined against the white background`，shingip 色板补一行（暖白用途扩「神坦云履」），白底可见性靠金边＋轮廓句保证；B ＝ 定为「深墨布鞋 `#1C1335`」（深墨已在色板），需改 character.md 三处，且深色鞋在皮克斯材质下仍会有皮革感。**待用户拍板 A／B 后重出 v5。**

> ⚠️ **2026-09-27 用户清理**：下表所列 `_archived-v1/` 归档图**已全部实际删除**、不可回退；
> 现存归档以 `_archived-v1/_README.md` 为准。

## 图层一览

| 文件 | 来源 | 状态 |
|---|---|---|
| **`01-主身份展示.png`** | **v4（文生图；已去水印）** | ✅ 当前 |
| `_archived-v1/01-主身份展示-v1.png` | v1 | 归档 |
| `_archived-v1/01-主身份展示-v2（大头巨耳·卡通化）.png` | v2 | 归档 |
| `_archived-v1/01-主身份展示-v3（写实·偏年轻）.png` | v3 | 归档 |
| `_archived-v1/01-主身份展示-v4a（头大·闭眼）.png` | v4 候选 | 归档 |
| `_archived-v1/01-主身份展示-v4b（过老干瘪）.png` | v4 候选 | 归档 |
| `_archived-v1/01-主身份展示-v4c（比例好·卡通弱）.png` | v4 候选 | 归档 |
| `_archived-v1/01-主身份展示-v4d（卡通强·头大眼大）.png` | v4 候选 | 归档 |
