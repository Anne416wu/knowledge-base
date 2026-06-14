# AI 编程工具速查手册：从界面到原子技能

> 本手册按"用户感知深度"分为三层：L1 交互层（直接使用的产品）、L2 约束层（注入产品的行为规则）、L3 原子层（规则的最小可执行单元）。

---

## L1 交互层：用户直接操作的产品

现代 AI 编程工具已无纯粹"界面"，Agent 能力是标配。按交互形态分为 TUI（终端）、GUI（IDE/桌面）、框架型（自带 Web/CLI）。

---

### TUI 组（终端原生）

| 排序 | 产品 | Stars | 定价 | 功能与差异化 |
|:---|:---|:---|:---|:---|
| 1 | **Claude Code** | 闭源 | **Claude Pro $20/月**，Max/Team $75/月 | 自主编码（分析→规划→修改→测试→提交），百万Token上下文，路径级沙箱，CI集成；Claude模型深度优化，自主重构能力业界最强，但后台context处理不透明 |
| 2 | **Aider** | **41K+** | **免费开源**（API费另计） | 结对编程（diff即时确认），多文件协调编辑，自动Git提交+签名，20+模型接入；Git集成深度业界第一，完整审计追踪，SWE-bench成绩优异，稳定可预测 |
| 3 | **OpenCode** | **11K+** | **免费开源**（API费另计） | 75+模型切换，多会话并行，子代理持久化，Auto-compact压缩，LSP集成；模型生态最开放，分享链接协作；可通过 oh-my-opencode 插件升级为多代理团队 |
| 4 | **oh-my-opencode**（OpenCode插件） | **32K+** | **免费开源**（API费另计） | 11 Agent并行（Sisyphus/Prometheus/Oracle等），Background Agents，LSP/AST代码操作，自动上下文注入；唯一单代理升级多代理团队的插件，与Claude Code/Cursor兼容，安装命令 `bunx oh-my-opencode install` |
| 5 | **Pi** | **14.4K** | **免费开源**（API费另计） | 4工具核心（read/write/edit/bash），15+模型热切换，Tree Sessions分支，TypeScript扩展；极简标杆（TUI仅600行），完全透明可控，可自修改架构，不需要MCP/子代理 |

### GUI 组（图形界面 / IDE）

| 排序 | 产品 | Stars | 定价 | 功能与差异化 |
|:---|:---|:---|:---|:---|
| 1 | **Cursor** | 闭源 | **Pro $20/月**，Team $40/月 | AI原生IDE领导者，Composer多文件协调编辑，Supermaven业界最快自动补全，跨文件依赖理解最强 |
| 2 | **Cline** | **58K+** | **免费开源** + 企业版（SSO/审计） | 最受欢迎VS Code AI扩展（300万+安装），human-in-the-loop审批，MCP市场，子代理并行 |
| 3 | **Trae** | **11K+** | **免费版** / Pro $10/月 | 字节跳动免费AI IDE，Builder模式，Claude 4+GPT-4o双模型；隐私政策需注意 |
| 4 | **Windsurf** | 闭源 | **免费版** / Pro $15/月 | Codeium出品的Cascade代理IDE，Flows模式无缝切换Copilot↔Agent，上下文连续性最强 |

### 框架型产品（自带 Web/CLI 界面）

| 排序 | 产品 | Stars | 定价 | 功能与差异化 |
|:---|:---|:---|:---|:---|
| 1 | **Hermes Agent** | **114K** | **免费开源** | 自学习AI代理框架，三层记忆架构，6平台消息集成（Telegram/Discord/Slack/WhatsApp/Signal/CLI），自学习生成可复用技能 |
| 2 | **MetaGPT** | **67.4K** | **免费开源** | "首个AI软件公司"多代理模拟，PM→架构师→工程师→QA完整SOP流程 |
| 3 | **OpenHands** | **64K+** | **免费开源** | SWE-bench最强代理框架，Docker沙箱隔离，事件流驱动可审计 |
| 4 | **CrewAI** | **49.7K** | **免费开源** | 角色扮演型代理编排，独立于LangChain，306贡献者，179版本 |
| 5 | **Goose** | **33K+** | **免费开源**（API费另计） | Block企业级架构师代理，规划优先，Recipes工作流，MCP 3000+连接，万人规模实战 |
| 6 | **deer-flow** | **25K+** | **免费开源** | 字节跳动SuperAgent Harness，Research Team子代理机制，LangGraph架构，24h登顶Trending |

---

### TUI 产品快速上手指南

以下按产品列出**必须掌握的命令**和**使用必会**，帮助读者快速上手。

---

#### Claude Code

**必须掌握的命令：**

| 命令 | 作用 |
|:---|:---|
| `claude` | 在当前目录启动Claude Code，自动扫描代码库结构 |
| `claude "<任务描述>"` | 启动并直接分配任务，如 `claude "修复登录页面的bug"` |
| `--sandbox-policy <path>` | 限定代理可访问的文件路径，防止误操作敏感文件 |
| `--allowed-tools <list>` | 限制允许使用的工具集（如只允许read/write，禁止bash） |
| `/clear` | 清空当前会话上下文，重新开始（不中断会话） |
| `/compact` | 压缩历史上下文，保留关键信息释放Token额度 |
| `/cost` | 查看当前会话已消耗的Token和预估费用 |
| `/git <command>` | 在Claude Code内执行Git操作（如 `/git status` `/git diff`） |
| `/test` | 运行项目测试套件，Claude自动解析失败并修复 |
| `/doc` | 为当前代码生成文档或README |
| `/review` | 让Claude审查当前代码改动，指出潜在问题 |
| `/debug` | 进入调试模式，Claude逐步排查错误 |
| `/exit` 或 `Ctrl+D` | 退出会话；Claude会提示是否需要提交未保存的改动 |

**自然语言指令（最常用）：**
Claude Code的核心交互是**自然语言描述任务**，不需要记复杂命令：
- "给users表添加email_verified字段，并更新相关API和测试"
- "把utils.py里的重复代码提取成公共函数"
- "找出导致测试失败的原因并修复"
- "重构这个模块，把业务逻辑和数据访问层分离"

**使用必会：**
- 需订阅Claude Pro/Max/Team（$20-$75/月）
- 理解Claude Code的**自主执行逻辑**——它会自动分析→规划→修改→测试→提交，不需要逐行审批；学会"放手"让它干，但也要在关键节点审查
- 掌握成本意识：每次会话消耗大量Token，用 `/cost` 随时查看；长会话记得用 `/compact` 压缩，避免context窗口溢出导致质量下降
- 学会控制沙箱：处理含密钥、配置文件的仓库时，**务必**用 `--sandbox-policy` 限制可访问路径，如 `--sandbox-policy src/` 只允许修改源代码目录
- 审批机制：Claude Code在执行破坏性操作（如 `rm -rf`、修改 `.env`、强制push）前会询问确认，养成**仔细看提示再回车**的习惯；也可以设置 `--auto-accept` 让可信操作自动通过
- 区分Claude网页版 vs Claude Code：网页版是通用对话，Claude Code是**代码专用终端代理**，具备文件系统访问、Git操作、测试执行等物理能力，不要像聊天一样随意让它"试试"
- 测试驱动反馈：任务完成后让它 `/test` 验证，不通过就继续修；这是Claude Code闭环能力的核心

---

#### Aider

**必须掌握的命令：**

| 命令 | 作用 |
|:---|:---|
| `aider` | 在当前目录启动结对编程会话 |
| `--model gpt-4` / `--model claude` | 指定使用的LLM模型 |
| `/ask` | 向AI提问，不修改代码 |
| `/commit` | 手动触发提交（通常自动提交已开启） |
| `/diff` | 查看AI修改前后的差异 |
| `/undo` | 撤销最后一次AI修改 |

**使用必会：**
- 配置至少一个LLM的API密钥（OpenAI/Anthropic等）
- 接受**结对模式**——AI每次修改后都会diff展示，你需要确认或拒绝
- 理解 **Git自动提交机制**，每次修改自动commit+签名+生成描述性提交信息
- 熟悉多文件编辑时的协调逻辑，Aider会自动处理跨文件依赖

---

#### OpenCode

**必须掌握的命令：**

| 命令 | 作用 |
|:---|:---|
| `opencode` | 启动OpenCode终端界面 |
| `opencode chat` | 开始一个新的对话会话 |
| `/switch-model` | 在同一会话内切换不同LLM |
| `/session list` | 查看所有会话列表 |
| `/session save <name>` | 保存当前会话为可复用模板 |
| `/compact` | 手动触发上下文压缩 |

**使用必会：**
- 配置至少一个LLM的API密钥（75+模型可选）
- 理解**多会话并行**——可同时运行多个独立AI会话
- 了解**子代理持久化**——创建的子代理可保存复用
- 掌握 **Auto-compact** 机制，长会话会自动压缩历史

---

#### oh-my-opencode

**必须掌握的命令：**

| 命令 | 作用 |
|:---|:---|
| `bunx oh-my-opencode install` | 安装oh-my-opencode插件 |
| `omo run` | 启动多代理团队 |
| `omo status` | 查看当前各Agent的运行状态 |
| `omo stop` | 停止所有Background Agents |

**使用必会：**
- **先安装OpenCode**，oh-my-opencode是OpenCode的插件不能独立运行
- 理解 **11个内置Agent的分工**：Sisyphus编排全局、Prometheus规划任务、Oracle处理架构和调试等
- 掌握 **Background Agents** 的后台运行机制——它们不阻塞主会话，自动完成搜索/分析
- 了解Ralph Loop自动迭代机制，任务会自动循环优化直至达标

---

#### Pi

**必须掌握的命令：**

| 命令 | 作用 |
|:---|:---|
| `pi` | 启动Pi终端 |
| `pi --model claude` | 指定启动时使用的模型 |
| `/read <file>` | 读取文件内容 |
| `/write <file> <content>` | 写入文件 |
| `/edit <file>` | 进入行级/块级编辑模式 |
| `/bash <command>` | 执行Shell命令 |
| `/branch` | 查看Tree Sessions分支，可回到任意节点 |
| `/switch-model` | 同一会话内热切换模型 |

**使用必会：**
- 理解 **4工具哲学**——所有操作归结为read/write/edit/bash，极简但足够
- 掌握 **Tree Sessions分支操作**——像Git分支一样管理会话历史
- 了解 **TypeScript扩展开发基础**——可自己写扩展，hot reload即时生效
- 接受 **无内置子代理/MCP/plan mode** 的设计——用tmux/CLI/文件替代

---

## L2 约束层：行为定义与流程编排

这一层产品不直接面向终端用户操作，而是作为**规则、方法论、插件**注入到 L1 产品中，定义 AI 的行为方式。

| 排序 | 产品 | Stars | 约束类型 | 核心定位 | 关键差异 |
|:---|:---|:---|:---|:---|:---|
| 1 | **superpowers** | **166K** | 行为规范（强制TDD） | 最严格的工程纪律强制器 | 7阶段流水线，6工具兼容，不通过就删除代码 |
| 2 | **spec-kit** | **90.6K** | 规范约束（Spec先行） | GitHub官方规范入口 | Specify CLI + VS Code扩展，翻转"代码先于规范" |
| 3 | **gstack** | **81.8K** | 角色约束（23专家+8工具） | YC CEO个人生产力系统开源 | 23个领域专家slash命令 + 8个安全/效率工具，60天60万行验证 |
| 4 | **GSD** | **53.9K** | 迭代约束（六阶段） | 专治长任务上下文衰减 | Checkpoint→Reassess→Iterate机制，86技能+33子代理，原子Git提交 |
| 5 | **BMAD-METHOD** | **43K+** | 角色+流程约束（21+角色） | 最完整敏捷AI方法论 | Mary/Preston/Winston/Devon/Quinn等，模块化Method/Builder/Test/CIS |
| 6 | **OpenSpec** | **42.6K** | 规范约束（双目录结构） | 遗留代码库的规范救生艇 | openspec/specs + openspec/changes，brownfield-first设计 |
| 7 | **oh-my-opencode** | **32K+** | 代理编排插件（OpenCode扩展） | OpenCode的多代理团队增强 | 11个专业Agent并行，多模型并行，Claude Code兼容层 |
| 8 | **how-to-ralph-wiggum** | **1.6K** | 迭代约束（外部循环） | 迭代循环方法论开创者 | Bash脚本+原理说明 |
| 9 | **open-ralph-wiggum** | **1.5K** | 迭代约束（插件化循环） | 迭代循环的工程化实现 | CLI + OpenCode插件双模式 |
| 10 | **plandex** | **5.5K** | 迭代约束（计划循环） | 长任务自动分解执行器 | 计划-执行-验证-调整循环 |

---

## L3 原子层：具体技能清单

### 3.1 L1 交互层技能矩阵（交互能力维度）

列聚焦：**用户交互相关的核心能力**

| 产品 \ 技能 | **自动补全** | **多文件编辑** | **子代理/并行** | **记忆/上下文** | **Git集成** | **MCP/工具连接** | **沙箱隔离** | **迭代控制** | **安全约束** |
|:---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **Claude Code** | — | ✓ | ○ | ✓ 百万Token | ✓ | ○ | ✓ `--sandbox-policy` | ✓ | ✓ 路径控制 |
| **Aider** | — | ✓ 协调编辑 | — | ○ Git历史 | ✓ 自动提交+签名 | ○ | — | ✓ 多轮对话 | ○ Git回滚保护 |
| **OpenCode** | — | ✓ | ○ 子代理持久化 | ○ Auto-compact | ✓ | ○ | — | ✓ | — |
| **oh-my-opencode** | — | ✓ LSP/AST | ✓ 11Agent并行 | ✓ 上下文注入 | ✓ git-master | ✓ 内置MCPs | — | ✓ Ralph Loop | — |
| **Pi** | — | ✓ edit工具 | — | ○ Tree Sessions | ✓ | ○ 15+providers | — | ✓ 会话分支 | ✓ 完全透明 |
| **Cursor** | ✓ Supermaven | ✓ Composer | — | ✓ 跨文件索引 | ✓ | ○ | — | ✓ | — |
| **Cline** | ○ | ✓ | ✓ 子代理并行 | ○ 会话 | ✓ | ✓ MCP市场 | ○ | ✓ human-in-loop | — |
| **Hermes** | — | ✓ | ○ | ✓ 三层记忆 | ✓ | ✓ | ✓ Docker | ✓ | — |
| **MetaGPT** | — | ✓ | ✓ SOP流程 | ○ 共享代码库 | ✓ | — | ○ Docker可选 | ○ 角色反馈 | — |
| **OpenHands** | — | ✓ | ○ | ✓ 事件流记忆 | ✓ | ✓ | ✓ Docker核心 | ✓ 事件反馈 | — |

**图例：** ✓ 原生核心技能 / ○ 部分支持或间接支持 / — 非该框架重点

---

### 3.2 L2 约束层技能矩阵（约束能力维度）

列聚焦：**行为定义与流程编排相关的能力**

| 框架 \ 技能 | **TDD强制循环** | **角色定义** | **规范管理** | **多代理编排** | **记忆/上下文** | **Git集成** | **迭代控制** | **安全约束（执行保护）** |
|:---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **superpowers** | ✓ `tdd-red/green/refactor` | — | ○ `design-md` | — | — | ✓ `release` | ○ 流水线 | ✓ 不通过就拒绝 |
| **gstack** | ○ 隐含 | ✓ 23专家 | ○ 规划产出 | ○ Conductor | ✓ `/learn` | ✓ `/ship` | ✓ `/autoplan` | ✓ `/careful` `/freeze` `/guard` |
| **GSD** | ○ `tdd_mode` | — | — | ✓ 33subagents | ✓ `Checkpoint` | ✓ 原子提交 | ✓ 六阶段 | — |
| **BMAD** | ○ TEA模块 | ✓ Mary/Preston/Devon/Quinn | ○ BA产出 | ✓ | — | ○ | ○ 敏捷迭代 | — |
| **spec-kit** | ○ 支持 | — | ✓ `specify` | — | — | ○ 文件版本 | — | — |
| **OpenSpec** | — | — | ✓ `specs/`+`changes/` | — | — | ✓ CI/CD | — | — |
| **oh-my-opencode** | — | ✓ 11Agents | — | ✓ 并行编排 | ✓ 上下文注入 | ✓ git-master | ✓ Ralph Loop | — |
| **plandex** | — | — | — | — | ○ | ✓ | ✓ 计划循环 | — |

**图例：** ✓ 原生核心技能 / ○ 部分支持或间接支持 / — 非该框架重点

---

### 3.3 各框架完整技能清单

以下按框架分类，**完整列出**每个 Skills 框架下可确认的具体技能/角色/命令名称。

---

#### superpowers（166K）—— 14 个核心技能

superpowers 的 Skills Library 在仓库 README 中明确分类为 4 大类，共 **14 个命名技能**：

| 分类 | 技能名称 | 功能描述 |
|:---|:---|:---|
| **Testing** | `test-driven-development` | RED-GREEN-REFACTOR 强制循环，内含 testing anti-patterns 参考 |
| **Debugging** | `systematic-debugging` | 4 阶段根因分析流程 |
| **Debugging** | `verification-before-completion` | 确保修复真正完成，防止假阳性 |
| **Collaboration** | `brainstorming` | 苏格拉底式设计 refinement |
| **Collaboration** | `writing-plans` | 生成详细的实现计划 |
| **Collaboration** | `executing-plans` | 批量执行计划与 Checkpoint 检查 |
| **Collaboration** | `dispatching-parallel-agents` | 并发子代理工作流 |
| **Collaboration** | `requesting-code-review` | 提交前审查清单 |
| **Collaboration** | `receiving-code-review` | 响应审查反馈 |
| **Collaboration** | `using-git-worktrees` | 并行开发分支管理 |
| **Collaboration** | `finishing-a-development-branch` | 合并/PR 决策工作流 |
| **Collaboration** | `subagent-driven-development` | 两阶段审查（spec compliance + code quality）快速迭代 |
| **Meta** | `writing-skills` | 创建新技能的最佳实践（内含测试方法论） |
| **Meta** | `using-superpowers` | Skills 系统入门与使用规范 |

> **注**：superpowers 早期版本 skills 目录含 82 个文件，后迁移至独立的 `obra/superpowers-skills` 扩展仓库。上述 14 个为当前核心仓库 README 中明确命名的基础技能。

---

#### gstack（81.8K）—— 23 个专家技能 + 8 个安全/效率工具

**23 个领域专家 slash 命令（按开发流程分组）：**

| 流程阶段 | 命令 | 专家角色 | 功能 |
|:---|:---|:---|:---|
| **产品探索** | `/office-hours` | CEO | 产品需求探索，6 个强制问题挖掘真实痛点 |
| **规划审查** | `/plan-ceo-review` | CEO | 战略挑战，4 种范围模式审视需求 |
| **规划审查** | `/plan-eng-review` | Eng Manager | 工程视角审查，ASCII 架构图、测试矩阵、故障模式 |
| **规划审查** | `/plan-design-review` | Designer | 设计视角审查 |
| **规划审查** | `/autoplan` | Review Pipeline | 一键完整规划：CEO→设计→工程审查自动串联 |
| **设计** | `/design-consultation` | Designer | 设计咨询，苏格拉底式 refinement |
| **设计** | `/design-shotgun` | Designer | 多设计变体 shotgunning，配合 taste learning |
| **设计** | `/design-html` | Designer | HTML 设计实现 |
| **实现** | `/codex` | Multi-AI Reviewer | 多 AI 第二意见（OpenAI Codex 独立审查同一 diff） |
| **代码审查** | `/review` | Code Reviewer | 代码审查，自动修复问题，询问关键决策 |
| **QA 测试** | `/qa` | QA Engineer | 真实浏览器测试，Chromium 点击截图，~100ms 每命令 |
| **QA 测试** | `/qa-only` | QA Engineer | 纯 QA 模式，不修复只报告 |
| **安全审计** | `/cso` | Chief Security Officer | OWASP Top 10 + STRIDE 威胁模型，17 个误报排除，8/10+ 置信度门控 |
| **发布** | `/ship` | Release Engineer | 同步 main、运行测试、审计覆盖率、推送、开 PR |
| **发布** | `/land-and-deploy` | Release Engineer | 合并 PR、等待 CI 部署、验证生产健康 |
| **监控** | `/canary` | SRE | 部署后监控循环，监视控制台错误、性能回归、页面故障 |
| **性能** | `/benchmark` | Performance Engineer | 基线页面加载时间、Core Web Vitals、资源大小对比 |
| **文档** | `/document-release` | Technical Writer | 更新所有项目文档匹配最新代码，自动捕获陈旧 README |
| **团队复盘** | `/retro` | Eng Manager | 团队感知周复盘，每人分解、发布 streak、测试健康趋势 |
| **调查调试** | `/investigate` | Investigator | 根因调试方法论，自动冻结调查模块 |
| **浏览器** | `/browse` | QA Engineer | 给 Agent 眼睛，真实 Chromium 浏览器、真实点击、真实截图 |
| **学习记忆** | `/learn` | Memory Manager | 管理跨会话学习，审查/搜索/修剪/导出项目特定模式 |
| **开发者体验** | `/devex-review` | DevEx Engineer | 开发者体验审查（含 `/plan-devex-review` 规划版本） |

**8 个 Power Tools（安全约束 / 执行保护）：**

| 命令 | 功能 | 安全层级 |
|:---|:---|:---|
| `/careful` | 破坏性命令前警告（rm -rf、DROP TABLE、force-push、git reset --hard） | 命令级拦截 |
| `/freeze` | 冻结编辑到单个目录，防止调试时误改无关代码 | 范围级锁定 |
| `/guard` | 同时激活 `/careful` + `/freeze`，双重保护 | 组合保护 |
| `/unfreeze` | 解冻编辑范围，恢复正常编辑 | 范围解锁 |
| `/setup-browser-cookies` | 从真实浏览器导入 cookies 到 headless 会话 | 环境配置 |
| `/setup-deploy` | 部署环境设置 | 环境配置 |
| `/setup-gbrain` | GBrain 持久知识库初始化（Supabase/PGLite） | 记忆配置 |
| `/gstack-upgrade` | 自动升级 gstack | 维护工具 |

> **注**：gstack 支持 10 种 AI 代理（Claude Code、Codex CLI、OpenCode、Cursor、Factory Droid、Slate、Kiro、Hermes、GBrain、OpenClaw），通过 `./setup --host <name>` 安装。

---

#### GSD（53.9K）—— 86 个技能 + 33 个子代理

GSD 采用 **86 个 skills + 33 个 subagents** 的架构（默认安装，可选 `--minimal` 模式仅保留 6 个核心技能）。

**6 个核心技能（`--minimal` 模式保留）：**

| 技能名称 | 功能 |
|:---|:---|
| `new-project` | 项目初始化引导 |
| `discuss-phase` | 讨论阶段：需求澄清 |
| `plan-phase` | 计划阶段：任务分解与规划 |
| `execute-phase` | 执行阶段：编码实现 |
| `help` | 技能发现与帮助 |
| `update` | 升级与更新 |

**已公开的额外技能（默认安装的 86 个中的部分）：**

| 技能名称 | 功能 |
|:---|:---|
| `gsd-autonomous` | 自主模式运行 |
| `gsd-ship` | 发布交付 |
| `gsd-debug` | 调试流程 |
| `gsd-code-review` | 代码审查 |

**已知 Subagents（33 个中的部分）：**

| Subagent 名称 | 功能 |
|:---|:---|
| `gsd-phase-researcher` | 阶段研究员 |
| `gsd-planner` | 规划器 |
| `gsd-plan-checker` | 计划检查器 |

> **注**：完整 86 个技能和 33 个子代理的命名列表未在公开 README 中全部披露。

---

#### BMAD-METHOD（43K+）—— 10+ 已确认角色

BMAD 的 21+ 角色体系中，以下角色可从公开文档和示例会话中确认：

| 角色名称 | 职责 |
|:---|:---|
| `Mary` | 业务分析师（BA），需求收集和分析 |
| `Preston` | 产品经理（PM），产品规划和优先级排序 |
| `Winston` | 系统架构师，技术架构和选型 |
| `Sally` | 产品负责人（PO），Backlog 管理 |
| `Simon` | Scrum Master，流程协调和障碍移除 |
| `Devon` | 开发工程师，编码实现 |
| `Quinn` | QA 工程师，质量保证和测试 |
| `Test Architect (TEA)` | 基于风险的测试策略自动化 |
| `Builder` | 自定义模块创建和分发 |
| `CIS` | 创意智能套件，创新和头脑风暴 |

> **注**：完整 21+ 角色涵盖更多细分职能（如安全工程师、运维工程师、数据分析师等），公开文档未展示全部命名。

---

#### oh-my-opencode（32K+）—— 11 个内置 Agent + 3 个技能

oh-my-opencode 是 **OpenCode 的多代理编排插件**，内置 **11 个专业 Agent**：

| Agent 名称 | 职责 |
|:---|:---|
| `Sisyphus` | 主编排代理，协调全局任务分配 |
| `Prometheus` | 规划代理，复杂任务分解与验证 |
| `Metis` | 规划顾问，辅助 Prometheus 评估计划 |
| `Oracle` | 架构与调试代理，处理复杂技术问题 |
| `Librarian` | 文档与代码搜索代理，知识检索 |
| `Explore` | 快速代码库搜索代理，grep 级探索 |
| `Multimodal Looker` | 多模态观察代理，处理图像/UI |
| `Frontend UI/UX Engineer` | 前端与 UI 实现代理 |
| `Document Writer` | 文档编写代理 |
| `Git Master` | Git 操作代理，原子提交与 rebase |
| `Playwright` | 浏览器自动化代理 |

**内置 Skills（3 个可命名）：**

| 技能名称 | 功能 |
|:---|:---|
| `playwright` | 浏览器自动化测试 |
| `git-master` | 原子提交、rebase 手术 |
| `frontend-ui-ux` | 设计优先的 UI 实现 |

---

## 按层级 + 场景快速选型

| 你的需求 | L1 交互 | L2 约束 | L3 具体技能 |
|:---|:---|:---|:---|
| 个人开发者，追求效率 | Aider / OpenCode | gstack | `/office-hours` → `/autoplan` → `/review` → `/ship` |
| 小团队，想引入规范 | Cline（VS Code） | spec-kit + superpowers | `specify` + `tdd-red/green/refactor` |
| 中大型团队，完整交付 | Claude Code / Goose | BMAD-METHOD | Mary/Preston/Winston/Devon |
| 企业级，平台工程 | Goose（桌面） | Hermes Agent + GSD | `Checkpoint` `Reassess` |
| OpenCode 用户，想升级多代理 | OpenCode + oh-my-opencode | — | Sisyphus/Prometheus/Oracle 等 11 Agent |
| 遗留代码改造 | Aider | OpenSpec + GSD | `api-call` + `code-review` + `Checkpoint` |
| 长周期研究任务 | OpenCode / Pi | GSD | `Checkpoint` + `Reassess` |
| 远程/容器/无 GUI | OpenCode + Aider | superpowers | 全部 TUI 兼容 |
| 私有化部署，数据不出境 | Tabby | Mem0 | — |
| 探索多模型性价比 | LobeChat | — | — |
| 最极简可定制 | Pi | — | `read` `write` `edit` `bash` + TypeScript 扩展 |
