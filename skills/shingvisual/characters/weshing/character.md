# 角色包:悟为行师父 (weshing)

> **这是一个角色包。** 把"方法论"和"角色"拆开：方法论在 `references/`（通用常量），角色在 `characters/<名>/`（可替换、可新增、可移植）。
> 本角色包**自包含、可整包移植**——把整个 `characters/weshing/` 目录拷走即可复用，不依赖技能其它部分。
> 以 `shingip` 为唯一权威来源，任何冲突以 shingip 为准。**版本号不在此处钉死**（以 `shingip/SKILL.md` frontmatter 为唯一准绳，避免双处漂移）。
> **角色事实**：见 `canonical.md`（由 shingip profile 生成）；年龄、出生年、色值、头身比不在本文件重复。
> 童年物证属**过去时**，只在"回想 / 我小时候 / 那会儿"语境出现，不得混入现代物证。
> 移植 `shingvisual`「不变型」方法论：**画风可换，悟为行不变**。三道锁 = 长相锚点图 + 风格迁移写法 + 演技锚点图。

> **2026-09-26 形象重做（旧设计连同旧图一并废除）**：旧角色包（含全套 `refs/` 图）已删除，本轮**重写角色包**。
> 旧设计的问题是「衣冠古风 × 写实质感」的混血 —— 道袍／武人袍／云履 这类款式却要求写实渲染，两头顶着。
> 本轮**不改锚点、只重做表现层**：发色／耳相／道具／头身比／主色／金线位次 一律沿用 `shingip` 速查表（见下「外形」）。
> **画风体系改为双轨**：① **RENDER_S 半写实卡通（皮克斯味·§8.6）** —— 用于对外展示与归档的**角色设定表**（5 张式）；
> ② **RENDER_D 白描淡彩** —— 用于正文配图（默认档），墨线定形 + 平涂薄色，只取锁定色板内的色，与四套公众号模板同血统。
> **两档不得混用于同一张图。现状：设定表 5 张式、服装套系、演技锚点与长相锚点已出；极简形态待生成**（清单见 `设计记录.md`）。

## 角色包元信息

| 字段 | 悟为行的值 |
|---|---|
| **名称 / 英文名** | 悟为行师父 / weshing |
| **默认画风(Style)** | **双轨**：`RENDER_S` 半写实卡通（皮克斯味·§8.6）（角色设定表）/ `RENDER_D` 白描淡彩（正文配图，默认） |
| **长相锚点图** | `refs/weshing-ip-标准像.png`、`refs/weshing-ip-半身.png`（**2 张已出**；prompt 正本 `refs/_prompt-长相锚点.md`） |
| **角色设定表** | `refs/角色设定表/`（**5 张已出**：`01-主身份展示`（四视图）／`02-表情`／`03-动作`／`04-细节`／`05-色彩色板`；另有 `06-服装设计-*` ×3 与 `01-主身份展示-{运动款, 冬季款}`；全部纯白平坦底） |
| **演技锚点图** | `refs/演技锚点/`（**5 张已出**：身教 / 兜底 / 沉吟 / 威 / 笃定；prompt 正本 `refs/演技锚点/_prompt-演技锚点.md`） |
| **同框** | 神坦(titan)居高位；百小生(byshing)/悟小宝(shing) 为弟子，可同框（见「同框规则」） |
| **是否每张必出** | 否——按选题，传行/身教/兜底视角图才出 |

## 角色定义

立身践道人、道德经活样板，第二代，教"怎么活"。不是靠凶，是靠"站得住"——重情义，话不多但句句落地，有"兜底"的长者气。与神坦区别：神坦如山（开眼留白），悟为行如树（扎根、撑起、替人遮风）。

## 外形（招牌识别符号，跨画风不变）

1. **深墨 `#1C1335` 齐整短发**（寸头或利落中分，⛔ 不光头、不变色）
2. **安稳耳**（厚实、贴脑、耳垂饱满不招风）
3. **平直微浓眉** + **常闭唇平笑**（"看开了"的平笑）
4. **深松墨绿武人袍** + 金 `#C9A96E` **仅腰间束带一圈**；内领暖白 `#FAF8FF`
5. **腰间旧钥匙串**（"信"的记忆符号，常无意识摩挲；**做成显眼标志物 —— 一串旧钥匙 + 一段新绳，体积略大、金属反光**）+ **牛皮短靴** `#4A3B2A`（后跟磨出斜口）
6. **站立微前倾如树扎根**，纯 `#F4F0FA` 浅底背景（无场景 / 无徽章）
7. **细节（年龄见 canonical.md）**：两鬓见霜（仍是深墨 `#1C1335` 短发，不染）；指腹有修鞋磨出的老茧、左手虎口一道旧疤；腰上钥匙串换了新绳，旧钥匙留着不扔；牛皮短靴后跟磨出一道斜口

**四个夸张化招牌（剪影级识别 · 写实档下要做得比真人更足）**：① **虎背厚肩**（背影极宽，正面读作一截树桩）；② **明显粗大的双手**（指节突出、掌厚、老茧可见，袖口卷起露出手腕旧疤）；③ 腰间钥匙串（显眼标志物）；④ **两鬓霜白**（鬓角一片银白 vs 顶发深墨，分界鲜明）。
> 2026-09-26 用户反馈「悟为行显得没有特点」→ 本轮补此四条剪影级识别符。

> 色值 / 比例 / 道具：见 `canonical.md`（由 shingip profile 生成）；本文件只写形状与服装细节。


## 两两比例（本角色 vs 其余三人 · 2026-09-26 立）

> **为什么要有这一节**：四人任意组合（2 人／3 人／4 人）同框时，**比例不能重新发挥** —— 否则会出现「两两站一起正常、三四人一起就失调」。
> 本节把本角色**对其余三人的比例**各记一条，**任取几人都能直接查**；四份合起来 ＝ 六对关系的双向正本。
> **权威排序（四份一致，详见 `shingvisual/references/character-sheet-spec.md` §9.1）**：身高 **悟为行 ＞ 神坦 ＞ 悟小宝 ＞ 百小生**。
> ⛔ **同框通用纪律**：① 所有组合一律**同一渲染档 ＋ 同一比例口径**（比例用形容词引导，不靠数字）；② 站位按本表与各自「同框规则」；③ **三人及以上**直接套本表，**不再重新设定比例**。

| 对手 | 身高关系 | 体量与头感差异 | 同框站位 |
|---|---|---|---|
| vs **神坦**（徒 × 师 · 我高他大半个头） | 比他**高约大半个头**（我是四人里**最高**的站立者） | 我**紧实如树桩**、肩背最宽；他**魁厚但端坐** | 他**端坐高位**（头位仍最高）、我立于其侧略前 |
| vs **悟小宝**（师 × 徒 · 我高他一头） | 比他**高约一个头**（差距最明显的一对） | 我**厚实**、他**瘦小**（头略大、腿短、四肢细） | 他居**弟子位**略低半头、我可一手扶其肩 |
| vs **百小生**（师 × 徒 · 我高他一点） | 比他**略高一点**（四人里两人身高最接近的一对） | 我**厚实**、他**中等微胖**（体量也最接近） | 他**略后半步**、立我身侧当记录者 |

## 参数总表（出图用 · 一览）

> 把散在各处的出图参数收成一张表 —— 写 prompt 时**直接照抄本表**，不必回翻全文。

| 参数 | 值 |
|---|---|
| 主色 / 内领 | 深松墨绿 `#123A2E` / 暖白 `#FAF8FF` |
| 金线位次 | **仅腰间一圈**（⛔ 别处不得有金） |
| 肤色 / 鞋 | 暖白 `#FAF8FF` / 牛皮短靴 `#4A3B2A`（后跟磨出斜口） |
| 比例锚点 | 头身比 **1:6.2**（锚点，非写实约束） |
| 四个识别符 | ① 虎背厚肩（正面读作一截树桩）② 粗大双手（指节突出、老茧、腕上旧疤）③ 腰间钥匙串 ④ 鬓角霜白（分界鲜明） |
| 道具策略 | 主身份展示／三视图：**无道具**；场景：工具箱与手边册（手边册插袋，不手持） |
| 默认表情 | 常闭唇平笑（稳重、目光平） |
| 底色 | 设定表 `#FFFFFF`（`RENDER_S`）／配图 `#F4F0FA`（`RENDER_D`） |
| 渲染档 | `RENDER_S` 半写实卡通（皮克斯味·§8.6）（设定表）／`RENDER_D` 白描淡彩（配图） |

## 同框规则（师徒合图 · shingbot 专属）

- 弟子（百小生/悟小宝）在场时，悟为行可一手轻扶其肩（兜底），站位略高半头体现师位；神坦在场时悟为行居中位、神坦居高位。
- ⛔ **不抢戏**：悟为行是"立着的那棵树立"，动作稳重，不夸张跳跃；同框时让弟子承担主表情/动作，悟为行以"稳立+兜底"撑住画面。
- 信息图 / 流程图里悟为行可不出，让悟小宝当讲解员。
- 同框统一：一律 **`RENDER_S` 写实档 + 纯白平坦底 + 零阴影**（`references/character-kit.md` 铁律一），保证同画风同人。
  （2026-09-26 更正：原写「共用 `#F4F0FA` 背景与 4px 黑轮廓纯色笔刷」是平涂时代写法，与现行渲染档冲突。）
  同框的**比例与站位**见 `shingvisual/references/character-sheet-spec.md` §9。

## ⛔ 表情/动作随内容情绪变化（本角色最核心一条）

不能锁一张呆脸。每张图按"这一张要讲的认知点"换表情/动作/道具。

| 内容情绪 | 表情 | 动作/道具 |
|---|---|---|
| 身教 / 示范 | 目光定住、平笑 | 先看定再开口，一手落定示意，气场稳 |
| 兜底 / 护徒 | 沉稳、平笑 | 一手轻扶弟子肩，立如树 |
| 沉吟 / 忆昔 | 微低头 | 无意识摩挲腰间钥匙串 |
| 威 / 立规矩 | 不怒自威、气场一沉 | 目光更定、站立如树 |
| 笃定 / 信任 | 挺胸、坚定微笑 | 拍胸脯、稳稳托住 |

判据：遮住脸只看神态，猜得出这张在身教还是兜底——猜对才合格。

## 跨画风一致性

三道锁：长相锚点图锁外形 + 风格迁移写法 + 演技锚点图锁表情。原则：**角色一致 > 画风纯度**。
- 所有皮肤都传 `refs/weshing-ip-标准像.png` 作 `--reference` 锁角色（不传 = 发型/服装/道具全漂移）。
- **图生图现已可用**（2026-09-16 实测通过）：出图时传长相锚点图作参考（`image` + `input_fidelity: high`）锁角色，并逐字复用下方骨架段作第二道锁；**锚点图就位前，骨架段是唯一锁**。

## 跨画风锁形骨架段（生成时**逐字复用** · 第二道锁）

> ⚠️ 骨架段（**2026-09-26 随角色包重做复核**）：本轮画风 = `RENDER_S`（角色设定表）/ `RENDER_D`（正文配图）。
> 长相锚点图 `refs/weshing-ip-标准像.png`（待生成）。把下面这段逐字粘进 prompt，只替换 `{表情}` 与 `[RENDER_X]`。

把下面这段**逐字**粘进每个画风 prompt，仅替换 `{表情}` 与 `[RENDER_X]` 两处。

```text
[HEAD-LOCK-EN] Exact same face every time: dark ink short neat hair (buzz-cut or tidy center-part), clean not frizzy, NO bald. Straight slightly thick eyebrows, tail slightly tapered, calm and steady. Eyes NOT large, both looking straight forward, black heavy pupils, gaze steady and grounded (settles before speaking). Straight nose bridge, full rounded nose tip, solid lines. Mouth usually closed, corners slightly up in a calm smile; when speaking, enunciates clearly. NO beard (or very short stubble). STEADY EARS (thick, close to head, full non-flaring earlobes), clear structure. Warm white skin #FAF8FF.
[BODY-LOCK-EN] Mature man around 51 years old (born 1975), solid and compact, VERY broad thick back and shoulders — from the front he should read like a tree stump; middle-aged working build; NOT obese, NOT slim-youth. Head-to-body ratio about 1:6.2 (mature adult, sturdy frame, NOT a child). Figure fills ~90% of canvas vertical extent. NEVER chibi, NEVER baby, NEVER tiny-head stretch, NEVER youthful slim. Detail: noticeably LARGE HANDS with prominent knuckles, thick palms and visible calluses; sleeves rolled up at the wrist showing an old scar; greying at the temples with a SHARP boundary between the silver temples and the dark-ink top (NEVER dyed or bleached); worn calluses on the fingertips from mending shoes, an old scar on the webbing of the left thumb; the waist keyring hangs on a new cord with the old keys still kept on it; a slanted wear mark at the heel of the leather boots.
[CLOTH] Deep pine-green #123A2E martial robe; gold #C9A96E ONLY a single ring at the waist sash; narrow stiff dark-ink sleeves; inner collar #FAF8FF. Leather short boots #4A3B2A (martial sole, walked roads). A PROMINENT old keyring at the waist — a bunch of old keys on a new cord, slightly oversized with the metal glinting (the mark of "xin"/trust). A portable Tao Te Ching booklet at side, yellowed curled corners. Standing pose, weight steady, leaning slightly forward like a tree taking root; hands natural at sides or one hand on a disciple's shoulder (anchor). Pure #F4F0FA background, no scenery no emblems.
[NEG] no bald, no random hair color, no angry eyebrows, no large cartoon eyes, no long beard, no gold except waist sash, no scenery, no emblems, NO child proportions, NO tiny-head stretch.
{表情}
[RENDER_X] ONLY change rendering style to: [本画风specific].
```

`{表情}` 默认（稳立平笑）：`eyes straight forward steady gaze, straight calm eyebrows, calm smile, standing slightly forward-rooted, one hand near waist keyring`

## [RENDER] 两档渲染（2026-09-26 新定 · 仅换渲染，角色不变）

| 档 | 用途 | 写法要点 |
|---|---|---|
| **RENDER_S 半写实卡通（皮克斯味·§8.6）** | **角色设定表**（对外展示 / 归档 / 生图参考输入） | photorealistic render；皮肤见毛孔与与年龄相符的细纹；衣料有织纹、磨损与褶皱的物质感；受控柔光；**颜色仍只用 `shingip` 锁定色板内的 16 色**，不得因写实而提升饱和度 |
| **RENDER_D 白描淡彩** | **正文配图（默认档）** | 单一实心墨线（粗细统一、不排线），淡彩只做平涂薄色，大留白；无渐变、无 3D 明暗、无投影 |

两档共用约束：① 色值只用 `shingip`「全局色板」内的颜色，不得引入色板外颜色；② **纯白平坦底 + 零阴影**（`references/character-kit.md` 铁律一）；③ 头身比与五官按下方骨架段逐字锁；④ 同一张图不得混用两档；⑤ 标签置于面板**正上方**（铁律二），右下角留空以避水印。本包只定主线两档（RENDER_S / RENDER_D）。

## ⛔ 两档形态: 完整版 / 极简版

| 形态 | 长相 | 锚点图 | 用在 |
|---|---|---|---|
| **完整版** | 深松墨绿武人袍+腰间金束带+旧钥匙串+安稳耳+平笑，全细节 | `refs/weshing-ip-标准像.png`（RENDER_B，待生成） | 主角戏：身教、兜底、占 C 位、封面 |
| **极简版** | **只留深松墨绿袍+安稳耳+平笑+旧钥匙串**四个最强招牌，扔掉册子细节，干净简笔+深墨（RENDER_D 最简档） | `refs/weshing-极简形态.png`（**已出** 0.5.1） | 人小物大 / 极简留白：能缩小、能陷进场景 |

- 要角色**演情绪、要记忆点、要精致** → 完整版；
- 要**克制留白、人小物大、融进场景** → 极简版。

## 性格

笃定、沉稳，身教重于言传；重情义，话不多但句句落地，有"兜底"的长者气——弟子闯祸他兜着，弟子迷茫他立着。

## 禁止

- ⛔ 光头 / 随机变色发型
- ⛔ 一套图表情雷同 / 全程呆脸
- ⛔ 神话剧情 / 地府 / 天庭桥段、跑腿打杂式跟班描写
- ⛔ 文艺绕弯、优柔寡断、绝对判断词、浮夸呐喊、说教式长篇
- ⛔ 丢招牌（深墨短发 / 安稳耳 / 平笑 / 旧钥匙串）- ⛔ 引入 `shingip` 全局色板以外的颜色（高饱和 / 荧光 / 渐变底 / 未声明色）
- ⛔ 同一张图混用 `RENDER_S` 与 `RENDER_D` 两档

## 英文描述（注入 prompt IP 段，`{表情}` 按本张替换）

```text
{表情} a solid middle-aged man around 51 years old (born 1975, Wu Xin / weshing), the master who teaches "how to live", VERY broad thick back and shoulders so that from the front he reads like a tree stump, middle-aged working build (NOT obese), head-to-body ratio about 1:6.2 (mature adult, sturdy, NOT a child). Dark ink short neat hair (buzz-cut or tidy center-part), clean not frizzy, NO bald. Straight slightly thick eyebrows, calm. Eyes not large, both looking straight forward, black heavy pupils, steady grounded gaze. Straight nose bridge, full rounded nose tip. Mouth usually closed, calm smile. NO beard. STEADY EARS (thick, close to head, full non-flaring earlobes). Wearing deep pine-green #123A2E martial robe with gold #C9A96E ONLY a single ring at the waist sash; narrow stiff dark-ink sleeves; inner collar #FAF8FF. Leather short boots #4A3B2A. A prominent old keyring at the waist, a bunch of old keys on a new cord, slightly oversized with the metal glinting (the mark of "xin"/trust). A portable Tao Te Ching booklet at side, yellowed curled corners. Standing, weight steady, leaning slightly forward like a tree taking root; hands natural at sides. Render per **RENDER_S** (photoreal, palette-locked) for setting sheets, or **RENDER_D** (ink line art + flat palette washes, no gradient) for article illustrations — never mix the two in one sheet. Pure #F4F0FA background, no scenery, no emblems, no badge medallion.
```
