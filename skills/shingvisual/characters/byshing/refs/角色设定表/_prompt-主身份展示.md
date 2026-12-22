# 出图 prompt · 主身份展示（百小生 byshing）

> **归属**：`shingvisual/characters/byshing/` 角色包 · 设定表**模块 3「主身份展示」**
> **规格正本**：`shingvisual/references/character-sheet-spec.md` §8（共享模板 + 参数 + 实测纪律）
> **产出**：`refs/角色设定表/01-主身份展示.png`
> **版本**：**v5**（2026-09-26）—— 鞋型回归帆布（shingip 原设定「青帆布鞋」的本质），炭灰配色不变：`deep charcoal canvas sneakers`。v4 已归档
> **定稿指纹（本次实出所用 · 勿手改）**：主 prompt 代码块 **10 段 / 4682 字符**，`md5` = `b33ebf967e294bad8ee3b066719c5104`。此段即 v5 实出原文；若被改动，md5 会变。

## 服装套系（2026-09-27 · 图生图换装 · 共享法见 spec §8.8）

> **方法**：图生图换装 —— `ImageGen` `image1` ＝ 本角色现行 `01-主身份展示.png`，`input_fidelity=high`，`1536×1024`，`quality=high`，一次一张。KEEP/NEG 骨架按 spec §8.8；**本角色 KEEP 专属：细框圆眼镜 ＋ 胸口金钢笔**。

| 套名 | 文件 | 服装 | 状态 |
|---|---|---|---|
| 基础款 | `01-主身份展示.png` | 灰褐 V 领针织毛衣（衬衫领）+ 灰褐直筒裤 + 炭灰帆布鞋 | ✅ 现行（v5 文生图） |
| 运动款 | `01-主身份展示-运动款.png` | 灰褐立领拉链运动外套 + 浅米白内搭一线 + 炭灰束脚运动裤 + 炭灰低帮运动鞋（米白底） | ✅ 2026-09-27 实出（图生图） |
| 冬季款 | `01-主身份展示-冬季款.png` | 灰褐呢大衣（中长翻领）+ 浅米白高领毛衣 + 炭灰冬裤 + 炭灰皮靴 | ✅ 2026-09-27 实出（图生图） |

**实测**：两套眼镜/脸/发型/微胖比例全部锁住 ✓，金钢笔保留 ✓，无品牌勾 ✓，足迹区 `flat` 一次过、eXIf 剥净 ✓。
**服装段原文**（拼进 §8.8 骨架即可复现；完整 KEEP/NEG 见 spec §8.8）：

```text
[运动款 TOP] GREY-TAUPE #8C8B82 stand-collar zip-up TRACK JACKET (athletic style), neat relaxed fit, ribbed cuffs and hem, NO print/lettering/logo; LIGHT-BEIGE #D6CFC0 crew-neck undershirt shows as one narrow line at the collar; the small GOLD PEN stays clipped at the jacket chest.
[运动款 TROUSERS] DEEP CHARCOAL #4b4a46 athletic JOGGER sweatpants: relaxed thigh, tapered lower leg, ribbed ankle cuffs.
[运动款 SHOES] DEEP CHARCOAL #4b4a46 LOW-TOP ATHLETIC SNEAKERS with LIGHT-BEIGE #D6CFC0 sole accents, flat laces; COMPLETELY UNBRANDED.
[冬季款 OUTER] GREY-TAUPE #8C8B82 wool-blend mid-length OVERCOAT, neat turn-down collar, front buttons, slightly heavier winter fabric; a small GOLD PEN clipped at the left chest pocket.
[冬季款 UNDER] LIGHT-BEIGE #D6CFC0 ribbed TURTLENECK sweater, about two fingers of ribbed collar showing above the coat collar.
[冬季款 TROUSERS] DEEP CHARCOAL #4b4a46 straight winter trousers in slightly thicker fabric, gently tapered, plain hems.
[冬季款 SHOES] DEEP CHARCOAL #4b4a46 leather winter BOOTS with LIGHT-BEIGE #D6CFC0 stitched sole edge; COMPLETELY UNBRANDED.
```

## 参数

| 项 | 值 |
|---|---|
| 工具 / 尺寸 / 质量 | `ImageGen` · `1536×1024` · `quality=high` |
| `footnote` | **不传**（⛔ 不额外加水印） |
| 并发 | ⛔ **一次一张** —— 实测并行调用时 `output_dir` **会串目录**（本轮百小生那张就落进了 `shing/`） |
| 出图后（**必做**） | `demini/scripts/watermark.py`：框内干净走 `--method flat`、框内含标签走 `--method bright`；再 `--scan-only` 复查无 `eXIf` |
| 背景电平 | 实测 246–252 不稳定 → 抠底阈值取 **`<244`** |

## prompt（**v5** · 直接复制 · 当前定稿）

```text
CHARACTER SHEET — module 3 "main identity display": a FOUR-VIEW FULL-BODY TURNAROUND of ONE single character.

RENDERING: cinematic film-grade lighting, realistic knit-fabric, glass and metal materials, soft matte shading, extremely high detail.
CHARACTER DESIGN: STYLISED, in the manner of a warm high-end CG ANIMATED FILM — softly rounded volumes, gently simplified smooth planes (NOT photographic), smooth curving smile lines, matte softly shaded surfaces with NO photographic pore or micro-wrinkle detail. The surfaces are SMOOTH and SIMPLIFIED the way an animated-film character is modelled. This is an animated-film character, not a documentary portrait — but its PROPORTIONS stay those of a normal adult, and its EYES and EARS stay true to life.

CHARACTER — a scholarly Chinese man of about 34 years old, and he must READ as early thirties. Ebony-coloured clean neat short hair, tidy and smooth, NOT bald, NO topknot, NO bun. Thin-framed ROUND glasses with a fine scratch on the upper-right lens, repaired with glue. Slender elongated eyes behind the glasses, gaze drifting and observant rather than fixed. Thin long eyebrows. CLEAN-SHAVEN: smooth full cheeks, NO beard, NO stubble — NOT a man in his forties; a SEASONED, composed scholar with subtle nasolabial folds, faint smile lines and a calm, knowing gaze — he must READ as a man in his MID-THIRTIES, NOT a college student. Slightly flaring common ears. Light rice-white skin. A writing callus on the inner side of the right ring finger; nails cut very short with flat fingertips.

BODY — a scholarly desk-bound build, medium and slightly plump, head a little larger, a man in his early thirties, absolutely NOT a child, NOT chibi, and NOT middle-aged. Head-to-body ratio about 1:6. Both feet and both shoes fully visible.

COSTUME — a grey-brown knit sweater worn over an open shirt that is NOT buttoned up, sleeves rolled up; GOLD appears ONLY as a single fountain-pen cap clipped at the chest; inner collar light rice-white; deep charcoal canvas sneakers. His hands are EMPTY and relaxed — no notebook, no pen in hand, no laptop, no bag, no prop of any kind.

HANDS — COMPLETELY EMPTY in all four views: the fingers are relaxed and softly curled, holding absolutely NOTHING. No notebook, no pen, no fountain pen, no pencil, no phone, no cards, no paper, nothing at all in either hand. The hands hang naturally at his sides and are seen holding nothing in every single view.

LAYOUT: four full-body views of the SAME character at the SAME scale, evenly spaced left to right: FRONT, 3/4, SIDE, BACK. All four labels must sit INSIDE THE TOP 8% BAND of the image, in clean small English capitals, each centred above its own figure — labels must NOT be at the bottom, and there must be NO duplicate or extra label anywhere else on the sheet. To the left of the FRONT view, a thin vertical scale bar with tick marks, each tick equal to one head height, EXACTLY 6 ticks total — the top of his head must reach the top tick and his soles must rest on the bottom tick.

BACKGROUND — ABSOLUTE REQUIREMENT: one COMPLETELY FLAT, UNIFORM, PURE WHITE (#FFFFFF) field covering the whole frame. FORBIDDEN: any gradient, vignette, studio falloff, floor, ground plane, horizon, backdrop edge, texture, AND ANY SHADOW WHATSOEVER — no cast shadow, NO contact shadow under the shoes, no soft shadow, no reflection of any kind; the shoes touch the flat white ground DIRECTLY with nothing beneath them. Perfectly even from edge to edge and corner to corner. Both feet and both shoes fully visible and clearly outlined so they do NOT disappear into the white. The bottom 12% of the image must be COMPLETELY EMPTY plain background — no text, no divider, no artwork — and the bottom-right corner must stay empty.

Clean technical reference-sheet layout, minimal and orderly, no logo, no watermark, no decorative frame, no extra text beyond the four view labels.

NEGATIVE: no shadow, no ground shadow, no contact shadow under the shoes, no soft shadow beneath the figure, no four-head or five-head proportions, no chibi, no oversized head, no anime, no manga, no cel shading, no flat 2D illustration, no line art, no documentary realism, no photographic pore detail, no bald, no beard, no stubble, no elderly wrinkles, no topknot, no bun, no random hair colour, no angry eyebrows, no large cartoon eyes, no gold except the pen cap, no notebook, no pen, no pencil, no writing tool, no laptop, no object held in either hand, no duplicate labels, no extra labels, no misspelled labels, no saturated or off-palette colour, no child proportions, no tiny-head, no deformed hands, no extra fingers, no duplicated character, no scenery, no watermark.
```

## v5 变更（2026-09-26 · 鞋型回归帆布）

**用户拍板方案 A**：v4 的 `deep charcoal cloth shoes`（布鞋）被皮克斯材质渲染成**深色小皮鞋**——材质词 "cloth" 压不过「深色＋正装感」。v5 只换鞋型词：`deep charcoal **canvas sneakers**`（炭灰帆布运动鞋）——回归 shingip 原设定「青帆布鞋」的**帆布本质**，只保留 v4 的换色（青绿→炭灰）。
**实测**：帆布运动鞋（橡胶头＋鞋带＋帆布质感）✓，与悟小宝的帆布鞋型呼应；炭灰与「米白衬衫→灰褐毛衣」灰调三段协调 ✓；年龄感保持 ✓；其余同 v4 ✓。
**规律补一条（并入 §8.6 第 3 条 family）**：**材质词也会被画风先验改写**——"cloth shoes" 在皮克斯质感＋深色下必出皮革感；要什么鞋型就写什么鞋型的具体名（canvas sneakers / leather shoes / cloth shoes），措辞越具体越压得住先验。

## v4 变更（2026-09-26 · 年龄感修复 ＋ 鞋色改深炭灰）

**用户两条**：「年龄是否与角色设定一致」（分析结论：v3 读作 20 上下，设定三十四岁）＋「鞋子和这一身衣服不协调」。
- **年龄三件套**：CLEAN-SHAVEN 句删 `no deep lines around the eyes`，改为 `a SEASONED, composed scholar with subtle nasolabial folds, faint smile lines and a calm, knowing gaze — must READ as a man in his MID-THIRTIES, NOT a college student`；NEG `no aged or lined face` → `no elderly wrinkles`（全禁「纹」会连成熟感一起禁掉）。
- **鞋色**：`soft green cloth shoes` → `deep charcoal canvas sneakers`；同步 shingip 色板两行（青帆布鞋行标废止／深炭灰行补「鞋色」用途）＋ `character.md` 四处（色值锁定行／参数总表鞋行／[CLOTH]／英文描述）。
**实测**：年龄感到位（法令纹＋成熟凝视，读作三十五六）✓；炭灰鞋与「米白衬衫（亮）→ 灰褐毛衣（中）→ 炭灰鞋（收底）」三段协调 ✓；其余同 v3 ✓。

## v3 变更（2026-09-26 · 切换 §8.6 半写实卡通配方 · 四角色画风统一）

按规格 **§8.6 标准配方**切换：`RENDERING` ＋ `CHARACTER DESIGN` 双段替换原 `photorealistic 3D render` 单段；NEG 补 `no anime / no manga / no cel shading / no flat 2D illustration / no line art / no documentary realism / no photographic pore detail`；新增独立 `HANDS —` 段与零阴影条款；比例尺改 `EXACTLY 6 ticks`＋首尾对齐句。
**实测**：皮克斯味 ✓（与神坦/悟为行/悟小宝统一）；圆眼镜＋胸口金钢笔 ✓；微胖体型 ✓；双手空 ✓；四标签全对 ✓；足迹区 `flat` 一次过 ✓。至此**四角色主身份展示画风全部统一为半写实卡通**。
**⚠️ 年龄感残留（用户问询后复核）**：面相**明显偏年轻**——皮肤光滑无纹、脸颊饱满、大圆眼，读作 **20 上下的大学生**，而设定是三十四岁的「编译《人相谱》大师兄」。根因三层：① 皮克斯画风天然年轻化（光滑皮肤＋大眼＋圆润脸颊是它的默认审美），**画风本身也在压年龄感**——§8.3 第 4 条"年龄由形容词决定"需补：**形容词压不过画风**；② v2→v3 只堵了「变老」（`no aged or lined face`），没给「成熟」的**正向**特征；③ `slightly plump, head a little larger` 在皮克斯先验下进一步儿童化。**待用户拍板**是否出 v4：加 `subtle nasolabial folds / faint smile lines / a seasoned scholar's gaze / must READ as mid-thirties, NOT a college student`，并把 NEG 的 `no aged or lined face` 弱化为 `no elderly wrinkles`。
**⚠️ 鞋色协调问题（用户同轮反馈）**：现行「青帆布鞋 `#6B7261`」与整身不协调 —— 全身是**暖灰书卷调**（灰褐毛衣 `#8C8B82` ＋ 米白衬衫 `#D6CFC0` ＋ 金笔帽 `#C9A96E`），唯独鞋是**孤立冷调灰绿**；且它与毛衣**同明度、异色相**＝最容易互相显脏的组合，全身上下也没有任何颜色与它呼应（金笔帽呼应不了鞋）。**建议修法（色板内解决，不动色板外）**：鞋色改 **深炭灰 `#4b4a46`** —— 该色本就登记在百小生名下（shingip 色板用途「封面底／页脚留白」），改后全身成为「米白衬衫（亮）→ 灰褐毛衣（中）→ 炭灰鞋（收底）」的安稳三段，金笔帽仍是唯一落点，书卷气更足。**执行链**：shingip 色板两行（青帆布鞋行标废止／深炭灰行补鞋色用途）→ `character.md`（色值锁定行／参数总表鞋行／外形鞋条／英文描述）→ 本 prompt COSTUME 段。**与年龄感修复合并为一次 v4 出图即可。**

## 与 v1 的差异（2026-09-26 用户反馈后修正）

1. **去胡须**（用户要求「不要胡子」）：删去原 v1 的 `Trimmed neat short beard`，改为 `CLEAN-SHAVEN, smooth full cheeks, NO beard, NO stubble`
2. **年轻化**（用户反馈「年龄偏大」）：加 `must READ as early thirties` / `NOT a man in his forties` / `no deep lines around the eyes`，NEG 增 `no aged or lined face`；BODY 增 `NOT middle-aged`
3. **标签硬化**：同上

## 实测要点（本角色）

- **比例锚点**写在 BODY 段（数值出处见 `character.md`），但**模型主要听形容词**（「头略大」「大圆眼」等）—— 这是**刻意的**：用户 2026-09-26 明确表示喜欢这种略风格化的比例，⛔ 不要改成严格的写实几何约束。
- 配色一律取 `character.md`「色值锁定」行；金线位次以 `shingip` 速查表为准（本角色：仅书扣／钢笔帽）。
- 主身份展示**一律无手持道具**（道具归设定表模块 10）。
