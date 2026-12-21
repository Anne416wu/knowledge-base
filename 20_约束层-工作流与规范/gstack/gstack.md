---
slug: l2/gstack

title: gstack
tags:
  - 知识库/L2
  - AI工具/框架
  - AI工具/gstack
stars: 71K+
约束类型: 角色约束
---


# gstack

> 角色约束型 · YC CEO 个人生产力系统开源 — 将 Claude Code 转变为虚拟软件工程团队
>
> GitHub: [garrytan/gstack](https://github.com/garrytan/gstack) | Stars: **71K+** | License: MIT | 作者: Garry Tan（Y Combinator CEO）
> 发布时间: 2026年3月中旬 | 爆发式增长: 首周 18K+，11天 39K+，4月突破 71K

---

## 核心定位

gstack 是一个**角色约束型技能框架**，通过 **23+ 个领域专家 slash 命令** 和 **8 个安全/效率工具**，将单一的 AI 助手转变为结构化的「虚拟软件工程团队」。每个命令激活特定的认知模式和专业视角，覆盖从产品设计到发布部署的完整生命周期。

核心理念：**"Planning is not review. Review is not shipping... I want explicit gears."** — 规划不是审查，审查不是发布，每个阶段必须有明确的齿轮咬合。

### 作者背景

- **Garry Tan**：Y Combinator 总裁兼 CEO
- 前 Palantir 第10号员工，Posterous 联合创始人（被 Twitter 收购）
- Initialized Capital 联合创始人
- 声称使用 gstack + Claude Code 在 **60 天内产出 60 万+ 行生产代码**（含 35% 测试），每天 1-2 万行，每周约 100 个 PR

---

## 23+ 专家技能（6大职能域）

| 职能域 | 角色 | 命令 | 核心功能 |
|--------|------|------|----------|
| **产品/CEO** | YC Office Hours | `/office-hours` | 六个强制性问题，在编码前重构产品思路，挑战前提假设 |
| **产品/CEO** | CEO/Founder | `/plan-ceo-review` | 重新思考问题本质，寻找10星产品；四种模式：扩展、选择性扩展、保持范围、缩减 |
| **工程管理** | Eng Manager | `/plan-eng-review` | 锁定架构、数据流、ASCII 图、边界情况、测试策略 |
| **工程管理** | Review Pipeline | `/autoplan` | 一键顺序运行 CEO → 设计 → 工程三重审查 |
| **设计** | Senior Designer | `/plan-design-review` | 0-10 分评分设计维度，AI slop 检测，交互式选择 |
| **设计** | Design Partner | `/design-consultation` | 从零构建设计系统，研究竞品，生成 mockup |
| **设计** | Design Explorer | `/design-shotgun` | 生成 4-6 个 AI mockup 变体，对比板，品味记忆学习 |
| **设计** | Design Engineer | `/design-html` | Mockup → 生产级 HTML（Pretext 计算布局，30KB，零依赖） |
| **开发** | Staff Engineer | `/review` | 发现生产级 bug，自动修复明显问题，标记完整性缺口 |
| **开发** | Debugger | `/investigate` | 系统性根因调试；"no fixes without investigation" |
| **开发** | Designer Who Codes | `/design-review` | 审计+修复；原子提交，前后对比截图 |
| **质量** | QA Lead | `/qa` | 测试应用、发现 bug、原子提交修复、重新验证、生成回归测试 |
| **质量** | QA Reporter | `/qa-only` | 同 `/qa` 但仅报告，不修改代码 |
| **质量** | QA Engineer | `/browse` | 真实 Chromium 浏览器，~100ms 每命令 |
| **质量** | DevEx Lead | `/plan-devex-review` | 交互式 DX 审查，基准 TTHW，追踪摩擦点；三种模式 |
| **质量** | DX Tester | `/devex-review` | 实时 DX 审计，测试 onboarding，计时 TTHW |
| **安全** | Chief Security Officer | `/cso` | OWASP Top 10 + STRIDE 威胁建模；17 个误报排除项 |
| **发布** | Release Engineer | `/ship` | 同步 main、运行测试、审计覆盖率、推送、开 PR |
| **发布** | Release Engineer | `/land-and-deploy` | 合并 PR、等待 CI/部署、验证生产健康 |
| **发布** | SRE | `/canary` | 部署后监控：console 错误、性能回归、页面故障 |
| **发布** | Technical Writer | `/document-release` | 更新所有文档以匹配已发布代码；捕获陈旧 README |
| **效能** | Performance Engineer | `/benchmark` | 基准页面加载、Core Web Vitals、资源大小；前后对比 |
| **效能** | Eng Manager | `/retro` | 每周复盘，按人分解，发货 streak，测试趋势 |
| **协作** | Multi-Agent Coordinator | `/pair-agent` | 与任意 AI 代理共享浏览器；作用域 token，标签隔离 |
| **记忆** | Memory | `/learn` | 跨会话管理学习到的模式；复利积累 |

---

## 8 个 Power / Safety 工具

| 命令 | 工具名 | 功能 |
|------|--------|------|
| `/codex` | Second Opinion | 独立调用 OpenAI Codex CLI 审查；三种模式：审查、对抗、咨询 |
| `/careful` | Safety Guardrails | 破坏性命令前警告（rm -rf、DROP TABLE、force-push） |
| `/freeze` | Edit Lock | 限制编辑仅在一个目录内 |
| `/guard` | Full Safety | `/careful` + `/freeze` 组合 |
| `/unfreeze` | Unlock | 解除 freeze 边界 |
| `/open-gstack-browser` | GStack Browser | 带侧边栏的 headed Chromium，反机器人隐身，自动模型路由 |
| `/setup-deploy` | Deploy Configurator | `/land-and-deploy` 的一次性配置 |
| `/setup-gbrain` | GBrain Onboarding | 5 分钟内从零到运行；三种路径（PGLite 本地、Supabase 现有、自动配置） |
| `/gstack-upgrade` | Self-Updater | 升级到最新版；检测全局 vs vendored 安装 |

---

## 代表工作流：Sprint 流水线

```
/office-hours  ──→  /plan-ceo-review  ──→  /plan-eng-review  ──→  [实现代码]
   (产品审问)          (CEO视角审查)           (工程架构锁定)
                                                            ↓
/review  ──→  /qa  ──→  /cso  ──→  /ship  ──→  /land-and-deploy  ──→  /canary
(代码审查)    (QA测试)   (安全审计)   (发PR)      (合并部署)           (部署后监控)
```

**一键审查链**：`/autoplan` = CEO → 设计 → 工程审查自动顺序运行

### 持续检查点模式

- **Auto-commit WIP**：工作过程中自动提交 WIP
- **`/context-save`**：保存当前会话的 git 状态、已做决策、剩余工作，供后续恢复
- **`/context-restore`**：重建会话状态，从上次保存点继续
- **`/ship`**：自动 squash WIP 提交

> **注意**：`context-save` / `context-restore` 原名为 `/checkpoint` / `/checkpoint resume`，因 Claude Code 将 `/checkpoint` 用作原生回滚别名而更名，避免命令冲突。

---

## The Conductor — 多代理并行编排

gstack 的核心差异化能力：**协调多个 Claude Code 会话在隔离工作区并行运行**。

- 每个会话拥有**独立 git worktree、上下文窗口和任务范围**
- Garry Tan 报告实际运行 **10-15 个并行 sprint**
- 典型并行场景：
  - Session 1: 运行 `/office-hours` 做产品探索
  - Session 2: 运行 `/review` 审查已有代码
  - Session 3: 实现新功能
  - Session 4: 在 staging 环境运行 `/qa`

> *"Without process, ten agents is ten sources of chaos."* — 没有流程，十个代理就是十个混乱源。

---

## 安装与启用

### 环境要求

- Claude Code
- Git
- Bun v1.0+（Windows 用 Node.js）

### 个人安装（30秒）

```bash
git clone --single-branch --depth 1 https://github.com/garrytan/gstack.git ~/.claude/skills/gstack \
  && cd ~/.claude/skills/gstack && ./setup
```

### 团队模式（自动更新）

```bash
(cd ~/.claude/skills/gstack && ./setup --team) \
  && ~/.claude/skills/gstack/bin/gstack-team-init required \
  && git add .claude/ CLAUDE.md \
  && git commit -m "require gstack for AI-assisted work"
```

- `required` 或 `optional` 两种模式
- **无 vendored 文件**，无版本漂移
- 每小时自动检查更新一次

### 跨平台支持（10种工具）

```bash
./setup --host <name>
```

| 工具 | Flag | 安装路径 |
|------|------|----------|
| Claude Code | （默认） | `~/.claude/skills/gstack-*/` |
| OpenAI Codex CLI | `--host codex` | `~/.codex/skills/gstack-*/` |
| Cursor | `--host cursor` | `~/.cursor/skills/gstack-*/` |
| OpenCode | `--host opencode` | `~/.config/opencode/skills/gstack-*/` |
| Factory Droid | `--host factory` | `~/.factory/skills/gstack-*/` |
| Slate | `--host slate` | `~/.slate/skills/gstack-*/` |
| Kiro | `--host kiro` | `~/.kiro/skills/gstack-*/` |
| Hermes | `--host hermes` | `~/.hermes/skills/gstack-*/` |
| GBrain | `--host gbrain` | `~/.gbrain/skills/gstack-*/` |

---

## 安全与防御机制

| 机制 | 说明 |
|------|------|
| **Prompt Injection 防御** | 22MB ML 分类器 + Claude Haiku 检查 + 随机 canary token + 2/3 多数决 |
| **Browser 交接** | `$B handoff` 人类介入处理 CAPTCHA/MFA；`$B resume` 继续 |
| **Raw CDP 逃生舱** | `$B cdp <Domain.method>`，默认拒绝的 allowlist |
| **Anti-bot Stealth** | GStack Browser 内置反机器人检测绕过 |
| **Domain Skills 隔离** | 按站点笔记自动激活；隔离区 → 使用 3 次后激活 |

---

## 适用场景

| 场景 | 为什么选它 | 推荐命令链 |
|------|-----------|-----------|
| **个人开发者提效** | 一人拥有完整虚拟工程团队 | `/office-hours` → `/autoplan` → `/review` → `/ship` |
| **SaaS/Web 应用快速迭代** | Garry Tan 的 60 万行代码场景 | 全流水线 |
| **多项目并行** | The Conductor 支持 10-15 个并行 sprint | 多会话 + `/canary` |
| **团队标准化** | 团队模式确保所有人用同一套专家 | `./setup --team` |
| **安全敏感项目** | 内置 OWASP + STRIDE + prompt injection 防御 | `/cso` + `/guard` |
| **设计驱动开发** | 从 mockup 到生产 HTML 的完整设计链路 | `/design-shotgun` → `/design-html` |

---

## L2 框架横向对比

| 维度 | gstack | superpowers | GSD | BMAD-METHOD | spec-kit | ECC |
|------|--------|-------------|-----|-------------|----------|-----|
| Stars | 71K+ | 175K | 53.9K | 43K+ | 90.6K | - |
| 约束类型 | **角色约束** | 行为规范 | 迭代约束 | 角色+流程 | 规范约束 | 跨平台优化 |
| 专家角色 | **✓ 23+** | - | - | ✓ 21+ | - | - |
| TDD 强制 | ○ 隐含 | **✓ 核心** | ○ tdd_mode | ○ TEA | ○ 支持 | - |
| 安全工具 | **✓ 8个** | ✓ 不通过就删 | - | - | - | - |
| QA 测试 | **✓ 真浏览器** | - | - | ✓ Quinn | - | - |
| 多代理并行 | **✓ The Conductor** | ✓ 子代理 | ○ 有限 | ○ 有限 | - | ✓ 支持 |
| 兼容工具 | **10种** | 6种 | CC 为主 | CC 为主 | CC+VS Code | 6种+ |
| 代码审查 | **✓ Staff Engineer** | ✓ 独立子代理 | ○ 阶段内 | ○ 角色负责 | - | - |
| 团队模式 | **✓ 自动更新** | - | - | - | - | - |

> 完整对比见 [L2_框架对比总览](../L2_框架对比总览.md)

---

## 与其他框架的联动

| 组合 | 效果 |
|------|------|
| gstack + superpowers | gstack 提供角色分工和审查流水线，superpowers 提供 TDD/调试刚性纪律 |
| gstack + spec-kit | gstack 的 `/plan-ceo-review` 配合 spec-kit 的 Spec 先行，实现「需求→规范→实现」闭环 |
| gstack + ECC | ECC 提供跨平台性能优化，gstack 提供工程团队角色覆盖 |

---

## 争议与注意

- **生产力声称**：60 万行/60 天的数据引发社区讨论，实际效果因项目类型而异
- **模型锁定**：原生为 Claude Code 设计，其他平台为适配模式
- **学习曲线**：23+ 命令需要一定时间熟悉何时调用哪个专家

---

## 实战记录

（待填充 — 建议记录每次使用 gstack 的具体命令链、遇到的问题和效率对比）

---

> **更新**: 2026-05-02
> **状态**: active（已安装）
> **相关**: [L2_框架对比总览](../L2_框架对比总览.md) | [gstack实战](gstack实战.md) | [实践索引](../../40_场景实战/index.md) | [角色定义](../../30_原子层-可复用技能/L2约束技能/角色定义.md)
