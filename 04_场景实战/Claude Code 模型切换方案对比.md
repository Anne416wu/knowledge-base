---
slug: practice/claude-code/model-switch

title: Claude Code 模型切换方案对比
tags:
  - 知识库/场景
  - AI工具/实战
  - Claude Code
  - 模型切换

---


# Claude Code 模型切换方案对比

> 三种切 model backend 的方案对比与决策指南

## TL;DR

**只在固定几个 backend 间切 → shell 函数(切 `~/.claude/settings.json`)就够。** CCR 和 cc-switch 都为更复杂的场景设计,小需求下 overkill。

## 三方案核心差异

| 维度 | shell 函数 | CCR | cc-switch |
|------|----------|-----|-----------|
| **形态** | zsh 函数 | 本地代理进程 + JSON | Tauri 桌面 app |
| **切换方式** | `use-kimi`/`use-mimo`,新会话生效 | `/model provider,model` 同会话生效 | GUI 点击 / 系统托盘 |
| **同会话 mid-session 切换** | ❌ 必须重启 claude | ✅ **CCR 杀手锏** | ✅(仅 Claude Code 热切) |
| **智能路由** (think/longContext/background 自动分流) | ❌ | ✅ 唯一支持 | ❌ |
| **Transformer** (Anthropic/OpenAI/Gemini 协议适配) | ❌ | ✅ | ❌ |
| **多 CLI 工具统管** (Codex/Gemini CLI/OpenCode 等) | ❌ Claude only | ❌ Claude only | ✅ **5 个工具** |
| **50+ 预设供应商** | ❌ 自己写 | ❌ 自己写 | ✅ |
| **MCP/Skills/Prompts 跨工具同步** | ❌ | ❌ | ✅ |
| **用量统计/健康检查/会话浏览** | ❌ | ❌(基础) | ✅ |
| **配置复杂度** | ★ | ★★★ | ★ (GUI) |
| **进程开销** | 0 | 1 daemon | 1 GUI + 1 daemon |
| **依赖** | jq | nodejs + ccr | Tauri runtime |

## CCR 不可替代的两个场景

1. **同会话 mid-session 切换** — 一个 claude 会话里 `/model kimi,kimi-k2.6` → 写几句 → `/model mimo,MiMo-V2.5-Pro`,**上下文不丢**
2. **智能路由** — 任务类型自动分流:
   - `think` (Plan Mode 推理) → 强推理 model
   - `default` (普通代码) → 便宜快的 model
   - `longContext` (>60k tok) → 长上下文 model
   - `background` (后台) → 本地小模型省钱

如果节奏是"开始就选好,一直用",这两个能力都用不上。

## cc-switch 不可替代的四个场景

1. **同时用多个 CLI**(Codex / Gemini CLI / OpenCode 等)— 这是它的核心定位
2. **频繁加新供应商**(智谱/通义/DeepSeek/AWS Bedrock 等),50+ 预设比手写 JSON 快
3. **跨工具同步 MCP/Skills/Prompts** — 改一处五处生效
4. **多设备配置同步**(Dropbox / iCloud / WebDAV / 坚果云)

只用 Claude Code 一个工具时,这些都只是装饰。

## 决策路径

```
你只用 Claude Code,且只在固定几个 backend 间切?
├─ 是 → ✅ shell 函数
└─ 否
    ├─ 想"同会话切" / "按任务类型自动分流"   → CCR
    ├─ 同时用 Codex/Gemini CLI 等多个 CLI    → cc-switch
    └─ 都不是                                 → ✅ shell 函数
```

## shell 函数实现参考

`~/.zshrc` 末尾加:

```bash
# Claude Code 模型源切换
# 只覆盖 .env 字段,其它(permissions/effortLevel/插件等)完整保留
# 切换是"下次启动 claude 时生效",当前会话不受影响
_cc_switch_env() {
  local src=$1 label=$2
  local dst=~/.claude/settings.json
  local tmp
  tmp=$(mktemp) || { echo "❌ 无法创建临时文件"; return 1; }
  if jq --slurpfile s "$src" '.env = $s[0].env | del(.model)' "$dst" > "$tmp"; then
    mv "$tmp" "$dst"
    echo "✅ $label — 下次启动 claude 生效"
  else
    rm -f "$tmp"
    echo "❌ 切换失败"
    return 1
  fi
}
function use-kimi() { _cc_switch_env ~/.claude/settings.kimi.json "Kimi (kimi-k2.6)"; }
function use-mimo() { _cc_switch_env ~/.claude/settings.mimo.json "MiMo (V2.5-Pro)"; }
```

前置条件:

- `~/.claude/settings.kimi.json` 与 `~/.claude/settings.mimo.json` 各自含完整 `.env` 块
- 两个文件的 `env.ANTHROPIC_MODEL` 必须与各自 backend 的 model 名一致(否则会报 `400 Not supported model`)
- 顶层 `model` 字段会被 `del(.model)` 清掉,避免切完后旧 model 名匹配不上

## 关键技术细节

### CCR 路由类别

| 类别 | 触发场景 |
|------|---------|
| `default` | 通用任务,默认 fallback |
| `background` | 后台任务,可用本地小模型省钱 |
| `think` | 推理密集型(Plan Mode 等) |
| `longContext` | token 数超过 `longContextThreshold`(默认 60000) |
| `webSearch` | 网页搜索,模型需支持(OpenRouter 模型名加 `:online`) |
| `image` | 图像任务(beta) |

子 agent 路由:子 agent prompt 开头加 `<CCR-SUBAGENT-MODEL>provider,model</CCR-SUBAGENT-MODEL>`。

### CCR /model 语法

```
/model provider_name,model_name
```

provider 与 model 间用**逗号**,provider 必须是 `config.json` 已配置的名字。

### cc-switch 热切换边界

- **Claude Code** 支持热切换(供应商数据,无需重启)
- **其他 4 个 CLI**(Codex/Gemini CLI/OpenCode/OpenClaw)切换后必须重启终端
- 数据存放:`~/.cc-switch/`(SQLite + JSON + 备份)

## 参考资料

- [musistudio/claude-code-router (GitHub)](https://github.com/musistudio/claude-code-router)
- [Claude Code Router 官方文档](https://musistudio.github.io/claude-code-router/)
- [farion1231/cc-switch (GitHub)](https://github.com/farion1231/cc-switch)
- [CCR Quick Start](https://musistudio.github.io/claude-code-router/docs/cli/quick-start/)

## 相关笔记

- [选型指南](选型指南.md) — 通用选型参考
- [L1_产品定位矩阵](../01_L1交互层-agent和工具/L1_产品定位矩阵.md) — L1 产品横向对比
- [L2_框架对比总览](../02_L2约束层-技能和规范/L2_框架对比总览.md) — L2 框架横向对比
