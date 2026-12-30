# NESND 技能仓库

这个文件夹是 Neo-Era Southern and Northern Dynasties（NESND，北明世界）维多利亚3 MOD 的全部技能，也是一个独立的 Git 仓库。

MOD 本身的开发入口不在这里，而在源目录 `D:/Users/Eric Liu/Documents/Paradox Interactive/Victoria 3/nesnd-source/AGENTS.md`（开工前检查、源目录与 MOD 文件夹、任务记录、项目现状）。

## 资料与调用

默认用 [README.md](README.md) 索引，按题查资料。九个快捷入口仅供点名，`agents/openai.yaml` 的 `policy.allow_implicit_invocation` 保持 false。没有必须串读的共用技能。术语、写作细则在各自 GUIDE.md，文件归属在 references/project-editing.md。源目录 AGENTS.md 统一管理部署和提交权限，其他入口只引用。

| 任务 | 用哪个技能 | 它自己的文件 | 共用的文件（在 nesnd-victoria3） |
|---|---|---|---|
| 修复 | nesnd-fix | `references/debugging.md` | verification、journal-ui、script-safety、journal-state/display、compatibility、engine-facts、tools |
| 新内容 | nesnd-new-content | — | content-design、verification、topics 及各主题文件 |
| 文字 | nesnd-player-writing | voice、fields、no-invention、author-samples、mode-4-ui-short-fields、english-vanilla-benchmarks、dynamic-loc | journal-ui、canon、script-safety |
| 迁移 | nesnd-migration | `references/game-update.md`、`references/migration.md` | vanilla-overrides、engine-facts、verification |
| 工具 | nesnd-tools | `references/skill-maintenance.md` | tools、verification、paths |
| 分析 | nesnd-analysis | `references/content-tree.md` | tools、verification、numeric-scale-contract |

## 维护

- 保留原版样例、作者原话、工具和经验证的事实。专用材料跟随主题，共用索引列出路径，新增文档不自动引入其他任务。
- 大改前用 `tools/upkeep/backup.py --paths` 备份，改后运行 `python tools/upkeep/skill_loss_check.py --old <备份>/skills`。删改条目核对去向并记录于 MIGRATION.md。变更二进制或 YAML 要单独核对。
- 状态在源目录 issue 和 STATUS.md。详见 [资料维护](skills/nesnd-tools/references/skill-maintenance.md)。

## Git

- 本文件夹就是仓库根目录；`.gitignore` 排除 `__pycache__/`。
- 改完技能在这里提交并直接推送到远端（作者 2026-12-09）。
- 2026-11-14 之前的技能历史在 MOD 仓库的 `development/nesnd-skill/`、`development/nesnd-player-writing/`（Git 历史中可查）。
