# WeSkills/muse

Agent skills by WeSkills, in the [Agent Skills](https://agentskills.io) format.

## Skills

| Skill | What it does |
|---|---|
| [x-post-reader](skills/x-post-reader/) | Read and browse X/Twitter without login or an API key: posts, threads, replies, timelines, trending, search. Read-only; see its SKILL.md "Permissions & safety" for the exact network hosts and local-write behaviour. |
| [wechat-article-reader](skills/wechat-article-reader/) | Read public WeChat Official Account articles (mp.weixin.qq.com) as clean Markdown without login: title, account, author, publish time, evidence grading, browser fallback for the "环境异常" human check, optional MCP server and opt-in local cache. Read-only; see its SKILL.md "Permissions & safety". |
| [shingvisual](skills/shingvisual/) | 原创 IP 角色视觉资产库与角色资产生产线：35 个角色的形象包、比例/色板/道具锁定、设定表/服装套系/表情动作/合影模板。Character visual asset library & pipeline for consistent original-IP character sheets. |

## Install

```bash
git clone https://github.com/WeSkills/muse
cp -r muse/skills/x-post-reader ~/.claude/skills/   # Claude Code
cp -r muse/skills/x-post-reader ~/.agents/skills/   # Codex / other Agent Skills clients
```

## License

MIT — see [LICENSE](LICENSE). Each skill also carries its own LICENSE file.
