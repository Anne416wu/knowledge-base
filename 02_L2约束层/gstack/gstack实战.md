---
title: gstack 实战速查与最佳实践
tags:
  - 知识库/L2
  - AI工具/框架
  - AI工具/gstack
  - 实战
  - 速查
aliases:
  - gstack速查
  - gstack实战
date: 2026-04-28
status: active
---

# gstack 实战速查与最佳实践

> 纯实操内容：浏览器命令、实战模板、配置进阶、最佳实践与故障排查。
> 框架全貌与技能索引见 [[gstack]]。

---

## 核心速览

### 最值得记住的 10 个命令

| 场景 | 命令 |
|------|------|
| 遇到 Bug | `/investigate` |
| 测试功能 | `/qa` |
| 代码审查 | `/review` |
| 发版/PR | `/ship` |
| 安全检查 | `/cso` |
| 性能测试 | `/benchmark` |
| 新想法 | `/office-hours` |
| 架构评审 | `/plan-eng-review` |
| 一键全评审 | `/autoplan` |
| 浏览器 QA | `/browse` 或 `$B` |

### 标准开发工作流

```
/office-hours → /plan-eng-review → [编码] → /qa → /benchmark → /review → /ship → /canary
```

---

## 浏览器 QA 实战（$B 命令）

gstack 内置持久化无头 Chromium（~100-200ms/命令），是 QA 测试的核心工具。

### 基本工作流

```bash
# 1. 导航
$B goto https://app.example.com

# 2. 查看可交互元素（带 @e 引用）
$B snapshot -i

# 3. 交互
$B fill @e3 "user@example.com"
$B fill @e4 "password"
$B click @e5

# 4. 验证
$B snapshot -D              # diff 对比前后变化
$B is visible ".dashboard"  # 断言检查
$B screenshot /tmp/result.png
```

### 命令速查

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
- `handoff` — 移交控制权给用户（CAPTCHA/MFA）
- `resume` — 从 handoff 恢复

### 实战模板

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

## 状态报告规范

gstack skill 完成后会报告状态：

| 状态 | 含义 |
|------|------|
| **DONE** | 全部完成，每项声明都有证据 |
| **DONE_WITH_CONCERNS** | 完成，但有需要注意的问题 |
| **BLOCKED** | 无法继续，说明阻塞原因和已尝试的方案 |
| **NEEDS_CONTEXT** | 缺少继续所需的信息 |

升级格式：
```
STATUS: BLOCKED | NEEDS_CONTEXT
REASON: [1-2 sentences]
ATTEMPTED: [what you tried]
RECOMMENDATION: [what the user should do next]
```

---

## 配置进阶

### 连续检查点模式

```bash
# 开启后自动 WIP commit
gstack-config set checkpoint_mode continuous

# 可选：同时推送到远程（默认不推送）
gstack-config set checkpoint_push true
```

WIP commit 格式：
```
WIP: add user auth flow

[gstack-context]
Decisions: 使用 JWT instead of session cookie
Remaining: 需要添加刷新令牌逻辑
Skill: /ship
[/gstack-context]
```

### 常用配置项

```bash
gstack-config set proactive true          # 开启主动推荐
gstack-config set explain_level terse     # 精简输出模式
gstack-config set telemetry off           # 关闭遥测
```

### 语音触发别名

支持语音转文本触发（无需精确输入）：
- "ship it" → `/ship`
- "speed test" → `/benchmark`
- "quality check" → `/qa`
- "see so" → `/cso`
- "auto plan" → `/autoplan`

### 问题敏感度调优

```bash
/plan-tune
```

可设置每个问题的偏好：
- `never-ask` — 不再问这个问题
- `always-ask` — 每次都问
- `ask-only-for-one-way` — 仅对单向门（破坏性操作）提问

### 学习记录

查看 gstack 自动记录的操作经验：
```bash
~/.claude/skills/gstack/bin/gstack-learnings-search --limit 10
```

项目独立存储路径：
```
~/.gstack/projects/<project-slug>/
  ├── learnings.jsonl      # 操作经验
  ├── timeline.jsonl       # 会话时间线
  ├── ceo-plans/           # CEO 评审文档
  └── checkpoints/         # 上下文检查点
```

---

## 最佳实践

### DO（推荐）

1. **总是让 skill 完成完整工作流** — 不要中途打断
2. **使用 `/autoplan` 做重要决策前** — 多花 5 分钟，避免方向错误
3. **QA 分 tier** — Quick（关键bug）/ Standard（中等）/ Exhaustive（全部）
4. **检查 `console` 和 `network` 后做交互** — JS 错误常常在交互后暴露
5. **用 `snapshot -a` 截 annotated 图** — 带标注的截图是 bug 报告利器
6. **定期运行 `/health` 和 `/cso`** — 预防胜于治疗
7. **开启 proactive mode** — 让 gstack 主动推荐 skill

### DON'T（避免）

1. **不要直接回答可以被 skill 处理的问题** — skill 有专门的检查清单
2. **不要跳过 `/investigate` 的根因分析直接修** — Iron Law: no fixes without root cause
3. **不要在 `continuous` checkpoint 模式用 `git add -A`** — 只 stage 你改动的文件
4. **不要忽略 `DONE_WITH_CONCERNS` 里的警告** — 那是需要你知道的事

---

## 故障排查

| 问题 | 解决 |
|------|------|
| browse daemon 未启动 | `cd ~/.claude/skills/gstack && ./setup` |
| bun 未安装 | 安装脚本自动安装，或手动 `curl -fsSL https://bun.sh/install \| bash` |
| skill 未触发 | 检查 `CLAUDE.md` 是否有 Skill routing 规则 |
| 项目有 vendored gstack | 迁移到 team 模式：`gstack-team-init required` |
| 上下文丢失 | 使用 `/context-restore` 恢复 |
| 问题太多 | `/plan-tune` 调优，或 `gstack-config set proactive false` |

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

> **相关**：[[gstack]] — 框架全貌、技能索引与横向对比
