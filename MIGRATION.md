# 技能结构的变更记录

> 何时读：要改技能的结构，或者要知道某一类内容为什么不在技能里。不必读：日常开发。

## 1. 2026-11-17 工具改为总目录加分组细则

- 作者要求：工具太多，改为一个总目录（每个场景一行短句：用什么、怎么用、细则在哪），各组的细则和脚本放在子文件夹里管理。

## 2. 2026-12-08 撤下大陆会议线

- 作者 2026-12-08：大陆会议线不再推进。

## 3. 2026-12-23 删去旧内容并大批量删减

- 作者 2026-12-23：「旧东西不要保留在我们这个里面。」「现在AI读skill并没有帮助，反而被skill里面早期累积下来的AI八股文风所带偏。所以要大批量删减和精简skill。」
- 删去的内容有：单次任务的经过，已经失效的路径，旧版本的说明，没有作者出处的写作看法和设计议论，规则的理由，重复的规则，口号。技能里可以写什么，见 nesnd-tools 技能的 `references/skill-maintenance.md`「什么可以写进技能」。
- 作者决定整份删去六个 2026-10-31 至 2026-11-06 写成的做法文件：`references/economic-agency-and-crises.md`、`references/subsistence-transition.md`、`references/political-design-and-difficulty.md`、`references/regional-history-and-survival.md`、`references/map-economy-design.md`、`references/map-transport.md`。

## 2026-12-30 · 按需资料与会话许可

只接受本次会话在源目录 AGENTS.md 下的授权。九个 Codex 入口保留点名调用，均设 `allow_implicit_invocation: false`。本次改了原有八份 agents/openai.yaml 的自动选择或提示词，为玩家文字补一份。tools/deploy/pack_tieba.py 只更新版本异常提示，撤下让代理额外部署提交的措辞。旧版防丢失工具将八个变更的 YAML 报为非 Markdown 文件差异，需要逐项核对新旧字段。原始资料、工具与样例仍留在原处。

- `skills/nesnd-analysis/references/batch-review.md`　保留复核步骤与证据。撤下额外开工与自动派发修复。 u:289da8c1, u:59b4b4cd
- `skills/nesnd-analysis/SKILL.md`　保留点名入口及专题材料。撤下统一前置调用、整本必读和修后自动部署。 u:ea495349, u:76210d01, u:4a5c4bbe, u:f72de6d8, u:57a2f37d, u:0408b7e4
- `skills/nesnd-fix/SKILL.md`　保留点名入口及专题材料。撤下统一前置调用、整本必读和修后自动部署。 u:88666ee1, u:b3cf3033, u:44bd6ed9, u:8d78a1dd, u:6b2b8a85, u:a910b8bd, u:98b03ace, u:f72de6d8
- `skills/nesnd-game-concepts/SKILL.md`　写作与术语转入对应 GUIDE.md，保留原样本与技术内容。按章节查阅。 u:2d0b8cb1, u:0572474f
- `skills/nesnd-migration/SKILL.md`　保留点名入口及专题材料。撤下统一前置调用、整本必读和修后自动部署。 u:88666ee1, u:f72de6d8
- `skills/nesnd-new-content/SKILL.md`　保留点名入口及专题材料。撤下统一前置调用、整本必读和修后自动部署。 u:88666ee1, u:f72de6d8, u:085da813, u:9a838dcf, u:c2820389, u:787cf4a0, u:3ab31ff7, u:7082fafe, u:389881e1
- `skills/nesnd-player-writing/lookup/author-samples.md`　写作与术语转入对应 GUIDE.md，保留原样本与技术内容。按章节查阅。 u:16d7b083
- `skills/nesnd-player-writing/lookup/english-vanilla-benchmarks.md`　写作与术语转入对应 GUIDE.md，保留原样本与技术内容。按章节查阅。 u:81381f17
- `skills/nesnd-player-writing/SKILL.md`　写作与术语转入对应 GUIDE.md，保留原样本与技术内容。按章节查阅。 u:2f66c0f3, u:29a2d99b
- `skills/nesnd-tools/references/skill-maintenance.md`　项目入口统一授权与导航。撤下重复规则和自动安装联接的旧示例。 u:07090b06, u:efacf2d0, u:b65a5f2a, u:129ea9fd, u:c5cf7f11, u:92b9a991
- `skills/nesnd-tools/SKILL.md`　保留点名入口及专题材料。撤下统一前置调用、整本必读和修后自动部署。 u:07ae844f, u:d95178b8, u:3a95ac03, u:54334336, u:8afb06c2, u:14a6a75c, u:e72fccde
- `AGENTS.md`　共用授权、游戏启动、读写和提交边界归源目录 AGENTS.md。归档与脚本细则见 references/project-editing.md。索引改为 README.md。撤下固定派工、串读、返工话术和无条件更新所有状态的要求。 u:875400ce, u:c763a07a, u:5469129b, u:65fbe800, u:7258895c, u:2d600466, u:60f97fd4, u:708e5383, u:39be89cd, u:c0308a02, u:72ceda51, u:5c499d00, u:5f9269bf
- `lookup/paths.md`　旧入口的第 2 节改指源目录 AGENTS.md 与 references/project-editing.md。写作规则查对应 GUIDE.md。 u:5b997c82, u:c68eb53a, u:cb6c4273
- `lookup/topics.md`　旧入口的第 2 节改指源目录 AGENTS.md 与 references/project-editing.md。写作规则查对应 GUIDE.md。 u:bf22419b, u:6e9b9fd8
- `README.md`　共用授权、游戏启动、读写和提交边界归源目录 AGENTS.md。归档与脚本细则见 references/project-editing.md。索引改为 README.md。撤下固定派工、串读、返工话术和无条件更新所有状态的要求。 u:67ad1201
- `references/compatibility.md`　旧入口的第 2 节改指源目录 AGENTS.md 与 references/project-editing.md。写作规则查对应 GUIDE.md。 u:bef59f9e
- `references/content-design.md`　旧入口的第 2 节改指源目录 AGENTS.md 与 references/project-editing.md。写作规则查对应 GUIDE.md。 u:f4665855
- `references/tools.md`　命令按源目录 AGENTS.md 授权，撤下自动部署与重复确认。 u:f7d76406
- `references/verification.md`　旧入口的第 2 节改指源目录 AGENTS.md 与 references/project-editing.md。写作规则查对应 GUIDE.md。 u:832720bb, u:2097be42
- `SKILL.md`　共用授权、游戏启动、读写和提交边界归源目录 AGENTS.md。归档与脚本细则见 references/project-editing.md。索引改为 README.md。撤下固定派工、串读、返工话术和无条件更新所有状态的要求。 u:a141f196, u:b6209a18, u:f1881206, u:715766b4, u:098bbd18, u:8f9b12d9, u:dd255e8f, u:b5174d0a, u:02d47847, u:9d673fb3, u:1e5986dd, u:14749ff9, u:56d8906a, u:4d2ae382, u:92430830, u:a38255e2, u:a27bc999, u:8eb54c52, u:4641d984, u:0b7c501b, u:4fc267b1, u:6c8c191b, u:81571f95, u:15c821d8, u:483f1de9, u:d499569c, u:5421f5c6, u:6ebfa1f9, u:307a9d61, u:bf409dfc, u:df1e9825, u:822c0894
- `tools/deploy/README.md`　命令按源目录 AGENTS.md 授权，撤下自动部署与重复确认。 u:5e1ffd2a, u:cff1ffea, u:9736f2a3, u:cf0952f7, u:ba129aeb
- `tools/logs-saves/README.md`　命令按源目录 AGENTS.md 授权，撤下自动部署与重复确认。 u:7d89dabd

## 2026-12-31 · 额外保障与遍历

授权归源目录 AGENTS.md「玩法设计、派工与复核」第四条。保留技术示例，撤下可据此自行增加保障的写法。

- `references/project-editing.md` 的实机出错例外撤下。`references/content-design.md` 将失效与 AI 方案限于已定设计。u:93532e3c, u:0a75d3d8
- `references/script-safety.md` 和 `references/journal-state.md` 的战后周检、补漏回调及次日恢复只适用于相应设计。u:0bfa3828
- `references/cohesion-journal.md` 只记录既有预告清理，不再要求新日志默认接入月检。u:59de124d, u:288d2378
