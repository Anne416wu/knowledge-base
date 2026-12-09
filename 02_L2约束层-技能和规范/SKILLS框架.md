---
slug: l2/skills

title: SKILLS 框架对比与选型
tags:
  - 知识库/L2
  - 选型分析
icon: material/brain

---

# SKILLS 框架对比与选型

> 本文由 AI 生成，仅供参考，建议人工核实关键信息。

我需要区别的几个比较重的技能框架：
spec-kit superpowers gstack ecc gsd
请帮我区别这几个重型框架并且说明各自的功能，上 github 获得标准信息。需要详细并且清晰，说明怎么帮助我开发

## 文档地址

- kimi code: https://www.kimi.com/code/docs/kimi-code-cli/customization/skills.html
- claude code: https://code.claude.com/docs/zh-CN/skills#使用-skills-扩展-claude
- opencode: https://dev.opencode.ai/docs/zh-cn/skills/

---

> **更新日期**: 2026-04-27

---

## 一句话定位

| 框架 | 作者 | 定位 | Stars |
|------|------|------|-------|
| gstack | Garry Tan (YC CEO) | 一个人的虚拟工程团队 | ~66K |
| Superpowers | Jesse Vincent (obra) | AI 的纪律教官 | ~99K |
| ECC | Affaan M | AI 代理的性能优化系统 | ~140K |
| GSD | TÂCHES | 上下文工程师 | ~49K |
| Spec-Kit | GitHub 官方 | 规格驱动开发标准 | 官方 |

---

## 快速选择器

**先看你解决什么问题，再选框架：**

| 你的痛点 | 首选框架 | 次选补充 |
|----------|----------|----------|
| AI 一上来就写代码，不做调研 | **Superpowers** | gstack `/office-hours` |
| 代码没有测试，上线就崩 | **Superpowers** | ECC `tdd-workflow` |
| 对话长了 AI 变傻，遗漏需求 | **GSD** | gstack `/checkpoint` |
| 需求变来变去，追溯困难 | **Spec-Kit** | gstack `/plan-ceo-review` |
| 从 0 到 1 做产品 | **gstack** | GSD 项目管理 |
| 多语言技术栈，统一规范 | **ECC** | Superpowers 纪律层 |
| 长周期项目，session 重启丢状态 | **GSD** | ECC `continuous-learning-v2` |
| 需要安全审计 | **ECC** AgentShield | gstack `/cso` |

---

## 横向能力矩阵

| 能力维度 | gstack | Superpowers | ECC | GSD | Spec-Kit |
|----------|:------:|:-----------:|:---:|:---:|:--------:|
| 需求探索 | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ |
| 架构规划 | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ |
| 设计系统 | ⭐⭐⭐⭐⭐ | ⭐⭐ | ⭐⭐⭐ | ⭐⭐ | ⭐⭐ |
| 代码质量 / TDD | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐ |
| 安全审计 | ⭐⭐⭐⭐⭐ | ⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐ | ⭐⭐ |
| 浏览器测试 / QA | ⭐⭐⭐⭐⭐ | ⭐⭐ | ⭐⭐⭐ | ⭐⭐ | ⭐⭐ |
| 多代理并行 | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐ |
| 上下文管理 | ⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐ |
| 跨平台支持 | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ |
| 技术栈覆盖 | ⭐⭐ | ⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐ | ⭐⭐ |
| 记忆 / 持续学习 | ⭐⭐⭐⭐ | ⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐ |
| 发布部署 | ⭐⭐⭐⭐⭐ | ⭐⭐ | ⭐⭐⭐ | ⭐⭐ | ⭐⭐ |

---

## 1. gstack — 虚拟工程团队

- **仓库**: https://github.com/garrytan/gstack
- **状态**: 已安装 `~/.agents/skills/gstack/`
- **作者**: Garry Tan (Y Combinator CEO)
- **特色**: 把 Claude Code 变成 23 个角色明确的专家

### 核心命令速查

**产品阶段**

| 命令 | 角色 | 功能 |
|------|------|------|
| `/office-hours` | YC 合伙人 | 6 个强制问题重新框定需求 |
| `/plan-ceo-review` | CEO | 挑战前提、扩大 scope、找 10 星产品 |
| `/plan-design-review` | 设计师 | 视觉 QA，各维度打分 0-10 |
| `/design-shotgun` | 设计探索 | 生成多版设计对比，收集反馈迭代 |
| `/design-html` | 前端工程师 | 生产级 HTML/CSS，30KB 零依赖 |

**工程阶段**

| 命令 | 角色 | 功能 |
|------|------|------|
| `/plan-eng-review` | 工程经理 | 锁定架构、数据流、边界、测试覆盖 |
| `/review` | Staff 工程师 | 多代理 PR 审查（架构+Bug+安全+测试） |
| `/codex` | 多模型评审 | 用 OpenAI Codex 做独立第二意见 |

**发布阶段**

| 命令 | 角色 | 功能 |
|------|------|------|
| `/ship` | 发布工程师 | 同步 main、跑测试、审覆盖率、开 PR |
| `/land-and-deploy` | SRE | 合并 PR、等 CI、验证生产健康 |
| `/canary` | SRE | 部署后监控 console 错误、性能回归 |
| `/qa` | QA 工程师 | Playwright 开真浏览器测 staging |

**安全与运维**

| 命令 | 角色 | 功能 |
|------|------|------|
| `/cso` | 安全官 | OWASP Top 10 + STRIDE 威胁建模 |
| `/investigate` | 调试专家 | 四阶段系统调试：调查→分析→假设→实施 |
| `/careful` | 安全网 | 警告 rm -rf / DROP TABLE / force-push 等 |
| `/freeze` | 安全网 | 锁定只编辑指定目录 |
| `/guard` | 安全网 | careful + freeze 同时开启 |

**团队协作**

| 命令 | 角色 | 功能 |
|------|------|------|
| `/retro` | 工程经理 | 周回顾：个人贡献、测试健康趋势 |
| `/autoplan` | 审查流水线 | 一键自动跑 CEO→设计→工程三级审查 |
| `/learn` | 记忆系统 | 跨 session 学习，越用越懂代码库 |
| `/checkpoint` | 状态管理 | 保存/恢复工作状态，跨 session 接力 |

### 什么时候用它

- 独立创始人，需要"一个人的团队"
- 从 0 到 1 做产品，需要全流程指导
- 需要设计探索、浏览器测试、自动发布

---

## 2. Superpowers — 纪律教官

- **仓库**: https://github.com/obra/superpowers
- **状态**: 已安装 `~/.agents/skills/superpowers/`
- **作者**: Jesse Vincent (Perl 前 Pumpking)
- **特色**: 强制执行纪律，AI 不能跳步骤

### 核心机制（自动拦截流程）

用户说"帮我做个功能"后，Superpowers 自动接管：

1. **brainstorming** — 必须先问 5-10 个苏格拉底式问题，明确需求、约束、边界
2. **writing-plans** — 拆成 2-5 分钟原子任务，精确到文件路径
3. **test-driven-development** — 红→绿→重构。AI 先写测试再写实现；如果先写实现，skill 要求删除重写
4. **subagent-driven-development** — 每个任务派独立子代理，防上下文漂移
5. **verification-before-completion** — 声称完成前必须跑验证命令

### 14 个核心 Skills

| Skill | 作用 |
|-------|------|
| `using-superpowers` | 建立 skill 优先规则，每次对话开始 |
| `brainstorming` | 苏格拉底式需求探索 |
| `writing-plans` | 拆分为原子任务 |
| `executing-plans` | 执行已写好的计划 |
| `test-driven-development` | 强制红绿重构 |
| `subagent-driven-development` | 子代理执行 |
| `dispatching-parallel-agents` | 并行执行无依赖任务 |
| `systematic-debugging` | 根因调查 |
| `using-git-worktrees` | 隔离工作区 |
| `finishing-a-development-branch` | 决定合并/PR/清理 |
| `requesting-code-review` | 代码审查 |
| `receiving-code-review` | 处理审查反馈 |
| `verification-before-completion` | 验证完成声明 |
| `writing-skills` | 写自定义 skill |

### 什么时候用它

- 受够了 AI "vibe coding"（随意写代码）
- 团队要求严格的测试覆盖
- 需要 AI 像资深工程师一样思考

---

## 3. ECC — 完整性能优化系统

- **仓库**: https://github.com/affaan-m/everything-claude-code
- **状态**: 已安装 `~/.agents/skills/ecc/` (185+ skills)
- **作者**: Affaan M (Anthropic Hackathon 获奖)
- **特色**: 技能 + 记忆 + 安全 + 持续学习

### 五大子系统

**1. SKILLS (185+)**

- 语言：TypeScript / Python / Go / Java / Kotlin / PHP / C++ / Rust / Perl / Dart / Swift / C#
- 前端：react-patterns / nextjs-turbopack / frontend-patterns / frontend-slides
- 后端：backend-patterns / api-design / django-patterns / springboot-patterns
- 数据库：postgres-patterns / clickhouse-io / database-migrations
- 测试：tdd-workflow / e2e-testing / python-testing / golang-testing
- AI/ML：pytorch-patterns / mcp-server-patterns
- 运维：docker-patterns / deployment-patterns
- 安全：security-review / security-scan / llm-trading-agent-security
- 效率：search-first / deep-research / cost-aware-llm-pipeline

**2. AGENTS (30+)**

- code-reviewer / typescript-reviewer
- java-build-resolver / kotlin-build-resolver
- pytorch-build-resolver

**3. HOOKS (8 种事件)**

- PreToolUse — 拦截危险操作（如阻止生产环境危险 SQL）
- PostToolUse — 执行后触发
- Stop — session 空闲自动保存

**4. RULES (29+)**

- common/ — 通用原则
- typescript/ — TS/JS 规范
- python/ — Python 规范
- golang/ / swift/ / php/ — 各语言专属

**5. 生态工具**

- AgentShield — 安全审计，1282 测试 / 102 规则
- Continuous Learning v2 — 自动从 session 提取模式，进化成 skills
- Eval Harness — 形式化评估框架

### 什么时候用它

- 多语言全栈项目，需要统一规范
- 需要安全审计、合规检查
- 想让 AI 越用越懂代码库（持续学习）
- 想节省 API 费用（cost-aware 模型路由）

---

## 4. GSD — 上下文工程师

- **仓库**: https://github.com/gsd-build/get-shit-done
- **状态**: 未安装
- **作者**: TÂCHES (独立开发者)
- **特色**: 根治 Context Rot（上下文腐烂）

### 核心问题

传统 AI 编程：对话 1-20 轮 AI 聪明，21-50 轮开始说 "I'll be more concise"，51+ 轮遗漏需求、逻辑混乱。因为上下文窗口被历史填满，AI "没空间思考"。

### GSD 的解决方案

永远不累积上下文。每个任务用全新 200K token 窗口，只注入该任务需要的信息，执行完立即原子提交。主上下文保持干净（仅 30-40% 占用）。

### 五阶段工作流

| 阶段 | 命令 | 做什么 |
|------|------|--------|
| 初始化 | `/gsd:new-project` | 深度提问 → 领域研究 → 生成路线图 |
| 讨论 | `/gsd:discuss-phase N` | 明确视觉风格、API 设计、消除歧义 |
| 规划 | `/gsd:plan-phase N` | 研究方案 → 生成 2-3 个计划 → 检查器验证 |
| 执行 | `/gsd:execute-phase N` | 分析依赖 → 独立任务并行 → 原子提交 |
| 验证 | `/gsd:verify-work N` | 验证"目标达成"而非"任务做完" |

### 状态持久化

- 所有状态存于 `.planning/` 的 Markdown / JSON
- 无数据库、无服务器、无外部依赖
- Claude Code 重启后状态不丢

### 快速模式

`/gsd:quick` — 跳过研究/检查/验证，适合小修小补

### 什么时候用它

- 长周期复杂项目（开发周期 > 1 周）
- 每次 session 结束都怕丢失上下文
- 需要并行处理大量独立任务
- 希望 git 历史清晰可追溯

---

## 5. Spec-Kit — 规格驱动开发

- **仓库**: https://github.com/github/spec-kit
- **状态**: 目录存在但为空 `~/.agents/skills/spec-kit/`
- **作者**: GitHub 官方
- **特色**: Intent > Implementation，规格是可执行资产

### 核心理念对比

| 传统开发 | Spec-Driven |
|----------|-------------|
| 规格是一次性脚手架 | 规格是可执行资产，持续维护 |
| Code is king | Intent is king |
| 关注"怎么做" | 关注"做什么 + 为什么" |
| 一次性 prompt | 多步精炼迭代 |
| 代码和需求脱节 | 每个代码变更追溯到原始需求 |

### 六步精炼工作流

| 步骤 | 名称 | 输出 |
|------|------|------|
| 1 | Constitution (项目宪法) | constitution.md |
| 2 | Specify (规格化) | requirements.md |
| 3 | Clarify (澄清) [可选] | clarifications.md |
| 4 | Plan (技术规划) | technical-design.md |
| 5 | Tasks (任务拆分) | execution-tasks.md |
| 6 | Implement (执行) | 代码 |

### CLI 工具

```bash
# 安装
uv tool install specify-cli --from git+https://github.com/github/spec-kit.git

# 初始化
specify init . --ai claude

# 验证规格完整性
specify check
```

### 什么时候用它

- 产品需求频繁变更，需要追溯
- 产品经理和工程师交接频繁
- 需要"需求即代码"的治理方式

---

## 组合推荐

### 组合 A：全能型（推荐）

| 层级 | 框架 | 作用 |
|------|------|------|
| 底层纪律 | Superpowers | 强制 TDD + 计划 + 审查 |
| 日常 workflow | gstack | /review /ship /qa /canary |
| 技术补充 | ECC | 语言-specific skills + 安全扫描 |
| 大项目 | GSD | 里程碑管理，防上下文腐烂 |

### 组合 B：质量优先

| 层级 | 框架 | 作用 |
|------|------|------|
| 核心 | Superpowers | TDD 强制执行 |
| 审查 | gstack | /review + /codex 第二意见 |
| 安全 | ECC + gstack | AgentShield + /cso |

### 组合 C：产品驱动

| 层级 | 框架 | 作用 |
|------|------|------|
| 需求 | Spec-Kit | 宪法→规格→任务 |
| 规划 | gstack | /plan-ceo-review + /plan-eng-review |
| 执行 | GSD | 阶段管理 + 上下文隔离 |
| 验证 | gstack + Superpowers | /qa + verification |

---

## 当前 Skills 库状态

| 框架 | 路径 | 状态 | 操作 |
|------|------|------|------|
| gstack | `~/.agents/skills/gstack/` | 已安装 | 无需操作 |
| Superpowers | `~/.agents/skills/superpowers/` | 已安装 | 无需操作 |
| ECC | `~/.agents/skills/ecc/` | 已安装 | 无需操作 |
| GSD | 不存在 | 未安装 | 需要安装 |
| Spec-Kit | `~/.agents/skills/spec-kit/` | 空目录 | 需要安装内容 |

### 安装缺失框架

```bash
# === 安装 GSD ===
npx get-shit-done-cc@latest
# 按提示选择: Claude Code + 全局/本地

# === 安装 Spec-Kit Skills ===
# 方式 1: 基础版
git clone --depth 1 https://github.com/dceoy/speckit-agent-skills.git /tmp/speckit
cp -R /tmp/speckit/skills/* ~/.agents/skills/spec-kit/

# 方式 2: 完整版 (推荐)
git clone --depth 1 https://github.com/partme-ai/speckit-skills.git /tmp/speckit-full
cp -R /tmp/speckit-full/skills/* ~/.agents/skills/spec-kit/

# === 安装 Spec-Kit CLI (可选) ===
uv tool install specify-cli --from git+https://github.com/github/spec-kit.git
```

---

## 参考链接

**框架仓库**

- gstack: https://github.com/garrytan/gstack
- Superpowers: https://github.com/obra/superpowers
- ECC: https://github.com/affaan-m/everything-claude-code
- GSD: https://github.com/gsd-build/get-shit-done
- Spec-Kit: https://github.com/github/spec-kit
- Spec-Kit Skills: https://github.com/dceoy/speckit-agent-skills
- Agent Skills Spec: https://github.com/choutos/agent-skills-spec

**平台文档**

- Kimi Code: https://www.kimi.com/code/docs/kimi-code-cli/customization/skills.html
- Claude Code: https://code.claude.com/docs/zh-CN/skills
- OpenCode: https://dev.opencode.ai/docs/zh-cn/skills/
