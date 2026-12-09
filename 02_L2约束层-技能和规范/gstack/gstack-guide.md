---
slug: l2/gstack/guide
---

# gstack 完全使用攻略

> 基于 gstack v1.x 整理。gstack 是一个为 Claude Code 设计的开源 AI 构建框架，由 Garry Tan 的产品、创业和工程判断塑造。

---

## 📋 速览（核心内容速查）

### 最值得记住的 10 个命令

| 场景 | 命令 |
|-----|------|
| 🐛 遇到 Bug | `/investigate` |
| 🧪 测试功能 | `/qa` |
| 🔍 代码审查 | `/review` |
| 🚀 发版/PR | `/ship` |
| 🔒 安全检查 | `/cso` |
| ⚡ 性能测试 | `/benchmark` |
| 💡 新想法 | `/office-hours` |
| 🏗️ 架构评审 | `/plan-eng-review` |
| 📊 代码健康 | `/health` |
| 🖥️ 浏览器QA | `/gstack` |

### 典型开发工作流

```
/office-hours → /plan-eng-review → [编码] → /qa → /benchmark → /review → /ship → /canary
```

### 浏览器 QA 三板斧

```bash
$B goto https://yourapp.com     # 跳转
$B snapshot -i                  # 查看可交互元素
$B click @e3                    # 点击
$B snapshot -D                  # diff 对比变化
$B is visible ".success"        # 断言验证
$B screenshot /tmp/result.png   # 截图留证
```

### 常用配置

```bash
# 开启主动推荐（强烈建议）
gstack-config set proactive true

# 连续检查点（自动 WIP commit）
gstack-config set checkpoint_mode continuous

# 精简输出
gstack-config set explain_level terse
```

---

## 一、gstack 是什么

gstack 不是单一工具，而是一个**技能生态系统**。它把软件工程中的常见工作流（调试、代码审查、QA 测试、发布、安全审计等）封装成可复用的 Skill，通过 `/` 命令一键触发。

核心设计哲学：**Boil the Lake（煮沸湖水）** —— AI 让"把事情做完整"的边际成本趋近于零，所以永远推荐完整的方案，而不是捷径。

### 工作流压缩比参考

| 任务类型 | 人工团队 | CC + gstack | 压缩比 |
|---------|---------|------------|--------|
| 样板代码 | 2 天 | 15 分钟 | ~100x |
| 测试 | 1 天 | 15 分钟 | ~50x |
| 功能开发 | 1 周 | 30 分钟 | ~30x |
| Bug 修复 | 4 小时 | 15 分钟 | ~20x |

---

## 二、安装与初始化

### 2.1 安装

```bash
# 进入 gstack 目录并运行安装
cd ~/.claude/skills/gstack
./setup

# 团队模式（推荐）
./setup --team
```

第一次运行任意 gstack skill 时，会自动检测是否需要构建 browse daemon（约 10 秒）。

### 2.2 初始化配置

运行任意 skill（如 `/qa`）后，gstack 会按顺序引导你完成一次性设置：

1. **Boil the Lake 介绍** — 了解完整性原则
2. **遥测设置** — 可选 community / anonymous / off
3. **主动模式** — 是否让 gstack 主动推荐 skill（推荐开启）
4. **Skill Routing** — 在项目的 `CLAUDE.md` 中添加路由规则

### 2.3 配置文件

```bash
# 查看/修改配置
gstack-config get <key>
gstack-config set <key> <value>

# 常用配置项
gstack-config set proactive true          # 开启主动推荐
gstack-config set checkpoint_mode continuous  # 连续检查点模式
gstack-config set explain_level terse     # 精简输出模式
gstack-config set telemetry off           # 关闭遥测
```

### 2.4 在项目中启用 Skill Routing

在项目根目录的 `CLAUDE.md` 中添加：

```markdown
## Skill routing

When the user's request matches an available skill, invoke it via the Skill tool.

Key routing rules:
- Product ideas, "is this worth building" → /office-hours
- Bugs, errors, "why is this broken" → /investigate
- Ship, deploy, create PR → /ship
- QA, test the site, find bugs → /qa
- Code review, check diff → /review
- Security audit → /cso
- Performance check → /benchmark
- Weekly retro → /retro
```

---

## 三、核心技能速查表

### 3.1 产品规划（Plan Mode）

| 命令 | 用途 | 何时使用 |
|-----|------|---------|
| `/office-hours` | YC 式头脑风暴 | 有新想法，"这个想法值得做吗" |
| `/plan-ceo-review` | CEO 视角产品评审 | 质疑范围、野心，"想得更宏大" |
| `/plan-eng-review` | 工程架构评审 | 锁定执行计划，架构、数据流、边界情况 |
| `/plan-design-review` | 设计计划评审 | 评审 UI/UX 方案 |
| `/plan-devex-review` | 开发者体验评审 | API/CLI/文档的开发者体验 |
| `/autoplan` | 自动审查管道 | 一键运行所有评审（CEO+设计+工程+DX） |

### 3.2 开发调试

| 命令 | 用途 | 何时使用 |
|-----|------|---------|
| `/investigate` | 系统调试 | 遇到 bug、错误、"为什么坏了" |
| `/codex` | OpenAI Codex 第二意见 | 代码审查、挑战、咨询 |
| `/careful` | 安全模式 | 生产环境操作警告 |
| `/guard` | 完全安全模式 | careful + freeze 组合 |
| `/freeze` | 锁定编辑目录 | 防止意外修改无关代码 |
| `/unfreeze` | 解除目录锁定 | — |

### 3.3 代码质量

| 命令 | 用途 | 何时使用 |
|-----|------|---------|
| `/review` | PR 预合并审查 | 合并前检查 diff，SQL 安全、LLM 边界等 |
| `/cso` | CSO 安全审计 | secrets 考古、依赖供应链、OWASP、STRIDE |
| `/health` | 代码健康度面板 | 类型检查、lint、测试、死代码检测 |
| `/qa` | 系统 QA 测试+修复 | "测试一下"、"找找 bug" |
| `/qa-only` | 仅报告不修复 | 只需要 bug 报告 |

### 3.4 浏览器与 QA

| 命令 | 用途 | 何时使用 |
|-----|------|---------|
| `/gstack` 或 `/browse` | 无头浏览器 QA | 打开页面、测试交互、截图 |
| `/open-gstack-browser` | 启动真实 Chrome | 需要可视化浏览器时 |
| `/setup-browser-cookies` | 导入真实浏览器 Cookie | 测试登录态页面 |
| `/benchmark` | 性能基准测试 | 页面速度、Core Web Vitals |
| `/canary` | 发布后金丝雀监控 | 部署后监控错误和性能 |

### 3.5 发布与部署

| 命令 | 用途 | 何时使用 |
|-----|------|---------|
| `/ship` | 发布工作流 | 创建 PR、跑测试、审查 diff、更新 CHANGELOG |
| `/land-and-deploy` | 合并+部署+验证 | PR 合并后的完整部署流程 |
| `/setup-deploy` | 配置部署设置 | 首次配置 Fly/Vercel/Render 等平台 |
| `/document-release` | 发布后文档更新 | 同步 README/ARCHITECTURE/CHANGELOG |

### 3.6 设计与文档

| 命令 | 用途 | 何时使用 |
|-----|------|---------|
| `/design-consultation` | 设计系统咨询 | 创建 DESIGN.md、品牌指南 |
| `/design-review` | 视觉审计+修复 | "看起来不对劲"、设计打磨 |
| `/design-shotgun` | 多方案设计探索 | 想看到多种设计变体 |
| `/design-html` | 生成 Pretext HTML/CSS | 将设计稿转为生产代码 |
| `/make-pdf` | Markdown 转 PDF | 生成出版物级 PDF |

### 3.7 上下文与记忆

| 命令 | 用途 | 何时使用 |
|-----|------|---------|
| `/context-save` | 保存工作上下文 | "保存进度"、跨会话恢复 |
| `/context-restore` | 恢复工作上下文 | "回到之前的状态" |
| `/learn` | 查看 gstack 学习记录 | "我们之前学到了什么" |

### 3.8 团队与流程

| 命令 | 用途 | 何时使用 |
|-----|------|---------|
| `/retro` | 每周工程回顾 | 分析提交历史、工作模式 |
| `/landing-report` | 查看发布队列 | 哪些 VERSION 被占用 |
| `/gstack-upgrade` | 升级 gstack | 获取最新版本 |
| `/plan-tune` | 调整问题敏感度 | "别老问我这个" |

---

## 四、浏览器 QA 实战指南

gstack 内置了一个持久化的无头 Chromium（~100-200ms/命令），是 QA 测试的核心工具。

### 4.1 基本工作流

```bash
# 1. 导航到页面
$B goto https://app.example.com

# 2. 查看可交互元素（带 @e 引用）
$B snapshot -i

# 3. 与元素交互
$B fill @e3 "user@example.com"
$B fill @e4 "password"
$B click @e5

# 4. 验证结果
$B snapshot -D              # diff 对比前后变化
$B is visible ".dashboard"  # 断言检查
$B screenshot /tmp/result.png
```

### 4.2 常用命令大全

**导航**
- `goto <url>` — 跳转
- `back` / `forward` / `reload` — 浏览器导航

**快照与检查**
- `snapshot -i` — 可交互元素（按钮、链接、输入框）
- `snapshot -a -o file.png` — 带标注的截图
- `snapshot -D` — 与前一次快照 diff
- `snapshot -C` — 查找所有可点击元素（含 cursor:pointer）
- `text` — 页面纯文本
- `html [selector]` — HTML 内容
- `accessibility` — 完整 ARIA 树

**交互**
- `click <sel>` — 点击
- `fill <sel> <val>` — 填充输入框
- `select <sel> <val>` — 下拉框选择
- `upload <sel> <file>` — 文件上传
- `press <key>` — 按键（Enter, Tab, Escape, ArrowUp...）
- `hover <sel>` — 悬停
- `scroll [sel]` — 滚动

**断言**
- `is visible <sel>` — 可见
- `is hidden <sel>` — 隐藏
- `is enabled/disabled <sel>` — 启用/禁用
- `is checked <sel>` — 选中状态
- `is editable <sel>` — 可编辑

**检查**
- `console` — JS 控制台消息
- `console --errors` — 仅错误
- `network` — 网络请求
- `perf` — 页面加载时间
- `js "document.title"` — 执行 JS

**视觉**
- `screenshot [sel] [path]` — 截图（支持元素裁剪）
- `screenshot --viewport` — 仅视口
- `screenshot --clip x,y,w,h` — 区域裁剪
- `responsive [prefix]` — 三端截图（mobile/tablet/desktop）
- `pdf [path]` — 保存 PDF

**会话**
- `cookie-import-browser` — 从真实浏览器导入 Cookie
- `state save <name>` / `state load <name>` — 保存/加载状态
- `newtab [url]` / `closetab [id]` / `tabs` — 标签页管理

**高级**
- `diff <url1> <url2>` — 两页对比
- `chain` — JSON 管道批量执行
- `connect` — 启动有头浏览器
- `handoff` — 移交控制权给用户

### 4.3 实战模板

**测试登录流程**
```bash
export TEST_EMAIL="user@test.com"
export TEST_PASSWORD="secret"

$B goto https://app.example.com/login
$B snapshot -i
$B fill @e3 "$TEST_EMAIL"
$B fill @e4 "$TEST_PASSWORD"
$B click @e5
$B snapshot -D
$B is visible ".dashboard"
$B console --errors
```

**验证部署**
```bash
$B goto https://yourapp.com
$B text
$B console
$B network
$B is visible ".hero-section"
$B screenshot /tmp/prod-check.png
```

**测试响应式**
```bash
$B goto https://yourapp.com
$B responsive /tmp/layout
# 输出: layout-mobile.png, layout-tablet.png, layout-desktop.png
```

**多步骤链式调用**
```bash
echo '[
  ["goto","https://app.example.com"],
  ["snapshot","-i"],
  ["fill","@e3","$TEST_EMAIL"],
  ["fill","@e4","$TEST_PASSWORD"],
  ["click","@e5"],
  ["snapshot","-D"],
  ["screenshot","/tmp/result.png"]
]' | $B chain
```

---

## 五、典型工作流

### 5.1 新功能开发流程

```
1. /office-hours          # 头脑风暴，确定是否值得做
2. /plan-ceo-review       # 产品视角评审范围
3. /plan-eng-review       # 技术架构评审
4. [编码实现]
5. /qa                    # QA 测试并修复 bug
6. /benchmark             # 性能基准测试
7. /review                # 代码审查
8. /ship                  # 创建 PR、更新 CHANGELOG
9. /land-and-deploy       # 合并部署
10. /canary               # 发布后监控
11. /document-release     # 更新文档
```

### 5.2 Bug 修复流程

```
1. /investigate           # 系统调试，找根因
2. [修复代码]
3. /qa                    # 验证修复
4. /review                # 审查修复
5. /ship                  # 发布
```

### 5.3 每周例行

```
1. /retro                 # 工程回顾
2. /health                # 代码健康度检查
3. /cso                   # 安全审计（月度）
```

---

## 六、配置与进阶

### 6.1 连续检查点模式

```bash
# 开启后，gstack 会自动 WIP commit 你的工作
gstack-config set checkpoint_mode continuous

# 可选：同时推送到远程（默认不推送）
gstack-config set checkpoint_push true
```

WIP commit 格式：
```
WIP: add user auth flow

[gstack-context]
Decisions: 使用 JWT instead of session
cookie
Remaining: 需要添加刷新令牌逻辑
Skill: /ship
[/gstack-context]
```

### 6.2 语音触发

支持语音转文本别名（无需精确输入命令）：
- "ship it" → `/ship`
- "speed test" → `/benchmark`
- "quality check" → `/qa`
- "see so" → `/cso`
- "auto plan" → `/autoplan`

### 6.3 问题调优

```bash
/plan-tune
```

可以设置每个问题的偏好：
- `never-ask` — 不再问这个问题
- `always-ask` — 每次都问
- `ask-only-for-one-way` — 仅对单向门（破坏性操作）提问

### 6.4 学习记录

gstack 会自动记录操作经验。查看：
```bash
~/.claude/skills/gstack/bin/gstack-learnings-search --limit 10
```

### 6.5 项目记忆

每个项目独立存储学习记录：
```
~/.gstack/projects/<project-slug>/
  ├── learnings.jsonl      # 操作经验
  ├── timeline.jsonl       # 会话时间线
  ├── ceo-plans/           # CEO 评审文档
  └── checkpoints/         # 上下文检查点
```

---

## 七、状态报告规范

gstack skill 完成后会报告状态：

- **DONE** — 全部完成，每项声明都有证据
- **DONE_WITH_CONCERNS** — 完成，但有需要注意的问题
- **BLOCKED** — 无法继续，说明阻塞原因和已尝试的方案
- **NEEDS_CONTEXT** — 缺少继续所需的信息

升级格式：
```
STATUS: BLOCKED | NEEDS_CONTEXT
REASON: [1-2 sentences]
ATTEMPTED: [what you tried]
RECOMMENDATION: [what the user should do next]
```

---

## 八、最佳实践

### 8.1 DO（推荐）

1. **总是让 skill 完成完整工作流** — 不要中途打断
2. **使用 `/autoplan` 做重要决策前** — 多花 5 分钟，避免方向错误
3. **QA 要分 tier** — Quick（关键bug）/ Standard（中等）/ Exhaustive（全部）
4. **检查 `console` 和 `network` 后做交互** — JS 错误常常在交互后暴露
5. **用 `snapshot -a` 截 annotated 图** — 带标注的截图是 bug 报告利器
6. **定期运行 `/health` 和 `/cso`** — 预防胜于治疗
7. **开启 proactive mode** — 让 gstack 主动推荐 skill

### 8.2 DON'T（避免）

1. **不要直接回答可以被 skill 处理的问题** — skill 有专门的检查清单
2. **不要跳过 `/investigate` 的根因分析直接修** — Iron Law: no fixes without root cause
3. **不要在 `continuous` checkpoint 模式用 `git add -A`** — 只 stage 你改动的文件
4. **不要忽略 `DONE_WITH_CONCERNS` 里的警告** — 那是需要你知道的事

---

## 九、故障排查

| 问题 | 解决 |
|-----|------|
| browse daemon 未启动 | 运行 `cd ~/.claude/skills/gstack && ./setup` |
| bun 未安装 | 安装脚本会自动安装，或手动 `curl -fsSL https://bun.sh/install \| bash` |
| skill 未触发 | 检查 `CLAUDE.md` 是否有 Skill routing 规则 |
| 项目有 vendored gstack | 迁移到 team 模式：`gstack-team-init required` |
| 上下文丢失 | 使用 `/context-restore` 恢复 |
| 问题太多 | `/plan-tune` 调优，或 `gstack-config set proactive false` |

---

## 十、完整 Skill 列表

### 产品规划
- `/office-hours` — YC 式头脑风暴
- `/plan-ceo-review` — CEO 视角评审
- `/plan-eng-review` — 工程架构评审
- `/plan-design-review` — 设计评审
- `/plan-devex-review` — 开发者体验评审
- `/autoplan` — 自动审查管道

### 开发调试
- `/investigate` — 系统调试（根因分析）
- `/codex` — Codex 第二意见
- `/careful` — 安全模式
- `/guard` — 完全安全模式
- `/freeze` / `/unfreeze` — 目录锁定

### 代码质量
- `/review` — PR 审查
- `/cso` — 安全审计
- `/health` — 代码健康度
- `/qa` — QA 测试+修复
- `/qa-only` — 仅报告

### 浏览器与性能
- `/gstack` / `/browse` — 无头浏览器
- `/open-gstack-browser` — 真实 Chrome
- `/setup-browser-cookies` — Cookie 导入
- `/benchmark` — 性能基准
- `/canary` — 金丝雀监控

### 发布
- `/ship` — 发布工作流
- `/land-and-deploy` — 合并部署
- `/setup-deploy` — 部署配置
- `/document-release` — 文档更新

### 设计
- `/design-consultation` — 设计系统
- `/design-review` — 视觉审计
- `/design-shotgun` — 多方案探索
- `/design-html` — HTML/CSS 生成
- `/make-pdf` — PDF 生成

### 上下文
- `/context-save` — 保存进度
- `/context-restore` — 恢复进度
- `/learn` — 查看学习记录

### 团队
- `/retro` — 每周回顾
- `/landing-report` — 发布队列
- `/gstack-upgrade` — 升级
- `/plan-tune` — 调优问题敏感度

---

## 附录：快捷参考卡

```
【发现问题】
bug/错误/坏了     → /investigate
测试/找bug        → /qa
审查代码          → /review
安全检查          → /cso
性能问题          → /benchmark

【计划决策】
新想法            → /office-hours
架构评审          → /plan-eng-review
全部评审          → /autoplan

【发布】
发版/PR           → /ship
合并部署          → /land-and-deploy
部署后检查        → /canary

【浏览器QA】
$B goto <url>     # 跳转
$B snapshot -i    # 交互元素
$B snapshot -D    # diff
$B click @e3      # 点击
$B is visible X   # 断言
$B console        # 控制台
$B screenshot     # 截图
```

---

> **记住**：gstack 的精髓是 **"用 skill 做完整事"**。看到匹配的场景，直接打 `/命令`，不要手工拼凑工具链。
