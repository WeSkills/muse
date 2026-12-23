# wechat-article-reader MCP server

把「读公众号文章」做成 MCP server，Claude Desktop / Codex / Cursor 等任何 MCP 客户端都能直接当工具调用。核心脚本仍是纯标准库，MCP 只是可选层。

## 安装

```bash
pip install "mcp<2"          # FastMCP v1 接口，与 x-post-reader 同一 pin；mcp v2 已改名
# 或 uv pip install "mcp<2"
```

没装 `mcp` 包时 `server.py` 仍可 import（工具函数可测），但启动会明确报错并提示安装命令，不会假装在服务。

## 配置

**Claude Desktop**（`claude_desktop_config.json`）：

```json
{
  "mcpServers": {
    "wechat-article-reader": {
      "command": "python",
      "args": ["/path/to/wechat-article-reader/mcp/server.py"]
    }
  }
}
```

**Codex**（`~/.codex/config.toml`）：

```toml
[mcp_servers.wechat-article-reader]
command = "python"
args = ["/path/to/wechat-article-reader/mcp/server.py"]
```

## 工具清单

| 工具 | 说明 |
|---|---|
| `read_article(url, max_chars=30000, images=false, timeout=12, cache_dir=null, cache_ttl_days=30)` | 读一篇：Markdown 正文 + 标题/公众号/作者/时间/封面/子链接 |
| `read_articles(urls, max_chars, images, timeout, delay=2.0, cache_dir=null, cache_ttl_days=30)` | 批量读：规范化去重、短/长链同一篇学到身份后复用首读（`deduped`，不重复请求）、间隔 `delay` 秒、单篇失败不拖垮整批（上限 20 篇） |
| `article_metadata(url, timeout=12, cache_dir=null, cache_ttl_days=30)` | 只拿元数据，证据恒为 PARTIAL |
| `channel_status()` | 通道与默认参数说明，**不发网络请求**（探活本身可能触发微信验证，故不探） |

全部只读、无 key、无登录、无 cookie。参数校验与 CLI 一致：`timeout` 3–30 秒默认 12、`max_chars` 非负、`delay` 0–60 秒、`cache_ttl_days` >0–3650 默认 30；非法输入返回结构化错误，不抛 traceback。

## 返回与浏览器兜底契约

返回与 CLI `--json` 一致的信封 `{source, evidence, results}`，每篇带自己的 `evidence`，失败带 `error: {code, message, next_action}`。

机房 IP 直连微信常撞「环境异常」或超时，这时 `next_action` 为 `browser_fallback`：**调用方 agent** 应把同一链接在自己的真实浏览器里打开、过滑块、只读正文，并以 `source: browser` 单独标注证据等级。MCP server 本身不驱动浏览器、不装指纹/无头 Chrome 绕过工具。`rate_limited` 的 `next_action` 是等待，不要换浏览器硬闯。

## 不提供写文件（含缓存只读）

MCP 层故意没有 `--save` / `--download-images`：MCP 客户端不应能让 server 写本地磁盘。需要存 Markdown 或下载图片时走 CLI（`scripts/wechat_article.py --save ...`），写到哪、写什么由人在命令行明确指定。

本地缓存同理：CLI 的 `--cache DIR` 是显式开启、默认关的写缓存；MCP 层只允许调用方显式传 `cache_dir` 时**只读命中**已有条目（新鲜命中返回 `source=cache` + `cached_at` + `origin`/`original_source`、不发请求、批量时跳过间隔；短链/长链别名命中同样生效并保留 origin），从不创建目录、写入、刷新、修剪条目或别名文件，连 LRU 的 mtime 都不碰，元数据也不会被存入。缓存要先由人在 CLI 用 `--cache DIR` 填充，浏览器兜底读到的正文由 CLI `--store-browser` 显式入库（`origin=browser`，带 `final_url` 可学短长链别名，MCP 不入库也不写别名）；容量上限（默认 500 条 / 200 MB，别名不计条数、字节计入，过期/孤儿别名先删再 LRU）与 `--cache-stats`/`--cache-prune`/`--cache-clear` 管理也都在 CLI，`channel_status` 会报这些默认值但不探活。命中是缓存副本而非实时读取，原文可能已删改，证据等级保留原等级但要注明缓存时间与来源。第一次见到某种链接形态、缓存里只有另一形态且尚无别名时，仍需读一次才能学会对应关系。
