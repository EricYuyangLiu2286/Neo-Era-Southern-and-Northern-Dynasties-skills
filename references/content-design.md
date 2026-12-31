# 内容设计：形状、尺寸与层级

> 何时读：设计新内容，或改造日志链、事件、按钮、进度条之前。不必读：只改玩家文字、只调数值（读 numeric-scale-contract.md）、只修一个引用报错（读 script-safety.md）。

一项内容不是“一个日志加几个按钮”，而是一棵树：

```
根日志（玩家面对的处境与总目标）
├─ 状态量：原生条件 / 计数 / 进度条（谁写入、周期、上下限）
├─ 玩家行动：按钮或决议（每个都有可见反馈，多数触发事件）
├─ 世界反应：脉冲随机事件、危机事件
├─ 分支：选择后开启的子日志（各有自己的小状态量和行动）
└─ 结局：成功 / 失败 / 超时 / 失效（各有一个事件或明确效果）
```

## 1. 先选形状

A–D 和 F 来自原版 1.15，E 是作者自己的法兰西链。

### A. 里程碑链

原版 `00_liberalism.txt`。每个日志一个具体目标（法律 + 建筑等级与雇佣率 + 合法性≥50），完成时触发一个事件，并设变量开启下一环。没有按钮，没有进度条，每个日志约 40–100 行。

### B. 计时压力

原版 `00_opium_wars.txt`：每月脉冲在满足条件时给计数变量 +1，用原生 `progressbar`（按月显示）。另有两个按钮（禁/解禁），成功、失败、超时三个结局，`timeout = 3650`。月度随机事件权重 `200 = 0` 对 20，约每月 9%。
原版 `01_coup.txt`：用 scripted 进度条，达到 120 胜、降到 0 败，`timeout = 730`。每周一个检查事件，每月从 10 个随机事件中抽取（约 40%）。参与者消失时由一个 hidden invalid 结局收尾（`NOT = { exists = scope:golpista_ig }`）。

### C. 主日志 + 子目标

原版 `00_meiji_restoration.txt`：主日志有 12 年时限和几个关键按钮，经济、军队、外交子日志各管一项，每年各有自己的随机事件。超时按已完成的进度给部分结果。
原版 `08_tsarpoints.txt`：主日志统一管理资源，子目标完成任意 3/4（`calc_true_if = { amount >= 3 … }`）；失败时若进度大于 0 仍给部分奖励。

### D. 原版的对立势力条

原版 `01_french_monarchism.txt`：一个日志挂三条势力进度条和三个按钮，每周、每月脉冲比较哪一方领先，触发巩固或政变事件。

### E. 作者的深系统（法兰西帝国链）

原作见 tag `original-20261030` 的 `ce_french_empire*.txt` 和 `ce_fra_unrest_events.txt`：

```
维持拿破仑王朝（根，1836→1860/1870）
├─ 王朝稳定度 0–1000，起点 750，约 20 项具名月度来源（摄政、人物人气、运动、IG、GDP 排名、
│   工业利润、法律、生活水平、官僚、机构、厌战、破产、对立王朝在场），由隐藏周事件重算
├─ 月度随机风味事件 8 个（每个 2–4 选项，改变稳定度 ±25…100；300 = 0 对 130，约每月 30%）
├─ 4 个互斥路线按钮，1838.12 前必须选（否则失败）
│   ├─ 保卫王朝 → 压制共和派子日志（共和呼声 0–100；满条触发 5 选项危机事件）
│   ├─ 向共和进发 → 玩家扮演共和派（5 个行动按钮，同时只能进行一项）
│   ├─ 奥尔良 / 波旁 → 政变准备子日志（0–200），成功或错失各有事件
└─ 结局：成功、失败、失效各一个事件
合计：5 个日志、4 条进度条、13 个按钮、25 个事件
```

作者原作的 CNE 地权革命是 B 的变体：完成条与失败条年度竞速；几个旁支日志（市场接入、对西秦战争、对明战争等）达成时推进完成条，未达成时每年推进失败条，每年约 10% 抽一个随机事件。

### F. 两套议程计数（原版天保改革）

原版 `07_tenpo_crisis.txt`（作者 2026-11-21 指定为参考）。两套议程各 4 项、共用 4 项，每项是一条看得见的法律、建筑或利益集团状态，由脚本值逐项计数（`script_values/ep2_japan_values.txt:2、35、76`）。合计 ≥8 项即完成（日志 :37-41），结局事件比较两套的项数：哪边多给哪边的修正，相等给“平衡”修正（`events/japan_events/ep2_tenpo_events.txt:288-300`）。三种修正方向不同、各有用处，期限都是 long（`static_modifiers/00_ep2_02_modifiers.txt:9-33`）。超时 4380 天（约 12 年）失败。

## 2. 尺寸

- 原版和作者的日志把条件、效果写在日志里。
- 多数日志没有按钮。按钮用于真正的选择或行动，不用于“开始/停止”开关。原版的做法是一个按钮加事件选项，或用 `ordered_scope_state` 自动选目标。

## 3. 每个节点的最低要求

- **开启**：`possible` 或由按钮/事件 `add_journal_entry`；需要提前显示时用 `is_shown_when_inactive`。
- **正文**（`_reason`）：按字段查 skills/nesnd-player-writing 下的 `GUIDE.md` 第 1 节和 `references/fields.md`。
- **行动**：一次只能进行一项行动时，用一个锁变量。
- **结局**：原版日志中位数 2 个结局，最多 4 个。超时用唯一的 `flags = { timeout }` 结局；对象消失用一个 hidden invalid 结局。
- **结局要有后果（作者 2026-11-24，不可变通）**：每个非隐藏结局都要有持久的收获或代价，并有导向（开下一段、解锁按钮，或用事件让玩家选方向）。「删除日志给的临时效果」「120 个月修正」不算结局，失败结局也要有实在的代价。原版多用 `trigger_event` 收尾，并用 `event_outcome_desc` 写明事件做什么（`common/journal_entries/00_abolish_monarchy.txt:46-105`）。效果读得出来：法律、宣称、本土、利益、利益集团、修正、人物、人口。**国家结局修正（完成奖励、失败惩罚、失效惩罚）有期限且写 `is_decaying = yes`。地区修正可按实际建设成果合理给永久增益，例如大型矿区（作者 2026-12-17 澄清）。** 设计军事和贸易奖励时查 [军贸修正速查](../lookup/modifier-values.md)，按发展阶段对照同类原版实例。**结局修正的效果按日志性质取（作者 2026-12-10）**：不要连篇累牍地给合法性、威望。威望 +10 约等于没有；要给威望只用 `country_prestige_mult` 这类百分比，留给名分最重的结局（奥斯曼只留「哈里发的帝国」「伊斯兰领袖」各 +5%）。外交争夺给影响力、改善关系、恶名衰减；战争胜负给军队攻防、经验、军方认可；收复领土给权威、税收能力、征兵；宗教名分给同宗教接受度、虔信者认可；国制给激进运动、官僚、权威。类型名对照游戏本体 `common/modifier_type_definitions`，数值照原版静态修正的常用档位。持续经营的日志可用一次性里程碑事件加失败结局。
- **清理**：结局效果里移除本链变量；多处要清理同一组变量时，提取一个 cleanup effect（原版 `je_opium_wars_cleanup`）。

## 4. 局部安全检查与已定结局

仅对当前对象防止无效读取可直接用局部检查。下表的失效条件、继承规则与 AI 路径只用于已确定的设计。新增保障先按源目录 AGENTS.md 第四条取得批准。

| 情形 | 原版做法 |
|---|---|
| 保存的对象可能不存在 | `scope:target ?= { … }` |
| 关键人物或 IG 消失 | hidden invalid 结局：`NOT = { exists = scope:x }` |
| 革命继承、转让 | `can_revolution_inherit = no`、`transferable = no` |
| 设计已指定 AI 单独结局或策略 | 一个按日期或 `is_ai = yes` 的结局，或 `set_strategy` |

## 5. 改造现有链

搜索所有引用该链的事件 ID、变量和本地化键。保留外部入口，或明确迁移；新旧状态机不能同时结算。旧档迁移只在作者要求时做。

### 事件链与分支的登记

先查 GAME `events` 中 `type = country_event` 和需要的 effect；本项目入口 `events/flavorUSM_ce.txt` 的 `flavorUSM.1`，由 `common/on_actions/ce_code_on_actions.txt` 的月脉冲调用。

真实项目形状：
```text
trigger_event = { id = flavorUSM.1 popup = yes }
set_global_variable = flavor_USM_crisis_ongoing_global
add_journal_entry = { type = ce_usm_conflicts_within }
```

国家变量记录各国进度，全局变量仅记录真正世界共享状态；`save_scope_as` 目标在延时期间可能死亡/被吞并，后续用可空 scope/exists 保护。月脉冲不能每月重复开同一事件。

## 6. 文件功效与替代入口

| 要改变的行为 | 查证入口 | 注意 |
|---|---|---|
| 宣战、主战目标 | `common/diplomatic_plays/`，本项目 `ce_diplomatic_plays.txt`、`nesnd_japan.txt` | 博弈选了哪个 war_goal；退让和正式开战分别验证 |
| 战争执行后再分国 | GAME `common/war_goal_types/war_goal_types.md`、`00_annex_country.txt` | `on_enforced` 追加效果；`kind = custom` 无预设效果；settings 只照抄原版同类，`country_creation` 不给指向现存国家的目标（lookup/engine-facts.md「战争目标被作废」） |
| 兼容已有战目标的回调 | GAME `common/on_actions/00_code_on_actions.txt` 的 `on_wargoal_enforced` | root=Country，`scope:target` 为被执行国 |
| 亡国后重建政权 | `docs/effects.log` 的 `create_country`；`country_definitions/`、`scripted_effects/` | 由存活的控制者调用；不重复刷已存活的 TAG |
| 法律与社会阶序 | GAME `law_groups → laws → ideologies → social_hierarchies → social_classes → modifier_type_definitions → GUI` | `on_law_activated` 的 root 是 law；固定阶序须每个职业恰好命中一个 class |

## 7. 规划

外交援助、供货和预算相关的需求，先读[原生条约、供给和援助](../lookup/native-treaty-aid.md)。

不要将“AI想支持某法”实现成直接 `activate_law`，也不要将“完整广东”实现成跟随原版国界的机械迁移。

要估一条日志链的完成概率或时间、一套倾向或一组数值在 AI 与玩家手里的结果，照 [tools/simulate](../tools/simulate/README.md) 的做法：按已部署脚本逐月建模、AI 与玩家分开、参数扫描、对照作者目标列分布。
