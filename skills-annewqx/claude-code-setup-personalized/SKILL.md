---
slug: skills/claude-code-setup
name: claude-code-setup-personalized
description: >
  Claude Code 个性化环境搭建助手。管理 settings.json、statusLine 脚本、
  Ghostty 终端配置、多模型切换。支持一键部署到新电脑。
  上下文监控基于 Matt Pocock Smart Zone 理论（AI Engineer 2026）。
  Use when user says "配置 claude", "claude 设置", "statusline",
  "settings.json", "claude 配置迁移", "部署 claude",
  or invokes /claude-code-setup-personalized.
tags:
  - 类型/Skill分享
  - 来源/自建
  - 场景/配置
---

# Claude Code 个性化配置

> 博客说明：[Claude Code 个性化配置](https://anne416wu.github.io/knowledge-base/skills/claude-code-setup/){ target="_blank" rel="noopener" } · GitHub：[skills-annewqx/claude-code-setup-personalized](https://github.com/Anne416wu/knowledge-base/tree/main/skills-annewqx/claude-code-setup-personalized){ target="_blank" rel="noopener" } · 安装：`cp -R skills-annewqx/claude-code-setup-personalized ~/.agents/skills/`

帮助用户管理 Claude Code 的完整配置，包括 settings.json、statusLine 脚本、终端设置。

## 配置文件位置

| 文件 | 路径 | 用途 |
|------|------|------|
| settings.json | `~/.claude/settings.json` | Claude Code 主配置 |
| statusline-command.sh | `~/.claude/statusline-command.sh` | 底部状态栏脚本 |
| Ghostty config | `~/.config/ghostty/config` | 终端配置 |

## 新电脑一键部署

执行以下命令完成部署（本 skill 同目录自带所需文件）：

```bash
# 1. 安装 Claude Code
npm install -g @anthropic-ai/claude-code

# 2. 创建目录
mkdir -p ~/.claude

# 3. 复制 statusLine 脚本（本 skill 同目录）
SKILL_DIR="$(dirname "$(realpath "$0")")"  # 或手动指定 skill 目录路径
cp "$SKILL_DIR/statusline-command.sh" ~/.claude/statusline-command.sh
chmod +x ~/.claude/statusline-command.sh

# 4. 写入 settings.json（需替换 env 中的代理配置）
# 见下方 settings.json 参考配置

# 5. Ghostty 终端配置（可选）
mkdir -p ~/.config/ghostty
cat > ~/.config/ghostty/config << 'EOF'
clipboard-trim-trailing-spaces = true
copy-on-select = clipboard
EOF

# 6. 重启 Claude Code 生效
```

## settings.json 参考配置

配置分为**通用部分**（所有机器相同）和**机器相关部分**（需按环境修改）。

```json
{
  "language": "chinese",
  "model": "opus",
  "effortLevel": "high",
  "skipDangerousModePermissionPrompt": true,
  "permissions": {
    "defaultMode": "bypassPermissions"
  },
  "enabledPlugins": {
    "frontend-design@claude-plugins-official": true,
    "superpowers@claude-plugins-official": true,
    "context7@claude-plugins-official": true,
    "code-review@claude-plugins-official": true,
    "code-simplifier@claude-plugins-official": true,
    "github@claude-plugins-official": true,
    "skill-creator@claude-plugins-official": true,
    "playwright@claude-plugins-official": true,
    "feature-dev@claude-plugins-official": true,
    "claude-md-management@claude-plugins-official": true,
    "ralph-loop@claude-plugins-official": true,
    "typescript-lsp@claude-plugins-official": true,
    "security-guidance@claude-plugins-official": true,
    "commit-commands@claude-plugins-official": true,
    "vercel@claude-plugins-official": true,
    "sonarqube@claude-plugins-official": true,
    "claude-mem@thedotmack": true
  },
  "env": {
    "ANTHROPIC_AUTH_TOKEN": "PROXY_MANAGED",
    "ANTHROPIC_BASE_URL": "http://127.0.0.1:15721",
    "ANTHROPIC_DEFAULT_HAIKU_MODEL": "claude-haiku-4-5",
    "ANTHROPIC_DEFAULT_HAIKU_MODEL_NAME": "mimo-v2.5",
    "ANTHROPIC_DEFAULT_OPUS_MODEL": "claude-opus-4-8",
    "ANTHROPIC_DEFAULT_OPUS_MODEL_NAME": "mimo-v2.5-pro",
    "ANTHROPIC_DEFAULT_SONNET_MODEL": "claude-sonnet-4-6",
    "ANTHROPIC_DEFAULT_SONNET_MODEL_NAME": "mimo-v2.5-pro",
    "CLAUDE_CODE_NO_FLICKER": "1"
  },
  "statusLine": {
    "type": "command",
    "command": "bash ~/.claude/statusline-command.sh"
  },
  "tui": "fullscreen",
  "theme": "light-daltonized",
  "viewMode": "verbose",
  "autoScrollEnabled": true,
  "spinnerTipsEnabled": false,
  "showTurnDuration": true,
  "showThinkingSummaries": true,
  "awaySummaryEnabled": true,
  "preferredNotifChannel": "ghostty",
  "feedbackSurveyRate": 0,
  "cleanupPeriodDays": 7,
  "fastModePerSessionOptIn": true,
  "hooks": {
    "Notification": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "osascript -e 'display notification \"Claude needs your attention\" with title \"Claude Code\"'"
          }
        ]
      }
    ]
  }
}
```

### 机器相关配置（迁移时需替换）

| 字段 | 说明 | 示例 |
|------|------|------|
| `ANTHROPIC_AUTH_TOKEN` | API 认证方式 | `PROXY_MANAGED`（代理）或实际 API Key |
| `ANTHROPIC_BASE_URL` | API 端点 | `http://127.0.0.1:15721`（代理）或官方地址 |
| `ANTHROPIC_DEFAULT_*_MODEL` | 实际模型 ID | 按代理/提供商配置 |
| `ANTHROPIC_DEFAULT_*_MODEL_NAME` | 模型显示名 | 自定义名称 |

## 配置项说明

| 分类 | 设置 | 值 | 作用 |
|------|------|-----|------|
| 模型 | `model` | `"opus"` | 默认使用 Opus 模型 |
| | `effortLevel` | `"high"` | 高推理强度 |
| 环境变量 | `CLAUDE_CODE_NO_FLICKER` | `"1"` | 全屏 TUI 渲染防闪烁 |
| 界面 | `tui` | `"fullscreen"` | 全屏渲染模式 |
| | `theme` | `"light-daltonized"` | 色盲友好浅色主题 |
| | `viewMode` | `"verbose"` | 详细视图 |
| | `autoScrollEnabled` | `true` | 自动滚动到底部 |
| | `spinnerTipsEnabled` | `false` | 关闭加载小贴士 |
| | `showTurnDuration` | `true` | 每轮显示耗时 |
| | `showThinkingSummaries` | `true` | 显示思考过程摘要 |
| | `awaySummaryEnabled` | `true` | 离开回来时显示摘要 |
| | `statusLine` | 自定义脚本 | 底部状态栏 |
| 行为 | `language` | `"chinese"` | 中文回复 |
| | `permissions.defaultMode` | `"bypassPermissions"` | 跳过权限确认 |
| | `fastModePerSessionOptIn` | `true` | fast mode 不跨会话 |
| | `feedbackSurveyRate` | `0` | 不弹满意度调查 |
| | `cleanupPeriodDays` | `7` | 会话记录保留 7 天 |
| 通知 | `preferredNotifChannel` | `"ghostty"` | Ghostty 原生通知 |
| | Notification hook | `osascript` | macOS 系统通知弹窗（非 macOS 可删除） |

## StatusLine 脚本

脚本文件：同目录 `statusline-command.sh`

基于 Powerlevel10k p10k-lean 风格：
- **左侧**：当前目录名（蓝）| Git 分支+状态（青）| 提示符 ❥
- **右侧**：上下文用量 | 代码行数 | 时间 | 模型名

上下文颜色基于绝对 token 数。原理：LLM 的注意力机制使上下文越大质量越低，Smart Zone（~100k tokens）内推理精准，超过后进入 Dumb Zone 开始遗忘和胡编，且该界限不随窗口大小变化（Matt Pocock, AI Engineer 2026）。

- 绿色 <100k（Smart Zone）
- 黄色 100k-200k（接近 Dumb Zone）
- 红色 >=200k（Dumb Zone，建议换会话）

模型名通过 JSON `.model.id` 动态匹配 `ANTHROPIC_DEFAULT_*_MODEL_NAME` 环境变量，无硬编码。

### StatusLine 自定义

修改 `~/.claude/statusline-command.sh`：
- 上下文阈值：修改 `100000` / `200000` 的数值
- 模型名映射：修改 `case` 语句中的 `ANTHROPIC_DEFAULT_*_MODEL_NAME`
- 显示字段：在 "assemble right side" 部分增删

## 操作指引

### 查看当前配置
读取 `~/.claude/settings.json` 并展示。

### 修改配置
1. 读取当前 settings.json
2. 根据用户需求修改对应字段
3. 写入文件，提示用户重启生效

### 配置迁移（新电脑）
1. 运行上方「新电脑一键部署」的命令
2. 修改 `env` 中的机器相关配置（API 端点、模型名等）
3. 安装插件：启动 Claude Code 后运行 `/plugins`
4. 重启生效

### cc-switch 用户注意事项

如果你使用 cc-switch 切换模型（如 `use-mimo`、`use-kimi`），cc-switch 只替换 `env` 字段，其余配置从通用配置继承。

**新增模型时必须同步通用配置**：将 settings.json 中除 `env` 以外的所有字段保存为 cc-switch 的通用配置基底，确保切换模型后 statusLine、tui、theme、hooks 等配置不丢失。

通用配置 = settings.json 去掉 `env` 字段后的内容。每次修改 settings.json 的通用部分（如新增 hook、改 theme），都要同步到 cc-switch 的通用配置中。

### 多模型切换
通过 jq 只替换 `env` 字段实现模型切换，其它配置保留：
```bash
_cc_switch_env() {
  local src=$1 label=$2
  local dst=~/.claude/settings.json
  local tmp
  tmp=$(mktemp) || { echo "无法创建临时文件"; return 1; }
  if jq --slurpfile s "$src" '.env = $s[0].env | del(.model)' "$dst" > "$tmp"; then
    mv "$tmp" "$dst"
    echo "$label 切换完成，下次启动生效"
  else
    rm -f "$tmp"
    echo "切换失败"
    return 1
  fi
}
```

## 参考资源

- 完整配置指南：`config-guide.md`（同目录）
- StatusLine 脚本：`statusline-command.sh`（同目录）
