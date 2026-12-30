---
name: nesnd-fix
description: 点名查阅 NESND 排错经验。
---

# NESND 修复

修复以修正版新局为验收基准，旧档用于定位。对照 error.log 的时间和该次部署记录，标明旧日志。排查线索见 [debugging.md](references/debugging.md)。部署与否只看源目录 AGENTS.md 中本会话的许可。

## 按症状查询

表中未标本地链接的路径相对资料库根目录。

| 症状 | 读 |
|---|---|
| 本地化“数据上下文”报错：`No context supplied`、`New data types does not contain a '…' data context`、`FetchData failed`、`Data error in loc string`（常为每帧刷屏） | `lookup/journal-ui.md` §3：哪个字段有哪种数据对象（`status_desc` 用 `ROOT`，进度条 desc 有 JournalEntry，增减项没有） |
| 议和界面缺某方战争目标、存档里 `status=discarded` | `lookup/engine-facts.md`「战争目标被作废」：先查 settings（如 `country_creation`），再查 valid |
| 引用、预览、延迟回复报错 | `references/script-safety.md` |
| 日志与进度条 | `references/journal-state.md`、`references/journal-display.md` |
| 崩溃与人物像 | `references/compatibility.md` |
| 接口事实 | `lookup/engine-facts.md` |
| 工具（日志归类、静态检查、索引、存档解码） | `references/tools.md` |
| 其他主题 | `lookup/topics.md` |
