---
slug: l2/bmad

title: BMAD-METHOD
tags:
  - 知识库/L2
  - AI工具/框架
  - AI工具/BMAD
stars: 37K+
约束类型: 角色+流程约束
---


# BMAD-METHOD

> 角色+流程约束型 · 最完整的敏捷AI驱动开发方法论 — 从 "vibe coding" 到生产级软件
>
> GitHub: [bmad-code-org/BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD) | Stars: **37K+** | License: MIT | 官网: [bmadcodes.com](https://bmadcodes.com)

---

## 核心定位

**BMAD**（Breakthrough Method for Agile AI-Driven Development）是一个开源的**规范驱动型敏捷框架**，将AI编码从"随意提示"转变为结构化的、多角色的代理敏捷流程。它不只是一个技能集合，而是一套完整的方法论，通过 21+ 个专业AI角色、50+ 确定性YAML工作流和严格的阶段交接，实现从需求分析到发布上线的全生命周期管理。

核心理念：**从提示工程（Prompt Engineering）转向上下文工程（Context Engineering）** — 优化信息环境而非仅仅优化提问方式。

---

## 21+ 专业AI角色体系

BMAD 的核心设计是**角色分离**：每个代理有专门的 `.md` 角色文件，定义其专业知识、语气、职责和禁忌行为（anti-patterns）。

| 角色名 | 代号 | 职责 |
|--------|------|------|
| **Analyst** | Mary | 需求收集、研究、项目简报 |
| **Product Manager** | Preston / John | PRD创建、Epic、用户故事、实现就绪度评估 |
| **Architect** | Winston | 系统设计、技术蓝图、实现审查 |
| **Product Owner** | Sally | 故事细化、文档对齐、维护真相来源 |
| **Scrum Master** | Simon / Bob | Sprint规划、故事创建、复盘、路线修正 |
| **Developer** | Devon / Amelia | 基于规范实现代码 |
| **QA Engineer** | Quinn | 测试策略、验证、质量门禁 |
| **UX Designer** | — | 用户流程、界面设计、可用性 |
| **Technical Writer** | Paige | 技术文档、标准、Mermaid图表 |
| **BMAD Master** | — | 总协调、跨域任务 |
| **BMAD Orchestrator** | — | 方法论专家、任务路由、引导用户到正确代理 |
| **Test Architect** | — | 测试架构和覆盖率设计 |
| **Quick Flow Solo Dev** | Barry | 快速修复的精简路径 |
| **Builder** | — | 自定义代理/工作流创建 |
| **Infrastructure Analyst** | — | 基础设施规划 |
| **Cloud Architect** | — | 云设计和成本分析 |
| **Cost Optimizer** | — | 成本分析和优化（FinOps） |

### 角色权限控制

- 每个角色有**明确的权限边界**，防止范围蔓延
- 例如：**Developer 代理不能修改 Architect 代理定义的模式**
- 多个代理可在同一会话中协作（**Party Mode**），解决架构冲突或共同规划功能

---

## 50+ 确定性YAML工作流

BMAD 的工作流不是对话式即兴发挥，而是**基于YAML配置的确定性流程**：

```
分析 (Analysis) → 规划 (Planning) → 方案设计 (Solutioning) → 实现 (Implementation)
```

每个阶段有严格的交接标准，必须满足质量门禁（通常要求 **90%+ 完成度**）才能进入下一阶段。

### 规模自适应智能

BMAD 自动根据项目复杂度调整严格程度：

| 级别 | 场景 | 流程 |
|------|------|------|
| **Level 0-1 (Quick Flow)** | Bug修复、孤立变更 | 轻量级技术规范，快速路径 |
| **Level 2+ (Enterprise Flow)** | 完整平台开发 | 完整PRD、架构审查、正式质量门禁 |

---

## 文档优先 / 规范驱动

BMAD 将规范视为**一等公民**和**真相来源**：

```
docs/
├── requirements.md     # Analyst 产出
├── architecture.md     # Architect 产出
├── cost-analysis.md    # Cost Optimizer 产出
└── stories.md          # Scrum Master 产出
```

通过强制AI遵循文档化的契约而非从聊天历史即兴发挥，有效防止幻觉和方向偏离。

### 基于文件的上下文保持

代理通过**文件制品**而非共享内存进行通信。每个代理只接收它需要的制品，优化上下文窗口并保持专注。

---

## 安装与使用

### 安装

```bash
# 基础安装
npx bmad-method install

# Claude Code 技能包
cd /tmp
git clone https://github.com/aj-geddes/claude-code-bmad-skills.git
cd claude-code-bmad-skills
chmod +x install-v6.sh
./install-v6.sh
```

### 常用命令

| 命令 | 角色 |
|------|------|
| `/pm` | Product Manager |
| `/sm` | Scrum Master |
| `/dev` | Developer |
| `/qa` | QA Engineer |
| `/bmad-bmm-create-prd` | 创建PRD |
| `/bmad-help` | 上下文引导 |

### IDE 支持

Claude Code、Cursor、Windsurf、VS Code扩展、GitHub Copilot、OpenAI Codex CLI — **IDE无关、模型厂商无关**。

---

## 代表工作流：角色接力

```
Mary(Analyst 需求分析)
    ↓ 产出 requirements.md
Preston(PM 产品规划)
    ↓ 产出 PRD / Epic / 用户故事
Winston(Architect 架构设计)
    ↓ 产出 architecture.md / 技术蓝图
Sally(PO 排优先级)
    ↓ 对齐文档、维护真相来源
Simon(SM 协调)
    ↓ Sprint规划、故事创建
Devon(Developer 开发)
    ↓ 基于规范实现代码
Quinn(QA 验证)
    ↓ 测试策略、质量门禁
```

---

## BMAD vs 传统方法

| 维度 | 传统提示方式 | BMAD 方法 |
|------|-------------|-----------|
| 方法 | 基于聊天的最后一条消息引导 | 文档优先，规范即契约 |
| 结构 | 单一通用代理 | 21+ 专业角色 |
| 可追溯性 | 仅聊天历史 | 每个阶段有版本化制品 |
| 质量门禁 | 无 | 自动验证（90%+ 要求） |
| 上下文 | 容易丢失 | 基于文件的持久化 |
| 可扩展性 | 仅单任务 | 从Bug修复到企业级系统 |

---

## L2 框架横向对比

| 维度 | BMAD-METHOD | gstack | superpowers | GSD | ECC |
|------|-------------|--------|-------------|-----|-----|
| Stars | 37K+ | 71K+ | 175K | 59.2K | 100K+ |
| 约束类型 | **角色+流程** | 角色约束 | 行为规范 | 迭代约束 | 跨平台优化 |
| 角色数量 | **21+** | 23+ | - | 33 | 28 |
| 敏捷流程 | **✓ 完整** | ○ 隐含 | - | ○ | - |
| TDD | ○ TEA | ○ | **✓ 核心** | ○ | ✓ |
| 规范驱动 | **✓ 核心** | ○ 规划产出 | - | ✓ | - |
| 质量门禁 | **✓ 90%+** | ✓ 审查 | ✓ 测试 | ○ | ✓ |
| 兼容工具 | CC为主 | 10种 | 6种 | 15+ | 6种+ |

---

## 适用场景

| 场景 | 为什么选它 |
|------|-----------|
| **企业级项目** | 完整的敏捷流程、质量门禁、可追溯性 |
| **团队协作** | 角色分离防止冲突，文档作为契约 |
| **从0到1的产品** | Level 2+ Enterprise Flow 确保不遗漏关键环节 |
| **规范驱动开发** | 文档优先，防止AI幻觉和方向偏离 |
| **多代理协作** | Party Mode 支持多代理同时解决复杂架构问题 |
| **告别 vibe coding** | 结构化替代随意提示，适合严肃项目 |

---

## 实战记录

（待填充 — 建议记录每次使用 BMAD 的角色链、遇到的问题和效率对比）

---

> **更新**: 2026-05-02
> **状态**: active
> **相关**: [L2_框架对比总览](L2_框架对比总览.md) | [实践索引](../40_场景实战/index.md) | [角色定义](../30_原子层-可复用技能/L2约束技能/角色定义.md)
