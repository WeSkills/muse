# 辅助角色（auxiliary）

shingvisual 的非写作角色集中在这里，与 `characters/` 中的写作角色、原创叙事角色分开。

| 目录 | 内容 | 状态 |
|---|---|---|
| `food-mascots/` | 16 个谐音梗食物/符号 meme 角色（蕉绿、暴躁辣椒、苦瓜脸…） | active，已建包 |
| `animals/` | 灵宝动物配角：`_registry/` 名单与设计记录；`patch/` 已建包 | 1 已建 / 9 待建 |

## 与写作角色的边界

- `characters/<id>/` 中的写作角色（shing/titan/byshing/weshing）继续走 style/aigc/Layout/record/xiezuo；封面统一走 `cover-render`。
- `characters/<id>/` 中的原创叙事角色（dandan…xuming）与这里的辅助角色，走 `shingip/character-slots` 的 `kind: narrative`，只服务视频/故事。
- 注册/发现：

```bash
python3 shingip/scripts/character_slot.py import-shingvisual
python3 shingip/scripts/character_slot.py list --kind narrative
```

## 新辅助角色

1. 在对应分类下建 `<id>/character.md` + `refs/`
2. 跑 `import-shingvisual`（或手写 narrative slot）
3. 更新 `ip-library.html` 陈列（如需）
## 已废弃的符号旧版（已删除，git 历史可找回）

| 旧角色 | 被取代为 |
|---|---|
| 双子·问号君 / 叹号君（shuangzi） | 问号人 / 叹号人 |
| 阿冲（achong） | 闪电 |
| 小星（xiaoxing） | 五角星 |
| 棱角（lengjiao） | 三角 |

删除理由：均为 1:1 被 meme「符号成精」版取代，旧包没有独立剧情或专属数据；保留只会形成两套设定。
