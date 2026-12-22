# shingvisual · 版本历史（完整）

> 自 SKILL.md 拆出；当前版本以 SKILL.md frontmatter 与 INDEX 为准。

## 版本历史

- **2.0.4** — **shing 归档图清理**（2026-11-12）：`characters/shing/refs/角色设定表/_archived-v1/` 删除 `04-细节-v2a（HANDS 缺指）` 与 `04-细节-v2c（HANDS第5格侧面4指）` 两份指型废稿（均已被 v2b 取代，v2b 早于 2026-09-28 删除），现存 `04-细节-*` 仅 `v1a`；该目录 `_README.md` 的「现存清单」由三份（v1a / v2a / v2c）改为一份（v1a），并按既有体例补记本次清理行。成图正本与 prompt 正本未动。

- **2.0.3** — **文档收口**（2026-11-07）：写作包覆盖路径统一为 cover-render；小交互引用清理。

- **2.0.2** — **SKILL 瘦身**（2026-11-07）：版本历史与角色库目录拆入 references/。
- **2.0.1** — **移除小互 + 品牌/展示重整**（2026-11-07）：角色库 36 → 35；ip-library 改为 `SHING VISUAL · 悟行合一 IP 库`、写作角色置顶且悟小宝领衔；清理 xiaohu 卡/槽位/旧品牌引用；`CREDITS` 等无关文件引用收口。
- **2.0.0** — **改名 shingvisual + 辅助角色重整**（2026-11-07）：`shingram` → `shingvisual`；定位收口为“角色视觉资产与形象标准”，服务配图/视频数据；辅助角色收进 `auxiliary/`（food-mascots / animals），旧符号角色删除。
- **1.2.0** — **辅助角色目录重整**（2026-11-07）：`food-mascots/`、`_animal-cast/`、`_archived-symbols-20260617/` 收进 `auxiliary/`（food-mascots / animals / _archive）；`characters/` 只留写作 4 + 原创叙事 16 + `_group`；ip-library 与 SKILL 路径同步；叙事角色注册到 `shingip/character-slots`。
- **1.1.9** — **叙事角色槽位**（2026-11-07）：辅助角色注册到 `shingip/character-slots`（kind=narrative），支持 `import-shingvisual` / `list --kind narrative`；不进入写作管线。
- **1.1.8** — 断引用归零轮（2026-10-13）：版本历史五处旧路径改断开写法（`references/` 下的 `style-dna.md`、`backends-model-scope.md`；`scripts/` 下的 `generate.py`、`illo.py`、`prompt-shing-anchor.md`），事实未动。
- **1.1.7** — 去水印路径迁移（2026-10-04）：出图后处理引用的去水印正本自 `cover/scripts/` 迁至 `demini/scripts/`（技能已独立）。共 17 处引用（SKILL.md / references 三份 / characters 下 13 份 `_prompt-*.md`）同步改指；`cutout_bg.py` 的前置顺序不变。
- **1.1.6** — **灵宝首包落地：斑点（patch）**（2026-10-04）：① `auxiliary/animals/patch/` 建包——`character.md` 灵宝版段落全立（身份＋主联动=百小生/职能镜像=神坦「看」、性格典故 ×3、识别符 ×3、体长 0.75u、淡水鱼缸设定、RENDER 两轨、物种行为学表情动作、同框规则）；② 素材随包迁移 `patch/refs/`（IMG_6679 参考图 git mv ＋ IMG_6667 黏土风设定表素材 10 张：主视觉五角度 / 表情七格 / 姿势六格 / 尺寸比较双参考版——image2 引悟小宝主身份展示）；③ prompt 正本 `refs/_prompt-斑点.md`（成对留档）；④ 出图教训入档：设定表级多区块图生图必乱码须分块、扩散模型同框极端比例有系统性偏置（精确值以 u 表为准）；⑤ `_animal-cast` 状态同步（斑点已建包，其余九只未建）。依赖 shingip 3.9.0 灵宝全局层（animal-canon 建包适配附则）。
- **1.1.5** — 动物配角 v8 名性关联修订（2026-10-03 晚，用户三轮+四轮拍板）：① **灵宝改「皮蛋」**（英文 lingbao → **rascal**）——名性关联标准（看名猜性）全员审计后，灵宝＝「机灵宝贝」与「话多传歪」错位；首推「胡豆」被用户否，六候选终选皮蛋（「皮」＝调皮直指、「蛋」＝「捣蛋鬼」双关）；函谷关彩蛋随名退役（记录于设计记录，二期可改挂狐狸集市线）；② **名性关联纪律新立**（`_animal-cast/README.md` 命名纪律第 7 条）：小名须看名猜性，直指 / 反讽 / 落差三路均可，纯装饰名不过闸；③ **名性咬合复查**——七只性格列微调把名字织进性格画面（麦麦「像麦子一样实在」/ 南瓜「蜷成一只南瓜」/ 瑶瑶「美玉一样的性子」等），阿龟 / 闪电 / 满堂原句已咬合不动；④ 雪球放行（名字管外观）、瑶瑶保留（用户裁定「遥遥不像名字」）。
- **1.1.4** — 动物配角 v7 设定扩充（2026-10-03 晚，用户六条拍板）：① 斑斑改**斑点**（英文名 banban → **patch**，规避《蜘蛛侠：纵横宇宙》反派 The Spot 同名联想）；② 瑶瑶英文名 **polaris → fawn**（修中英气质断裂，回归物象直指装置）；③ 新增**道德经典故支撑表**（每只 ≥3 条、共 30 条，稿内不点破）；④ 新增**比例参考基准**（以悟小宝为基准，质感锚点先行、数字建包实测后入各 character.md）；⑤ 新增**夜位三季暂补**（春/冬夜=南瓜、秋夜=雪球；刺猬为二期真夜位首选）；⑥ **动物配角暂不参与 wenan 管线**（下游引用纪律节）；⑦ 斑点鱼缸设定定案（淡水比目鱼路线，海水种不采用），场景占位扩为「水底·屋内鱼缸」；参考图改名 `refs/斑点-参考图-IMG_6679.jpg`。细节见 `_animal-cast/设计记录.md`「二轮拍板」。
- **1.1.3** — 动物配角立项 + 悟小宝形象描述校准（2026-10-03）：① 新增**动物配角规划 ×10**（`auxiliary/animals/_registry/`，名单锁版、**未建包**，与四角色包分开建档）——阿龟 / 麦麦 / 斑斑 / 灵宝 / 闪电 / 满堂 / 瑶瑶 / 南瓜 / 小薇 / 雪球；只留**小名+英文双名**（正式名层已废止，典故梗下沉进性格描写）、场景占位审计通过（每只独有生态位，十只封顶）；定稿表与建包待办在该目录 `README.md`，决策演进与体检判据在 `设计记录.md`，斑斑参考图入 `refs/`。② 悟小宝形象描述由「绿T恤少年 + 深黑短发」校准为「经典紫卫衣少年 + 深黑碎刘海」；「角色资产管理」入口指路表补 `auxiliary/animals/_registry/README.md` 行。
- **1.1.2** — 收编 `image-cutout-transparent` 技能（2026-09-28 全仓体检，用户拍板「只是一个脚本，不用单独列出」）：脚本收进 `scripts/cutout_bg.py`，方法论（四步法 / 软 alpha + 边缘去污 / 参数分组 / 自检判据）并入 `references/character-kit.md` §4 后处理节，技能目录删除（INDEX 计数 38 → 37）。外部引用同步：`cover/references/watermark.md` ×2、`cover/README.md` 使用者清单。
- **1.1.1** — 死文件清理（2026-09-28 全仓体检）：删除配图引擎时代遗留且全仓零活引用的 `templates/shing-character-template.md`（43 行）与 `scripts/` 下的 `prompt-shing-anchor.md`（33 行指针存根，仅 0.2.0 版本历史提及）。references 正本三份（character-sheet-spec / character-spec / character-kit）不受影响。
- **1.1.0** — **收编 `character-kit` 技能**（2026-09-28 用户拍板「角色创建管理统一放在 shingvisual」）：
  独立技能 `character/character-kit`（v1.0.2，出图三铁律 + 八陷阱 + 验证判据）整体迁入本技能为
  `references/character-kit.md` 正本，技能目录随之删除（INDEX 技能计数 40 → 39）。
  收编时校准三处旧口径（新增「适用范围与现行口径」表）：六皮肤 A–F 限定通用自建角色、
  四角色走 RENDER_S/D 两档；主锚点图「全身标准像」限定自建角色、四角色为长相锚点（胸像/半身）+
  主身份展示（全身）；演技/姿态锚点主线 = prompt 正本独立出图、切分法降为轻量备选；归档目录统一
  `_archived-v1/`。同步面：spec / template / 四角色包 character.md·设计记录·_prompt·_待生成 共 17 处
  引用改指 `references/character-kit.md`；外部活引用（`cover/references/watermark.md`、
  `shingip` 白名单与注释、INDEX、README）同轮改指。description 补「形象换代」触发词。
- **1.0.1** — **版本历史压缩**（2026-09-28 用户指令「太长了，清理优化」）：0.1.x 配图引擎时代
  十二条合并为单条沿革摘要（四角色包奠基 / 悟小宝六轮迭代 / 仍然有效的现行决策 / 过程记录四组），
  1.0.0 归顶修正（此前误插 0.2.1 之后）；版本历史 206 行 → 112 行。完整原文 git 历史 ≤ 0.1.12 可查。
- **1.0.0** — **技能定名 shingvisual**（2026-09-28 用户拍板，自 shingvisual 0.5.1 改名而来）：
  shing + gram（希腊语「写/画」，同 diagram 词根）——与 shingbot / shingip 组成三连家族。
  同步面：目录改名、frontmatter name、17 文件 47 行活引用（shingip 检查清单与
  character_refs_check 白名单 / INDEX / README / cover 组 / character 组 / Layout / github-push-fix）；
  版本重置 1.0.0 = 新名字新起点。旧名 shingvisual 的引用如再发现，以本条目为准。
- **0.5.1** — **极简形态 4 张全部实出**（2026-09-28；补齐此前盘点漏数的第 4 角色口径——
  shing 两档形态表早有极简版定义，仅漏标「待生成」致盘点误报 3 张）：
  ① prompt 正本 `refs/_prompt-极简形态.md` ×4（RENDER_S → RENDER_D **画风转换**图生图：
  白描单色平涂、丢细节保招牌；⛔ NEG 特例——写实类 NEG 的 `no flat 2D illustration / no line art`
  会压死白描目标，极简形态 NEG 不含这两项）；② 4 张全部一次成 ✓（白描单色、招牌保留、ID 贴合）；
  ③ shing 两抽：v1 幼态（1:4.5）归档 `_archived-v1/`，v2 加 PROPORTION LOCK 后收录；
  ④ 顺修 shing 两档形态表三处旧口径（完整版行「+ 斜挎书包」、萌核心句「绿T恤轮廓」——v8 前旧形象）；
  ⑤ 元信息表 / 设计记录同步；⚠️ 教训：**盘点用「待生成」关键词会漏掉漏标状态的行**——
  shing 极简行即因此被误报为「极简形态仅 3 张」。
- **0.5.0** — **shing 姿态锚点 8 张全部实出 + 四角色透明底**（2026-09-28）：
  ① **姿态锚点**：`refs/姿态锚点/_prompt-姿态锚点.md`（8 段——KEEP/CHANGE **只换姿态**，
  表情锁默认「困惑好问」；参考图 = 现行 01，1024×1536）；8 姿态 = 站立 / 行走 / 奔跑 / 坐下 /
  跳跃 / 挥手 / 指向 / 思考；「坐下」单列例外（NEG 允许一张木凳）；
  ② **透明底 ×4**：`refs/透明底/01-主身份展示-透明底.png`——**边缘泛洪抠底**
  （bg 阈值 242、边界 1px 半透柔化），白须 / 白鞋无泄漏（灰底合成验证 ✓；
  脚下原图自带淡接触影保留，叠白底自然）；
  ③ 元信息表 / 设计记录同步。残留 = 极简形态 3 张（titan/weshing/byshing）。
- **0.4.1** — **长相锚点图 4×2 = 8 张全部实出**（2026-09-28）：
  ① prompt 正本 `refs/_prompt-长相锚点.md`（标准像 = 胸像 / 半身 = 腰上，各角色**默认表情**，
  参考图 = 现行 01，图生图，⛔ 一次一张）；② 8 张全部一次成；
  ③ **新水印形态处置**：本批出现暗灰文字水印（"AI生成 WORKBUDDY"），bright 亮笔画判据抓不到——
  标准处置 = 右下角逐行扫描定水印上缘 → **裁底**（胸像/半身裁后取景无损）；
  白底上的白-on-white 淡水印 → **区域亮度带白化**（235–254 → 255，byshing 半身 1499 px 清零）；
  ④ 已知残留：shing 初版两颊雀斑（禁令重出后大幅减轻，半身极淡红润接受）；
  ⑤ ⚠️ 教训再+1：byshing KEEP 措辞（外套）与参考图（针织衫）失配——参考图权重兜底出对图，
  正本已按实况修正；⑥ 元信息表 / 设计记录 / 现状句同步。
- **0.4.0** — **演技锚点图 4×5 = 20 张全部实出**（2026-09-28 用户指令「开始出图」）：
  ① **prompt 正本先行**：每角色新建 `refs/演技锚点/_prompt-演技锚点.md`（5 段 KEEP/CHANGE prompt——
  §8.8 骨架的「只换表情与少量肢体」变体；参考图 = 各角色现行 `01-主身份展示.png`，`input_fidelity=high`，
  1024×1536 单张全身立姿，无标签、白底零影）；
  ② **情绪清单**：titan 开示/点化/留白/威严/慈和、weshing 身教/兜底/沉吟/威/笃定、
  byshing 记相/补证/圆滑/考据/道眼（源自各 `_待生成.md` 原计划）、
  shing 困惑好问/思考/顿悟/欣慰展示/敬畏（取自情绪表 5 行 + 八格肌肉级定义）；
  ③ **道具口径同步**：原清单要点中的经卷 / 手谱 / 琴袋等已废止道具全部剥除（0.1.10 定案）；
  ④ **20 张全部一次成 ✓**（表情差异到位、ID 贴参考、单人全身、eXIf 剥净）；
  已知残留：shing 五张面部轻微雀斑/红晕（§13 已记的幼化系统倾向又一实例）；
  ⑤ ⚠️ 教训：**KEEP 段措辞必须与参考图实况一致**——weshing 初版误写便装（zip-up）措辞、
  shing 初版残留琴袋句，本批靠参考图权重兜底出对图，但措辞失配是重跑漂移隐患（均已修正）；
  ⑥ `_待生成.md` ×3 销账、元信息表 / 设计记录同步。
- **0.3.1** — **四角色 refs 结构归位**（2026-09-28 用户指出「四角色目录文件层级乱」）：
  ① shing 独有的退役档案 `_prompt-设定表.md`（§10 九区密集版方法档案，其余三角色未建此档案）
  从活正本区移入 `_archived-v1/`，归档索引补行，spec §3 与两份 `_prompt-细节.md`（shing / titan）
  的引用路径同步；② byshing 混入的 `.DS_Store` 清除；
  ③ **结构口径确认（不拆子目录）**：`refs/角色设定表/` 平铺是 §8.7 的故意设计——
  `_prompt-*.md` 与成图同目录成对留档、`_archived-v1/` 收旧版、`_` 前缀排序自然置顶；
  归位后四角色结构**完全一致**（唯一差异 = shing 无 `refs/演技锚点/`，该目录退役与否待用户拍板，
  若退役则三份 `_待生成.md` 一并清）。
- **0.3.0** — **纯角色管理重排：旧引擎目录作废，技能重建**（2026-09-28 用户指令）：
  ① 旧目录整体改名 **`../shingram-已作废/`**（墓碑 `DEPRECATED.md`；配图引擎残件与方法论 git 历史 ≤ 0.2.1 可查）；
  ② 新建本目录只装角色管理真件：`characters/` 全量（36 角色 + `_group` 合影 + `auxiliary/food-mascots/` 16 +
  `auxiliary/_archive/symbols-20260617/` 归档）、`references/` 两份 spec、`templates/` 与 `scripts/` 指针存根、
  `ip-library.html`、CREDITS / LICENSE / NOTICE；
  ③ 新增 **「与 shingip 的权威链」** 节（参数权威 → 配图适配 → 管线方法论 → 三组校验脚本，兼容上游整条管线）；
  ④ **技能改名（如 character-studio）挂起**——全部就绪后再做（会大量修改联动技能：INDEX、检查器白名单、
  shingip 清单、各下游引用路径）。核心结构变更，升 0.3.0。
- **0.2.1** — **配图时代残留清理**（2026-09-28 用户指出「还有一堆没用的文件，目前只用来创建管理角色」）：
  移除 `assets/`（16 张配图引擎示例图）、`docs/introduction.md`（上游公众号原文存档）、`output/`、
  `styles/皮肤样张` ×6、`references/` 下的 `style-dna.md` 与 `style-spec.md`（配图画风皮肤体系——
  shingbot 四角色只用 RENDER_S / RENDER_D 两档，定义在各自 `character.md` 与 spec §8.6）、
  `README.md` / `README.en.md`（上游引擎说明书，SKILL.md 为唯一准绳）；修 5 处 `character.md` 的
  style-dna 指针（四角色尾句改为「只定主线两档」、xiaohu 元信息表去指针）；散落 `.DS_Store` 清除。
  **保留**：角色库全量（含 `auxiliary/food-mascots/` 16 角色与 `auxiliary/_archive/symbols-20260617/` 归档）、两份 spec、
  `templates/` 与 `scripts/` 的两个指针存根、LICENSE / NOTICE / CREDITS / ip-library.html。
  （0.2.0 曾保留 style-dna / style-spec，本轮判定为配图残留继续移除。）
- **0.2.0** — **定位收敛：正文配图工作流整体移除，技能收敛为「IP 角色库 + 角色资产管线」**（2026-09-28 用户拍板方案 C）：
  背景事实 —— 技能自带生图脚本（`generate.py` / Agnes / ModelScope / FAL）**从未配置 API key**
  （`~/.config/shingvisual/` 不存在，doctor 报 config 缺失），本仓实际生产**全部走 WorkBuddy 内置 ImageGen**
  （无需 key）；脚本那条腿是死的，而角色库与资产管线是近两周全部生产的地基。
  ① **移除正文配图工作流**（圈候选 IP → 枚举表 → 深层提炼 → 三轨分流 → shot list → 单张生成 → QA → 交付 → 公众号嵌入）
  及其专属参考文件 11 份：cognitive-anchors / deep-reading / metaphor-method / expression-method / display-modes /
  explanatory-diagrams / comic-strip / infographic-poster / anti-ppt-qa / prompt-template / wechat-embedding；
  ② **移除自带生图脚本与后端文档**：`scripts/` 下的 `generate.py`、`illo.py`、`rerun-072*.sh` ×2、
  `backends.md`、`references/` 下的 `backends-model-scope.md`、`config.example.yaml`、`install.sh`
  （`scripts/` 下的 `prompt-shing-anchor.md` 为指针存根，保留）；
  ③ **保留**：角色库 36 角色（含四角色包）、`character-spec.md` / `character-sheet-spec.md`（资产管线唯一正本）、
  `style-dna.md` / `style-spec.md`（角色库画风基础设施，5 份角色包仍有引用）、`ip-library.html`、CREDITS；
  ④ `README.md` / `README.en.md` 顶部加定位变更注记；
  ⑤ description / INDEX 描述同步（触发词改为 新建角色 / 设定表 / 服装套系 / 合影 等）。
  ⚠️ 配图方法论如需找回：git 历史 0.1.12 及更早。**核心定位变更属破坏性变更，故升 0.2.0。**
- **0.1.1–0.1.12 · 配图引擎时代沿革**（2026-09-26 至 09-28 十二轮；完整原文 git 历史 ≤ 0.1.12 可查）：
  ① **四角色包奠基**——0.1.1 接入 `shingip` 3.1.0 四角色时代坐标；0.1.4 全部 `refs/` 图与旧 `设计记录.md`
  废除重写（`RENDER_S`/`RENDER_D` 双轨 + `character-sheet-spec.md` 正本立项、§7 去水印后处理实测）；
  0.1.5 百小生去须年轻化、神坦/悟为行剪影级招牌、**prompt 正本制度（§8.7）** 与 §9 同框权威表立项；
  0.1.2 去版本钉死、旧正本改指针存根。
  ② **悟小宝形象六轮迭代**（0.1.2–0.1.7，v3→v13 前身）——服装重设计（绿T恤→紫卫衣家族）、
  斜挎书包→琴袋、比例形容词→几何锁（PROPORTION LOCK）、左胸拨片标志（§11）、两两比例双向正本；
  旧形象与旧图已随换代清理。
  ③ **仍然有效的现行决策**——0.1.8 身高排序定案（悟为行 > 百小生 > 神坦 > 悟小宝，见 §9.1 与 `shingip`）、
  0.1.10 同框道具定案「无书籍无吉他」（见 §9.2/9.3）、0.1.12 编号修正（06-服装设计独立编号）。
  ④ **过程记录**——0.1.3 版本钉死收尾、0.1.6 「未删」误记修正、0.1.7 四角色设定表模块补齐 +
  服装套系 + 合影三套 + §10 九区密集版退役、0.1.9 三套合影 v2 重出与正本落盘、
  0.1.11 「角色资产管理」入口指路表。

> 本技能源自外部配图引擎（血统/致谢记录已随无关文件清理移除），上游无版本历史章节；本节自 0.1.1 起补建，
> **只记录 shingbot 四角色包**（`characters/{titan,weshing,shing,byshing}/`）的自有改动，上游内容变更不在此列。
