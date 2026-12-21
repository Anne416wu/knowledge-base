# AI 协作开发知识库 — Claude 工作上下文

> 本文件为 Claude 提供全局上下文。所有在此知识库中的工作，均围绕「人和AI协作开发」这一核心主题展开。

---

## 1. 知识库定位

这是一个**个人AI开发知识体系**，采用 **L1/L2/L3 三层递进模型**组织，所有内容基于 Obsidian 格式（YAML frontmatter + wiki links + tags）。

- **目的**：系统性地记录、对比和选型AI编程工具及配套框架
- **使用方式**：Obsidian 打开本目录作为 Vault，配合 Dataview 等插件做动态查询
- **更新频率**：持续迭代，框架笔记随官方版本更新

---

## 2. 三层模型（核心架构）

```
L1 交互层  →  用户直接操作的产品（按交互形态分组）
L2 约束层  →  注入 L1 的行为规则、插件、方法论
L3 原子层  →  不可再分的具体技能单元
```

### L1 交互层 — 产品形态

| 分组 | 代表产品 |
|------|----------|
| CLI+TUI | Claude Code, Codex CLI, Gemini CLI, OpenCode, Aider, Pi, Kilo, DeepSeek-TUI, Qwen Code, oh-my-opencode |
| GUI | Cursor, Cline, Trae, Windsurf |
| 框架与运行时 | Hermes Agent, MetaGPT, OpenHands, CrewAI, Goose, deer-flow |

### L2 约束层 — 行为框架

| 类型 | 框架 | 核心机制 |
|------|------|----------|
| 行为规范 | superpowers | TDD 强制循环 |
| 行为规范 | spec-kit | Spec 先行开发 |
| 角色约束 | gstack | 23 专家 + 8 Power Tools |
| 角色约束 | BMAD-METHOD | 21+ 角色接力 |
| 迭代约束 | GSD | 六阶段衰减对抗 |
| 迭代约束 | plandex | 计划循环分解 |
| 规范约束 | OpenSpec | Brownfield 双目录规范 |
| 编排插件 | oh-my-opencode | 11 Agent 并行 |
| 跨平台优化 | ECC | 185+ Skills 多工具兼容 |
| 迭代方法论 | ralph-wiggum | 外部迭代循环 |

### L3 原子层 — 技能单元

跨 L1/L2 提取的不可再分能力：自动补全、多文件编辑、子代理/并行、记忆/上下文、Git 集成、MCP/工具连接、沙箱隔离、迭代控制、安全约束、TDD 强制循环、角色定义、规范管理、多代理编排等。

---

## 3. 目录结构与命名约定

```
知识库/
├── 知识地图/              ← 总纲速查手册（不占层号）
├── 00_环境与基础设施/      ← L0：终端、Shell、字体/CJK
├── 10_交互层-Agent 产品与工具/  ← L1：CLI+TUI、GUI、框架与运行时
├── 20_约束层-工作流与规范/      ← L2：流程框架、技能框架、协作契约
├── 30_原子层-可复用技能/        ← L3：交互技能、约束技能
├── 40_场景实战/            ← 跨层级组合应用（工作法、评测、自动化、案例）
├── 50_资源与素材/          ← Obsidian、字体等素材
├── 00_Inbox/              ← 临时收件箱
├── 99_Templates/          ← 笔记模板
├── CLAUDE.md              ← 本文件
└── README.md              ← Vault 首页
```

### 文件命名规则

- 目录：`NN_层名/`（00/10/20/30/40/50，步长 10）或 `产品名/`
- 笔记：`框架名.md`（主笔记）、`框架名实战.md`（实战记录）
- 模板放在 `99_Templates/`，使用时复制到目标位置
- 所有笔记均使用 YAML frontmatter（title, tags, aliases, date, status）

---

## 4. 当前管理框架（已安装）

以下框架已在 Claude Code 中安装，可直接调用：

| 框架 | 调用方式 | 用途 |
|------|----------|------|
| superpowers | 自动触发 / Skill 调用 | TDD 强制、系统调试、代码审查 |
| gstack | `/office-hours` 等 | CEO 视角全流程（设计→审查→发布） |
| ECC | Skill 调用 | 跨平台性能优化（Cursor/Codex/Gemini 等） |

### 常用命令速查

- 遇到 Bug → `/investigate`
- 测试功能 → `/qa`
- 代码审查 → `/review`
- 发版/PR → `/ship`
- 安全检查 → `/cso`
- 头脑风暴 → `/brainstorm`（superpowers）

---

## 5. 笔记质量标准

每篇框架/产品深度笔记应包含：

1. **YAML frontmatter**：title, tags, aliases, date, status（stub/active/complete）
2. **一句话定位**：该框架解决什么问题
3. **核心机制**：与同类框架最本质的区别
4. **代表工作流**：至少一条完整的主流程
5. **安装/启用方式**：如何在自己的环境中使用
6. **适用场景**：什么情况下选它
7. **横向对比**：与同类框架的差异（引用 [[L2_框架对比总览]]）
8. **实战记录**（可选）：个人使用记录和心得

---

## 6. 相关文件索引

| 文件 | 作用 |
|------|------|
| [[00-知识体系架构]] | 三层模型的完整架构说明 |
| [[AI 编程工具速查手册：从界面到原子技能]] | 总纲速查手册 |
| [[L1_产品定位矩阵]] | L1 产品横向对比 |
| [[L2_框架对比总览]] | L2 框架横向对比 |
| [[L3_技能速查表]] | L3 原子技能一览 |
| [[40_场景实战/index|实践索引]] | 实践面索引：案例、评测、自动化 |

---

## 7. 网站发布流程

编辑 markdown → git commit → git push → GitHub Actions 自动部署到 [网站](https://anne416wu.github.io/knowledge-base/)。新增内容后检查 `mkdocs.yml` 的 `nav` 是否需要更新，新增目录需在 `docs/` 下创建符号链接。

**URL 规则**：每个页面 frontmatter 必须有 ASCII `slug`（小写、`a-z0-9/_-`），线上 URL 由 `hooks/url_slugs.py` 按 slug 生成；源文件名可以继续用中文。旧中文 URL 会自动生成 meta-refresh 重定向，不要手工维护映射。

---

> **最后更新**: 2026-06-14
> **当前维护者**: qinxuanwu
> **管理框架**: gstack + superpowers + ECC
