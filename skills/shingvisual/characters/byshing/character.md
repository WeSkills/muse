# 角色包:百小生 (byshing)

> **这是一个角色包。** 把"方法论"和"角色"拆开：方法论在 `references/`（通用常量），角色在 `characters/<名>/`（可替换、可新增、可移植）。
> 本角色包**自包含、可整包移植**——把整个 `characters/byshing/` 目录拷走即可复用，不依赖技能其它部分。
> 以 `shingip` 为唯一权威来源，任何冲突以 shingip 为准。**版本号不在此处钉死**（以 `shingip/SKILL.md` frontmatter 为唯一准绳，避免双处漂移）。
> **角色事实**：见 `canonical.md`（由 shingip profile 生成）；年龄、出生年、色值、头身比不在本文件重复。
> 童年物证属**过去时**，只在"回想 / 我小时候 / 那会儿"语境出现，不得混入现代物证。
> 移植 `shingvisual`「不变型」方法论：**画风可换，百小生不变**。三道锁 = 长相锚点图 + 风格迁移写法 + 演技锚点图。

> **2026-09-26 形象重做（旧设计连同旧图一并废除）**：旧角色包（含全套 `refs/` 图）已删除，本轮**重写角色包**。
> 旧设计的问题是「衣冠古风 × 写实质感」的混血 —— 道袍／武人袍／云履 这类款式却要求写实渲染，两头顶着。
> 本轮**不改锚点、只重做表现层**：发色／耳相／道具／头身比／主色／金线位次 一律沿用 `shingip` 速查表（见下「外形」）。
> **画风体系改为双轨**：① **RENDER_S 半写实卡通（皮克斯味·§8.6）** —— 用于对外展示与归档的**角色设定表**（5 张式）；
> ② **RENDER_D 白描淡彩** —— 用于正文配图（默认档），墨线定形 + 平涂薄色，只取锁定色板内的色，与四套公众号模板同血统。
> **两档不得混用于同一张图。现状：设定表 5 张式、服装套系、演技锚点与长相锚点已出；极简形态待生成**（清单见 `设计记录.md`）。

## 角色包元信息

| 字段 | 百小生的值 |
|---|---|
| **名称 / 英文名** | 百小生 / byshing |
| **默认画风(Style)** | **双轨**：`RENDER_S` 半写实卡通（皮克斯味·§8.6）（角色设定表）/ `RENDER_D` 白描淡彩（正文配图，默认） |
| **长相锚点图** | `refs/byshing-ip-标准像.png`、`refs/byshing-ip-半身.png`（**2 张已出**；prompt 正本 `refs/_prompt-长相锚点.md`） |
| **角色设定表** | `refs/角色设定表/`（**5 张已出**：`01-主身份展示`（四视图）／`02-表情`／`03-动作`／`04-细节`／`05-色彩色板`；另有 `06-服装设计-*` ×3 与 `01-主身份展示-{运动款, 冬季款}`；全部纯白平坦底） |
| **演技锚点图** | `refs/演技锚点/`（**5 张已出**：记相 / 补证 / 圆滑 / 考据 / 道眼；prompt 正本 `refs/演技锚点/_prompt-演技锚点.md`） |
| **同框** | 悟为行(weshing)为师、悟小宝(shing)为师弟，可同框（见「同框规则」） |
| **是否每张必出** | 否——按选题，记相/考据/补证视角图才出 |

## 角色定义

艺校在读 / 年龄见 canonical的现代读书人，道书兼通，《人相谱》当代修谱人——把散落各处的人与相记成一套**可查证的资料库**（活页手帐 + 笔记本电脑）。悟为行师父的大弟子（师兄），第三代，教"怎么录"。喜欢上网查资料、收集书籍，更乐于把藏书借给人、把查到的出处告诉人。表面圆滑、笑面，什么人都周旋；底色有洁癖、不喜粗鄙，骨子里是个信道者，言谈间常带经句底色。与悟为行区别：悟为行"活出来给人看"，百小生"记下来给人悟"。

## 外形（招牌识别符号，跨画风不变）

1. **乌墨色清爽短发**（顺而利落，⛔ 不光头、不丸子头）+ **细框眼镜**（圆框，书卷气）
2. **细长眼**（镜片后看人先扫三停、再飞快记下、目光飘而不定）+ **略招风耳**（书卷气）
3. **无须**（⛔ 不留胡须、胡茬，面颊干净 —— 显年轻的关键）+ 淡而长眉
4. **灰褐 `#8C8B82` 毛衣/衬衫**（不系扣、袖口挽起）+ 金 `#C9A96E` **仅钢笔笔帽**；内领浅米白 `#D6CFC0`
5. **《人相谱》活页手帐**（夹满便签、封面磨毛）+ **钢笔**（笔帽有牙印）+ **外接机械键盘**（键帽磨亮）
6. **笔记本电脑**（开着几十个查资料标签页）摆在手边；抱谱含笑打量，纯 `#F4F0FA` 浅底背景（无场景 / 无徽章）
7. **细节（年龄见 canonical.md）**：**面颊仍饱满、眼周无明显纹路 —— 必须读成「三十出头」，⛔ 不得画成四十多**；镜片右上有一道细划痕（自己用胶补过）；右手无名指内侧握笔压出的茧；指甲剪得极短、指尖平（敲键盘敲的）；活页手帐里夹着一沓打印出来的旧资料

> 色值 / 比例 / 道具：见 `canonical.md`（由 shingip profile 生成）；本文件只写形状与服装细节。


## 两两比例（本角色 vs 其余三人 · 2026-09-26 立）

> **为什么要有这一节**：四人任意组合（2 人／3 人／4 人）同框时，**比例不能重新发挥** —— 否则会出现「两两站一起正常、三四人一起就失调」。
> 本节把本角色**对其余三人的比例**各记一条，**任取几人都能直接查**；四份合起来 ＝ 六对关系的双向正本。
> **权威排序（四份一致，详见 `shingvisual/references/character-sheet-spec.md` §9.1）**：身高 **悟为行 ＞ 神坦 ＞ 悟小宝 ＞ 百小生**。
> ⛔ **同框通用纪律**：① 所有组合一律**同一渲染档 ＋ 同一比例口径**（比例用形容词引导，不靠数字）；② 站位按本表与各自「同框规则」；③ **三人及以上**直接套本表，**不再重新设定比例**。

| 对手 | 身高关系 | 体量与头感差异 | 同框站位 |
|---|---|---|---|
| vs **悟为行**（徒 × 师 · 我矮他一点） | 比他**略矮一点**（四人里与他最接近的一对） | 我**中等微胖、头略大**；他**厚实如树桩** | 他居前、我**略后半步**当记录者 |
| vs **神坦**（徒 × 祖 · 我高他大半个头） | 比他**高约大半个头** | 我**头略大身偏短**；他**魁伟宽厚** | 他**端坐高位**、我在师侧略后 |
| vs **悟小宝**（师兄 × 师弟 · 我高他一头） | 比我这位师弟**高约一个头**（四人里**最矮**的是他） | 我**头略大、身偏短**；他**头略大但更瘦更小** | **师兄弟并立**时我略高／在前（按各包同框规则）；同框靠姿态区分：他主动发问、我含笑记注 |

## 参数总表（出图用 · 一览）

> 把散在各处的出图参数收成一张表 —— 写 prompt 时**直接照抄本表**，不必回翻全文。

| 参数 | 值 |
|---|---|
| 主色 / 内领 | 灰褐 `#8C8B82` / 浅米白 `#D6CFC0` |
| 金线位次 | **仅钢笔帽**（别在胸口） |
| 肤色 / 鞋 | 浅米白 `#D6CFC0` / 深炭灰帆布鞋 `#4b4a46` |
| 比例锚点 | 头身比 **1:6**（锚点；头略大、中等微胖 —— 本站刻意保留风格化比例） |
| 四个识别符 | ① 细框圆眼镜（右上镜片一道胶补划痕）② **无须**（面颊干净）③ 开衫卷袖 ④ 胸口金钢笔 |
| 道具策略 | 主身份展示／三视图：**无道具**；场景：钢笔（别在胸前，**不抱谱**——2026-09-28 用户定案：不出现书籍，原活页手谱废止） |
| 默认表情 | 含笑打量（细长眼微眯、目光飘而不定） |
| 底色 | 设定表 `#FFFFFF`（`RENDER_S`）／配图 `#F4F0FA`（`RENDER_D`） |
| 渲染档 | `RENDER_S` 半写实卡通（皮克斯味·§8.6）（设定表）／`RENDER_D` 白描淡彩（配图） |

## 同框规则（师徒合图 · shingbot 专属）

- 百小生是"记谱的师兄"：同框时空手立于悟为行身侧略后（钢笔别胸前、不抱谱——2026-09-28 用户定案不出现书籍），或俯身记注；与悟小宝同框为师兄弟并立（百小生略高/在前）。
- ⛔ **不抢戏**：百小生以"含笑打量 + 飞快记下"撑住书卷气，不喧宾夺主；悟为行/神坦在场时他退后一步当记录者。
- 信息图 / 流程图里百小生可不出，让悟小宝当讲解员。
- 同框统一：一律 **`RENDER_S` 写实档 + 纯白平坦底 + 零阴影**（`references/character-kit.md` 铁律一），保证同画风同人。
  （2026-09-26 更正：原写「共用 `#F4F0FA` 背景与 4px 黑轮廓纯色笔刷」是平涂时代写法，与现行渲染档冲突。）
  同框的**比例与站位**见 `shingvisual/references/character-sheet-spec.md` §9。

## ⛔ 表情/动作随内容情绪变化（本角色最核心一条）

不能锁一张呆脸。每张图按"这一张要讲的认知点"换表情/动作/道具。

| 内容情绪 | 表情 | 动作/道具 |
|---|---|---|
| 记相 / 观察 | 含笑、细长眼微眯 | 抱谱于怀、钢笔在手、飞快记下 |
| 补证 / 点睛 | 抬眼、嘴角微扬 | 抬眼一句收束、钢笔点页 |
| 圆滑 / 周旋 | 笑而不答 | 含笑不语、目光飘移、不置可否 |
| 考据 / 翻查 | 专注 | 垂眼翻谱、钢笔点注，旁边电脑开着几个标签页 |
| 整理 / 比对 | 专注带点兴奋 | 指尖敲键、屏幕反光，另一只手飞快记一笔 |
| 道眼 / 收束 | 气定神闲 | 以老庄语体收束、气定 |

判据：遮住脸只看神态，猜得出这张在记相还是圆滑——猜对才合格。

## 跨画风一致性

三道锁：长相锚点图锁外形 + 风格迁移写法 + 演技锚点图锁表情。原则：**角色一致 > 画风纯度**。
- 所有皮肤都传 `refs/byshing-ip-标准像.png` 作 `--reference` 锁角色（不传 = 发型/服装/道具全漂移）。
- **图生图现已可用**（2026-09-16 实测通过）：出图时传长相锚点图作参考（`image` + `input_fidelity: high`）锁角色，并逐字复用下方骨架段作第二道锁；**锚点图就位前，骨架段是唯一锁**。

## 跨画风锁形骨架段（生成时**逐字复用** · 第二道锁）

> ⚠️ 骨架段（**2026-09-26 随角色包重做复核**）：本轮画风 = `RENDER_S`（角色设定表）/ `RENDER_D`（正文配图）。
> 长相锚点图 `refs/byshing-ip-标准像.png`（待生成）。把下面这段逐字粘进 prompt，只替换 `{表情}` 与 `[RENDER_X]`。

把下面这段**逐字**粘进每个画风 prompt，仅替换 `{表情}` 与 `[RENDER_X]` 两处。

```text
[HEAD-LOCK-EN] Exact same face every time: ebony-color clean neat short hair, tidy and smooth, NO topknot, NO bun, NO bald. Thin-framed round glasses (scholarly air). Slender elongated eyes behind glasses, when looking at people first scans the three sections (forehead/mid/lower), then quickly notes down, gaze drifting not fixed. Thin long eyebrows. CLEAN-SHAVEN face, smooth full cheeks, NO beard, NO stubble, no deep lines around the eyes — he must read as a man in his EARLY THIRTIES, NOT his forties. SLIGHTLY FLARING COMMON EARS (scholarly air), clear structure. Light rice-white skin #D6CFC0.
[BODY-LOCK-EN] Scholarly young adult man around 34 years old (born 1992), medium build slightly plump, desk-bound scholar, head slightly larger. Head-to-body ratio about 1:6 (head slightly bigger), mature adult, NOT a child. Figure fills ~90% of canvas vertical extent. NEVER chibi, NEVER baby, NEVER tiny-head stretch, NEVER slim-youth. Detail: a fine scratch on the upper-right lens of the round glasses (self-repaired with glue); a writing callus on the inner side of the right ring finger; nails cut very short with flat fingertips (from typing); a sheaf of printed old documents tucked into the loose-leaf notebook.
[CLOTH] Gray-brown #8C8B82 sweater or open shirt, NOT buttoned up, sleeves rolled up; gold #C9A96E ONLY a pen cap. Inner collar #D6CFC0. Deep charcoal canvas sneakers #4b4a46. Holds the "Ren Xiang Pu" loose-leaf notebook (stuffed with sticky notes, worn cover) in arms or on desk, a fountain pen in right hand (habit of pinching page corner or holding pen). A laptop (dozens of research tabs open) at hand. A portable Tao Te Ching booklet at side, frayed corners. Standing or seated scholarly pose, smiling-and-watching. Pure #F4F0FA background, no scenery no emblems.
[NEG] no bald, no beard, no stubble, no aged or lined face (he must read early-thirties), no topknot, no bun, no random hair color, no angry eyebrows, no large cartoon eyes, no gold except pen cap, no scenery, no emblems, NO child proportions, NO tiny-head stretch.
{表情}
[RENDER_X] ONLY change rendering style to: [本画风specific].
```

`{表情}` 默认（含笑打量）：`slender eyes slightly squinting behind glasses, clean-shaven with smooth full cheeks, gentle smile, notebook held in arms, fountain pen in right hand`

## [RENDER] 两档渲染（2026-09-26 新定 · 仅换渲染，角色不变）

| 档 | 用途 | 写法要点 |
|---|---|---|
| **RENDER_S 半写实卡通（皮克斯味·§8.6）** | **角色设定表**（对外展示 / 归档 / 生图参考输入） | photorealistic render；皮肤见毛孔与与年龄相符的细纹；衣料有织纹、磨损与褶皱的物质感；受控柔光；**颜色仍只用 `shingip` 锁定色板内的 16 色**，不得因写实而提升饱和度 |
| **RENDER_D 白描淡彩** | **正文配图（默认档）** | 单一实心墨线（粗细统一、不排线），淡彩只做平涂薄色，大留白；无渐变、无 3D 明暗、无投影 |

两档共用约束：① 色值只用 `shingip`「全局色板」内的颜色，不得引入色板外颜色；② **纯白平坦底 + 零阴影**（`references/character-kit.md` 铁律一）；③ 头身比与五官按下方骨架段逐字锁；④ 同一张图不得混用两档；⑤ 标签置于面板**正上方**（铁律二），右下角留空以避水印。本包只定主线两档（RENDER_S / RENDER_D）。

## ⛔ 两档形态: 完整版 / 极简版

| 形态 | 长相 | 锚点图 | 用在 |
|---|---|---|---|
| **完整版** | 灰褐毛衣/衬衫+细框眼镜+《人相谱》活页手帐+钢笔+略招风耳，全细节 | `refs/byshing-ip-标准像.png`（RENDER_B，待生成） | 主角戏：记相、补证、占 C 位、封面 |
| **极简版** | **只留灰褐衣+细框眼镜+略招风耳+《人相谱》**四个最强招牌，扔掉钢笔细节，干净简笔+灰褐（RENDER_D 最简档） | `refs/byshing-极简形态.png`（**已出** 0.5.1） | 人小物大 / 极简留白：能缩小、能陷进场景 |

- 要角色**演情绪、要记忆点、要精致** → 完整版；
- 要**克制留白、人小物大、融进场景** → 极简版。

## 性格

表面圆滑、笑面虎，什么人都周旋；底色有洁癖、不喜粗鄙，骨子里是个信道者，言谈间常带经句底色。与悟为行区别：悟为行"活出来给人看"，百小生"记下来给人悟"——一个立身，一个录道。

## 禁止

- ⛔ 光头 / 丸子头 / 束发 / 随机变色发型
- ⛔ 一套图表情雷同 / 全程呆脸
- ⛔ 粗鄙、煽情、暴露底牌、长段说教、喧宾夺主
- ⛔ 丢招牌（细框眼镜 / 略招风耳 / 细长眼 / 《人相谱》）- ⛔ 引入 `shingip` 全局色板以外的颜色（高饱和 / 荧光 / 渐变底 / 未声明色）
- ⛔ 同一张图混用 `RENDER_S` 与 `RENDER_D` 两档

## 英文描述（注入 prompt IP 段，`{表情}` 按本张替换）

```text
{表情} a scholarly young adult man around 34 years old (born 1992, Bai Xiao Sheng / byshing), compiler of the "Ren Xiang Pu" (Human Physiognomy Codex), the eldest disciple, medium build slightly plump (NOT obese), head slightly larger, head-to-body ratio about 1:6 (mature adult, NOT a child). Ebony-color clean neat short hair, tidy and smooth, NO topknot, NO bun. Thin-framed round glasses. Slender elongated eyes, gaze drifting when observing; thin long eyebrows; CLEAN-SHAVEN with smooth full cheeks, NO beard and NO stubble, reading clearly as a man in his early thirties. SLIGHTLY FLARING COMMON EARS (scholarly air). Light rice-white skin #D6CFC0. Wearing gray-brown #8C8B82 sweater or open shirt, NOT buttoned up, sleeves rolled up; gold #C9A96E ONLY a pen cap; inner collar #D6CFC0. Deep charcoal canvas sneakers #4b4a46. Holds the "Ren Xiang Pu" loose-leaf notebook (stuffed with sticky notes, worn cover) in arms, a fountain pen in right hand, a laptop with dozens of research tabs open at hand. A portable Tao Te Ching booklet at side, frayed corners. Standing or seated scholarly pose, smiling and watching. Render per **RENDER_S** (photoreal, palette-locked) for setting sheets, or **RENDER_D** (ink line art + flat palette washes, no gradient) for article illustrations — never mix the two in one sheet. Pure #F4F0FA background, no scenery, no emblems, no badge medallion.
```
