---
name: shingvisual
description: "角色视觉资产与形象标准（原 shingram）：管理 35 个 IP 角色的形象包、设定表模板、色板/比例/道具/同框/措辞数据标准，为公众号配图与视频生成提供可复用、可校验的角色数据。含新建角色包、角色设定表 5 张式、服装套系、表情/动作/细节模板、四角色合影比例表、去水印与 AIGC 元数据剥离、成图与 prompt 成对留档。当用户说「新建角色」「出设定表」「角色设定表」「主身份展示」「服装套系」「表情表」「动作表」「四角色合影」「角色包」「形象换代」「视频角色数据」时使用。生图执行器 = WorkBuddy 内置 ImageGen。"
version: 2.0.4
---

# shingvisual · 角色视觉资产与形象标准

> 把「IP 角色库」+「角色视觉标准」打包的技能。**shingvisual** = shing + visual（形象视觉），与 shingbot / shingip 组成三连家族。原 `shingram` 已改名。
>
> **本文件是流程骨架 + 指针,不复述方法。** 每个概念有唯一真源 reference;骨架点到为止,卡住了再翻对应文件——不必前置通读。
>
> **生图执行器**：WorkBuddy 内置 `ImageGen`（图生图传 `image1` + `input_fidelity=high`，⛔ 一次一张）。**无需任何 API key**。旧配图引擎已整体移除，方法论 git 历史 ≤ 0.2.1 可查。
>
> **角色唯一真源规则**：每个角色的所有关键约束（比例、色值、配饰、笔位置、身高）必须写在 `characters/<名>/character.md` 中，shot prompt 里的 IP 角色段只做引用（如"直接使用 `characters/shing/character.md` 定义的悟小宝"），不再重复描述完整外形。重复描述会导致多版本间不一致。

## 目录结构（2026-11-07 重整）

```text
characters/               写作角色 + 原创叙事角色
  shing|titan|byshing|weshing   写作四角色（kind=writer）
  dandan … xuming               原创叙事角色 15 个（kind=narrative）
  _group/                       四角色合影素材
auxiliary/                非写作辅助角色
  food-mascots/                 谐音梗 meme 16 个
  animals/                      _registry/ 十只名单 + 设计记录；patch/ 已建包
references/               角色包 spec
scripts/                  工具
ip-library.html           可视化索引
```

- 写作角色走 style/aigc/Layout/record/xiezuo；封面统一走根级 `cover-render`。
- 叙事角色（原创 16 + 食物拟人 16 + 斑点）走 `shingip/character-slots`，只服务视频/故事。
- 旧符号角色已删除（1:1 被 meme 版取代，git 历史可找回）。

## 核心定位

**IP 角色库 + 角色资产生产线**。① **角色库**：35 个角色 = 写作 4 + 原创叙事 15 + 谐音梗 meme 16（含动物配角 1 已建包）；配图规格以 `shingip` 为权威；② **角色资产管线**：新建角色包 → 设定表 5 张式 → 服装套系/资料卡 → 表情/动作/细节 → 四角色合影 → 去水印留档的完整方法（唯一正本 `references/character-sheet-spec.md` §1–13）。
旧配图引擎已整体移除（git 历史 ≤ 0.2.1 可查）。

## 叙事角色注册（shingip character-slots）

> 叙事辅助角色（不参与写作）注册在 `shingip/character-slots/slots/`，`kind: narrative`。
> 发现：`python3 shingip/scripts/character_slot.py list --kind narrative`
> 新增：先建 `characters/<id>/character.md`，再跑 `import-shingvisual` 或手写 slot。
> 写作四角色（kind: writer）仍走 style/aigc/Layout/record/xiezuo；封面统一走 `cover-render`。

## 与 shingip 的权威链（上游管线兼容 · 必守）

本技能是 `shingip` 体系的**下游执行层**，角色事实的权威链自上而下、不可跳级：

| 层 | 家 | 管什么 |
|---|---|---|
| ① 参数唯一权威 | `shingip` | 年龄 / 出生年 / 色板 / 头身比 / 道具（**数字只在三处**之一） |
| ② 配图适配版 | `characters/<名>/character.md` | 把 ① 落成可出图规格：色值锁定 / 比例锁 / 识别符 / 同框规则 / 两两比例 |
| ③ 管线方法论 | `references/character-sheet-spec.md` | 设定表 / 服装套系 / 表情动作 / 合影 / 去水印 / 留档（§1–13） |

**联动义务（改角色参数的标准路径）**：改角色参数 → 先改 `shingip` → 同步四份 `character.md` → 跑
`python3 shingip/scripts/character_refs_check.py`（三组检查：越界命中 / 结构齐备 / **六对双向对称**）→
`bash github-push-fix/scripts/check_all.sh` 全绿才算完成。⛔ 数字不进本技能的任何引用性文件
（「数字只在三处」：`shingip` / 各 `*-style` §0 / 各 `character.md`）。

## 角色库(characters/)

> 分组与角色清单见 `references/catalog.md`。

## 角色资产管理（设定表 / 服装套系 / 表情动作 / 合影）

> shingbot 四角色的**形象资产生产线**，也是本技能的**主生产线**：
> 从新建角色到设定表、服装套系、表情/动作/细节、四角色合影。
> **唯一正本 = `references/character-sheet-spec.md`**（比本文件还长，按需翻对应节），本节只指路。

| 要做什么 | 去 spec 哪节 | 配套正本 / 工具 |
|---|---|---|
| 新建角色包 | `references/character-spec.md`（目录结构；参数以 `shingip` 为权威） | `references/character-kit.md`（形象落地 / 换代 / 出图三铁律正本） |
| 设定表 5 张式（取名 / 落盘 / 出图顺序） | §3 取名落盘 · §4 填写分家 · §5 出图顺序与验收 | 各模块 `_prompt-*.md`（与成图同目录，§8.7 成对） |
| 主身份展示（四视图） | §8 模板骨架与实测纪律 · §8.6 画风双段 | `_prompt-主身份展示.md` |
| 服装套系 / 服装设计资料卡 | §8.8 图生图换装 · §12 RANDOM COSTUME DESIGN | `_prompt-服装设计.md` |
| 表情表 / 动作表 / 细节 | §13（分开两张 + HANDS 指型三件套） | `_prompt-表情.md` / `_prompt-动作.md` / `_prompt-细节.md` |
| 四角色合影（便装 / 冬装 / 学院风） | §9 比例与站位权威表 + §9.3 写法要点 | `characters/_group/refs/_prompt-合影.md`（单参考位图生图） |
| 去水印 + 剥 AIGC 元数据 | §7 出图与后处理 | `demini/scripts/watermark.py`（先 `--preview-box` 再选 flat / bright） |
| 留档纪律 | §8.7 成图与 prompt 缺一不可 + 升版归档 | 各 `refs/角色设定表/_archived-v1/`（索引 `_README.md`） |

## 参考文件地图(按需翻,不前置通读)

| 文件 | 唯一真源管什么 |
|---|---|
| `character-spec.md` | 怎么自建角色：`characters/<名>/` 目录结构与必填段 |
| `auxiliary/animals/_registry/README.md` | 动物配角十只名单定稿（v6 锁版）/ 建包待办 / 场景占位纪律；决策日志在 `auxiliary/animals/_registry/设计记录.md` |
| `character-sheet-spec.md` | **角色资产管线唯一正本**（§1–§13）：模板对表 / 取名落盘 / 出图顺序 / 去水印后处理 / 出图 prompt 正本 / 合影比例站位 / 角色标志 / 服装设计资料卡 / 表情表与动作表 |
| `character-kit.md` | **角色包落地方法论正本**（原独立技能 `character-kit`，2026-09-28 收编）：出图三铁律 / 六皮肤派生（自建角色）/ 锚点切分 / 八条已知陷阱 / 验证判据 |
| `ip-library.html` | 角色库可视化索引页 |

## 自修复
步骤失败 / 过时 / 产出不符预期 → 立即告知哪步出问题并提议修改，不默默绕过。

---

## 与 shingbot 体系的协作

| 技能 | 关系 | 说明 |
|------|------|------|
| **shingip** | 引用 | shingbot 四角色（神坦/悟为行/悟小宝/百小生）的外观参数应以 `shingip` 为权威来源；本技能 `characters/{titan,weshing,shing,byshing}/character.md` 是 shingip 角色设定的配图适配版（锚点图待生成，用文本锁形段兜底） |
| **wenan** | 上游 | wenan 生成的口播文案是四角色的语境与素材上游（角色资产与其口径联动） |

> **色值统一**：`characters/shing/character.md` 中悟小宝肤色已统一为 `#FAF8FF`（暖白），与 `shingip:色板` 一致。如遇其他角色文件存在色值差异，以 `shingip:色板` 为准。

---

---

## 版本历史

- **2.0.4** — **shing 归档图清理**（2026-11-12）：删 `_archived-v1/` 下 `04-细节` 两份指型废稿（v2a / v2c），现存仅 `v1a`；该目录 `_README.md` 现存清单同步。

- **2.0.3** — **文档收口**（2026-11-07）：写作包覆盖路径统一为 cover-render；小交互引用清理。

- **2.0.2** — **SKILL 瘦身**（2026-11-07）：版本历史与角色库目录拆入 references/。

> 完整历史见 `references/version-history.md`。
