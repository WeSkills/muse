# 出图 prompt · 主身份展示（悟小宝 shing）

> **归属**：`shingvisual/characters/shing/` 角色包 · 设定表**模块 3「主身份展示」**
> **规格正本**：`shingvisual/references/character-sheet-spec.md` §8（共享模板 + 参数 + 实测纪律）
> **产出**：`refs/角色设定表/01-主身份展示.png`
> **版本**：**v13**（2026-09-26）—— 落定「高级 CG 动画电影角色的半写实卡通质感（皮克斯味）」画风（§8.6 标准配方）；**头身比 1:6.04，与 v1（1:5.93）几乎完全重合** —— 画风与比例首次同时达标。v12 已归档
> **定稿指纹（本次实出所用 · 勿手改）**：主 prompt 代码块 **12 段 / 6495 字符**，`md5` = `953853d55f2b060534f036b0cea727d4`。此段即 v13 实出原文；若被改动，md5 会变。**另附 v1 重建 prompt（附录 A，指纹另算）**。

## 参数

| 项 | 值 |
|---|---|
| 工具 / 尺寸 / 质量 | `ImageGen` · `1536×1024` · `quality=high` |
| `footnote` | **不传**（⛔ 不额外加水印） |
| 并发 | ⛔ **一次一张** —— 实测并行调用时 `output_dir` **会串目录**（本轮百小生那张就落进了 `shing/`） |
| 出图后（**必做**） | `demini/scripts/watermark.py`：框内干净走 `--method flat`、框内含标签走 `--method bright`；再 `--scan-only` 复查无 `eXIf` |
| 背景电平 | 实测 246–252 不稳定 → 抠底阈值取 **`<244`** |

## prompt（**v13** · 直接复制 · 当前定稿）

```text
CHARACTER SHEET — module 3 "main identity display": a FOUR-VIEW FULL-BODY TURNAROUND of ONE single character.

RENDERING: cinematic film-grade lighting, realistic cloth and metal materials, soft matte shading, extremely high detail.
CHARACTER DESIGN: STYLISED, in the manner of a warm high-end CG ANIMATED FILM — softly rounded volumes, gently simplified smooth planes (NOT photographic), smooth curving smile lines, matte softly shaded surfaces with NO photographic pore or micro-wrinkle detail. The surfaces are SMOOTH and SIMPLIFIED the way an animated-film character is modelled. This is an animated-film character, not a documentary portrait — but its PROPORTIONS stay those of a normal youth, and its EYES and EARS stay true to life.

CHARACTER — a youthful East-Asian boy of about 17 years old: rounded cheeks, soft jawline, slightly pointed chin — NOT an adult face, NOT a child face. VERY LARGE ROUND eyes (eye width about 24% of face width) with warm brown pupils and clearly visible white sclera, gaze lifted slightly upward in thought. Straight dark eyebrows with a soft natural arch. Small minimal nose. Small mouth with relaxed corners, slightly open. Warm light skin, a faint bluish shadow under the eyes, and one small tuft of hair behind the ear that never lies flat.

HAIR — SHORT DARK-INK hair in an ASYMMETRIC CHOPPY FRINGE: on the RIGHT the bangs sweep long, past the eyebrow; on the LEFT they stop just above the eyebrow; an irregular parting between them. The sides are trimmed short with the RIGHT ear fully exposed. The TOP is voluminous and flows toward ONE side with an irregular uneven edge — NOT a smooth glossy helmet, NOT a round cap. The fringe breaks into several SHARP SEPARATED strands. The nape is tapered into a short undercut edge. NEVER bald, NEVER long hair, NEVER tied up.

BODY — a slim teenage boy. PROPORTION LOCK (the most important line in this prompt) — the head, measured from the crown of the hair to the chin, must be about ONE SIXTH of his total standing height (a roughly 1:6 head-to-body ratio): a boy whose whole standing figure is about SIX head-heights tall, no fewer. The torso is COMPACT. The legs are about half the total height, not longer. The shoulders are only slightly wider than the head, and the arms are slim. Slightly big-headed storybook proportions, but a SIX-HEAD figure — NOT a four-head or five-head chibi figure, do NOT enlarge the head beyond one sixth, do NOT shorten the body. He is a YOUTH, not a child, not an adult. Both feet and both shoes fully visible.

COSTUME — a LOOSE CLASSIC-VIOLET #3B2575 oversized plain crew-neck sweatshirt with drop shoulders (NO print, NO lettering, NO logo), worn over a plain WARM-WHITE #FAF8FF crew-neck t-shirt whose collar shows as one narrow line; ONE THIN GOLD #C9A96E line WOVEN INTO the collar rib itself — a flat stitched line, NOT a necklace, NOT a chain, nothing hanging from the neck. Deep charcoal #4b4a46 straight work trousers, slightly loose with a small break at the ankle. VIOLET low-top canvas sneakers #7B4FA0, worn at one heel — the violet shoes answer the violet sweatshirt as the SAME colour family in two depths. On the LEFT CHEST of the sweatshirt there is ONE small FLAT SOLID PICK emblem — a rounded triangle (guitar-pick shape), warm white #FAF8FF, single colour, flat, no outline, no detail, about one-sixth of a palm wide, always in the same spot.

CARRYING — He carries ABSOLUTELY NOTHING: NO guitar, NO guitar case, NO bag, NO schoolbag, NO backpack, NO satchel, NO strap across the chest or over either shoulder, nothing hanging or slung from anywhere. His whole silhouette from every view is COMPLETELY CLEAN — just the boy in his clothes; nothing else is worn, carried or slung.

HANDS — COMPLETELY EMPTY in all four views: the fingers are relaxed and softly curled, holding absolutely NOTHING. No pen, no marker, no pencil, no brush, no phone, no cards, no paper, nothing at all in either hand. The hands hang naturally at his sides and are seen holding nothing in every single view.

LAYOUT: four full-body views of the SAME character at the SAME scale, evenly spaced left to right: FRONT, 3/4, SIDE, BACK. All four labels must sit INSIDE THE TOP 8% BAND of the image, in clean small English capitals, each centred above its own figure — labels must NOT be at the bottom, and there must be NO duplicate or extra label anywhere else on the sheet; the third label is spelled SIDE. To the left of the FRONT view, a thin vertical scale bar with tick marks, each tick equal to one head height, EXACTLY 6 ticks total — the top of his head must reach the top tick and his soles must rest on the bottom tick.

BACKGROUND — ABSOLUTE REQUIREMENT: one COMPLETELY FLAT, UNIFORM, PURE WHITE (#FFFFFF) field covering the whole frame. FORBIDDEN: any gradient, vignette, studio falloff, floor, ground plane, horizon, backdrop edge, texture, AND ANY SHADOW WHATSOEVER — no cast shadow, NO contact shadow under the shoes, no soft shadow, no reflection of any kind; the shoes touch the flat white ground DIRECTLY with nothing beneath them. Perfectly even from edge to edge and corner to corner. Both feet and both shoes fully visible and clearly outlined so they do NOT disappear into the white. The bottom 12% of the image must be COMPLETELY EMPTY plain background — no text, no divider, no artwork — and the bottom-right corner must stay empty.

Clean technical reference-sheet layout, minimal and orderly, no logo, no watermark, no decorative frame, no extra text beyond the four view labels.

NEGATIVE: no shadow, no ground shadow, no contact shadow under the shoes, no soft shadow beneath the figure, no four-head or five-head proportions, no chibi, no oversized head, no big-head, no necklace, no chain, no pendant, no jewellery, no anime, no manga, no cel shading, no flat 2D illustration, no line art, no documentary realism, no photographic pore detail, no guitar, no guitar case, no instrument, no bag, no schoolbag, no backpack, no satchel, no book bag, no shoulder bag, no messenger bag, no strap across the chest, no pen, no marker, no pencil, no writing tool, no object held in either hand, no duplicate labels, no extra labels, no misspelled labels, no adult face, no mature features, no plastic skin, no glossy helmet hair, no hair colour change, no eyewear, no extra text or logo anywhere, no saturated or off-palette colour, no child proportions, no tiny-head, no deformed hands, no extra fingers, no duplicated character, no scenery, no watermark.
```

## v13 变更（2026-09-26 · 落定「半写实卡通质感（皮克斯味）」画风）

**用户指令**：「把这一段记录在提示词中：`高级 CG 动画电影角色` 的半写实卡通质感（有皮克斯味）」。

按规格 **§8.6 标准配方**落定：开头改为 **`RENDERING` ＋ `CHARACTER DESIGN` 双段**（v12 的 `photorealistic 3D render` 单段措辞废弃）；NEG 补 `no anime / no manga / no cel shading / no flat 2D illustration / no line art / no documentary realism`。

**实测（本轮最大成果）**：画风＝皮克斯味 ✓；**头身回到约六头身 —— 与 v1 的目视基准几乎完全重合（偏差 0.11 个头身）**。这是九个版本里第一次**画风与比例同时达标**。解释：此前 photorealistic 措辞下，模型在「写实少年先验 1:4.5」与卡通之间摇摆（v8 写 1/4→3.87、v9 写 1/6→4.49、v10 写 1/7→3.68、v11 宽度锚→小孩化）；**v13 换成皮克斯配方后，风格先验本身把比例带向了 v1**，比例锁（ONE SIXTH）第一次被执行到位。四标签全对 ✓、双手空 ✓、无道具 ✓、足迹区 `flat` 一次过 ✓。
**残留**：耳朵略外扩（皮克斯式）；「领口一线金」偶被画成细链（NEG 已含 no necklace / no chain，本版成图可接受）。
**推论**：**换画风会改变数字锚的执行度** —— `character.md`「出图实测口径（比例）」行已按 v13 重写（v12 的"先验 1:4.5 拉不动"仅对 photorealistic 措辞成立）。
**二次实出（2026-09-27 应用户要求重出）**：同 prompt（指纹 `953853d5…` 未变）再出一张——四标签全对 ✓、双手空 ✓、无道具 ✓、零影 ✓、发量更蓬；比例目测约 **1:5.4**（仍在 v1 基准附近）。⚠️ **量测脚本在本图失效**：蓬松发＋背景 251 下，`<244` 阈值把全图算前景（1:2.49 垃圾值）、色差>60 法让肩线误触发（1:15.4）——**自动量测的阈值必须按图自适应，失效时以同口径目测为准并注明**。**四次实出（2026-09-27 晚 · 图生图 · v1 底图 · 用户决策）**：用户确认「v13 观感与 v1 比例不一致」，改用**运动款同款图生图路子**——`image1` = v1 绿T恤基准图，KEEP UNCHANGED 锁脸/发型/大头比例/四视图姿势，CHANGE ONLY CLOTHING 换 v13 紫卫衣全套（炭灰直筒工装裤 + 锦紫帆布鞋）。**头身比与 v1 完全一致达成** ✓、服装紫系统一 ✓、双手空 ✓；残留：BACK 标签截断跟随底图、脚下极淡影（底图自带）。落为 `01-主身份展示.png`（现行）；原文生图版归档 `_archived-v1/01-主身份展示-v13（二次实出·文生图版·git可恢复）.png`。

**三次实出（2026-09-27 · 用户清理归档素材后要求重出，替换现行资产）**：同 prompt（指纹 `953853d5…` 未变）再出一张，落为 `01-主身份展示.png`——四标签全对 ✓、双手空 ✓、无道具 ✓、零影 ✓、左胸拨片四视图位置一致 ✓、比例目测约 1:5.5（v1 基准附近）；足迹区 `flat` 一次过（填充电平 249）、eXIf 剥净。上一版（二次实出）曾以**未跟踪文件**归档，**已随 2026-09-27 用户清理删除**（现仅存 `_archived-v1/01-主身份展示-v13（首次实出）.png.prompt.txt`）。本轮同批用户清理：删除 `02-表情.png` 与 `_archived-v1/` 内 7 份旧版（00-绿T恤版设定表、v4、v6、v8、v9、v10、v12），保留 v1（比例基准）/ v3 / v7 / v11 / v13 两次实出。

## v9–v12 变更（2026-09-26 · 「头身比例和 v1 一致」四轮量测攻坚）

**用户要求**：「注意头身比例，和 v1 一致」。先**像素级量出基准**（不靠目测）：**v1 ≈ 1:5.93**（头高/身高 = 0.169）。

**四轮实测（正面视图同口径量测：发顶→肩线为头高）**：

| 版 | BODY 段写法 | 实出头身比 | 其它 |
|---|---|---|---|
| v8 | `ONE QUARTER`（1:4） | **1:3.87** | 带琴袋、脚下淡影 |
| v9 | `ONE SIXTH`（1:6） | **1:4.49** | 领口金线织对 ✓；标签拼成 `3IDE` |
| v10 | `ONE SEVENTH`（1:7）＋ NEG `no big-head`×2 | **1:3.68**（更糟——NEG 里 "big-head" 反向激活） | 标签再错 |
| v11 | **宽度锚**（`head nearly as WIDE as shoulders`） | 量测失效（1:1.79），**画风漂成动画小孩**、发型失真 | 废 |
| **v12** | **v9 措辞 ＋ `the third label is spelled SIDE`** | **1:4.45** | ✅ **四标签全对**，其余全达标 → **定稿** |

**结论（三条硬规律）**：
1. **数字对这个角色失灵**：写 1/4 → 3.87、写 1/6 → 4.45–4.49（两次稳定）、写 1/7 → 3.68（随机回弹）——模型对「大圆眼东亚少年」的先验就钉在 **1:4.5 附近**。
2. **NEG 里写 `no big-head` 会反向激活**（v10 头反而更大）——负面词里含目标词本身有风险。
3. **v1 的 1:5.93 是当次生成的偶然值**，不可稳定复现；`ONE SIXTH` 是可稳定获得的最接近口径。若未来必须精确 1:5.93，等图生图授权后以 v1 图为参考重出。

**v12 定稿实测**：四标签全对（SIDE 拼写句生效）✓；双手空 ✓；无琴袋无书包 ✓；脚下零影 ✓；领口金线织在领口 ✓；比例 1:4.45（先验极限）△；足迹区 `flat` 一次过 ✓。

⚠️ **工具教训（本轮抓到的静默失败）**：v8 轮更新本文档时，代码块替换的正则里 `（**v7**）` 的 `**` **未转义**，`re.sub` **静默失败**——版本行/标题/指纹行都更新了，**唯独代码块还是 v7 旧内容**，导致"指纹与代码块不符"（指纹 ac67928… ≠ 代码块实算）。**教训：含 `*` 的标题做正则锚点必须 `re.escape`；改完文档必须复算代码块 md5 与指纹行比对。**

## v8 变更（2026-09-26 · 用户三条：无阴影 / v1 比例 / 主身份展示不带吉他）

**用户原话**：「不要阴影；人物比例按照 v1 比例重建；主身份信息，不要添加吉他，参考 v1 的设计，只是衣服和鞋子换了而已」。

| # | 指令 | v8 落法 |
|---|---|---|
| 1 | 不要阴影 | BACKGROUND 段升级为 `AND ANY SHADOW WHATSOEVER — no cast shadow, NO contact shadow under the shoes, no soft shadow, no reflection; the shoes touch the flat white ground DIRECTLY`；NEG 增 `no shadow / no ground shadow / no contact shadow under the shoes / no soft shadow beneath the figure`（v7 只在 NEG 写过一次，不够） |
| 2 | 比例按 v1 | 保持 v6 起的 `PROPORTION LOCK`（头＝全身高 1/4）—— 它的出图观感正是 v1 那种「头略大故事书比例」，实测与 v1 一致 |
| 3 | 主身份展示不带吉他 | **新增独立 `CARRYING —` 段**：`carries ABSOLUTELY NOTHING … NO guitar, NO guitar case, NO bag … NO strap across the chest … silhouette COMPLETELY CLEAN`；NEG 加 `no guitar / no guitar case / no instrument / no strap across the chest`。**这推翻了 v4–v7「主身份展示带琴袋」的定稿**，`character.md` 道具策略已同步改写 |

**实测结果（v8 出图）**：四视图 silhouette **完全干净**（无琴袋／无书包／无胸前三点，STRAP 全无）✓；**脚下零影** ✓（鞋直接踩白底）；双手空 ✓；比例头略大（与 v1 观感一致）✓；紫卫衣＋拨片＋锦紫鞋 ✓；足迹区 `flat` 一次过 ✓。
**残留瑕疵**：① 左上角多出一个重复的 `FRONT VIEW` 标签（模型把比例尺上方也标了）；② 「领口一线金」被画成**细金链状**（挂在脖子上而非织在领口）—— 均不影响识别与使用，暂记。

> **道具策略改写（同步 `character.md`）**：主身份展示／设定表／三视图＝**一律无道具**（干净剪影）；**其它场景配图**＝吉他尽量跟随（琴袋背身后）。「识别符④深墨琴袋」改为「琴袋（仅场景配图加成）」。

## v7 变更（2026-09-26 · 用户指出「手里多了马克笔」＋ 重申「无斜挎书包」）

**用户原话**：「悟小宝 是不需要 斜挎书包，如果需要道具，也只有 吉他，还有他手里怎么会多一个 马克笔」。

**读图取证（v6）**：FRONT／3-4 两个视图的**左手确实握着一支深色马克笔** —— v6 虽写了 `hands are EMPTY … no prop of any kind`，但**没点名「笔」**，模型把 CHARACTER 段里 `late-night study`（熬夜学习）的联想兑现成了文具；`00-角色设定表.png` 与 `02-表情.png` 复查**无此问题**。另：琴袋的**斜挎带**横过胸前，存在被误认成书包的风险。

| # | v7 对策 |
|---|---|
| 1 | **新增独立 `HANDS —` 段**：`COMPLETELY EMPTY in all four views … No pen, no marker, no marker pen, no pencil, no brush, no phone, no cards, no paper, no strap in the hands, nothing at all in either hand.` |
| 2 | CHARACTER 段删掉 `from late-night study`（只留 `a faint bluish shadow under the eyes`）—— **掐掉「学习 → 文具」的联想源** |
| 3 | 琴袋句写死「唯一携带物 ＋ 一眼是吉他 ＋ 不是任何包」：`The ONLY thing he carries is … a hard GUITAR case … NOT a schoolbag, NOT a satchel, NOT a book bag, NOT a messenger bag; NO bag of any other kind anywhere on him` |
| 4 | NEGATIVE 逐项点名：`no pen / marker / marker pen / pencil / pen in hand / writing tool / object held in either hand / schoolbag / backpack / satchel / book bag / shoulder bag / messenger bag` |

**实测结果（v7 出图）**：四视图**双手全空** ✓；琴袋**一眼是吉他**（FRONT／3-4 可见琴头轮廓、BACK 完整琴形）✓；斜挎带即琴袋背带 ✓；其余与 v6 一致 ✓；足迹区干净（`flat` 一次过）✓。
**残留瑕疵**：脚下有**极淡接触影**（`no shadow` 执行不彻底）；视觉影响小、`<244` 阈值下不构成抠底碎屑，暂记不改。
**规律沉淀**：**「EMPTY hands」这类否定式描述挡不住语义联想** —— prompt 里出现 `study`（学习）就会招来笔。**掐联想源 ＋ 独立段点名 ＋ NEG 逐项列举**，三件套才压得住。

## v6 变更（2026-09-26 · 比例措辞升级）

**实测暴露**：v4 用形容词引导（`a slightly LARGE head … COMPACT torso … SHORTER legs`）**一次到位**，但 v5 同样的句子**又飘回了瘦长** —— 说明形容词**约束力不够**（生成有随机性）。
**改法**：按 `references/character-kit.md` 铁律三（「头身比与五官要逐项写死，给几何约束」）升级为 **PROPORTION LOCK**：
`the head, measured from the crown of the hair to the chin, must be about ONE QUARTER of his total standing height (a roughly 1:4 head-to-body ratio); the torso is COMPACT and SHORT; the legs are SHORTER than half the total height; the shoulders are barely wider than the head; ⛔ do NOT use fashion proportions, do NOT lengthen the legs, do NOT shrink the head`。
（该句同时同步进 `character.md`「参数总表」的**出图实测口径（比例）**行 —— 由形容词版升级为几何锁版。）

## v5 变更（2026-09-26 用户要求加标志）

紫卫衣**左胸上方**加一枚 **实心小拨片**（圆角三角形、暖白 `#FAF8FF`、单色实心、无描边、约掌心 1/6）。
选它的理由与四条判据见规格正本 **§11**；它在配色里的作用是给「上紫 — 中灰白 — 下紫」的三段式补一个**视觉落点**（缩略图里尤其重要）。

## v4 变更（2026-09-26 用户明确）

1. **斜挎书包 → 吉他**：琴袋（深墨 `#1C1335`）**背在身后、斜挎带横过胸前**，**主身份展示也带**（书包废止）。
2. **比例口径**：用户「我还是喜欢 **01-主身份展示-v1.png** 的比例」→ v1 ＝ **头略大、身紧凑、腿较短、四肢细**（故事书比例）；v3 出图偏**瘦长成人感**（腿长、头小）。根因是本角色比例锚点写 `head-to-body ratio about 1:7`，模型照做即偏瘦长。
   **改法**：prompt 里**不再用数字硬拉**，改形容词引导 —— `a slightly LARGE head for the body, big expressive eyes, a COMPACT torso, proportionally SHORTER legs, slim arms — a storybook proportion; do NOT stretch the body or shrink the head`。
   （已同步进 `character.md`「参数总表」的**出图实测口径（比例）**行；头身比锚点仍按 `shingip`。）

## v3 服装（2026-09-26 整套重设计 · 全部落锁定色板）

| 部位 | v3 取值 | 色板 |
|---|---|---|
| 上装 | **经典紫 `#3B2575` 宽松圆领卫衣**（oversize 落肩、**无印花无文字**） | ✓ |
| 内搭 | 暖白 `#FAF8FF` 素 T（领口露一线） | ✓ |
| 裤 | 深炭灰 `#4b4a46` 直筒工装裤（原 `#292D33` 越板） | ✓ |
| 鞋 | **锦紫 `#7B4FA0` 低帮帆布鞋**（色板早已声明为本角色鞋色） | ✓ |
| 配饰 | 领口一线金 `#C9A96E`；斜挎书包深墨 `#1C1335` | ✓ |
| 发 | 深墨 `#1C1335`（原 `#1C1916` 越板） | ✓ |

**设计理由（依据身份／年龄／喜好）**：十七岁高三艺校在读、正往独立音乐人走 → **oversize 卫衣 ＋ 工装裤 ＋ 帆布鞋 ＋ 斜挎书包**（不正式、能上台也能进教室）；
**关键修正 ＝ 让「紫」成家族**：上衣经典紫 ＋ 鞋锦紫同色系深浅两档 → 解决用户指出的「紫鞋配绿 T 恤互补撞色」；
**废止绿色 T 恤 ＋ `D G &` 字母印花**（既撞色，又属「设计感装饰」、且在写实档显成贴图）。**越板色从 5 处收敛到 1 处**（仅剩肤色，见 `character.md`）。

## 与 v1 的差异（2026-09-26 用户反馈后修正）

1. **设计未动**（用户明确喜欢本角色的比例与造型）—— 只做一处**标签硬化**：v1 的 `placed ABOVE its figure` 实测被忽略、标签掉到图下方（正好落进水印足迹区），v2 改为 `must sit INSIDE THE TOP 8% BAND … must NOT be at the bottom`

## 服装套系（2026-09-27 立 · 三套并存）

> **方法**：全部走**图生图换装**（ImageGen `image1` = `_archived-v1/01-主身份展示-v1（绿T恤旧形象·比例基准·用户偏好保留）.png`，`input_fidelity=high`，`1536×1024`，`quality=high`，一次一张）—— v1 底图锁脸/发型/大头比例/四视图姿势，prompt 只写「KEEP UNCHANGED + CHANGE ONLY THE CLOTHING」。共享方法与通用 NEG 见规格正本 **§8.8「服装套系变体 · 图生图换装法」**。
> **命名**：`01-主身份展示-<套名>.png`（不带「测试」字样；同套重出覆盖前先归档旧图）。

| 套名 | 文件 | 服装 | 状态 |
|---|---|---|---|
| 紫卫衣款（基础款） | `01-主身份展示.png` | 经典紫卫衣 + 炭灰直筒工装裤 + 锦紫低帮帆布鞋 | ✅ 现行（v13 prompt 文生图） |
| 运动款 | `01-主身份展示-运动款.png` | 经典紫卫衣 + 炭灰束脚运动裤 + 白锦紫低帮运动鞋 | ✅ 2026-09-27 实出（图生图） |
| 冬季款 | `01-主身份展示-冬季款.png` | 经典紫绗缝羽绒服 + 暖白高领内搭（领口一线金）+ 炭灰卷边冬裤 + 白锦紫高帮运动鞋 | ✅ 2026-09-27 实出（图生图） |

**套系实测**：两套人物脸/发型/比例均与 v1 锁定一致 ✓；左胸拨片、双手空、无道具全部保持 ✓。
**坑（两轮实测）**：① 鞋的描述出现 `side panel` 会联想出 **Nike 勾** —— NEG 必须带 `no swoosh / no brand logo / no brand stripe`，且服装描述避开 panel/stripe 类词；② 图生图产物右下水印框内常压着 BACK 视图鞋角与标签 → **先 `--preview-box` 看框内**，有主体就用 `--box` 自定义小框只盖水印区走 `flat`（如 `1430,963,1536,1024`），无可见水印则只剥元数据不动像素。

### 运动款 prompt（图生图 · 可直接复制）

```text
Image-to-image clothing swap on the EXACT SAME character from the reference sheet. KEEP UNCHANGED: the same boy's face, hairstyle, big round eyes, head-to-body proportion (slightly large head, storybook proportion), all four poses (FRONT, 3/4, SIDE, BACK), the four-view sheet layout with labels, the thin vertical scale bar on the left, and the plain light background.

CHANGE ONLY THE CLOTHING:
TOP — replace the green t-shirt with a LOOSE CLASSIC-VIOLET #3B2575 oversized plain crew-neck sweatshirt with drop shoulders (NO print, NO lettering, NO logo), worn over a plain WARM-WHITE #FAF8FF crew-neck t-shirt whose collar shows as one narrow line; ONE THIN GOLD #C9A96E line WOVEN INTO the collar rib itself — a flat stitched line, NOT a necklace, NOT a chain. On the LEFT CHEST of the sweatshirt there is ONE small FLAT SOLID PICK emblem — a rounded triangle (guitar-pick shape), warm white #FAF8FF, single colour, flat, no outline, about one-sixth of a palm wide.
TROUSERS — replace the skinny jeans with DEEP CHARCOAL #4b4a46 athletic JOGGER sweatpants: relaxed thigh, tapered lower leg, ribbed ankle cuffs ending just above the shoe, elastic waist; same charcoal colour in all four views.
SHOES — replace the canvas sneakers with LOW-TOP ATHLETIC RUNNING SNEAKERS: white #FAF8FF body with CLASSIC-VIOLET #7B4FA0 accents on the sole and heel, violet flat laces, clean simple sporty silhouette. The shoes are COMPLETELY UNBRANDED — plain white-and-violet trainers with NO swoosh, NO stripe, NO logo mark of any brand anywhere.

HANDS stay COMPLETELY EMPTY in all four views; NO bag, NO guitar, NO strap, NO prop. NO necklace, NO jewellery.
BACKGROUND: keep it a COMPLETELY FLAT, UNIFORM, PURE WHITE field — remove the reference image's soft floor shadow and grey gradient; no cast shadow, no contact shadow, no reflection; the shoes touch the flat white ground directly. The bottom of the image stays empty background.
Clean technical reference-sheet look, no watermark, no extra text.
NEGATIVE: no green shirt, no jeans, no canvas shoes, no swoosh, no Nike logo, no brand logo, no brand stripe, no emblem on the shoes, no print or lettering on the sweatshirt, no necklace, no chain, no bag, no guitar, no prop in hands, no shadow, no grey gradient background, no proportion change, no face change, no hairstyle change, no chibi, no adult face, no duplicated figure, no watermark.
```

### 冬季款 prompt（图生图 · 可直接复制）

```text
Image-to-image winter outfit swap on the EXACT SAME character from the reference sheet. KEEP UNCHANGED: the same boy's face, hairstyle, big round eyes, head-to-body proportion (slightly large head, storybook proportion), all four poses (FRONT, 3/4, SIDE, BACK), the four-view sheet layout with labels, the thin vertical scale bar on the left, and the plain light background.

CHANGE ONLY THE CLOTHING, to a WINTER OUTFIT:
OUTER — a CLASSIC-VIOLET #3B2575 quilted PUFFER JACKET, short cropped length ending at the hip, horizontal quilting channels, high stand collar, full-length front zipper in the same violet, drop shoulders, slightly puffy but neat (NO print, NO lettering, NO logo, NO hood).
UNDER — a WARM-WHITE #FAF8FF ribbed TURTLENECK sweater, about two fingers of ribbed turtleneck showing above the jacket collar; ONE THIN GOLD #C9A96E line WOVEN INTO the turtleneck collar rib — a flat stitched line, NOT a necklace, NOT a chain. On the LEFT CHEST of the puffer jacket there is ONE small FLAT SOLID PICK emblem — a rounded triangle (guitar-pick shape), warm white #FAF8FF, single colour, flat, no outline, about one-sixth of a palm wide.
TROUSERS — DEEP CHARCOAL #4b4a46 straight winter trousers in a slightly thicker fabric, gently tapered, plain hems; same charcoal colour in all four views.
SHOES — HIGH-TOP winter SNEAKERS: white #FAF8FF body with CLASSIC-VIOLET #7B4FA0 accents on the sole and heel, violet flat laces, warm padded collar, clean simple sporty silhouette. The shoes are COMPLETELY UNBRANDED — NO swoosh, NO stripe, NO logo mark of any brand anywhere.

HANDS stay COMPLETELY EMPTY and BARE in all four views (no gloves). NO scarf, NO beanie, NO hat, NO earmuffs, NO bag, NO guitar, NO strap, NO prop. NO necklace, NO jewellery.
BACKGROUND: keep it a COMPLETELY FLAT, UNIFORM, PURE WHITE field — no cast shadow, no contact shadow, no reflection; the shoes touch the flat white ground directly. The bottom of the image stays empty background.
Clean technical reference-sheet look, no watermark, no extra text.
NEGATIVE: no green shirt, no jeans, no canvas shoes, no scarf, no beanie, no hat, no gloves, no hood, no fur, no swoosh, no brand logo, no brand stripe, no print or lettering anywhere, no necklace, no chain, no bag, no guitar, no prop in hands, no shadow, no grey gradient background, no proportion change, no face change, no hairstyle change, no chibi, no adult face, no duplicated figure, no watermark.
```

## 实测要点（本角色）

- **比例锚点**写在 BODY 段（数值出处见 `character.md`），但**模型主要听形容词**（「头略大」「大圆眼」等）—— 这是**刻意的**：用户 2026-09-26 明确表示喜欢这种略风格化的比例，⛔ 不要改成严格的写实几何约束。
- 配色一律取 `character.md`「色值锁定」行；金线位次以 `shingip` 速查表为准（本角色：仅领口）。
- 主身份展示**一律无手持道具**（道具归设定表模块 10）。

---

## 附录 A · v1 prompt 重建版（⚠️ 非原始原文 · 据图与变更记录重建）

> **起因**：用户 2026-09-26 表示仍很喜欢 `_archived-v1/01-主身份展示-v1.png`，问它的提示词能否找回。
> **结论：原始 prompt 未保存。** 本文件直到本轮都**未被 git 跟踪**（`git status` 为 `??`），文档历代只保留「当前版」代码块，v1 原文在升版时被覆盖，**无历史可回滚**（`git log -- <该文件>` 为空）。
> **重建依据（三条）**：① 直接**读 v1 成图**提取视觉事实 —— 绿 T 恤 ＋ 胸口 `D G &` 方格印 ＋ 深灰蓝牛仔裤 ＋ 灰白帆布鞋 · **无任何背包或道具** · 标签落在**画面底部**且 `BACK` 被截断 · 左侧比例尺 7 格；② 本文档 v2–v6 的**逐版变更记录**（据此逆向撤销 4 处改动：标签句、服装、比例句、拨片）；③ `_group/refs/_prompt-师徒合图.md` 中保留的**绿 T 恤措辞**（同一件衣服，可直接复用）。
> **可信度**：结构（分段／顺序／背景与排版段）**高**；服装与道具段**高**（有图与合图措辞双重佐证）；比例段**中**（当年究竟写数字还是形容词已不可考，此处按 §8.3 第 1 条记录的当年口径写成**形容词版**）；个别修饰语**不可复原**。
> **用法**：需要重出「绿 T 恤 v1 形象」时以本段为起点。⚠️ **v1 那个"头略大"的比例并非来自几何锁，而是形容词引导 ＋ 生成随机性** —— 本段已写进该口径，但**不保证逐张复现**（这正是后来升级为 `PROPORTION LOCK` 的原因，见 v6 变更）。

```text
CHARACTER SHEET — module 3 "main identity display": a FOUR-VIEW FULL-BODY TURNAROUND of ONE single character, photorealistic 3D render, cinematic film-grade lighting, realistic skin / cotton fabric materials, extremely high detail.

CHARACTER — a youthful East-Asian boy of about 17 years old: rounded cheeks, soft jawline, slightly pointed chin — NOT an adult face, NOT a child face. VERY LARGE ROUND eyes (eye width about 24% of face width) with warm brown pupils and clearly visible white sclera, gaze lifted slightly upward in thought. Straight dark eyebrows with a soft natural arch. Small minimal nose. Small mouth with relaxed corners, slightly open. Warm light skin, a faint bluish shadow under the eyes from late-night study, and one small tuft of hair behind the ear that never lies flat.

HAIR — SHORT DARK-INK hair in an ASYMMETRIC CHOPPY FRINGE: on the RIGHT the bangs sweep long, past the eyebrow; on the LEFT they stop just above the eyebrow; an irregular parting between them. The sides are trimmed short with the RIGHT ear fully exposed. The TOP is voluminous and flows toward ONE side with an irregular uneven edge — NOT a smooth glossy helmet, NOT a round cap. The fringe breaks into several SHARP SEPARATED strands. The nape is tapered into a short undercut edge. NEVER bald, NEVER long hair, NEVER tied up.

BODY — a slim teenage boy. PROPORTION — the head should read as slightly LARGE for the body, with big expressive eyes, a COMPACT torso, proportionally SHORTER legs and slim arms: a storybook proportion, NOT a fashion proportion. Do NOT stretch the body upward and do NOT shrink the head. He is a YOUTH, not a child, not an adult. Both feet and both shoes fully visible.

COSTUME — a plain deep-green long-sleeve crew-neck cotton t-shirt with a single pale-green GRIDDED SQUARE PRINT on the chest containing the darker-green letters D G & — that embroidery is the ONLY lettering anywhere on the figure; the crew collar has a thin paler-green rib. Slim dark grey-navy denim jeans, straight, slightly worn at the knee. Grey low-top canvas sneakers with white rubber toe caps, laces tied short, worn at one heel. NO bag, NO guitar case, NO prop of any kind — his hands are EMPTY and relaxed at his sides.

LAYOUT: four full-body views of the SAME character at the SAME scale, evenly spaced left to right: FRONT, 3/4, SIDE, BACK. Each view carries a small clean English capital label placed ABOVE its figure. Identical pose, identical expression, identical proportions in all four views. To the left of the FRONT view, a thin vertical scale bar with tick marks, each tick equal to one head height, 7 ticks total.

BACKGROUND — ABSOLUTE REQUIREMENT: one COMPLETELY FLAT, UNIFORM, PURE WHITE (#FFFFFF) field covering the whole frame. FORBIDDEN: any gradient, vignette, studio falloff, floor, ground plane, horizon, backdrop edge, texture, AND any shadow whatsoever (no cast shadow under the feet, no contact shadow, no reflection). Perfectly even from edge to edge and corner to corner. Both feet and both shoes fully visible and clearly outlined so they do NOT disappear into the white. The bottom 12% of the image must be COMPLETELY EMPTY plain background — no text, no divider, no artwork.

Clean technical reference-sheet layout, minimal and orderly, no logo, no watermark, no decorative frame, no extra text beyond the four view labels.

NEGATIVE: no adult face, no mature features, no plastic skin, no glossy helmet hair, no hair colour change, no eyewear, no bag or backpack, no prop of any kind, no extra text or logo anywhere beyond the three letters D G &, no saturated or off-palette colour, no child proportions, no tiny-head, no fine-limbed fashion proportions, no deformed hands, no extra fingers, no duplicated character, no scenery, no watermark.
```

> **v1 重建版指纹**：代码块 **9 段 / 3784 字符**，`md5` = `42dc115b26071d7c241c04bea956d559`。（与主 prompt 的指纹分开计算，互不影响。）

## 附录 B · v1 图与当前图「并存」登记

用户明确要**两张并存**（都喜欢）。现状与影响评估：

| 文件 | 形象 | 定位 |
|---|---|---|
| `01-主身份展示.png` | **紫卫衣 v6**（现行） | ✅ **当前正式资产**（与 `character.md` 现行服装一致） |
| `_archived-v1/01-主身份展示-v1（绿T恤旧形象·比例基准·用户偏好保留）.png` | **绿 T 恤 v1** | 📌 **并存保留**（用户偏好；同时是「比例口径」的目视基准） |

**影响评估 → 小，但必须加一条约束**：

- ✅ **文件层面：无影响。** 同一目录多一张 PNG，不引入新的命名规则成本 —— `_archived-v1/` 本就是存放历史版本的地方。
- ⚠️ **规格层面有风险**：v1 是**绿 T 恤旧形象**，而 `character.md` 现行登记的是紫卫衣。**若不加标注，下游（配图／同框／视频）可能把它误当"现行形象"引用**，造成服装前后不一致。
- 📌 **因此立三条约定**：① v1 **留在 `_archived-v1/`**（不迁到正式目录，避免与现行资产并列而被误用）；② 文件名已写明「绿T恤旧形象·比例基准·用户偏好保留」，**勿删**；③ 它的身份是**"并存备选"**，不是"废稿" —— 这两个词的区别必须在文档里说清，否则下一个人会把它当垃圾清掉。

