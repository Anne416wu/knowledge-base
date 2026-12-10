---
slug: skills/pocock-skills

title: Matt Pocock Skill 地图
tags:
  - 类型/Skill分享
  - 来源/常用
  - 场景/工程
---

# Matt Pocock Skill 地图

[Matt Pocock 的 skills 仓库](https://github.com/mattpocock/skills){ target="_blank" rel="noopener" }面向 AI 辅助工程开发：用结构化流程（对齐需求 → 写 PRD → 拆 issue → TDD）取代“想到哪写到哪”的 vibe coding。本页只做选型地图，不复制完整指南。

## 安装

```bash
npx skills@latest add mattpocock/skills
```

首次使用任何工程类技能前，先运行 `/setup-matt-pocock-skills`，它会确认 issue tracker、triage 标签和领域文档（`CONTEXT.md` / `docs/adr/`）的位置。

## 从想法到交付

| 起点 | 推荐路径 |
|------|---------|
| 只有一个模糊想法 | `grill-me`（轻量对话）或 `grill-with-docs`（同步 CONTEXT.md 和 ADR）→ `to-prd` → `to-issues` → `tdd` → `diagnose` |
| 已有明确计划或 spec | 直接 `to-issues` → `tdd` |
| 需求复杂、涉及测试策略和架构决策 | 不要跳过 `to-prd` |
| 开发中卡在硬 bug / 性能回归 | `diagnose`（六阶段严格调试） |
| 功能分支写完，要人工复盘 | `writing-issues` 生成 issue 模板文件 |
| 代码腐化、想找重构机会 | `improve-codebase-architecture` |
| 接手不熟悉的代码 | `zoom-out` 先画出模块与调用者全景 |

一句话记忆：**想清楚（grill）→ 写下来（to-prd）→ 拆开（to-issues）→ 做出来（tdd）→ 查到底（diagnose）**。

## 工程核心

| 技能 | 一句话 | 何时用 |
|------|--------|--------|
| `setup-matt-pocock-skills` | 项目初始化配置 | 首次使用任何工程技能前 |
| `grill-me` / `grill-with-docs` | 需求对齐拷问，后者同步文档 | 编码前验证计划完整性 |
| `to-prd` | 对话上下文 → 产品需求文档 | 需求已对齐，要正式记录 |
| `to-issues` | 计划/PRD → 垂直切片 issue | 已有计划，拆成可执行任务 |
| `triage` | issue 状态机分诊 | 管理 incoming issues，准备交给代理 |
| `tdd` | 测试驱动开发（红绿重构） | 用 TDD 开发功能或修 bug |
| `diagnose` | 六阶段严格调试 | 硬 bug、性能回归 |
| `prototype` | 可丢弃原型验证 | 验证逻辑或 UI 设计 |
| `improve-codebase-architecture` | 架构深化分析 | 代码腐化、找重构机会 |
| `zoom-out` | 向上抽象理解代码 | 不熟悉某段代码 |
| `writing-issues` | 功能完成后生成 issue 模板 | 开发后人工复盘、QA 记录（Matt Pocock 原版，**非本站自建**） |

## 效率

| 技能 | 一句话 | 何时用 |
|------|--------|--------|
| `grill-me` | 无文档版需求拷问 | 快速压力测试计划 |
| `caveman` | 压缩通信，省约 75% token | 需要精简对话时 |
| `handoff` | 会话交接文档 | 换窗口或换代理时保留上下文 |
| `teach` | 在 workspace 中教学 | 学习新概念并沉淀 lessons |
| `write-a-skill` | 创建新技能 | 写自己的 SKILL.md |

## 杂项

| 技能 | 一句话 | 何时用 |
|------|--------|--------|
| `git-guardrails-claude-code` | 拦截危险 git 操作 | 防止代理误执行 push / reset --hard |
| `migrate-to-shoehorn` | 测试类型断言迁移 | 用 `as` 的测试代码改 shoehorn |
| `scaffold-exercises` | 课程练习脚手架 | 创建教学 exercises 目录 |
| `setup-pre-commit` | Husky + lint-staged 配置 | 添加提交前检查 |

## 先装哪几个

不确定时按这个最小组合起步，其余按需补：

1. `setup-matt-pocock-skills` —— 一次配置，后续技能都依赖它。
2. `to-issues` —— 直接产出可执行的垂直切片，收益最快。
3. `tdd` —— 约束实现质量，避免“写完再说”。
4. `diagnose` —— 出问题时不用靠猜。
5. `writing-issues` —— 开发后留痕，复盘和交接都靠它。

## 延伸阅读

- 完整指南：[Matt Pocock Skills](../02_L2约束层-技能和规范/Matt%20Pocock%20Skills.md) —— 每个技能的详细流程与模板
- 上游仓库：[mattpocock/skills](https://github.com/mattpocock/skills){ target="_blank" rel="noopener" }
