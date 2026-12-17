# 2026-11-11 技能整理：各段去向

> 何时读：在旧任务记录、交接或提示词里看到已不存在的技能文件名，或要核对某段旧规则去了哪里。不必读：日常开发。

- 整理前备份：`WORK/backups/pre-change-skill-reorg-20261111T120525Z/`（两个技能目录、主 MOD 的 `AGENTS.md` 与 `docs/agents/`，67 个文件，SHA-256 清单在 `manifest.json`）。
- 防丢失检查：`python scripts/skill_loss_check.py --old <上面的备份>/skills`。结果见文末。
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

## 2. 段落级去向

由拼装脚本按“旧文件第几节第几段”生成；段、项从 0 开始计。未写段号的表示整节搬入。

| 旧文件 § 段落 | 新位置 |
|---|---|
| pw:SKILL.md § （文首） | 第0段 → pw:SKILL.md |
| pw:SKILL.md § 1. 先定叙述者与事实 | 第0段 → pw:references/voice.md；第1段 → pw:references/voice.md；第2段 → pw:references/voice.md；第3段 → pw:references/voice.md；第4段 → pw:references/voice.md；第5段 → pw:references/voice.md |
| pw:SKILL.md § 2. 按玩家看到文字的时点落笔 | → pw:references/fields.md §按玩家看到文字的时点落笔 |
| pw:SKILL.md § 3. 主动使用 Victoria 3 的动态本地化 | 第0段 → pw:lookup/dynamic-loc.md §主动使用 Victoria 3 的动态本地化；第1段 → pw:lookup/dynamic-loc.md §主动使用 Victoria 3 的动态本地化 |
| pw:references/author-samples.md § 作者样本 | → pw:lookup/author-samples.md |
| pw:references/author-samples.md § 日志正文中的历史来路与政治判断 | → pw:lookup/author-samples.md §日志正文中的历史来路与政治判断 |
| pw:references/author-samples.md § 事件正文：具体的人和利益 | → pw:lookup/author-samples.md §事件正文：具体的人和利益 |
| pw:references/author-samples.md § 标题、引文、选项 | → pw:lookup/author-samples.md §标题、引文、选项 |
| pw:references/author-samples.md § 按钮、进度条、修正 | → pw:lookup/author-samples.md §按钮、进度条、修正 |
| pw:references/author-samples.md § 英文（作者原作） | → pw:lookup/author-samples.md §英文（作者原作） |
| pw:references/author-samples.md § 对照用的旧代理稿 | → pw:lookup/author-samples.md §对照用的旧代理稿 |
| pw:references/no-invention.md § 不编造、不八股：作者已否决的写法 | → pw:references/no-invention.md |
| pw:references/no-invention.md § 1. 不替机制编理由 | → pw:references/no-invention.md §1. 不替机制编理由 |
| pw:references/no-invention.md § 2. 不预设剧情事实 | → pw:references/no-invention.md §2. 不预设剧情事实 |
| pw:references/no-invention.md § 3. 称谓 | → pw:references/no-invention.md §3. 称谓 |
| pw:references/no-invention.md § 4. 1836 年的人和政治 | → pw:references/no-invention.md §4. 1836 年的人和政治 |
| pw:references/no-invention.md § 5. 官样八股 | → pw:references/no-invention.md §5. 官样八股 |
| pw:references/no-invention.md § 6. 按钮 | → pw:references/no-invention.md §6. 按钮 |
| v3:SKILL.md § 5. 向谁学 | 第0段 → lookup/paths.md §向谁学 |
| v3:references/character-book.json § （整个文件） | → lookup/canon/character-book.json |
| v3:references/compatibility.md § 东亚服装与 UI 兼容 | → references/compatibility.md §东亚服装与 UI 兼容 |
| v3:references/compatibility.md § East Asian Clothes: Redux | → references/compatibility.md §East Asian Clothes: Redux |
| v3:references/compatibility.md § UI | → references/compatibility.md §UI |
| v3:references/compatibility.md § 日志人物像与悬停 | → references/compatibility.md §日志人物像与悬停 |
| v3:references/content-design.md § 内容设计：形状、尺寸与层级 | → references/content-design.md |
| v3:references/content-design.md § 1. 先选形状 | → references/content-design.md §1. 先选形状 |
| v3:references/content-design.md § A. 里程碑链 | → references/content-design.md §A. 里程碑链 |
| v3:references/content-design.md § B. 计时压力 | → references/content-design.md §B. 计时压力 |
| v3:references/content-design.md § C. 主日志 + 子目标 | → references/content-design.md §C. 主日志 + 子目标 |
| v3:references/content-design.md § D. 原版的对立势力条 | → references/content-design.md §D. 原版的对立势力条 |
| v3:references/content-design.md § E. 作者的深系统（法兰西帝国链） | → references/content-design.md §E. 作者的深系统（法兰西帝国链） |
| v3:references/content-design.md § 2. 尺寸 | → references/content-design.md §2. 尺寸 |
| v3:references/content-design.md § 3. 每个节点的最低要求 | → references/content-design.md §3. 每个节点的最低要求 |
| v3:references/content-design.md § 4. 兜底：用一行，不用一个系统 | → references/content-design.md §4. 兜底：用一行，不用一个系统 |
| v3:references/content-design.md § 5. 改造现有链 | → references/content-design.md §5. 改造现有链 |
| v3:references/content-design.md § 6. 文件功效与替代入口 | → references/content-design.md §6. 文件功效与替代入口 |
| v3:references/content-design.md § 7. 规划 | → references/content-design.md §7. 规划 |
| v3:references/content-tree.md § 什么时候用 | 第0段第0-1项 → references/content-tree.md |
| v3:references/content-tree.md § 规则 | → references/content-tree.md |
| v3:references/debugging-and-updates.md § 修复问题与游戏更新 | → references/debugging-and-updates.md §修复问题与游戏更新 |
| v3:references/debugging-and-updates.md § 1. 修一个问题 | → references/debugging-and-updates.md §1. 修一个问题 |
| v3:references/debugging-and-updates.md § 新开局是验收基准 | → references/debugging-and-updates.md §新开局是验收基准 |
| v3:references/debugging-and-updates.md § 2. 游戏更新了 | → references/debugging-and-updates.md §2. 游戏更新了 |
| v3:references/economic-agency-and-crises.md § 经济压力、玩家选择与可恢复性 | → references/economic-agency-and-crises.md §经济压力、玩家选择与可恢复性 |
| v3:references/economic-agency-and-crises.md § 共同市场与产业专长（作者2026-11-02纠正） | → references/economic-agency-and-crises.md §共同市场与产业专长（作者2026-11-02纠正） |
| v3:references/economic-agency-and-crises.md § 先判问题性质，再决定是否改数值 | → references/economic-agency-and-crises.md §先判问题性质，再决定是否改数值 |
| v3:references/economic-agency-and-crises.md § 两极正例与反例 | → references/economic-agency-and-crises.md §两极正例与反例 |
| v3:references/economic-agency-and-crises.md § 每个实质问题先写路线蓝图 | → references/economic-agency-and-crises.md §每个实质问题先写路线蓝图 |
| v3:references/economic-agency-and-crises.md § 实验与封版判断 | → references/economic-agency-and-crises.md §实验与封版判断 |
| v3:references/economic-agency-and-crises.md § 本轮人口调整的25%边界 | → references/economic-agency-and-crises.md §本轮人口调整的25%边界 |
| v3:references/faction-model.md § 国家势力与玩家体验：设计前填写 | → references/regional-history-and-survival.md |
| v3:references/journal-text-contract.md § 1.15.0 Ivan-Chai 的日志退出、结案页与条（Steam 26453692） | → lookup/journal-ui.md §1. 1.15.0 Ivan-Chai 的日志退出、结案页与条（Steam 26453692） |
| v3:references/journal-text-contract.md § 2026-11-05实测纠正：公开条件、条内文本与配图 | 第4段 → references/journal-state.md §1. 唯一的状态与写入者；第0段第5项 → references/journal-state.md §常驻议程；第5段 → references/journal-state.md §3. 全局日志、节奏与按钮组；第6段第1-3项 → references/journal-state.md §3. 全局日志、节奏与按钮组；第0段第0项 → references/journal-display.md §公开条件逐层展开；第0段第1-4项 → lookup/journal-ui.md §2. 条面、配图与字段分工；第1段 → lookup/journal-ui.md §2. 条面、配图与字段分工；第2段 → lookup/journal-ui.md §2. 条面、配图与字段分工；第3段 → lookup/journal-ui.md §2. 条面、配图与字段分工；第9段 → lookup/journal-ui.md §2. 条面、配图与字段分工；第6段第0项 → lookup/journal-ui.md §2. 条面、配图与字段分工；第7段 → pw:references/no-invention.md §7. 开发说明不进正文 |
| v3:references/journal-text-contract.md § 概念、实际状态与随机姓名 | 第4段 → lookup/engine-facts.md §人物、IG 与文化；第0段 → lookup/journal-ui.md §3. 概念与数据上下文；第1段 → lookup/journal-ui.md §3. 概念与数据上下文；第2段 → lookup/journal-ui.md §3. 概念与数据上下文；第3段 → lookup/journal-ui.md §3. 概念与数据上下文 |
| v3:references/journal-text-contract.md § 改革子日志与具名目标（2026-11-01） | → references/journal-state.md |
| v3:references/journal-text-contract.md § 国家日志状态、预报和条的反例（2026-11-05） | → lookup/journal-ui.md |
| v3:references/journal-text-contract.md § 原生进度条与初始化恢复 | → references/journal-state.md |
| v3:references/journal-text-contract.md § 1.15 可见结局与自动激活（2026-11-06） | 第4段 → references/journal-display.md §1. 原生条件优先与状态节制（2026-11-02）；第5段 → references/journal-display.md §1. 原生条件优先与状态节制（2026-11-02）；第0段 → references/journal-display.md §4. 1.15 可见结局与自动激活（2026-11-06）；第1段 → references/journal-display.md §4. 1.15 可见结局与自动激活（2026-11-06）；第2段 → references/journal-display.md §4. 1.15 可见结局与自动激活（2026-11-06）；第3段 → references/journal-display.md §4. 1.15 可见结局与自动激活（2026-11-06） |
| v3:references/journal-text-contract.md § 非开局入口、终局回调与镜像条 | → references/journal-state.md |
| v3:references/journal-text-contract.md § 阶段可进入与永久结束分开 | → references/journal-state.md |
| v3:references/journal-text-contract.md § 按钮预览与周期占比：2026-11-03实际反馈 | → references/journal-display.md §2. 按钮预览与周期占比：2026-11-03实际反馈 |
| v3:references/journal-text-contract.md § 阶段切换与数值同步：印度反例 | → references/journal-state.md |
| v3:references/journal-text-contract.md § 法律影响按法组呈现 | → references/journal-display.md §3. 法律影响按法组呈现 |
| v3:references/journal-text-contract.md § 绝对条件数与切换重点（1851测试档反例，2026-11-04） | → references/journal-state.md |
| v3:references/map-economy-design.md § 地区尺度、设定与经济共同设计 | → references/map-economy-design.md |
| v3:references/map-economy-design.md § 图像与数据入口 | → lookup/map-data.md |
| v3:references/map-economy-design.md § 避免错误归因 | → references/map-economy-design.md §避免错误归因 |
| v3:references/map-economy-design.md § 迁移合同 | → references/map-economy-design.md §迁移合同 |
| v3:references/map-economy-design.md § 建筑总等级与投资股份分两步取整 | → references/map-economy-design.md §建筑总等级与投资股份分两步取整 |
| v3:references/map-economy-design.md § 唯一建筑也属于迁移图 | → references/map-economy-design.md §唯一建筑也属于迁移图 |
| v3:references/map-economy-design.md § 2026-10-31 实测补充：locator 不是交通 hub | 第4段 → references/map-economy-design.md §候选与合入；第5段 → references/map-economy-design.md §候选与合入；第1段 → lookup/map-data.md §交通网与港口的编号〔1.13.11 实文件；换版本须重新核对〕；第3段 → lookup/map-data.md §原生编辑器与军队界面操作（1.13.11 实测）；第0段 → references/map-transport.md；第2段 → references/map-transport.md |
| v3:references/map-economy-design.md § 有格式证据的 splnet 备选工具 | 第2段 → lookup/map-data.md §原生编辑器与军队界面操作（1.13.11 实测）；第0段 → references/map-transport.md；第1段 → references/map-transport.md |
| v3:references/map-economy-design.md § 地方就业证据 | → references/map-economy-design.md §地方就业证据 |
| v3:references/map-economy-design.md § 2026-10-31 原生海港断链：陆地port与海面harbor不同 | 第1段 → lookup/map-data.md §交通网与港口的编号〔1.13.11 实文件；换版本须重新核对〕；第0段 → references/map-transport.md；第2段 → references/map-transport.md；第3段 → references/map-transport.md；第4段 → references/map-transport.md |
| v3:references/map-economy-design.md § 已知负例驱动的导出门禁 | → references/map-transport.md §已知负例驱动的导出门禁 |
| v3:references/map-economy-design.md § 海域版本迁移：编号有效不等于地理正确 | → references/map-transport.md §海域版本迁移：编号有效不等于地理正确 |
| v3:references/migration.md § 保留设计意图的版本迁移 | → references/migration.md §保留设计意图的版本迁移 |
| v3:references/migration.md § 三份数据，而不是新旧文件覆盖 | → references/migration.md §三份数据，而不是新旧文件覆盖 |
| v3:references/migration.md § 地图的持久身份是 province 集合 | → references/migration.md §地图的持久身份是 province 集合 |
| v3:references/migration.md § 机制变化 | → references/migration.md §机制变化 |
| v3:references/migration.md § 每次迁移产物 | → references/migration.md §每次迁移产物 |
| v3:references/migration.md § 1.15 保留旧文化的引用检查 | → references/migration.md §1.15 保留旧文化的引用检查 |
| v3:references/narrative-context.md § 设定、角色与文风入口 | → lookup/canon/narrative-context.md |
| v3:references/narrative-context.md § 读取顺序 | → lookup/canon/narrative-context.md §读取顺序 |
| v3:references/narrative-context.md § 时代与证据 | → lookup/canon/narrative-context.md §时代与证据 |
| v3:references/narrative-context.md § 事件文本预设 | 第1段 → pw:references/voice.md §2. 语体；第0段 → pw:references/fields.md §按玩家看到文字的时点落笔 |
| v3:references/narrative-context.md § 图片预设 | → lookup/canon/narrative-context.md §图片预设 |
| v3:references/narrative-context.md § 日本资料专题 | → lookup/canon/narrative-context.md §日本资料专题 |
| v3:references/narrative-context.md § 日本修订2与印度专题 | → lookup/canon/narrative-context.md §日本修订2与印度专题 |
| v3:references/native-treaty-aid.md § 1.13.11 原生条约、供给和援助 | → lookup/native-treaty-aid.md §原生条约、供给和援助（1.13.11 起） |
| v3:references/native-treaty-aid.md § 预检和创建的商品字段不同：run150709真引擎反例 | → lookup/native-treaty-aid.md §预检和创建的商品字段不同：run150709真引擎反例 |
| v3:references/north-south-institutions.md § 南北朝制度与叙事主体 | → lookup/canon/north-south-institutions.md |
| v3:references/north-south-institutions.md § 北朝牧氏政权 | → lookup/canon/north-south-institutions.md §北朝牧氏政权 |
| v3:references/north-south-institutions.md § 南朝明、吴 | → lookup/canon/north-south-institutions.md §南朝明、吴 |
| v3:references/north-south-institutions.md § 英文用名与权力边界 | → lookup/canon/north-south-institutions.md §英文用名与权力边界 |
| v3:references/north-south-institutions.md § 行动主体与事件范围 | → lookup/canon/north-south-institutions.md §行动主体与事件范围 |
| v3:references/numeric-scale-contract.md § 数值量纲与成本：改数值前必读 | 第0段 → references/numeric-scale-contract.md；第2段 → references/numeric-scale-contract.md；第1段 → lookup/engine-facts.md §按钮、事件与 AI 权重 |
| v3:references/numeric-scale-contract.md § 本机1.13.11已核实例 | → lookup/numeric-facts.md §本机1.13.11已核实例〔1.15.0 未复核〕 |
| v3:references/numeric-scale-contract.md § 本机陆军军需数量与舰船维持 | → lookup/numeric-facts.md §本机陆军军需数量与舰船维持〔1.13.11；1.15.0 已核编制仍用 `ship_type:`，其余未复核〕 |
| v3:references/numeric-scale-contract.md § 有界算术与单向生活变化（1.13.11，西秦实证） | → lookup/numeric-facts.md |
| v3:references/paths.md § 绝对路径和读写范围 | → lookup/paths.md |
| v3:references/paths.md § 会话需要连接哪些目录 | → lookup/paths.md §会话需要连接哪些目录 |
| v3:references/paths.md § 参考来源，不是可修改的第二工作区 | → lookup/paths.md §参考来源，不是可修改的第二工作区 |
| v3:references/paths.md § 当前 MOD 内该去哪里 | → lookup/paths.md §当前 MOD 内该去哪里 |
| v3:references/political-design-and-difficulty.md § 政治目标、党派与难度 | → references/political-design-and-difficulty.md |
| v3:references/political-design-and-difficulty.md § 玩家可控制的目标 | → references/political-design-and-difficulty.md §玩家可控制的目标 |
| v3:references/political-design-and-difficulty.md § 党派定义与任务条件分层 | 第0段 → references/political-design-and-difficulty.md；第2段 → references/political-design-and-difficulty.md；第1段 → lookup/engine-facts.md §政治 |
| v3:references/political-design-and-difficulty.md § 人物、运动与人口的传播链 | → references/political-design-and-difficulty.md §人物、运动与人口的传播链 |
| v3:references/recipes.md § 函数库与具体实现路线 | 第0段 → lookup/engine-syntax.md §语法、作用域与官方文档 |
| v3:references/recipes.md § 事件链与分支 | → references/content-design.md §事件链与分支的登记 |
| v3:references/recipes.md § 带进度条的日志 | → references/journal-state.md |
| v3:references/recipes.md § 历史归属、人口、建筑 | 第2段 → references/map-economy-design.md §改归属与新地区的同步清单；第0段 → lookup/map-data.md §历史归属、人口、建筑的形状；第1段 → lookup/map-data.md §历史归属、人口、建筑的形状 |
| v3:references/recipes.md § 新地区与地块迁移 | → references/map-economy-design.md §改归属与新地区的同步清单 |
| v3:references/recipes.md § 独特 DNA 人物 | → lookup/engine-facts.md §独特 DNA 人物〔1.13.11，1.15.0 未复核〕 |
| v3:references/recipes.md § 需求可行性 | 第1段 → references/content-design.md §事件链与分支的登记 |
| v3:references/recipes.md § 1.13.11 已核实的说明差异 | 第0段 → lookup/engine-facts.md §外交、战争与条约；第3段 → lookup/engine-facts.md §外交、战争与条约；第1段 → lookup/engine-facts.md §按钮、事件与 AI 权重；第2段 → lookup/engine-facts.md §军事单位；第4段 → lookup/engine-facts.md §改革指标的作用域〔1.13.11，1.15.0 未复核〕 |
| v3:references/recipes.md § Country 标签的嵌套动态悬停（run143454 实际失败） | → lookup/journal-ui.md |
| v3:references/recipes.md § 事件AI权重依据 | 第0段 → lookup/engine-facts.md §按钮、事件与 AI 权重 |
| v3:references/regional-history-and-survival.md § 人物、市场与地区路线 | → references/regional-history-and-survival.md §人物、市场、地区路线与国家势力 |
| v3:references/regional-history-and-survival.md § 事实分层决定入口 | → references/regional-history-and-survival.md §事实分层决定入口 |
| v3:references/regional-history-and-survival.md § 人物是社会过程的参与者 | → references/regional-history-and-survival.md §人物是社会过程的参与者 |
| v3:references/regional-history-and-survival.md § 市场与政治自主分开 | → references/regional-history-and-survival.md §市场与政治自主分开 |
| v3:references/regional-history-and-survival.md § 运动字段的实际方向 | → references/regional-history-and-survival.md §运动字段的实际方向 |
| v3:references/regional-history-and-survival.md § 文字也要过分支测试 | → references/regional-history-and-survival.md §文字也要过分支测试 |
| v3:references/skill-maintenance.md § 维护本技能 | → references/skill-maintenance.md §维护本技能 |
| v3:references/skill-maintenance.md § 什么可以写进技能 | → references/skill-maintenance.md §什么可以写进技能 |
| v3:references/skill-maintenance.md § 篇幅 | → references/skill-maintenance.md §篇幅 |
| v3:references/skill-maintenance.md § 同步 | → references/skill-maintenance.md §同步 |
| v3:references/subsistence-transition.md § 自给经济、资格与转型：本机1.13.11 | → references/subsistence-transition.md |
| v3:references/subsistence-transition.md § 文件链 | → references/subsistence-transition.md §文件链 |
| v3:references/subsistence-transition.md § 判断方法 | → references/subsistence-transition.md §判断方法 |
| v3:references/syntax-and-routing.md § Victoria 3 专属约束 | → lookup/engine-syntax.md |
| v3:references/syntax-and-routing.md § 引用安全：按钮、延迟回复与预览 | 第0段 → references/script-safety.md §1. 引用安全：按钮、延迟回复与预览；第1段 → references/script-safety.md §1. 引用安全：按钮、延迟回复与预览；第2段 → references/script-safety.md §1. 引用安全：按钮、延迟回复与预览；第3段 → references/script-safety.md §1. 引用安全：按钮、延迟回复与预览；第4段 → references/script-safety.md §1. 引用安全：按钮、延迟回复与预览；第5段 → references/script-safety.md §1. 引用安全：按钮、延迟回复与预览；第7段 → references/script-safety.md §1. 引用安全：按钮、延迟回复与预览；第8段 → references/script-safety.md §1. 引用安全：按钮、延迟回复与预览 |
| v3:references/syntax-and-routing.md § 必读文档与当前实现配对 | → lookup/engine-syntax.md |
| v3:references/syntax-and-routing.md § 覆盖与编码 | → references/script-safety.md §2. 覆盖原版与编码 |
| v3:references/syntax-and-routing.md § 战争回调与一次全球日志（1.13.11） | 第0段第2项 → references/journal-state.md §3. 全局日志、节奏与按钮组；第0段第1项 → references/script-safety.md §3. 事件、回调与时序；第2段 → references/script-safety.md §3. 事件、回调与时序；第0段第3项 → references/map-economy-design.md §改归属与新地区的同步清单；第0段第0项 → lookup/engine-facts.md §外交、战争与条约；第1段 → lookup/engine-facts.md §外交、战争与条约 |
| v3:references/syntax-and-routing.md § 1.13.11 本机接口与创建回调 | 第0段 → lookup/engine-facts.md §人物、IG 与文化；第1段 → lookup/engine-facts.md §人物、IG 与文化 |
| v3:references/syntax-and-routing.md § 人物、日志局部scope及重复字段 | → lookup/engine-facts.md §按钮、事件与 AI 权重 |
| v3:references/syntax-and-routing.md § 宗室延续与无所属角色 | → references/script-safety.md |
| v3:references/syntax-and-routing.md § 印度实施的接口与案件隔离（1.13.11） | 第0段第1-2项 → references/script-safety.md §案件隔离与州转属（印度实施，1.13.11）；第1段 → references/script-safety.md §案件隔离与州转属（印度实施，1.13.11）；第0段第0项 → lookup/engine-facts.md §日志与国家对象〔1.13.11，1.15.0 未复核〕；第0段第3项 → lookup/engine-facts.md §日志与国家对象〔1.13.11，1.15.0 未复核〕 |
| v3:references/syntax-and-routing.md § 20261103 原生日志补证 | 第1段 → references/script-safety.md §宗室延续与无所属角色；第0段第1项 → lookup/engine-facts.md §人物、IG 与文化；第0段第2项 → lookup/engine-facts.md §日志与国家对象〔1.13.11，1.15.0 未复核〕 |
| v3:references/syntax-and-routing.md § 定点停用原版故障链 | → references/script-safety.md |
| v3:references/syntax-and-routing.md § 战后结算与寄居人物（2026-11-04） | → references/script-safety.md |
| v3:references/syntax-and-routing.md § 文化键与数量（2026-11-05） | 第2段 → references/script-safety.md §外交博弈与延迟答复的求值；第0段 → references/script-safety.md；第1段 → references/script-safety.md |
| v3:references/vanilla-overrides.md § 主 MOD 修改的原版文件 | → lookup/vanilla-overrides.md |
| v3:references/vanilla-overrides.md § 内容有改动（185 个） | → lookup/vanilla-overrides.md §内容有改动（185 个） |
| v3:references/vanilla-overrides.md § 仅编码标记或换行有差异（2 个） | → lookup/vanilla-overrides.md §仅编码标记或换行有差异（2 个） |
| v3:references/vanilla-overrides.md § 与原版逐字节相同的同路径副本（3 个） | → lookup/vanilla-overrides.md §与原版逐字节相同的同路径副本（3 个） |
| v3:references/verification.md § 检查、日志、备份与交付 | → references/verification.md §检查、日志、备份与交付 |
| v3:references/verification.md § 1. 检查顺序 | → references/verification.md §1. 检查顺序 |
| v3:references/verification.md § 2. 读日志 | → references/verification.md §2. 读日志 |
| v3:references/verification.md § 3. 交付时怎么写 | → references/verification.md §3. 交付时怎么写 |
| v3:references/verification.md § 4. 备份与版本 | → references/verification.md §4. 备份与版本 |
| v3:references/worldbook.json § （整个文件） | → lookup/canon/worldbook.json |
旧 `SKILL.md` 中手工改写的部分：§1 开工前 → 新 §1；§2 硬边界 → 新 §2（增加“新开局是验收基准”“产物写 D 盘”两条，静态≠实机说明改为指向 verification.md §3）；§3 默认工作方式 → 新 §3；§4 按任务找资料 → 新 §4 路由表与 §5 主题表；§6 交付 → `references/verification.md` §3 与新 §6；§7 维护 → 新 §6 与 `references/skill-maintenance.md`。

## 3. 删除或改写的段落

检查脚本找不到原文的段落逐条列在这里（`u:` 后为该段规范化文本的 SHA-1 前 8 位）。

| ID | 旧位置 | 处理 | 理由 / 现在在哪里 |
|---|---|---|---|
| u:08a581b3 | content-tree.md 开头 | 改写 | 现行工具换成 V3-content-tree；“给定根……覆盖率报告”一句原样保留，旧工具位置改写为“前身”一句 |
| u:8f475947 | content-tree.md §什么时候用 第3项 | 改写 | 重建索引改为 v3tree 的 `run.py index`（新 content-tree.md 开头） |
| u:440bf5f9 | journal-text-contract.md 按钮 AI 示例段 | 删除 | 重复；同一事实在 `lookup/engine-facts.md` §按钮、事件与 AI 权重 |
| u:a5eacebf | recipes.md §需求可行性 第1段 | 改写 | 条约事实与 `lookup/native-treaty-aid.md` 表格重复；保留为 content-design.md §7 的一句指引 |
| u:3ebce673 | recipes.md §事件AI权重依据 第2段 | 删除 | 重复；`good`/`goods` 全文在 `lookup/native-treaty-aid.md` 末节 |
| u:0ce5a782 | recipes.md §事件AI权重依据 第3段 | 删除 | 重复；港口须补 harbor 与海路在 `references/map-transport.md` §海港断链 |
| u:f77528ce | skill-maintenance.md §篇幅 | 改写 | SKILL.md 上限由约 6 KB 放宽到约 8 KB，因为加入了路由表与主题表 |
| u:46bdb5fb | subsistence-transition.md 末段 | 改写 | 原文指向已不存在的 `system-design-and-plans`，改指 verification.md；其余原文不变 |
| u:f1d37523 | syntax-and-routing.md §引用安全 `good`/`goods` 段 | 改写 | 例子与 native-treaty-aid 重复；保留通则一句（script-safety.md §1） |
| u:fe9f90d0 | syntax-and-routing.md §20261103 第1项 | 删除 | 重复；关系比较写法在 `lookup/engine-facts.md` §外交（取自 recipes，1.15.0 已核） |
| u:48ff4b0a | SKILL.md 开头 | 改写 | 新入口说明，意思不变并加路由提示 |
| u:e3eac65e | SKILL.md §3 第4条 | 改写 | 同义，链接位置调整 |
| u:d59ddbb4 | SKILL.md §3 第5条 | 改写 | script_docs 的位置细节归 verification.md §1，这里只留做法 |
| u:407c4a5a、u:16d41236、u:c3c46ecd、u:26ddca27、u:b4a3259a、u:0fd918af、u:8b695762、u:6ac93660、u:eaa56809、u:2f9035ef、u:f4b5ae91、u:d8ffb7d7、u:8537268c、u:6f91a805 | SKILL.md §4 旧路由表各行 | 取代 | 由新 SKILL.md §4 路由表（按任务类型）与 §5 主题表取代，原有每个目标文件都仍在表中 |
| u:0de6ca1d | SKILL.md §4 末句（1.13.11 提示） | 改写 | 新 SKILL.md §5 末句；engine-facts、numeric-facts 逐条标版本状态 |
| u:7fd481aa | SKILL.md §5 退役文字素材 | 删除 | 重复；在 nesnd-player-writing SKILL.md 路由表与 `resources/unused_localisations/README.md` |
| u:91fa3075 | SKILL.md §6 交付 | 删除 | 重复；四件事在 verification.md §3，“然后更新 STATUS.md”在新 SKILL.md §6 |
| u:ac167ed1 | SKILL.md §7 维护 | 删除 | 重复；同步规则在 skill-maintenance.md §同步 |
| u:5eeca787 | nesnd-player-writing SKILL.md §3 末句 | 改写 | 并入新 SKILL.md 路由表“找旧素材”一行 |
| u:39168817 | lookup/engine-facts.md §按钮 第一段 | 合并（2026-11-12） | 与下一段讲同一件事，合成一段放回原位，保留各自独有的出处与验证方法 |
| u:4a0becd1 | lookup/engine-facts.md §按钮 第二段 | 合并（2026-11-12） | 同上；“事件 modifier 内动态 add 不证明外层接受动态值”“两份 AST 核等价”两句保留 |
| u:ce2381f3 | references/journal-display.md §1“公开条件逐层展开” | 改写（2026-11-12） | 末句“any_* 中的国家身份比较”展开为同文件新小节“`any_*` 里随遍历对象变化的比较”，原处改为一句指引 |
| u:ac89d69c | references/journal-display.md §4 激活一段 | 改写（2026-11-12） | 纠正“add_journal_entry 绕过 possible”的说法：1.15.1 实测 `possible = { always = no }` 时 add 被拒，补正确写法 |
| u:7935d76e | references/character-design.md §二“用于” | 改写（2026-11-14） | 删去工坊 MOD 列宁一例（作者决定技能只引原版和 NESND），补“煽动者后来当君主接第八节”；现在 character-office.md §二 |
| u:7b7b474f | references/character-design.md §五“用于” | 改写（2026-11-14） | 删去工坊 MOD 银行经理一例，改为周学熙一句；现在 character-office.md §五 |
| u:30567507 | references/character-design.md §六“用于” | 改写（2026-11-14） | 工坊 MOD 居里一例换成原版沙皇宠臣议程（08_tsarpoints.txt:2678）；现在 character-office.md §六 |
| u:25ec218f | references/character-design.md 检查清单末条 | 改写（2026-11-14） | 命令出处由研究目录改为 tools.md（person 命令已写入），补变量列表节点的核对提示 |
| u:1291c06a | references/regional-history-and-survival.md §人物 第一段 | 改写（2026-11-14） | “人物死亡后组织延续”一句与 character-design.md 重复，改为一句指向；“唯一身份跨国复用”同理删去，规则在 character-office.md §四 |

## 4. 顺带修正的问题

- `journal-text-contract.md` 的标题错层：“原生条件优先与状态节制（2026-11-02）”标题下紧跟“1.15 可见结局”小节，原属前者的六条反而落在后者之下。现在分别是 journal-display.md §1 与 §4。
- 重复规则合并：按钮与事件 `ai_chance` 的两种形状原在 4 处（recipes、numeric、journal-text-contract、syntax）；`relations(scope:…)` 原在 2 处；`good`/`goods` 原在 3 处。现在各只在一处写全。
- `subsistence-transition.md` 的失效引用（`system-design-and-plans`）已改。
- 1.13.11 条目在 1.15.0 的复核（2026-11-11，只读 GAME 与 script_docs 导出）：

| 条目 | 结果 |
|---|---|
| 按钮 `ai_chance` 用 script value | 成立；`07_meiji_buttons.txt:87/211/295` 未变，殖民管理按钮的值现为 100 |
| `"relations(scope:target_country)"` | 成立，`01_event_catalysts.txt:24、30` |
| `annex_as_civil_war = yes` | 成立；1.15 另有同名效果条目，`create_diplomatic_play` 说明仍写旧名 |
| 条约预检 `good`、创建 `goods` | 成立 |
| `ig_clout`/`ig_approval`、`building_barrack`、`has_role`/`has_role_of_type`、`ideology_jingoist_leader` | 成立 |
| 海军编制用 `ship_type:` | 成立 |
| `on_enemy_capitulated_notification` | 存在，行号由 4217 变为 2297 |
| `concept_unemployed`（非 `concept_unemployment`）、`building_textile_mill` | 成立 |
| `should_be_pinned_by_default_*` 两项并用 | 成立，行号变为 695–696 |
| `MIN_RAISE_TO_HIRE = 0.10`、自给建筑每级 5000 农民 | 成立 |
| 事件 `DEFAULT_MONTHS_VALID` | 仍按月计；1.15 默认值为 −1（不过期） |
| 无 `customs_union` 条约条款；`economic_dependence`、`can_leave_power_bloc` 仍在 | 成立 |
| 事件 option `ai_chance` 的 `modifier` 全用 `add` | 未能复核（需重新计数），engine-facts 中保留“未复核” |

其余标 1.13.11 的条目在 engine-facts / numeric-facts 中标为“1.15.0 未复核”。

## 5. 防丢失检查结果


```
{"kept": 661, "edited": 7, "documented": 32, "missing": 0}
```

2026-11-11 运行。kept 为原样保留，edited 为小改后保留，documented 为第 3 节所列。

2026-11-12 补充经验后再次运行（备份 `WORK/backups/pre-change-skill-lessons-20261112-20261112T223738Z/`）。脚本改为同时跳过旧目录里的 `MIGRATION.md`，它是去向记录本身。

```
{"kept": 730, "edited": 0, "documented": 4, "missing": 0}
```

2026-11-14 拆分人物设计参考（备份 `WORK/backups/pre-change-character-design-split-20261114T182616Z/`）。

```
{"kept": 1016, "edited": 3, "documented": 5, "missing": 0}
```

## 6. 2026-11-14 源目录与部署

- 改动前备份：`WORK/backups/pre-change-source-deploy-20261114T200053Z/`（MOD 文件夹与 Git 工作副本全量）、`WORK/backups/pre-change-source-deploy-skill-text-20261114T201255Z/`（两个技能、`AGENTS.md`、`CLAUDE.md`、`docs/agents/`）。
- 主 MOD 的全部内容与 `.git` 合并到源目录 `D:/Users/Eric Liu/Documents/Paradox Interactive/Victoria 3/nesnd-source`。MOD 文件夹改为部署产物，由 `WORK/tools/source_deploy/deploy.bat` 清空重建。
- 本流程取代以下旧做法，它们已从技能中删除：
  - 发布前把代理文件（`AGENTS.md`、`CLAUDE.md`、`docs/`、`.scratch/`、`development/`、`.vscode/` 等）移出 MOD 文件夹、发布后再移回。现在 MOD 文件夹里只有运行文件，从启动器直接上传即可。
  - 主 MOD 与 Git 工作副本（工作台 `projects/nesnd-repository`）是两个目录、合并时逐文件比较（原 `references/verification.md` §4 第三条）。现在 Git 就在源目录里，`WORK/tools/sync_main_mod_to_repo.py` 停用。
- 新增：`SKILL.md` 开头的开工前检查；硬规则中“源目录”“MOD 文件夹”的定义与三条规则；`references/tools.md` §4 部署；`lookup/paths.md` 增加 MOD 文件夹一行，代号 MOD 改指源目录。
- 措辞：技能中指工作位置的“主 MOD”改为“源目录”。带日期的历史记录（本文件第 1–5 节、`compatibility.md` 的 2026-10-31 审计）保留原词。

## 7. 2026-11-14 按任务拆出 tasks/

- 改动前备份：`WORK/backups/pre-change-skill-task-split-20261114T202605Z/`。
- 原 `SKILL.md` §4 路由表每行 → `tasks/fix.md`、`new-content.md`、`writing.md`、`migration.md`、`tools.md`、`analysis.md`（必读与可选原样搬入）。`SKILL.md` §4 改为“任务 → 任务文件”表。
- 原 §2 中只适用于一类任务的硬规则：“新开局为验收基准，不写救档” → `tasks/fix.md`；“版本迁移保留架空设计”“版本更新时复查覆盖的原版文件和键” → `tasks/migration.md`。§2 留一句指向这两处。
- 原 §5 按主题查 → `tasks/topics.md`（主题名补了链接），1.13.11 版本说明一并移入。原 §6 改为 §5。
- 防丢失检查中改写而未逐字保留的 9 条（原 §4 路由表 6 行及其引言，以及两条随表格改写的说明）：u:8f934b55、u:cda3cd54、u:03d10b1e、u:555bf621、u:dd216446、u:50a0a7b7、u:9e84de21、u:195afdc4、u:f59ac79a。内容按上面三条的去向搬入 `tasks/`。

## 8. 2026-11-14 任务改为独立技能

- 改动前备份：`WORK/backups/pre-change-skill-split-into-task-skills-20261114T203000Z/`。
- 参照 mattpocock/skills 的做法：每类任务一个技能，由 `description` 触发，不再靠模型读表选文件。
- `tasks/fix.md` → `nesnd-fix/SKILL.md`（另加两条：读 error.log 前先 `deploy.bat check` 核对版本；修完部署并写新版本号，均出自 `references/tools.md` §4 与源目录 `AGENTS.md`）；`tasks/new-content.md` → `nesnd-new-content`；`tasks/migration.md` → `nesnd-migration`；`tasks/tools.md` → `nesnd-tools`；`tasks/analysis.md` → `nesnd-analysis`。每个新技能有 `agents/openai.yaml`。
- `tasks/writing.md` 删除：其“必读 nesnd-player-writing”与三条可选（journal-ui、canon、script-safety）已在 `nesnd-player-writing` 的路由表里。
- `tasks/topics.md` → `lookup/topics.md`。`tasks/` 目录删除。
- `SKILL.md` §4 改为“任务 → 技能”表；`description` 改为共用底座；可写范围改为 `nesnd-*` 技能。源目录 `AGENTS.md` 入口加同样的任务表（Claude 会话不扫描 Codex 技能目录，靠它找到任务技能）。
- 防丢失检查（只扫 nesnd-victoria3 与 nesnd-player-writing）中未逐字找到的 37 条：tasks/ 各行已搬入对应 nesnd-* 技能，链接改为 `../nesnd-victoria3/…`；各文件的“何时读”改写为技能的 `description`；writing 的三行在 nesnd-player-writing 路由表中；SKILL.md 与 skill-maintenance.md 的对应句按上文改写。u:f74ebca7、u:71e0115a、u:6bac20d5、u:a452acd5、u:56d1b220、u:c3157d7b、u:56faeeae、u:6bc129b8、u:958b407f、u:3e70275d、u:2a800217、u:8e57d630、u:d9f513ae、u:a6a3cc45、u:d37a143d、u:9f4f24c0、u:4e7e4c27、u:3a08446b、u:3a4e3fe0、u:576180e2、u:c3c6a0cb、u:54261c4b、u:907dc78c、u:897cbcc2、u:fec2e296、u:4e9c502d、u:cf13043f、u:a7ab8d84、u:1657e4ee、u:efb01326、u:3aff9b0c、u:dedb0db2、u:c40fd17c、u:1a36ba83、u:93758b95、u:bdeeef2a、u:9effb77f。
- 2026-11-14 稍后：部署工具从 `WORK/tools/source_deploy/` 移到源目录（`deploy.bat`、`deploy/`），本节与 §6 中的旧路径以此为准。

## 9. 2026-11-14 按 Pocock 规则整理成技能仓库

- 改动前备份：`WORK/backups/pre-change-skills-repo-pocock-20261114T205536Z/`（七个 nesnd-* 技能）。
- 依据：mattpocock/skills 的 `.agents/invocation.md` 与 `.agents/adr/0001-explicit-setup-pointer-only-for-hard-dependencies.md`：技能之间不写 `../别的技能/文件.md` 链接，要用别的技能就写“使用某某技能”；共用资料留在拥有它的技能里；只有缺了会做错的依赖才写明确指向。
- 文件去向：`references/debugging-and-updates.md` 拆为 `nesnd-fix/references/debugging.md`（原 §1 与修复样例）和 `nesnd-migration/references/game-update.md`（原 §2）；`references/migration.md` → `nesnd-migration/references/migration.md`；`references/content-tree.md` → `nesnd-analysis/references/content-tree.md`；`references/skill-maintenance.md` → `nesnd-tools/references/skill-maintenance.md`（结构与同步两节按技能仓库改写）。
- 五个任务技能的 `SKILL.md` 改写：开头“先使用 nesnd-victoria3 技能”，本技能的文件用链接，nesnd-victoria3 的文件用普通文字点名。本 `SKILL.md` §4 与 §5 的技能链接改为技能名。`nesnd-fix` 症状表加“本地化数据上下文报错 → lookup/journal-ui.md §3”。
- 作者把其余技能（含 `beiming-biography`）移入 `nesnd-victoria3/skills/`。技能仓库即 `nesnd-victoria3/`：根目录是共用技能本身，另加 `AGENTS.md`、`CLAUDE.md`、`.gitignore`。`scripts/skill_loss_check.py` 改为比对所有 `nesnd-*` 技能。
- 防丢失检查中改写而未逐字保留的条目（链接改为文字点名、维护规则按新结构改写、“何时读”并入 description）：u:5b737530、u:601bde71、u:9d00c03e、u:711ac8f2、u:370b8588、u:dfaa33ec、u:2973746e、u:781fb8db、u:e4cdad5d、u:0d9c3a75、u:fa4f31f9、u:cc3b1a70、u:07bb3664、u:0605341e、u:40c78f6f、u:fd3ea4a3、u:cfce1b5d、u:1e54059d、u:1c7dd317、u:1ed07bc8、u:726265fc、u:444705fa、u:6ec41b12、u:61636d3d。
- 按作者的新位置改写的路径记录：`lookup/paths.md` 的技能文件夹一行（u:bb7cdee4）改为技能仓库与 `skills/` 的说明。

## 10. 2026-11-17 工具改为总目录加分组细则

- 改动前备份：`WORK/backups/pre-change-skill-tools-reorg-20261117T132008Z/`（整个技能仓库）。
- 作者要求：工具太多，改为一个总目录（每个场景一行短句：用什么、怎么用、细则在哪），各组的细则和脚本放在子文件夹里管理。
- 结构：`scripts/` 撤销。脚本按用途移入 `tools/<组>/`：`check`（script_xcheck、static_lints、toolkit_check、tiger_delta）、`lookup`（docs_lookup、audit、je_stats、vanilla_overrides）、`logs-saves`（log_report）、`map-pops`（pop_rewrite）、`upkeep`（backup、skill_loss_check）；共用模块 catalog、pdx 移入 `tools/lib/`，各工具启动时自己加入导入路径；`backup.py`、`skill_loss_check.py`、`vanilla_overrides.py` 里按文件深度计算的路径同步加一层。各组 `README.md` 是细则；`tools/simulate/README.md` 新写（按脚本逐月模拟的做法与实例），`tools/deploy/README.md` 是原 tools.md §4 原文。
- `references/tools.md` 改为总目录；原第 1、2 节各行的用途、时机、命令按组搬进各 `README.md`，命令路径从 `scripts/` 改为 `tools/<组>/`。原第 3 节“链条概率模拟”一行并入 `tools/simulate/README.md` 的实例表。`content-design.md` §7、`numeric-scale-contract.md`、`verification.md` 指向 `tools/simulate`。
- 防丢失检查中改写而未逐字保留的条目（路径改名、并入新细则或改写为指向）：u:d0dceeee、u:b45d4fdb、u:ed979055、u:a8696628、u:2cc066e8、u:a08c31d2、u:e50497ce、u:79f0928e、u:bfc1b166、u:55a8c661、u:3b9e11b9、u:89332334。

## 11. 2026-11-21 组织的解散与改组单独成页

- `references/international-org.md` §17 整节移到 `references/international-org-lifecycle.md`，原处只留一行指向；`lookup/topics.md` 的「组织的解散与改组」「国家集团」两行改指新页。状态键表 `international-org-state.md` 是工具读的数据表，仍是一个文件。
- 同批按作者决定改写：解散流程从核心层 nesnd_org_dissolve 改为调度层 nesnd_org_flow_dissolve，核心层只提供 nesnd_org_core_forget，「核心层例外」与工具放行一条删去；会场日志不再经 owner 调 conclude_journal_entry，改用第一个 outcome 读全局变量 nesnd_$ORG$_dissolved 结束；改组新集团的身份由 identity_military_treaty_organization 改为 identity_trade_league。

## 12. 2026-12-08 撤下大陆会议线

- 作者 2026-12-08：大陆会议线不再推进。撤下国际组织四页参考与会议检查工具；`static_lints.py` 用的 `_international_org_nested_loc.py` 留下，登记在 tools/check 细则的 static_lints 一行。


## 13. 2026-12-08 `nesnd-player-writing` 双轨对齐、精简归并与去负面污染

- 改动前备份：`WORK/backups/pre-change-player-writing-refactor-20261208T173345Z/`（22 个文件）。
- 改造目标：对齐工作台验证成熟的 `nesnd-gemini-writing` 双轨体系（中文作者真迹 `1A–1C`/`2A–2B`/`3A–3G` 分档 × 100% Paradox Victoria 3 原版母语英式英文），补强代码代理写 UI 短字段的去策划黑话红线，砍掉反向污染 AI 语感的负面烂句反例与旧 MOD AI 英文样本，升级 `scripts/cliche_check.py` 机械拦截规则。
- 文件级去向：
  - `references/period-voices.md` 并入 `references/voice.md` §4（各国与时代文书语域）与 `references/no-invention.md` §3（非汉字文化圈禁用旧制词），原文件撤除；`AGENTS.md` 与 `references/journal-display.md` 同步改指。
  - 新增 `lookup/english-vanilla-benchmarks.md`（100% Victoria 3 原版母语英文标杆，含 `tenpo_events.2.f` 东亚奏议与 `persia_events.2.f` 古诗全译标杆）与 `lookup/mode-4-ui-short-fields.md`（121 条 Victoria 3 原版 + `original-20261030` 中英短字段逐字真迹及 1.15 原版按钮冷却/一次性实核说明）；`lookup/author-samples.md` 剔除旧 MOD AI 英文样本与旧代理负面对照稿，升级为 `1A–1C`/`2A–2B`/`3A–3G` 真迹库。
- 防丢失检查中改写、合并或刻意撤除的条目（共 164 条）：
  - **`SKILL.md`（14 条，改写/纠错）**：删除“一刀切只能写现代专著、禁用排比与古体”的旧死锁（改为 `1–4` 分档，并将 `3A/3B/1C` 与 `mode-2` 边界标为【待作者确认】），明确 `3G`/`1B`/`3F`/`mode-4` 原版中文例外口径，删除“英文参考 `author-samples.md`”的错误指向（改为 100% 对标原版母语英文并禁 `...` 截断），路由表按“写代码只填短字段 / 撰写或清洗中文叙事 / 英文对译”分流；全部硬规则均保留：u:0b7c222b、u:55970342、u:bd2c04c5、u:6d5af145、u:3e0555e2、u:9b847eb4、u:ff862fc4、u:85ece465、u:5127142d、u:73357536、u:8985ee4e、u:d9a98bbc、u:47c030cd、u:12793819。
  - **`references/fields.md`（8 条，改写/去正反例）**：依作者 2026-11-28“写作规则不附正反例”原则，删除正反例句示范与自拟替换词，短字段语感改直指 `lookup/mode-4-ui-short-fields.md`，§2 只留三项写后结构核对清单（进度条顶层 `desc`、改名改 `$对应键名$`、选项/按钮名与脚本 `effect` 方向一致），并补全英式拼写核对表：u:cc4d4c7f、u:74250336、u:e646b03b、u:7af7f43a、u:6e8907ee、u:6e29e28c、u:c66c7771、u:ed3e2acc。
  - **`references/no-invention.md`（53 条，保留客观边界 + 刻意撤除负面烂句反例）**：保留全部客观边界规则（不替数值编理由、不预设未检查事实、张百里北征 1823–1824 设定、动态国名与非汉字圈禁旧制词、1836 政治暴力直写与权力口吻、禁公文/开发黑话、不剧透机制、代理旧稿只取事实、引文核原文与禁匿名职业署名、`.f` 微镜头禁越界 `.d`、数字与文本函数）；刻意撤除原 §8 与 §10 中容易反向污染 AI 语感的几十条 AI 烂句反例及冗余说教，改由 `scripts/cliche_check.py` 机械拦截：u:77424db0、u:4e4972cd、u:58710363、u:f8df6fb4、u:e1c13ab8、u:c2dc5865、u:096c029e、u:00eed577、u:8afa9bed、u:63f4db6e、u:d5b4599e、u:fa60203c、u:fb069476、u:c574af79、u:ff674a0b、u:efe86b65、u:f5cf113b、u:34924e47、u:7ffafc97、u:b4c26818、u:a85ff04e、u:dc808203、u:6c6d5b9f、u:d4d2a2de、u:8ce3c0a2、u:48bc028e、u:9e167e35、u:9d4b7d7c、u:235c20ac、u:92c0e150、u:11e43180、u:1f3a6343、u:acb3590a、u:a9362b52、u:a0cc8ce6、u:1e917a76、u:8bc91de2、u:0335d76c、u:8f39c093、u:b3a09f0f、u:d91ccee4、u:b109c031、u:f4c0bb11、u:e87f8703、u:6b4e9e3b、u:48817385、u:d3dac23f、u:93ddbd7c、u:9d79d3b3、u:0876215f、u:0479e037、u:d9c3c76e、u:fbbcd1d5。
  - **`references/period-voices.md`（29 条，归并精简）**：整页核心体裁格式（清代官府文书/平民口述/议会政权、美国请愿与报纸、英国下院辩论、意大利复兴宣言、俄国诏书、其他地区通则）并入 `references/voice.md` §4，非汉字圈禁词并入 `references/no-invention.md` §3：u:5e795dd7、u:8f7a473a、u:e1ceb011、u:124f0083、u:62c1b96a、u:b96d65de、u:533666c9、u:bfff4fc2、u:9469cd6d、u:4ff22df8、u:a538e4b5、u:e56445bc、u:53ccd7f9、u:9f050075、u:6b1c71d2、u:8cdf2f20、u:3b6c179e、u:7353b459、u:d49ce4aa、u:8cbcc2e7、u:e664c208、u:0f330a2c、u:eaf89490、u:a446739e、u:25ac207b、u:5d2b1033、u:89f9aca8、u:5a445034、u:9c517877。
  - **`references/voice.md`（36 条，改写/浓缩）**：废除一刀切现代专著死锁，改为 `1/2/3` 三档分流；原 23 条现代史学专著写法浓缩归并为 §3 四组要点，保留“八州”地理词条范例与严禁仿古漏字截词硬规则：u:d676c400、u:c7692aaf、u:96178b18、u:c9a43ad8、u:e909b315、u:a3069010、u:ad2b594a、u:bd91f47b、u:104c42b7、u:e45746be、u:d666ff44、u:ebfb954e、u:a783abb9、u:63e332aa、u:1b3d55c2、u:2bdd2692、u:b6457d4d、u:749cae2e、u:9e8ede5f、u:2015706a、u:7ab5fbd5、u:697e988d、u:e514d151、u:05e1afca、u:f6df9a60、u:679f674c、u:b1223c00、u:7ce818f1、u:ba36c244、u:257a2c58、u:b9336a9d、u:75549d31、u:a932a455、u:96ff32f8、u:b6b31bf8、u:0ca8e065。
  - **`lookup/author-samples.md`（24 条，重构 + 撤除旧 AI 英文与负面代理稿）**：撤除全部 5 条旧 MOD AI 英文样本（u:6e63c8b7、u:cb4eb3f1、u:b47eb22e、u:729d753f、u:7dfb67da，改由 `lookup/english-vanilla-benchmarks.md` 取代）及 3 条旧代理负面对照稿（u:0209f15d、u:e1bf400e、u:460fb71b）；其余作者中文真迹全部保留并重排进 `1A–1C`/`2A–2B`/`3A–3G` 与界面短字段真迹表（u:e42650dc、u:7c07636f、u:01fb6a6c、u:83551ca8、u:d3650bab、u:a559cc1c、u:5f70839d、u:b6e5ac6c、u:1074334a、u:9125de1c、u:3082ca07、u:4801a817、u:76ada59e、u:33d65508、u:9baed547、u:95b3353a）。

## 2026-12-17　日志奖励分期

- u:37a67880　作者将总体贸易优势基准由 +5% 改为 +10%。旧的 +5% 保留为原版公司实例。现行数值见 lookup/modifier-values.md，通则与贷款利率辨误见 references/numeric-scale-contract.md。
