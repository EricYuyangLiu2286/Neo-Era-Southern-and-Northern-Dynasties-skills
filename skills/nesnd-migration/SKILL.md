---
name: nesnd-migration
description: 点名执行 Victoria 3 游戏更新后的 NESND 版本迁移。
---

# NESND：迁移

## 本类任务的硬规则（作者明确要求，不可变通）

- 版本迁移保留架空领土、人口、文化与制度意图，不照搬原版新国界，不删掉不再受支持的设计（改写为新接口）。
- 版本更新时提醒作者并复查 **MOD 覆盖的原版文件和键**：先按 资料库 `lookup/vanilla-overrides.md` 的同路径清单核对文件，再按 [migration.md](references/migration.md) 核对异文件同名键。

## 迁移步骤

1. [game-update.md](references/game-update.md)：更新后的第一步。
2. [migration.md](references/migration.md)：三方比较与迁移步骤。
3. 资料库的 `references/verification.md`。

## 可选

下列文件都在 资料库里。

| 需要 | 读 |
|---|---|
| 覆盖原版的文件清单 | `lookup/vanilla-overrides.md` |
| 接口事实（逐条核版本） | `lookup/engine-facts.md`；版本标注的含义见该文件开头 |
