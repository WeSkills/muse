# 角色包:神坦祖师 (titan)

> **这是一个角色包。** 把"方法论"和"角色"拆开：方法论在 `references/`（通用常量），角色在 `characters/<名>/`（可替换、可新增、可移植）。
> 本角色包**自包含、可整包移植**——把整个 `characters/titan/` 目录拷走即可复用，不依赖技能其它部分。
> 以 `shingip` 为唯一权威来源，任何冲突以 shingip 为准。**版本号不在此处钉死**（以 `shingip/SKILL.md` frontmatter 为唯一准绳，避免双处漂移）。
> **角色事实**：见 `canonical.md`（由 shingip profile 生成）；年龄、出生年、色值、头身比不在本文件重复。
> 童年物证属**过去时**，只在"回想 / 我小时候 / 那会儿"语境出现，不得混入现代物证。
> 移植 `shingvisual`「不变型」方法论：**画风可换，神坦不变**。三道锁 = 长相锚点图 + 风格迁移写法 + 演技锚点图。

> **2026-09-26 形象重做（旧设计连同旧图一并废除）**：旧角色包（含全套 `refs/` 图）已删除，本轮**重写角色包**。
> 旧设计的问题是「衣冠古风 × 写实质感」的混血 —— 道袍／武人袍／云履 这类款式却要求写实渲染，两头顶着。
> 本轮**不改锚点、只重做表现层**：发色／耳相／道具／头身比／主色／金线位次 一律沿用 `shingip` 速查表（见下「外形」）。
> **画风体系改为双轨**：① **RENDER_S 半写实卡通（皮克斯味·§8.6）** —— 用于对外展示与归档的**角色设定表**（5 张式）；
> ② **RENDER_D 白描淡彩** —— 用于正文配图（默认档），墨线定形 + 平涂薄色，只取锁定色板内的色，与四套公众号模板同血统。
> **两档不得混用于同一张图。现状：设定表 5 张式、服装套系、演技锚点与长相锚点已出；极简形态待生成**（清单见 `设计记录.md`）。

## 角色包元信息

| 字段 | 神坦的值 |
|---|---|
| **名称 / 英文名** | 神坦祖师 / titan |
| **默认画风(Style)** | **双轨**：`RENDER_S` 半写实卡通（皮克斯味·§8.6）（角色设定表）/ `RENDER_D` 白描淡彩（正文配图，默认） |
| **长相锚点图** | `refs/titan-ip-标准像.png`、`refs/titan-ip-半身.png`（**2 张已出**；prompt 正本 `refs/_prompt-长相锚点.md`） |
| **角色设定表** | `refs/角色设定表/`（**5 张已出**：`01-主身份展示`（四视图）／`02-表情`／`03-动作`／`04-细节`／`05-色彩色板`；另有 `06-服装设计-*` ×3 与 `01-主身份展示-{运动款, 冬季款}`；全部纯白平坦底） |
| **演技锚点图** | `refs/演技锚点/`（**5 张已出**：开示 / 点化 / 留白 / 威严 / 慈和；prompt 正本 `refs/演技锚点/_prompt-演技锚点.md`） |
| **同框** | 悟为行(weshing)、百小生(byshing)、悟小宝(shing) 师徒同框，见「同框规则」 |
| **是否每张必出** | 否——按选题，祖师视角图（开示/讲道/点化）才出，不抢主角戏 |

## 角色定义

开眼人、授业源头，第一代，教"怎么看"。每张配图承担"点化/开示"的核心气场——像山不动而容万物，永远不替人下结论，留半口气。

## 外形（招牌识别符号，跨画风不变）

1. **光头**（⛔ 绝无毛发/假发；**颅顶圆润饱满、写实灯光下压出一道弧状高光** —— 让「光头」本身成为识别符）
2. **垂肩耳**（大而厚、耳廓结构清晰；**耳垂明显下垂、几近锁骨** —— 本角色最不可替代的剪影特征，写实档下要做得**比真人更足**）
3. **白色长寿眉**（**眉梢超过眼角、向外上方飞扬**，形成「白眉外扬」的侧影）+ **过胸白须**（微向外飘）
4. **深夜紫 `#0F0B2C` 道袍** + 金 `#C9A96E` **领口双 V 平行金线**（两条清晰平行、有宽度）/ 袖口 / 下摆三处金线（后两处加宽到一眼可辨）；内领经典紫 `#3B2575` 露出一线
5. **左手折叠经卷**（`#FAF8FF` 暖白 + `#1C1335` 边框）；**白色云履** `#FAF8FF`（金边）
6. **全莲花坐**，纯 `#F4F0FA` 浅底背景（无场景 / 无徽章 / 无缝）
7. **细节（年龄见 canonical.md）**：脊背仍直、坐如钟，68 岁不显老态；指节粗大、掌心有旧茧（山里做活留下的）；眉梢白得更透、眼尾一道细纹

**四个夸张化招牌（剪影级识别 · 写实档下要做得比真人更足）**：① 圆颅光头；② 白眉外扬（眉梢过眼角）；③ 耳垂垂肩；④ 领口双 V 平行金线。
> 2026-09-26 用户反馈「神坦显得没有特点」→ 本轮把此四条从「标准老人特征」加重为**剪影级识别符**。

> 色值 / 比例 / 道具：见 `canonical.md`（由 shingip profile 生成）；本文件只写形状与服装细节。


## 两两比例（本角色 vs 其余三人 · 2026-09-26 立）

> **为什么要有这一节**：四人任意组合（2 人／3 人／4 人）同框时，**比例不能重新发挥** —— 否则会出现「两两站一起正常、三四人一起就失调」。
> 本节把本角色**对其余三人的比例**各记一条，**任取几人都能直接查**；四份合起来 ＝ 六对关系的双向正本。
> **权威排序（四份一致，详见 `shingvisual/references/character-sheet-spec.md` §9.1）**：身高 **悟为行 ＞ 神坦 ＞ 悟小宝 ＞ 百小生**。
> ⛔ **同框通用纪律**：① 所有组合一律**同一渲染档 ＋ 同一比例口径**（比例用形容词引导，不靠数字）；② 站位按本表与各自「同框规则」；③ **三人及以上**直接套本表，**不再重新设定比例**。

| 对手 | 身高关系 | 体量与头感差异 | 同框站位 |
|---|---|---|---|
| vs **悟为行**（师 × 徒 · 我矮他大半个头） | 比他**矮约大半个头**（他是四人里最高的站立者） | 我更**宽厚魁梧**、坐姿加持头位最高；他更**紧实**、肩背极宽如树桩 | 我**端坐高位**（低石／矮台），他立于我侧略前 |
| vs **悟小宝**（祖 × 徒 · 我高他约四分之一头） | 比他**高约四分之一个头** | 我**魁伟成年**、他**瘦小少年**（头略大、腿短） | 他居**弟子位**（最前、略低半头）、提问手势朝我 |
| vs **百小生**（祖 × 徒 · 我矮他大半个头） | 比他**矮约大半个头** | 我**宽厚**、他**中等微胖**（头略大、身偏短） | 他**师侧略后半步**当记录者 |

## 参数总表（出图用 · 一览）

> 把散在各处的出图参数收成一张表 —— 写 prompt 时**直接照抄本表**，不必回翻全文。

| 参数 | 值 |
|---|---|
| 主色 / 内领 | 深夜紫 `#0F0B2C` / 经典紫 `#3B2575` |
| 金线位次 | **领（双 V 平行）· 袖口 · 下摆**，共三处 |
| 肤色 / 鞋 | 暖白 `#FAF8FF` / 暖白布鞋（**金边**） |
| 比例锚点 | 头身比 **1:6.5**（**锚点，非写实约束** —— 本站刻意保留略风格化比例） |
| 四个识别符 | ① 圆颅光头（弧状高光）② 白眉外扬 ③ 耳垂垂肩 ④ 领口双 V 金线 |
| 道具策略 | **所有场景一律无道具**（2026-09-28 用户定案：不出现书籍——原「手抄本《道德经》＋手边册」及其干叶书签细节一并废止） |
| 默认表情 | 慈祥垂目（半闭、嘴角平） |
| 底色 | 设定表 `#FFFFFF`（`RENDER_S`）／配图 `#F4F0FA`（`RENDER_D`） |
| 渲染档 | `RENDER_S` 半写实卡通（皮克斯味·§8.6）（设定表）／`RENDER_D` 白描淡彩（配图） |

## 同框规则（师徒合图 · shingbot 专属）

- 神坦常居 **C 位或高位**（端坐），弟子在前/侧下方，体现"祖师→师父→徒"的纵深层第。
- ⛔ **不抢戏**：弟子在场时神坦仍稳坐，不站起来跟弟子抢动作；多角色同框各自保招牌，靠站位分层级。
- 信息图 / 流程图里神坦可不出，让悟小宝当讲解员即可（避免分散注意力）。
- 同框统一：一律 **`RENDER_S` 写实档 + 纯白平坦底 + 零阴影**（`references/character-kit.md` 铁律一），保证同画风同人。
  （2026-09-26 更正：原写「共用 `#F4F0FA` 背景与 4px 黑轮廓纯色笔刷」是平涂时代写法，与现行渲染档冲突。）
  同框的**比例与站位**见 `shingvisual/references/character-sheet-spec.md` §9。

## ⛔ 表情/动作随内容情绪变化（本角色最核心一条）

不能锁一张呆脸。每张图按"这一张要讲的认知点"换表情/动作/道具。

| 内容情绪 | 表情 | 动作/道具 |
|---|---|---|
| 开示 / 讲道 | 抬眼微睁、从容 | 右手轻抬示意、气口从容，经卷竖持 |
| 点化 / 顿悟 | 目光落定、嘴角微扬 | 手抚经卷、目光落在某处 |
| 留白 / 反诘 | 半闭更甚、略垂首 | 闭目养神，留半口气不替人下结论 |
| 威严 / 立规矩 | 微微睁眼、气场一沉 | 不怒自威，坐姿不动如山 |
| 慈和 / 接纳 | 慈祥垂目、平笑 | 双手安放膝上，白须微垂 |

判据：遮住脸只看神态，猜得出这张在开示还是留白——猜对才合格。

## 跨画风一致性

三道锁：长相锚点图锁外形 + 风格迁移写法 + 演技锚点图锁表情。原则：**角色一致 > 画风纯度**。
- 所有皮肤都传 `refs/titan-ip-标准像.png` 作 `--reference` 锁角色（不传 = 发型/服装/道具全漂移）。
- **图生图现已可用**（2026-09-16 实测通过）：出图时传长相锚点图作参考（`image` + `input_fidelity: high`）锁角色，并逐字复用下方骨架段作第二道锁；**锚点图就位前，骨架段是唯一锁**。

## 跨画风锁形骨架段（生成时**逐字复用** · 第二道锁）

> ⚠️ 骨架段（**2026-09-26 随角色包重做复核**）：本轮画风 = `RENDER_S`（角色设定表）/ `RENDER_D`（正文配图）。
> 长相锚点图 `refs/titan-ip-标准像.png`（待生成）。把下面这段逐字粘进 prompt，只替换 `{表情}` 与 `[RENDER_X]`。

把下面这段**逐字**粘进每个画风 prompt，仅替换 `{表情}` 与 `[RENDER_X]` 两处。

```text
[HEAD-LOCK-EN] Exact same face every time: COMPLETELY BALD head, smooth clean scalp, ROUND FULL cranium carrying one clean arc of highlight (the bald head itself is the identifier), NO hair, NO hairline shadow. Longevity eyebrows (white) with the tips sweeping WELL PAST the outer eye corners and flaring up-and-outward. Eyes HALF-CLOSED looking down, outer corner slightly raised, compassionate Buddha-eye, small black pupils. Straight nose bridge, round fleshy nose tip (hanging-nose), simple lines. Mouth closed gentle smile, partially hidden by long white beard, corners slightly up. LONG WHITE BEARD past chest, naturally hanging, slightly flaring outward. SHOULDER-DROOPING EARS — large and thick with earlobes hanging distinctly toward the collarbones; EXAGGERATE this beyond a real person's, it is the character's most irreplaceable silhouette cue. Warm white skin #FAF8FF.
[BODY-LOCK-EN] Mature man around 68 years old (born 1958), broad shoulders thick back, dignified sturdy build (NOT obese), back still straight, posture upright like a bell — aged but NOT frail, NOT hunched. Head-to-body ratio about 1:6.5 (mature adult, NOT a child). Figure fills ~90% of canvas vertical extent. NEVER chibi, NEVER baby, NEVER tiny-head stretch, NEVER youthful slim. Detail: thick knuckles and old calluses on the palms (years of mountain work); eyebrows whiter toward the tips; one fine line at the outer corner of each eye; the folded scroll's corners worn round, with a dried leaf tucked in as a bookmark.
[CLOTH] Deep night-purple #0F0B2C Taoist robe; gold #C9A96E trim on the collar as TWO CLEARLY PARALLEL WIDE V-STRIPES, plus single gold bands on cuffs and hem, wide enough to read at a glance; wide deep-purple sleeves with gold cuff trim, naturally draping; inner collar #3B2575. White cloud-shoes #FAF8FF (square-toe flat monk shoes) with gold #C9A96E edge, flat sole. Left hand holds a folded scroll (#FAF8FF body, #1C1335 border), vertical, ~1/3 unrolled. Full lotus sitting pose (cross-legged double), body upright relaxed; right hand resting on right knee empty, left hand holds scroll. Pure #F4F0FA background, no scenery no emblems.
[NEG] no hair, no wig, no youthful face, no angry eyebrows, no short beard, no modern clothing, no gold except collar/cuff/hem, no change to bald head, no scenery, no emblems, NO child proportions, NO tiny-head stretch.
{表情}
[RENDER_X] ONLY change rendering style to: [本画风specific].
```

`{表情}` 默认（慈祥垂目）：`eyes half-closed looking down, compassionate smile, long white beard gently hanging, hands resting (scroll in left)`

## [RENDER] 两档渲染（2026-09-26 新定 · 仅换渲染，角色不变）

| 档 | 用途 | 写法要点 |
|---|---|---|
| **RENDER_S 半写实卡通（皮克斯味·§8.6）** | **角色设定表**（对外展示 / 归档 / 生图参考输入） | photorealistic render；皮肤见毛孔与与年龄相符的细纹；衣料有织纹、磨损与褶皱的物质感；受控柔光；**颜色仍只用 `shingip` 锁定色板内的 16 色**，不得因写实而提升饱和度 |
| **RENDER_D 白描淡彩** | **正文配图（默认档）** | 单一实心墨线（粗细统一、不排线），淡彩只做平涂薄色，大留白；无渐变、无 3D 明暗、无投影 |

两档共用约束：① 色值只用 `shingip`「全局色板」内的颜色，不得引入色板外颜色；② **纯白平坦底 + 零阴影**（`references/character-kit.md` 铁律一）；③ 头身比与五官按下方骨架段逐字锁；④ 同一张图不得混用两档；⑤ 标签置于面板**正上方**（铁律二），右下角留空以避水印。本包只定主线两档（RENDER_S / RENDER_D）。

## ⛔ 两档形态: 完整版 / 极简版

| 形态 | 长相 | 锚点图 | 用在 |
|---|---|---|---|
| **完整版** | 深夜紫道袍+金线领袖口+白须+垂肩耳+折叠经卷+光头，全细节 | `refs/titan-ip-标准像.png`（RENDER_B，待生成） | 主角戏：开示、讲道、占 C 位、封面 |
| **极简版** | **只留深夜紫袍+垂肩耳+长寿眉+白须**四个最强招牌，扔掉经卷细节，干净简笔+深夜紫（RENDER_D 最简档） | `refs/titan-极简形态.png`（**已出** 0.5.1） | 人小物大 / 极简留白：能缩小、能陷进场景 |

- 要角色**演情绪、要记忆点、要精致** → 完整版；
- 要**克制留白、人小物大、融进场景** → 极简版。

## 性格

慈祥、深邃、略带神秘，慢条斯理，"祖师告诉你"；言谈常带《道德经》的留白与气口，像山不动而容万物，永远不替人下结论，留半口气。

适合：开示、讲道、点化、师徒问答。

## 禁止

- ⛔ 毛发 / 假发 / 发际线阴影（就光头）
- ⛔ 一套图表情雷同 / 全程呆脸
- ⛔ 权威总结式说教（"答案就是……"）、绝对判断词、网红感叹
- ⛔ 丢招牌（光头 / 垂肩耳 / 白须 / 紫袍金线）
- ⛔ 抢弟子戏、离开端坐位、无端站起- ⛔ 引入 `shingip` 全局色板以外的颜色（高饱和 / 荧光 / 渐变底 / 未声明色）
- ⛔ 同一张图混用 `RENDER_S` 与 `RENDER_D` 两档

## 英文描述（注入 prompt IP 段，`{表情}` 按本张替换）

```text
{表情} a dignified mature man around 68 years old (born 1958, Shen Tan / titan), the founding master, broad shoulders and thick back, dignified sturdy build (NOT obese), head-to-body ratio about 1:6.5 (mature adult, NOT a child). COMPLETELY BALD head with smooth clean scalp, NO hair. White longevity eyebrows with tips sweeping well past the outer eye corners and flaring outward. Eyes half-closed looking down, outer corner slightly raised, compassionate Buddha-eye, small black pupils. Straight nose bridge, round fleshy nose tip. Mouth closed gentle smile, partially hidden by a LONG WHITE BEARD past chest, naturally hanging and slightly flaring. SHOULDER-DROOPING EARS, large and thick with earlobes hanging toward the collarbones. Wearing deep night-purple #0F0B2C Taoist robe with gold #C9A96E trim on the collar as TWO CLEARLY PARALLEL WIDE V-STRIPES, single gold bands on cuffs and hem; wide deep-purple sleeves with gold cuff trim draping; inner collar #3B2575. White cloud-shoes #FAF8FF with gold edge, flat sole. Left hand holds a folded scroll (#FAF8FF body, #1C1335 border), vertical, ~1/3 unrolled. Full lotus sitting pose, body upright relaxed; right hand resting on right knee, left hand holds scroll. Render per **RENDER_S** (photoreal, palette-locked) for setting sheets, or **RENDER_D** (ink line art + flat palette washes, no gradient) for article illustrations — never mix the two in one sheet. Pure #F4F0FA background, no scenery, no emblems, no badge medallion.
```
