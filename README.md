# WeSkills/muse

Agent skills by WeSkills, in the [Agent Skills](https://agentskills.io) format.

## Skills

| Skill | What it does |
|---|---|
| [x-post-reader](skills/x-post-reader/) | Read and browse X/Twitter without login or an API key: posts, threads, replies, timelines, trending, search. Read-only; see its SKILL.md "Permissions & safety" for the exact network hosts and local-write behaviour. |

## Install

```bash
git clone https://github.com/WeSkills/muse
cp -r muse/skills/x-post-reader ~/.claude/skills/   # Claude Code
cp -r muse/skills/x-post-reader ~/.agents/skills/   # Codex / other Agent Skills clients
```

## License

MIT — see [LICENSE](LICENSE). Each skill also carries its own LICENSE file.
