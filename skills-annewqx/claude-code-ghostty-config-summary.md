# Claude Code + Ghostty 配置总结

> 2026-06-04 配置，2026-06-13 更新 statusLine 优化

---

## 1. Claude Code 设置

文件路径: `~/.claude/settings.json`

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
  "editorMode": "vim",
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

### 各配置项说明

| 分类 | 设置 | 值 | 作用 |
|------|------|-----|------|
| **模型** | `model` | `"opus"` | 默认使用 Opus 模型 |
| | `effortLevel` | `"high"` | 高推理强度 |
| **环境变量** | `CLAUDE_CODE_NO_FLICKER` | `"1"` | 全屏 TUI 渲染（与 `tui: fullscreen` 双重保障） |
| **界面** | `tui` | `"fullscreen"` | 全屏渲染模式，无闪烁 |
| | `theme` | `"light-daltonized"` | 色盲友好浅色主题 |
| | `viewMode` | `"verbose"` | 详细视图，显示完整交互历史 |
| | `editorMode` | (已移除) | 默认输入模式 |
| | `autoScrollEnabled` | `true` | 全屏模式自动滚动到底部 |
| | `spinnerTipsEnabled` | `false` | 关闭加载小贴士 |
| | `showTurnDuration` | `true` | 每轮显示耗时 |
| | `showThinkingSummaries` | `true` | 显示思考过程摘要 |
| | `awaySummaryEnabled` | `true` | 离开回来时显示摘要 |
| | `statusLine` | 自定义脚本 | 底部状态栏（目录、Git、上下文 tokens、模型等） |
| **行为** | `language` | `"chinese"` | 中文回复 |
| | `permissions.defaultMode` | `"bypassPermissions"` | 跳过权限确认 |
| | `skipDangerousModePermissionPrompt` | `true` | 跳过危险模式提示 |
| | `fastModePerSessionOptIn` | `true` | fast mode 不跨会话 |
| | `feedbackSurveyRate` | `0` | 不弹满意度调查 |
| | `cleanupPeriodDays` | `7` | 会话记录保留 7 天 |
| **通知** | `preferredNotifChannel` | `"ghostty"` | Ghostty 原生通知 |
| | Notification hook | `osascript` | macOS 系统通知弹窗 |
| **插件** | 17 个插件 | — | 见 enabledPlugins 字段 |

---

## 2. Ghostty 终端配置

文件路径: `~/.config/ghostty/config`

```
clipboard-trim-trailing-spaces = true
copy-on-select = clipboard
```

| 设置 | 作用 |
|------|------|
| `clipboard-trim-trailing-spaces` | 复制时自动去除行尾空格 |
| `copy-on-select = clipboard` | 选中文字自动复制到系统剪贴板（省去 Cmd+C） |

---

## 3. StatusLine 脚本

文件路径: `~/.claude/statusline-command.sh`

基于 Powerlevel10k p10k-lean 风格：
- **左侧**：当前目录名（蓝）| Git 分支+状态（青）| 提示符 ❥
- **右侧**：上下文用量 | `+156/-23` 代码行数 | `14:32:07` 时间 | 模型名

上下文颜色基于绝对 token 数（参考 Matt Pocock Smart Zone 理论）：
- 绿色 <100k（Smart Zone，推理精准）
- 黄色 100k-200k（接近 Dumb Zone）
- 红色 ≥200k（已在 Dumb Zone，建议换会话）

模型名通过 `ANTHROPIC_MODEL` 环境变量动态匹配 `ANTHROPIC_DEFAULT_*_MODEL_NAME`，无硬编码。

> 不显示速率限制和费用，保持简洁。

需要复制此文件到新电脑的相同路径，并确保有执行权限：`chmod +x ~/.claude/statusline-command.sh`

```shell
#!/usr/bin/env bash
# Claude Code status line -- mirrors p10k-lean prompt style
# Left:  dir (blue) | git branch + status (color-coded) | prompt_char
# Right: vim mode | context usage (tokens) | lines +/- | time | model
input=$(cat)

# helper: format token count as human-readable (e.g. 15500 -> 15.5k, 200000 -> 200k)
fmt_tokens() {
  local n=$1
  if [ "$n" -ge 1000000 ]; then
    printf '%.1fM' "$(echo "scale=1; $n/1000000" | bc)"
  elif [ "$n" -ge 1000 ]; then
    printf '%.1fk' "$(echo "scale=1; $n/1000" | bc)"
  else
    printf '%d' "$n"
  fi
}

# --- cwd (shortened, anchor-aware like p10k) ---
cwd=$(echo "$input" | jq -r '.workspace.current_dir // empty')
if [ -n "$cwd" ]; then
  cwd=$(basename "$cwd")
fi

# --- git branch + detailed status (skip optional locks) ---
git_info=""
if command -v git &>/dev/null; then
  real_dir=$(echo "$input" | jq -r '.workspace.current_dir')
  branch=$(git -C "$real_dir" --no-optional-locks rev-parse --abbrev-ref HEAD 2>/dev/null)
  if [ -n "$branch" ] && [ "$branch" != "HEAD" ]; then
    # Parse porcelain status for detailed indicators
    staged=0; modified=0; untracked=0; conflicted=0
    while IFS= read -r line; do
      [ -z "$line" ] && continue
      xy="${line:0:2}"
      case "$xy" in
        *U|U*|AA|DD) conflicted=$((conflicted + 1)) ;;
        ?[MADRC])    staged=$((staged + 1)) ;;
        [MADRC]?)    modified=$((modified + 1)) ;;
        \?\?)        untracked=$((untracked + 1)) ;;
        *)           modified=$((modified + 1)) ;;
      esac
    done < <(git -C "$real_dir" --no-optional-locks status --porcelain 2>/dev/null)

    git_info=$(printf '\033[38;5;75m%s\033[0m' "$branch")  # cyan branch
    # p10k colors: clean=76(green), modified=178(yellow), untracked=39(blue), conflicted=196(red)
    [ "$staged" -gt 0 ]     && git_info="$git_info $(printf '\033[38;5;76m+%d\033[0m' "$staged")"
    [ "$modified" -gt 0 ]   && git_info="$git_info $(printf '\033[38;5;178m!%d\033[0m' "$modified")"
    [ "$untracked" -gt 0 ]  && git_info="$git_info $(printf '\033[38;5;39m?%d\033[0m' "$untracked")"
    [ "$conflicted" -gt 0 ] && git_info="$git_info $(printf '\033[38;5;196m~%d\033[0m' "$conflicted")"
  fi
fi

# --- context window: show used_tokens/total_tokens + percentage with color thresholds ---
ctx=""
total_input=$(echo "$input" | jq -r '.context_window.total_input_tokens // empty')
ctx_size=$(echo "$input" | jq -r '.context_window.context_window_size // empty')
used_pct=$(echo "$input" | jq -r '.context_window.used_percentage // empty')
if [ -n "$total_input" ] && [ -n "$ctx_size" ]; then
  used_fmt=$(fmt_tokens "$total_input")
  total_fmt=$(fmt_tokens "$ctx_size")
  # Smart Zone ≈ 100k tokens; Dumb Zone starts ~200k
  # Green <100k (smart zone), Yellow 100k-200k (approaching dumb), Red ≥200k (dumb zone)
  if [ "$total_input" -ge 200000 ]; then
    ctx=$(printf '\033[38;5;196m%s/%s(%d%%) ctx\033[0m' "$used_fmt" "$total_fmt" "$pct_int")
  elif [ "$total_input" -ge 100000 ]; then
    ctx=$(printf '\033[38;5;178m%s/%s(%d%%) ctx\033[0m' "$used_fmt" "$total_fmt" "$pct_int")
  else
    ctx=$(printf '\033[38;5;76m%s/%s(%d%%) ctx\033[0m' "$used_fmt" "$total_fmt" "$pct_int")
  fi
fi

# --- lines added/removed ---
lines_info=""
added=$(echo "$input" | jq -r '.cost.total_lines_added // 0')
removed=$(echo "$input" | jq -r '.cost.total_lines_removed // 0')
if [ "$added" -gt 0 ] || [ "$removed" -gt 0 ]; then
  lines_info=$(printf '\033[38;5;76m+%d\033[0m/\033[38;5;196m-%d\033[0m' "$added" "$removed")
fi

# --- vim mode ---
vim_mode=$(echo "$input" | jq -r '.vim.mode // empty')
vim_part=""
if [ -n "$vim_mode" ]; then
  vim_part=$(printf '\033[38;5;208m[%s]\033[0m ' "$vim_mode")
fi

# --- time (p10k RIGHT_PROMPT includes time, 24h format) ---
time_str=$(date +%H:%M)

# --- model name: match model.id from JSON to ANTHROPIC_DEFAULT_*_MODEL_NAME ---
model_id=$(echo "$input" | jq -r '.model.id // empty')
case "$model_id" in
  *opus*)   model="${ANTHROPIC_DEFAULT_OPUS_MODEL_NAME:-$model_id}" ;;
  *sonnet*) model="${ANTHROPIC_DEFAULT_SONNET_MODEL_NAME:-$model_id}" ;;
  *haiku*)  model="${ANTHROPIC_DEFAULT_HAIKU_MODEL_NAME:-$model_id}" ;;
  *)        model="${model_id}" ;;
esac

# --- assemble left side ---
left=""
if [ -n "$cwd" ]; then
  left=$(printf '\033[38;5;31m%s\033[0m' "$cwd")     # p10k dir foreground
fi
if [ -n "$git_info" ]; then
  left="$left $git_info"
fi
# p10k prompt char (green when OK)
left="$left $(printf '\033[38;5;76m\xe2\x9d\xaf\033[0m')"

# --- assemble right side ---
right=""
[ -n "$vim_part" ] && right="$vim_part"
[ -n "$ctx" ]      && right="$right$ctx"
[ -n "$lines_info" ] && { [ -n "$right" ] && right="$right "; right="$right$lines_info"; }
[ -n "$time_str" ] && { [ -n "$right" ] && right="$right "; right="$right$(printf '\033[38;5;242m%s\033[0m' "$time_str")"; }
if [ -n "$model" ]; then
  [ -n "$right" ] && right="$right "
  right="$right$(printf '\033[38;5;242m%s\033[0m' "$model")"
fi

# --- output (left + separator + right, no right-alignment to support dynamic resize) ---
if [ -n "$right" ]; then
  printf '%s  %s' "$left" "$right"
else
  printf '%s' "$left"
fi

```



---

## 4. 多模型切换（cc switch）

本机配置了多个 API 提供商，通过 `_cc_switch_env` 函数在 `~/.zshrc` 中切换：

| 函数 | 提供商 | 设置文件 |
|------|--------|---------|
| `use-mimo` | MiMo (V2.5-Pro) | `~/.claude/settings.mimo.json` |
| `use-kimi` | Kimi (kimi-k2.6) | `~/.claude/settings.kimi.json` |
| （默认） | Claude (opus-4-8) | `~/.claude/settings.json` |

切换原理：用 jq 只替换 `env`（API 密钥/端点），**其它配置项（UI、插件等）全部保留**。

`.zshrc` 中的关键代码：

```bash
_cc_switch_env() {
  local src=$1 label=$2
  local dst=~/.claude/settings.json
  local tmp
  tmp=$(mktemp) || { echo "❌ 无法创建临时文件"; return 1; }
  if jq --slurpfile s "$src" '.env = $s[0].env | del(.model)' "$dst" > "$tmp"; then
    mv "$tmp" "$dst"
    echo "✅ $label — 下次启动 claude 生效;其它配置项全部保留"
  else
    rm -f "$tmp"
    echo "❌ 切换失败,settings.json 未改动"
    return 1
  fi
}
function use-kimi() { _cc_switch_env ~/.claude/settings.kimi.json "Kimi (kimi-k2.6)"; }
function use-mimo() { _cc_switch_env ~/.claude/settings.mimo.json "MiMo (V2.5-Pro)"; }
```

---

## 5. 新电脑部署清单

1. 安装 Claude Code: `npm install -g @anthropic-ai/claude-code`
2. 安装 Ghostty
3. 复制 `~/.claude/settings.json`（去掉 `env` 里的代理配置，换成新电脑的）
4. 复制 `~/.claude/statusline-command.sh` 并 `chmod +x`
5. 复制 `~/.config/ghostty/config`
6. （可选）复制多模型切换配置：`settings.mimo.json`、`settings.kimi.json`，并配置 `.zshrc` 中的 `_cc_switch_env` 函数
7. 安装插件: 启动 Claude Code 后运行 `/plugins` 安装上述 17 个插件
8. 重启 Ghostty 和 Claude Code

---

## 6. 已知问题

- **复制文字跨行截断**: Claude Code TUI 会在行尾插入真正的 `\n`（hardwrap），导致复制时断行。已知 bug [#64995](https://github.com/anthropics/claude-code/issues/64995)，Workaround: 拉宽终端窗口或使用 `/copy` 命令
