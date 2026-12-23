# 2026-11-11 技能整理：各段去向

> 何时读：在旧任务记录、交接或提示词里看到已不存在的技能文件名。不必读：日常开发。

- 整理目标：`SKILL.md` 只做入口；`references/` 放做法，`lookup/` 放查表；每个参考文件开头一行写何时读；同一条规则只在一处写全。

## 1. 文件级去向

| 旧文件 | 新位置 |
|---|---|
| `SKILL.md` | 改写为入口（硬规则、通用做法、路由表、主题表）；“向谁学”移到 `lookup/paths.md` |
| `references/recipes.md` | 拆分：事件链登记与需求可行性 → `references/content-design.md`；进度条 → `references/journal-state.md`；历史归属与新地区 → `lookup/map-data.md`、`references/map-economy-design.md`；DNA、1.13.11 差异与 AI 权重 → `lookup/engine-facts.md`；嵌套悬停 → `lookup/journal-ui.md`；目录说明 → `lookup/engine-syntax.md` |
| `references/syntax-and-routing.md` | 拆分：语法骨架与文档配对 → `lookup/engine-syntax.md`；引用安全、覆盖原版、回调、人物、案件隔离、文化转换 → `references/script-safety.md`；接口事实 → `lookup/engine-facts.md`；全局日志 → `references/journal-state.md`；湖泊 → `references/map-economy-design.md` |
| `references/journal-text-contract.md` | 拆分：1.15 字段、条面、配图、概念与数据上下文 → `lookup/journal-ui.md`；状态、同步、阶段、父子日志 → `references/journal-state.md`；条件、提示、按钮预览、可见结局 → `references/journal-display.md`；随机姓名 → `lookup/engine-facts.md`；“开发说明不进正文” → `nesnd-player-writing/references/no-invention.md` §7 |
| `references/map-economy-design.md` | 拆分：尺度、经济、建筑与唯一建筑、就业 → 原文件；交通网、港口、门禁、海域迁移 → `references/map-transport.md`；数据入口、编号、编辑器操作 → `lookup/map-data.md` |
| `references/numeric-scale-contract.md` | 方法留原文件；已核实例、军需、有界算术 → `lookup/numeric-facts.md`；按钮/事件 AI 权重段 → `lookup/engine-facts.md` |
| `references/political-design-and-difficulty.md` | 原文件；党派原生字段段 → `lookup/engine-facts.md` §政治 |
| `references/faction-model.md` | 并入 `references/regional-history-and-survival.md` 末节 |
| `references/paths.md`、`vanilla-overrides.md`、`native-treaty-aid.md` | 移到 `lookup/`，内容不变 |
| `references/narrative-context.md`、`north-south-institutions.md`、`worldbook.json`、`character-book.json` | 移到 `lookup/canon/`；“事件文本预设”两段 → `nesnd-player-writing/references/fields.md`（通则）与 `voice.md` §2 |
| 其余 `references/*.md` | 原位，加“何时读”一行，个别链接与指引更新 |
| `scripts/__pycache__/` | 删除（缓存） |
| 新增 | `MIGRATION.md`、`references/tools.md`、`references/map-transport.md`、`references/journal-state.md`、`references/journal-display.md`、`references/script-safety.md`、`lookup/engine-syntax.md`、`lookup/engine-facts.md`、`lookup/numeric-facts.md`、`lookup/journal-ui.md`、`lookup/map-data.md`；脚本见 `references/tools.md` |
| `nesnd-player-writing/SKILL.md` | 改写为入口；§1 → `references/voice.md`；§2 → `references/fields.md`；§3 → `lookup/dynamic-loc.md` |
| `nesnd-player-writing/references/author-samples.md` | 移到 `lookup/author-samples.md` |

旧任务记录里出现的旧文件名（例如源目录 `.scratch/denglai-route/handoff-prompt.md` 列出的 `syntax-and-routing.md`、`journal-text-contract.md`）按上表找新位置。源目录 `docs/agents/prompt-kit.md` 引用的四个文件（debugging-and-updates、content-design、migration、verification）名称与位置不变。

## 6. 2026-11-14 源目录与部署

- 主 MOD 的全部内容与 `.git` 合并到源目录 `D:/Users/Eric Liu/Documents/Paradox Interactive/Victoria 3/nesnd-source`。MOD 文件夹改为部署产物，由 `WORK/tools/source_deploy/deploy.bat` 清空重建。
- 本流程取代以下旧做法，它们已从技能中删除：
  - 发布前把代理文件（`AGENTS.md`、`CLAUDE.md`、`docs/`、`.scratch/`、`development/`、`.vscode/` 等）移出 MOD 文件夹、发布后再移回。现在 MOD 文件夹里只有运行文件，从启动器直接上传即可。
  - 主 MOD 与 Git 工作副本（工作台 `projects/nesnd-repository`）是两个目录、合并时逐文件比较（原 `references/verification.md` §4 第三条）。现在 Git 就在源目录里，`WORK/tools/sync_main_mod_to_repo.py` 停用。
- 新增：`SKILL.md` 开头的开工前检查；硬规则中“源目录”“MOD 文件夹”的定义与三条规则；`references/tools.md` §4 部署；`lookup/paths.md` 增加 MOD 文件夹一行，代号 MOD 改指源目录。
- 措辞：技能中指工作位置的“主 MOD”改为“源目录”。

## 8. 2026-11-14 任务改为独立技能

- 参照 mattpocock/skills 的做法：每类任务一个技能，由 `description` 触发，不再靠模型读表选文件。
- `SKILL.md` §4 改为“任务 → 技能”表；`description` 改为共用底座；可写范围改为 `nesnd-*` 技能。源目录 `AGENTS.md` 入口加同样的任务表（Claude 会话不扫描 Codex 技能目录，靠它找到任务技能）。
- 2026-11-14 稍后：部署工具从 `WORK/tools/source_deploy/` 移到源目录（`deploy.bat`、`deploy/`），本节与 §6 中的旧路径以此为准。

## 9. 2026-11-14 按 Pocock 规则整理成技能仓库

- 依据：mattpocock/skills 的 `.agents/invocation.md` 与 `.agents/adr/0001-explicit-setup-pointer-only-for-hard-dependencies.md`：技能之间不写 `../别的技能/文件.md` 链接，要用别的技能就写“使用某某技能”；共用资料留在拥有它的技能里；只有缺了会做错的依赖才写明确指向。
- 文件去向：`references/debugging-and-updates.md` 拆为 `nesnd-fix/references/debugging.md`（原 §1 与修复样例）和 `nesnd-migration/references/game-update.md`（原 §2）；`references/migration.md` → `nesnd-migration/references/migration.md`；`references/content-tree.md` → `nesnd-analysis/references/content-tree.md`；`references/skill-maintenance.md` → `nesnd-tools/references/skill-maintenance.md`（结构与同步两节按技能仓库改写）。
- 五个任务技能的 `SKILL.md` 改写：开头“先使用 nesnd-victoria3 技能”，本技能的文件用链接，nesnd-victoria3 的文件用普通文字点名。本 `SKILL.md` §4 与 §5 的技能链接改为技能名。`nesnd-fix` 症状表加“本地化数据上下文报错 → lookup/journal-ui.md §3”。
- 作者把其余技能（含 `beiming-biography`）移入 `nesnd-victoria3/skills/`。技能仓库即 `nesnd-victoria3/`：根目录是共用技能本身，另加 `AGENTS.md`、`CLAUDE.md`、`.gitignore`。`scripts/skill_loss_check.py` 改为比对所有 `nesnd-*` 技能。

## 10. 2026-11-17 工具改为总目录加分组细则

- 作者要求：工具太多，改为一个总目录（每个场景一行短句：用什么、怎么用、细则在哪），各组的细则和脚本放在子文件夹里管理。
- 结构：`scripts/` 撤销。脚本按用途移入 `tools/<组>/`：`check`（script_xcheck、static_lints、toolkit_check、tiger_delta）、`lookup`（docs_lookup、audit、je_stats、vanilla_overrides）、`logs-saves`（log_report）、`map-pops`（pop_rewrite）、`upkeep`（backup、skill_loss_check）；共用模块 catalog、pdx 移入 `tools/lib/`，各工具启动时自己加入导入路径；`backup.py`、`skill_loss_check.py`、`vanilla_overrides.py` 里按文件深度计算的路径同步加一层。各组 `README.md` 是细则；`tools/simulate/README.md` 新写（按脚本逐月模拟的做法与实例），`tools/deploy/README.md` 是原 tools.md §4 原文。
- `references/tools.md` 改为总目录；原第 1、2 节各行的用途、时机、命令按组搬进各 `README.md`，命令路径从 `scripts/` 改为 `tools/<组>/`。原第 3 节“链条概率模拟”一行并入 `tools/simulate/README.md` 的实例表。`content-design.md` §7、`numeric-scale-contract.md`、`verification.md` 指向 `tools/simulate`。

## 12. 2026-12-08 撤下大陆会议线

- 作者 2026-12-08：大陆会议线不再推进。撤下国际组织四页参考与会议检查工具；`static_lints.py` 用的 `_international_org_nested_loc.py` 留下，登记在 tools/check 细则的 static_lints 一行。


## 13. 2026-12-08 `nesnd-player-writing` 双轨对齐、精简归并与去负面污染

- 改造目标：对齐工作台验证成熟的 `nesnd-gemini-writing` 双轨体系（中文作者真迹 `1A–1C`/`2A–2B`/`3A–3G` 分档 × 100% Paradox Victoria 3 原版母语英式英文），补强代码代理写 UI 短字段的去策划黑话红线，砍掉反向污染 AI 语感的负面烂句反例与旧 MOD AI 英文样本，升级 `scripts/cliche_check.py` 机械拦截规则。
- 文件级去向：
  - `references/period-voices.md` 并入 `references/voice.md` §4（各国与时代文书语域）与 `references/no-invention.md` §3（非汉字文化圈禁用旧制词），原文件撤除；`AGENTS.md` 与 `references/journal-display.md` 同步改指。
  - 新增 `lookup/english-vanilla-benchmarks.md`（100% Victoria 3 原版母语英文标杆，含 `tenpo_events.2.f` 东亚奏议与 `persia_events.2.f` 古诗全译标杆）与 `lookup/mode-4-ui-short-fields.md`（121 条 Victoria 3 原版 + `original-20261030` 中英短字段逐字真迹及 1.15 原版按钮冷却/一次性实核说明）；`lookup/author-samples.md` 剔除旧 MOD AI 英文样本与旧代理负面对照稿，升级为 `1A–1C`/`2A–2B`/`3A–3G` 真迹库。
