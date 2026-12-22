# shingvisual · 角色视觉资产与形象标准

**IP 角色库 + 角色资产生产线**：[Agent Skill](https://agentskills.io) 形态的原创角色视觉资产库。
管理 35 个 IP 角色（写作四角色 4 + 原创叙事 15 + 谐音梗 meme 16）的形象包、设定表模板、
色板/比例/道具/同框/措辞数据标准，为公众号配图与视频生成提供可复用、可校验的角色数据。

**Character visual asset library & pipeline.** Manages 35 original IP characters — their
proportions, colour locks, props, group-shot ratio tables and character-sheet templates —
so downstream image/video generation stays visually consistent.

> 关键词 / Keywords：角色设定表 · 角色包 · 形象换代 · 主身份展示 · 服装套系 · 表情表 ·
> 动作表 · 四角色合影 · 锚点图 · character sheet · character design · IP character library · agent skill

---

## 内容

| 路径 | 作用 |
|---|---|
| `SKILL.md` | 流程骨架 + 指针（入口，先读它） |
| `characters/` | 写作角色 + 原创叙事角色（`<名>/character.md` + `refs/` 锚点图与设定表） |
| `auxiliary/` | 非写作辅助角色（谐音梗 meme / 动物配角） |
| `references/` | 角色包 spec / 设定表管线正本 / 落地方法论 / 角色目录 / 版本历史 |
| `scripts/cutout_bg.py` | 去底工具 |
| `ip-library.html` | 角色库可视化索引页 |

方法与验收标准以 `references/character-sheet-spec.md`（设定表管线唯一正本）与
`references/character-kit.md`（落地方法论正本）为准。生图执行器为外部 ImageGen，本仓库只提供资产与规范。

## License

MIT — 见 [LICENSE](LICENSE)。
