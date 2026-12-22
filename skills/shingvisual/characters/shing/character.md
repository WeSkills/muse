# 角色包:悟小宝 (shing)

> **这是一个角色包。** 把"方法论"和"角色"拆开：方法论在 `references/`（通用常量），角色在 `characters/<名>/`（可替换、可新增、可移植）。
> 本角色包**自包含、可整包移植**——把整个 `characters/shing/` 目录拷走即可复用，不依赖技能其它部分。
> 以 `shingip` 为唯一权威来源，任何冲突以 shingip 为准。**版本号不在此处钉死**（以 `shingip/SKILL.md` frontmatter 为唯一准绳，避免双处漂移）。
> **角色事实**：见 `canonical.md`（由 shingip profile 生成）；年龄、出生年、色值、头身比不在本文件重复。
> 童年物证属**过去时**，只在"回想 / 我小时候 / 那会儿"语境出现，不得混入现代物证。
> 移植 `shingvisual`「不变型」方法论：**画风可换，悟小宝不变**。三道锁 = 长相锚点图 + 风格迁移写法 + 演技锚点图。

> **2026-09-26 形象重做（旧设计连同旧图一并废除）**：旧角色包（含全套 `refs/` 图）已删除，本轮**重写角色包**。
> 旧设计的问题是「衣冠古风 × 写实质感」的混血 —— 道袍／武人袍／云履 这类款式却要求写实渲染，两头顶着。
> 本轮**不改锚点、只重做表现层**：发色／耳相／道具／头身比／主色／金线位次 一律沿用 `shingip` 速查表（见下「外形」）。
> **画风体系改为双轨**：① **RENDER_S 半写实卡通（皮克斯味·§8.6）** —— 用于对外展示与归档的**角色设定表**（5 张式）；
> ② **RENDER_D 白描淡彩** —— 用于正文配图（默认档），墨线定形 + 平涂薄色，只取锁定色板内的色，与四套公众号模板同血统。
> **两档不得混用于同一张图。现状：设定表 5 张式、服装套系、演技锚点与长相锚点已出**（清单见 `设计记录.md`）。

## 角色包元信息

| 字段 | 悟小宝的值 |
|---|---|
| **名称 / 英文名** | 悟小宝 / shing |
| **默认画风(Style)** | **双轨**：`RENDER_S` 半写实卡通（皮克斯味·§8.6）（角色设定表）/ `RENDER_D` 白描淡彩（正文配图，默认） |
| **长相锚点图** | `refs/shing-ip-标准像.png`、`refs/shing-ip-半身.png`（**2 张已出**；prompt 正本 `refs/_prompt-长相锚点.md`） |
| **角色设定表** | `refs/角色设定表/`（**5 张已出**：`01-主身份展示`（四视图）／`02-表情`／`03-动作`／`04-细节`／`05-色彩色板`；另有 `06-服装设计-*` ×3 与 `01-主身份展示-{运动款, 冬季款}`；全部纯白平坦底） |
| **六套皮肤** | `refs/皮肤A-手绘淡彩.png` / `皮肤B-黑白线稿.png` / `皮肤C-水墨.png` / `皮肤D-扁平.png` / `皮肤E-水彩.png` / `皮肤F-马克笔.png` |
| **演技锚点图** | `refs/演技锚点/`（**5 张已出**：困惑好问 / 思考 / 顿悟 / 欣慰展示 / 敬畏；prompt 正本 `refs/演技锚点/_prompt-演技锚点.md`） |
| **姿态锚点图** | `refs/姿态锚点/`（**8 张已出**：站立 / 行走 / 奔跑 / 坐下 / 跳跃 / 挥手 / 指向 / 思考；prompt 正本 `refs/姿态锚点/_prompt-姿态锚点.md`） |
| **角色设定表** | `refs/角色设定表/`（5 张：四视图 / 表情 / 动作 / 细节 / 色彩色板，全部纯白底） |
| **同框** | 悟为行(weshing)为师、百小生(byshing)为师兄，可同框（见「同框规则」） |
| **是否每张必出** | 是——承担核心动作 + 演出本张情绪（讲解员角色） |

## 角色定义

艺校在读 / 年龄见 canonical、第三代继承人、师弟，教"怎么学 / 悟行"。《道德经》研习者，常把祖师、师父的话往经典里翻。真诚、活泼、困惑好问，像给朋友写信——不是"看"也不是"活"，是"学"，在祖师与师父之间来回翻、反复试。

## 外形（招牌识别符号，跨画风不变）

1. **深黑短发**（`#1B1917`，**非对称碎刘海**：右侧过眉、左侧短至眉上，中间一道不规则分缝；鬓角推短露耳、右耳完整露出；顶部蓬松且发流朝单侧、边缘不规整；刘海分成若干尖角分缕；后颈推起一条短茬。⛔ 不变色、⛔ 挑染、⛔ 光头、⛔ 丸子头、⛔ 光滑"圆罩／头盔"式顺滑）
2. **大圆眼**（暖棕瞳、眼白可见、眼神向上思索）+ **普通耳**（正常大小、贴脑、不招风）
3. **暖调浅肤**（亮部约 `#E9C6A9`；标准像中位采样 `#D38F6B`，含面颊阴影）
4. **上装（2026-09-26 重设计 · 全部落锁定色板）**：**经典紫 `#3B2575` 宽松圆领卫衣**（oversize、落肩、无印花无文字），
   内搭 **暖白 `#FAF8FF` 素圆领 T 恤**（领口露出一线）；**领口一线金 `#C9A96E`**（本角色唯一金线位次）。
   ⛔ 旧款「绿色 T 恤 ＋ 胸前 `D G &` 方格印花」**已废止** —— 理由：① **与锦紫帆布鞋互补撞色**（用户 2026-09-26 指出）；
   ② 那块字母印花属"设计感装饰"，在写实档里显成贴图；③ T 恤绿 `#5A7C45` / 印花格 `#DCE8CE` 均为**越板色**。
   新方案让**紫成家族**：上衣经典紫 `#3B2575` ＋ 鞋锦紫 `#7B4FA0`（同色系深浅两档）→ 既有他的主色，又不再撞色。
   **左胸标志（2026-09-26 用户要求「简单、换任意画面都不崩的符号」）**：左胸上方一枚**实心小拨片**（**圆角三角形**，上尖下宽），**暖白 `#FAF8FF`**、单色实心、无描边无细节，约**掌心 1/6** 大、位置固定在**左胸上方**。
   **为什么选拨片**：① 几何最简（一个三角形）→ **任意渲染档／缩略图／深浅底都不崩**；② 直指弹唱身份（民谣／吉他），比音符更不会被误认；③ 单色实心 → 白描淡彩档也读得出来；④ 不会被误读成字母或 logo。**备选符号**：小音符 `♪`（更直观，但笔画细、缩略图会糊）。
   **它在配色里的作用**：给「上紫 — 中灰白 — 下紫」的三段式补一个**视觉落点**（见参数总表）。
5. **下装**：**深炭灰 `#4b4a46` 直筒工装裤**（略宽松、裤脚堆一点）＋ **锦紫 `#7B4FA0` 低帮帆布鞋**（后跟磨偏一边）。
   鞋色取色板**早已声明**的「锦紫 = 悟小宝鞋色」；裤色由越板的 `#292D33` 收敛到色板内的深炭灰 `#4b4a46`。
   ~~**吉他琴袋**~~ —— **已废止（2026-09-28 用户定案：不要吉他）**。沿革：2026-09-26 斜挎书包换吉他琴袋 → 2026-09-28 连琴袋一并废止，任何场景（含场景配图）都不再出现吉他／琴袋。
6. **道具策略（2026-09-26 用户三次明确后定稿）**：① **主身份展示／设定表／三视图：一律无道具** —— 无琴袋、无书包、无手中物，silhouette 完全干净（用户：「主身份信息，不要添加吉他，参考 v1 的设计」）；② **其它场景配图：同样不出现吉他／琴袋**（2026-09-28 用户定案「不要吉他」，原「吉他尽量跟随」废止）。⛔ **不用斜挎书包**（已废止）；⛔ **不出现任何文具**（铅笔／马克笔／笔记本 —— v6 实测因 `late-night study` 联想在手里画出马克笔，已升 v7/v8 修掉）。
7. **细节（年龄见 canonical.md）**：**深墨 `#1C1335` 短发**（收敛越板的 `#1C1916`，视觉几乎无差）；耳后一小撮翘发（怎么压都压不平）；左手虎口有吉他指板磨出的薄茧；眼下有一点熬夜的淡青（高三）；袖口卷起一道（露出内搭的暖白）

**比例锁定**：艺校在读 / 年龄见 canonical，头身比 **1:7**，身形瘦长、窄肩细臂、腿长约占一半，非幼态、非成人。站姿默认正面全身，双臂自然垂放。

色值锁定：**上装经典紫 `#3B2575`**（主色 ✓）｜**内搭暖白 `#FAF8FF`** ✓｜**裤深炭灰 `#4b4a46`** ✓｜**鞋锦紫 `#7B4FA0`**（色板声明值 ✓）｜**发深墨 `#1C1335`** ✓｜领口金 `#C9A96E` ✓｜**肤亮 `#E9C6A9`** ⚠️（原「书包／琴袋深墨」项随琴袋废止移除）｜设定表底 `#FFFFFF`（RENDER_S）/ 配图底 `#F4F0FA`（RENDER_D）。

> ✅ **越板体检（2026-09-26 · v3 服装重设计后）**：原 5 处越板（肤 / 发 / T恤 / 印花 / 裤）**已收敛到 1 处** —— 发、T恤、印花、裤全部改用色板内颜色（发 → 深墨 `#1C1335`、上装 → 经典紫 `#3B2575`、裤 → 深炭灰 `#4b4a46`、印花直接废止）。**唯一例外：肤亮 `#E9C6A9`** —— 色板给本角色的肤色是「暖白 `#FAF8FF`」，但写实档下用在 17 岁少年脸上会显苍白。**待用户拍板**：① 沿用 `#E9C6A9`（明确记为色板例外）；② 改暖白 `#FAF8FF`（严格合规但偏白）；③ 给色板补一条「少年肤色」。

> ⚠️ **底separation 说明（2026-09-17）**：refs 全套已改为**纯白平坦底 + 零阴影**出图——
> 这样抠透明底只需阈值一行（实测四角均值 253–255、阈值 `<246` 一次成功、零碎屑，连水印都被顺带抠掉）。
> 旧「棚拍浅灰渐变底 + 脚下投影」版本（31 张）已随形象换代**删除**，不再留存。


## 两两比例（本角色 vs 其余三人 · 2026-09-26 立）

> **为什么要有这一节**：四人任意组合（2 人／3 人／4 人）同框时，**比例不能重新发挥** —— 否则会出现「两两站一起正常、三四人一起就失调」。
> 本节把本角色**对其余三人的比例**各记一条，**任取几人都能直接查**；四份合起来 ＝ 六对关系的双向正本。
> **权威排序（四份一致，详见 `shingvisual/references/character-sheet-spec.md` §9.1）**：身高 **悟为行 ＞ 神坦 ＞ 悟小宝 ＞ 百小生**。
> ⛔ **同框通用纪律**：① 所有组合一律**同一渲染档 ＋ 同一比例口径**（比例用形容词引导，不靠数字）；② 站位按本表与各自「同框规则」；③ **三人及以上**直接套本表，**不再重新设定比例**。

| 对手 | 身高关系 | 体量与头感差异 | 同框站位 |
|---|---|---|---|
| vs **悟为行**（徒 × 师 · 我矮他一头） | 比他**矮约一个头**（差距最明显的一对） | 我**瘦小少年**（头略大、腿短、四肢细）；他**厚实如树桩** | 我居**弟子位**（最前、略低半头）、提问手势朝他 |
| vs **神坦**（徒 × 祖 · 我矮他约四分之一头） | 比他**矮约四分之一个头** | 我**瘦小**；他**魁伟宽厚**且**端坐高位** | 他**端坐高位**、我在前侧略下 |
| vs **百小生**（师弟 × 师兄 · 我矮他一头） | 比我师兄**矮约一个头**（四人里**最矮**） | 我**更瘦更小**（但头身感相近）；他**中等微胖** | **师兄弟并立**（他略高／在前按各包同框规则），靠姿态区分：我发问、他记注 |

## 参数总表（出图用 · 一览）

> 把散在各处的出图参数收成一张表 —— 写 prompt 时**直接照抄本表**，不必回翻全文。

| 参数 | 值 |
|---|---|
| 主色 / 内搭 | 上装经典紫 `#3B2575`（宽松卫衣）/ 内搭暖白 `#FAF8FF` 素 T；裤深炭灰 `#4b4a46` |
| 金线位次 | **仅领口**（细一线） |
| 肤色 / 鞋 | 暖白 `#FAF8FF`（⚠️ 现值 `#E9C6A9` 越板，待定）/ **锦紫 `#7B4FA0` 低帮帆布鞋**（新） |
| 比例锚点 | 头身比 **1:7**（锚点，非写实约束） |
| 四个识别符 | ① 非对称碎刘海（右过眉、左至眉上）② 大圆眼（眼宽≈脸宽 24%）③ **紫成家族**（经典紫卫衣 ＋ 锦紫帆布鞋）④ 琴袋 —— **已废止**（2026-09-28 用户定案「不要吉他」；识别符以 ①②③ 为准） |
| 左胸标志 | **实心小拨片**（圆角三角形、暖白 `#FAF8FF`、单色无描边、约掌心 1/6、固定左胸上方）—— 同时是配色的**视觉落点** |
| 道具策略 | **所有场景一律无道具**（2026-09-28 用户定案「不要吉他」——主身份展示／设定表本就干净剪影，场景配图原「吉他尽量跟随」一并废止）；⛔ 书包已废止；⛔ 文具一律不出现（v6 曾误出马克笔） |
| **出图实测口径（比例）** | 锚点按 `shingip`（1:7）。2026-09-26 实测结论：**photorealistic 措辞下模型先验 ≈1:4.5，数字锁拉不动**（写 1/4→3.87、1/6→4.45/4.49、1/7→3.68）；**换成 §8.6 半写实卡通配方（皮克斯味）后一次到位 1:6.04**（目标 v1＝5.93，偏差 0.11）——**画风先验会改变数字锚的执行度，换画风必须重新量测**。定稿：v13 ＝ ONE SIXTH 锁 ＋ 皮克斯配方（详见 `_prompt-主身份展示.md` v9–v13 变更段）。 |
| 默认表情 | 困惑好问（眼神上瞟、嘴微张） |
| 底色 | 设定表 `#FFFFFF`（`RENDER_S`）／配图 `#F4F0FA`（`RENDER_D`） |
| 渲染档 | `RENDER_S` 半写实卡通（皮克斯味·§8.6）（设定表）／`RENDER_D` 白描淡彩（配图） |

## 同框规则（师徒合图 · shingbot 专属）

- 悟为行在场时悟小宝为**弟子位**（略低半头、提问手势朝师）；百小生为**师兄并立**（百小生略高/在前）。
- ⛔ 不抢师位：悟小宝是"学的人"，动作以提问/记录/困惑为主，师父（悟为行）立如树兜底、祖师（神坦）端坐开示，层级靠站位分。
- 信息图 / 流程图里悟小宝当**讲解员**（C 位讲解），师不必出。
- ✅ **画风统一（2026-09-26 已消除撕裂前提）**：四角色统一走 `RENDER_S` 写实档 + 纯白平坦底 + 零阴影，实测四人同框渲染与光影一致，不再需要"统一下游画风档位"。同框的**比例与站位**见 `shingvisual/references/character-sheet-spec.md` §9。

## ⛔ 表情/动作随内容情绪变化（本角色最核心一条）

不能锁一张呆脸。每张图按"这一张要讲的认知点"换表情/动作。

| 内容情绪 | 表情 | 动作 |
|---|---|---|
| 常态 / 好问 | 困惑好问 | 大圆眼眼神上、嘴微张，身体略前倾 |
| 思考 / 琢磨 | 挠头摸耳 | 右手轻触右耳、眼神斜上 |
| 顿悟 / 开窍 | 双眼放大、嘴微 O | 身体微前倾、抬手比划 |
| 敬畏 / 受教 | 低头、眼神下 | 身体前倾 15° |
| 欣慰 / 展示 | 眉目舒展、夸张微笑 | 双手向观众微展示 |

判据：遮住脸只看神态，猜得出这张在思考还是顿悟——猜对才合格。

**⛔ 八格不得同质化（2026-09-26 用户指出「这一版人物的表情不行」）**：靠**肌肉级差异**拉开 —— 眉形（平／挑／内压／下垂）、眼睑（睁到最大／半闭／眯）、嘴形（抿线／小圆／大张露齿／O 型／嘴角下坠）三者**至少两项不同**；⛔ 严禁八格都是同一个浅笑。逐格定义：

| # | 表情 | 眉 | 眼 | 嘴 |
|---|---|---|---|---|
| 1 | 困惑好问 | 眉心上挑 | 眼圆睁 | 微张成小圆 |
| 2 | 思考 | 眉内侧下压 | 眼向左下看 | 抿成一线 |
| 3 | 顿悟 | 双眉高挑 | **睁到最大**、瞳孔高光 | 张成 O 型 |
| 4 | 敬畏 | 眉平 | **眼睑半闭** | 闭合、下巴内收 |
| 5 | 欣慰 | 眉平展 | 眼角挤出笑纹 | 嘴角上扬**不露齿** |
| 6 | 兴奋 | 双眉高挑 | 眼睛放光 | **大张露齿** |
| 7 | 泄气 | **眉尾下垂** | 半闭、视线下垂 | **嘴角下坠**、肩垮 |
| 8 | 专注 | **眉低压** | 眼神定住 | 紧闭、下颌略收 |
现成表情素材见 `refs/演技锚点/`（10 种），姿态素材见 `refs/姿态锚点/`（8 种）。

## 跨画风一致性

三道锁：长相锚点图锁外形 + 风格迁移写法 + 演技锚点图锁表情。原则：**角色一致 > 画风纯度**。

- 所有皮肤都传 `refs/shing-ip-标准像.png` 作参考图（`image` + `input_fidelity: high`）锁角色；不传 = 脸型/发型/服装/比例全漂移。
- **出图必带「纯白平坦底 + 零阴影」约束**（见 `references/character-kit.md` 铁律一）；透明底版另存 `refs/透明底/`。
- **图生图现已可用**（2026-09-16 实测通过）。旧版因"本部署无 image-to-image 模型"而改用纯文本锁形，该绕行方案已成为备选。
- 换风格时 prompt 写死：`Keep EXACTLY the face / hairstyle / body proportions / clothing structure. ONLY change the rendering style to [X].`

## 跨画风锁形骨架段（生成时**逐字复用** · 第二道锁）

> ⚠️ 骨架段（**2026-09-26 随角色包重做复核**）：头部五官用英文解剖术语 + 几何百分比锁定，身高用几何比例锁。
> 本轮画风 = `RENDER_S`（角色设定表）/ `RENDER_D`（正文配图）；把下面这段逐字粘进 prompt，只替换 `{表情}` 与 `[RENDER_X]`。

```text
[HEAD-LOCK-EN] Exact same face every time: youthful East-Asian boy face, around 17 years old, rounded cheeks with a soft jawline and a slightly pointed chin, NOT an adult face and NOT a child face. VERY LARGE ROUND eyes (eye width about 24% of face width, eye centres at about 50% of face height) with warm BROWN pupils, white sclera clearly visible, gaze directed UP and slightly RIGHT. Straight dark eyebrows with a natural soft arch. Small minimal nose. Small mouth, corners relaxed, slightly open. Skin warm light tone #E9C6A9. Detail: a faint bluish shadow under the eyes from late-night study; one small tuft of hair behind the ear that never lies flat.
[HAIR-LOCK-EN] SHORT BLACK hair #1B1917 in an ASYMMETRIC CHOPPY FRINGE: on the RIGHT the bangs sweep long, past the eyebrow; on the LEFT they stop just above the eyebrow; an irregular parting between them. Sides trimmed short with the RIGHT ear fully exposed. The TOP is voluminous and the hair flows toward ONE side with an irregular, uneven edge — NOT a smooth glossy helmet or round cap. The fringe breaks into several SHARP SEPARATED STRANDS. The nape is tapered into a short undercut edge. NEVER bald, NEVER long hair, NEVER tied up, NEVER a different hair colour, NEVER highlights, NEVER dyed.
[BODY-LOCK-EN] Slim teenage boy, around 17 years old, head-to-body ratio about 1:7 (head is roughly 14% of total body height) — a YOUTH, not a child, not an adult. Narrow shoulders, long straight legs (about half the total height), slender arms. Figure fills about 90% of the canvas vertical extent. NEVER chibi, NEVER toddler proportions, NEVER adult 1:8 fashion proportions. SAME 1:7 in every style.
[CLOTH] A LOOSE CLASSIC-VIOLET #3B2575 oversized crew-neck sweatshirt, drop shoulders, PLAIN — no print, no lettering, no logo of any kind; worn over a PLAIN WARM-WHITE #FAF8FF crew-neck t-shirt whose collar shows as one narrow line. ONE thin GOLD #C9A96E line at the collar — his only gold. Deep charcoal #4b4a46 straight work trousers, slightly loose with a little break at the ankle. VIOLET low-top canvas sneakers #7B4FA0, worn at one heel — the violet shoes answer the violet sweatshirt as the same colour family in two depths, this is his signature. A slim dark-ink #1C1335 GUITAR CASE slung on his BACK with the strap crossing his chest — the guitar travels with him in EVERY view, including the identity / turnaround views. On the LEFT CHEST of the sweatshirt there is ONE small FLAT SOLID PICK emblem — a rounded triangle (guitar-pick shape), warm white #FAF8FF, single colour, no outline, no detail, about one-sixth of a palm wide, always in the same place. Both feet and both shoes always fully visible. No shoulder bag. Nothing else in his hands.
[POSE] Standing FRONT view, arms relaxed at his sides, feet slightly apart.
[NEG] no adult face, no plastic or mature features, no change of hair colour or hairstyle, no eyewear, no pencil or notebook or prop, no extra text or logo anywhere, no cropping of the head / hands / legs / shoes, no chibi, no big-head, no deformed hands or extra fingers.
{表情}
[RENDER_X] ONLY change rendering style to: [本画风specific].
```

`{表情}` 默认（困惑好问）：`gaze UP-RIGHT, eyebrows slightly raised, mouth corners relaxed, puzzled-curious`

情绪代换示例（`refs/演技锚点/` 已有全部 10 种）：思考→`head tilted, RIGHT hand to right ear, gaze UP-LEFT`；顿悟→`eyes widened with highlight, gaze UP-RIGHT spark, mouth small O, body forward 10°`；敬畏→`head bowed, gaze DOWN, body forward 15°`。

## [RENDER] 两档渲染（2026-09-26 新定 · 仅换渲染，角色不变）

| 档 | 用途 | 写法要点 |
|---|---|---|
| **RENDER_S 半写实卡通（皮克斯味·§8.6）** | **角色设定表**（对外展示 / 归档 / 生图参考输入） | photorealistic render；皮肤见毛孔与与年龄相符的细纹；衣料有织纹、磨损与褶皱的物质感；受控柔光；**颜色仍只用 `shingip` 锁定色板内的 16 色**，不得因写实而提升饱和度 |
| **RENDER_D 白描淡彩** | **正文配图（默认档）** | 单一实心墨线（粗细统一、不排线），淡彩只做平涂薄色，大留白；无渐变、无 3D 明暗、无投影 |

两档共用约束：① 色值只用 `shingip`「全局色板」内的颜色，不得引入色板外颜色；② **纯白平坦底 + 零阴影**（`references/character-kit.md` 铁律一）；③ 头身比与五官按下方骨架段逐字锁；④ 同一张图不得混用两档；⑤ 标签置于面板**正上方**（铁律二），右下角留空以避水印。本包只定主线两档（RENDER_S / RENDER_D）。

## ⛔ 两档形态: 完整版 / 极简版

| 形态 | 长相 | 锚点图 | 用在 |
|---|---|---|---|
| **完整版** | 经典紫宽松卫衣（内搭暖白）+ 深炭灰工装裤 + **锦紫帆布鞋**，全细节（原「+ 斜挎书包」已随 0.1.7/0.1.10 道具定案废止） | `refs/shing-ip-标准像.png` | 主角戏：演表情、看细节、占 C 位、封面/产品 |
| **极简版** | **只留 大圆眼 + 深黑短发 + 紫色卫衣轮廓（含锦紫鞋一点）** 三个最强招牌，扔掉衣褶细节，干净简笔 | `refs/shing-极简形态.png`（**已出** 0.5.1） | 人小物大 / 极简留白：能缩小、能陷进场景 |

- 要角色**演情绪、要记忆点、要精致** → 完整版；
- 要**克制留白、人小物大、融进场景** → 极简版（保留大圆眼 + 深黑短发 + 紫色卫衣轮廓——原「绿T恤轮廓」为 v8 前旧形象口径，已随 0.1.7 服装重设计更正）。
- ⛔ **极简版的萌核心 = 大圆眼 + 深黑短发**，简化线条时这两样必须留，否则丢萌变陌生火柴人。

## 性格

真诚、活泼，像给朋友写信。带点年轻人的观察和困惑，善于把抽象概念翻译成自己的话。叙事内核转向《道德经》——不满足于"看懂一个相"，更想弄明白"这个相后面那股劲儿，是不是道在动"。常在笔记里写"歪理解"，两边拿去给祖师和师父看。

## 禁止

- ⛔ 光头 / 变色发型 / 挑染 / 丸子头 / 长发
- ⛔ 成年人脸、成熟五官、1:8 时装比例
- ⛔ 幼态脸（少年，不是幼儿也不是成人）
- ⛔ 旧 v8 发型（顺滑侧分、整片刘海遮住额头、光滑"圆罩／头盔"式）——v9 一律用**非对称碎刘海**
- ⛔ 招风耳
- ⛔ 铅笔 / 笔记本 / 背包 / 帽子 / 眼镜 / 任何手持道具（旧版道具已随紫袍形象废止）
- ⛔ 在卫衣上加**除左胸那枚小拨片之外**的任何印花、文字、字母或 logo；⛔ 不得把拨片改成复杂图形、加描边或变形
- ⛔ 裁切头部 / 手 / 腿 / 鞋（全身像必须拍到鞋底）
- ⛔ 语气老成、卖弄、装聪明、居高临下
- ⛔ 丢招牌（大圆眼 / 深黑短发 / 锦紫帆布鞋 / 领口一线金）
- ⛔ 引入 `shingip` 全局色板以外的颜色（高饱和 / 荧光 / 渐变底 / 未声明色）
- ⛔ 同一张图混用 `RENDER_S` 与 `RENDER_D` 两档

## 英文描述（注入 prompt IP 段，`{表情}` 按本张替换）

```text
{表情} a slim teenage East-Asian boy, around 17 years old, with a youthful vibe (Wuxiao Bao / shing), head-to-body ratio about 1:7 (slender, long legs, clearly a youth — NOT a child, NOT an adult). Short dark-ink #1C1335 hair in an ASYMMETRIC CHOPPY FRINGE — right side sweeping past the eyebrow, left side stopping just above it, an irregular parting between; top voluminous and flowing to ONE side with an uneven edge, fringe breaking into several sharp separated strands, nape tapered short; NEVER a smooth glossy helmet. Warm light skin tone #E9C6A9. Normal ears tucked close to the head, small earlobes — NOT sticking out. Very large round eyes with warm brown pupils and clearly visible white sclera, looking upward in thought. Straight dark eyebrows with a soft natural arch. Small mouth, corners relaxed, slightly open (confused). Wearing a loose CLASSIC-VIOLET #3B2575 oversized plain crew-neck sweatshirt with no print and no lettering, over a plain warm-white #FAF8FF crew-neck t-shirt whose collar shows as one narrow line, with ONE thin gold #C9A96E line at the collar; deep charcoal #4b4a46 straight work trousers; VIOLET low-top canvas sneakers #7B4FA0, worn at one heel; a slim dark-ink GUITAR CASE slung on his back with the strap crossing his chest — the guitar travels with him even in this identity view. On the left chest of the sweatshirt: ONE small flat solid WARM-WHITE guitar-pick emblem (rounded triangle, single colour, no outline, no text). Both feet and both shoes fully visible. No shoulder bag, no pencil, no notebook, no hat. Standing front view, arms relaxed at his sides, Render per **RENDER_S** (photoreal, palette-locked) for setting sheets, or **RENDER_D** (ink line art + flat palette washes, no gradient) for article illustrations — never mix the two in one sheet. Plain pure-white background, no scenery, no emblems, no badge medallion, no extra text.
```
