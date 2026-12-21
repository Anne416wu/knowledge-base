---
slug: l0/terminal/rex-bark
title: "Rex + OMP 通知实践：电脑交给 Rex，手机交给 Bark"
tags:
  - 层/L0
  - 家族/Rex
  - 类型/集成
---

# Rex + omp 通知实践：电脑交给 Rex，手机交给 Bark

## 背景：两套通知互相打架

把 omp（oh-my-pi）放进 Rex 里跑之后，通知变成了两个问题：

- **电脑上重复提醒** — omp 自带的完成/提问通知、自己写的扩展通知、Rex 的 Program Activity 同时弹，一次任务完成能收到两三条
- **手机上收不到** — Rex 的 iOS 客户端可以连服务器看状态，但还没有 APNs 推送；离开电脑就完全不知道任务跑完没有

这套配置的目标很明确：

- 在电脑前，只保留 Rex 的通知（tab 指示 + 后台时的 macOS 通知）
- 锁屏离开后，手机上收到一条带 pane 标题的推送
- 不锁屏就不会打扰手机

最终链路：

```text
omp --OSC 7501--> Rex Program Activity --> macOS 通知 / tab 指示
                                  |
                                  +--> Rex Lua 脚本 --> Bark --> iPhone
```

本文所有配置在 macOS 27.2.1、Rex 0.1.0-pre.25（public beta）、omp 19.x 上验证。

---

## 给 Agent 的配置指令

```text
请按本文完成配置，先通读全文再执行。

目标：电脑端统一使用 Rex 原生通知，停用 omp 自定义通知；手机端只在 Mac 锁屏时通过 Bark 接收 Rex 的完成、提问和错误提醒。

范围：只调整通知链路，保留 omp 的日志与其他功能；密钥、用户名、路径按实际环境替换，配置以本文为准。

不做：不实现"收到通知自动打开 Rex"；不改动 Rex 和 omp 的业务逻辑；不引入本文之外的服务。

验收：未锁屏触发完成事件时手机不响且日志显示跳过；锁屏后能收到带 pane 标题的 Bark 通知；LaunchAgent 常驻运行，日志有 listening 且无持续报错。
```

---

## 一、电脑端：关掉重复的 omp 通知

### 1.1 Rex 能接住什么

Rex 的 Program Activity 基于 OSC 7501 协议。omp 默认开启 `terminal.programStatus`，会上报四种状态：

- `working` — 正在跑
- `blocked` — 在等你，包括 `ask` 提问、工具审批、confirm 对话框
- `done` — 本轮结束
- `error` — 出错

`blocked` 会带 `kind=question|permission` 和提问内容，Rex 的表现是：

- tab 上出现待处理标记，blocked 时图标会跳动、消息滚动
- Session picker 里显示哪些会话完成了、哪些在等你
- Rex 在后台时弹 macOS 通知，点击直接跳到对应 pane
- 可选的 Dock 未读角标和提示音

这一步不需要写任何代码，omp 已经原生支持。

### 1.2 关掉自己的 omp 扩展通知

我以前在 `work-logger.ts` 扩展里用 `osascript` 发了三类通知：完成、兜底完成、`ask` 提问。既然 Rex 已经覆盖，就全部停用。

把对应调用注释掉即可，日志记录逻辑保持不变：

```ts
// agent_end 里
// notifyMacOS("✅ 任务完成", title);

// session_stop 里
// notifyMacOS("✅ 任务完成", title);

// tool_call 里，工具名为 ask 时
// notifyMacOS("Agent 正在向你提问", title);
```

注意两点：

- 扩展是在 omp 启动时加载的，**改完要新开 omp 会话才生效**，当前进程仍在用旧代码
- 如果你也用了类似扩展，先全局搜一遍 `osascript`、`display notification`、`terminal-notifier`，确认没有漏网的调用

### 1.3 检查 omp 内置通知

omp 自己还有三个通知开关，默认值并不全是关的：

```bash
omp config get ask.notify
omp config get completion.notify
omp config get error.notify
```

默认情况是 `ask.notify=on`、`completion.notify=on`、`error.notify=off`。

如果关掉扩展后仍然收到两份通知，说明内建通知也在发，可以一并关闭：

```bash
omp config set ask.notify off
omp config set completion.notify off
```

代价是：离开 Rex（比如用 Ghostty）时 omp 也不会再提醒。如果你还需要在别的终端里用 omp，建议先保留，观察一两次再决定。

### 1.4 Rex 侧的设置

`Rex > Settings > Notifications > Program Activity`，按需打开：

- **Show activity in tabs** — tab 上的转圈、待处理标记，建议必开
- **Show system notifications** — 仅当 Rex 在后台时弹 macOS 通知
- **Badge Dock icon** — Dock 上显示未读的 blocked/done 数量
- **Play sounds** — 完成、等待、出错音效，可单独调音量

Blocked、Done、Error 三类可以分别配置指示器、通知、角标和声音。比如只关心“在等你”的场景，可以把 Done 的系统通知关掉，只留 tab 标记。

---

## 二、手机端：Rex Lua 桥接 Bark

### 2.1 为什么需要桥

Rex 官方文档写得很清楚：手机推送还在计划中（"push notifying our mobile applications" 属于 future work），iOS App 目前只有界面、终端和键盘设置，没有通知选项。

所以现在要在 Rex 外面接一层推送。可选方案：

- **Bark** — iOS 免费，有官方服务器，拿一个 device key 就能用，支持点击跳转
- **ntfy** — 开源，可自建，topic 订阅模式，支持 `Click` 头跳转
- **Telegram Bot** — 跨平台，但需要科学上网环境

两个主流方案的差异：

| 维度 | Bark | ntfy |
| --- | --- | --- |
| 部署 | 官方服务器或自建 bark-server | 官方 ntfy.sh 或自建 |
| 鉴权 | device key 放在 URL 路径 | topic 名即凭证，可加 token |
| 点击跳转 | JSON 的 `url` 参数 | `Click` 请求头 |
| iOS 客户端 | Bark | ntfy |

下面以 Bark 为例，ntfy 只需替换发送函数。

### 2.2 准备 Bark

iPhone 安装 Bark，打开 App 复制 device key，然后先验证通路：

```bash
curl -X POST "https://api.day.app/<你的KEY>" \
  -H "Content-Type: application/json" \
  -d '{"title":"Rex 测试","body":"Bark 通路正常","group":"Rex"}'
```

返回 `{"code":200,"message":"success",...}` 即成功。

### 2.3 桥接脚本

Rex 的配置入口是 Lua。配置文件 `init.lua` 只适合注册按键和动作，**不能注册事件处理器**，所以监听逻辑要写成独立脚本，用 `rex do` 常驻。

新建 `~/.config/rex/notify.lua`：

```lua
-- Bridge Rex program status to Bark on iPhone.
-- Only sends while this Mac's screen is locked.
-- Run: rex do ~/.config/rex/notify.lua --all

local BARK_KEY   = "<你的 Bark key>"
local BARK_URL   = "https://api.day.app/" .. BARK_KEY
local GROUP      = "Rex"
local TTL        = 600
local SHORTCUT   = nil   -- 可选，设为 "OpenRex" 后点击通知会运行该快捷指令

local NOTIFY_STATE = { done = true, blocked = true, error = true }
local last = {}

-- nil = unknown, true/false = locked state of the console.
local function parse_locked(text)
  if not text then return nil end
  if text:match("<key>IOConsoleLocked</key>%s*<true/>") then return true end
  if text:match("<key>IOConsoleLocked</key>%s*<false/>") then return false end
  if text:match("<key>CGSSessionScreenIsLocked</key>%s*<true/>") then return true end
  return nil
end

local function is_locked()
  local r = rex.exec({ "/usr/sbin/ioreg", "-n", "Root", "-d1", "-a" }, { timeout = 3 })
  if not r or not r.ok then return nil end
  return parse_locked(r.stdout)
end

-- 取 pane 的 terminal title，保留原始前缀
local function pane_title(r)
  local t = rex.block.call("com.superlogical.terminal", "title", {})
  local s = t and t.title
  if not s or s == "" then
    s = (r.title and r.title ~= "") and r.title or (r.app or "agent")
  end
  return s
end

local function send(title, body, level)
  local payload = {
    title = title,
    body  = body,
    group = GROUP,
    level = level,
    ttl   = TTL,
  }
  if SHORTCUT then
    payload.url = "shortcuts://run-shortcut?name=" .. SHORTCUT
  end

  local r = rex.exec({
    "curl", "-fsS", "-m", "8",
    "-H", "Content-Type: application/json",
    "-d", rex.json.encode(payload),
    BARK_URL,
  }, { timeout = 10 })

  if r then
    rex.log(("bark code=%s title=%s"):format(tostring(r.code), title))
  else
    rex.log("bark not started: curl missing")
  end
end

rex.on("terminal.program_status_changed", function(ctx, ev)
  local r = ev.record
  if not r or not NOTIFY_STATE[r.state] then
    last[ctx.block_id] = nil   -- 新一轮开始，允许下一次 done 再通知
    return
  end

  local sig = table.concat({
    tostring(r.id or ""), r.state, tostring(r.title or ""), tostring(r.msg or ""),
  }, "|")
  if last[ctx.block_id] == sig then return end

  -- 只有锁屏才算离开电脑
  local locked = is_locked()
  if locked == nil then
    rex.log("skip bark: lock state unknown")
    last[ctx.block_id] = sig
    return
  end
  if not locked then
    rex.log(("skip bark: screen unlocked state=%s"):format(r.state))
    last[ctx.block_id] = sig
    return
  end

  local label = pane_title(r)
  local body  = (r.msg and r.msg ~= "") and r.msg or r.state
  local prefix = (r.state == "done") and "完成"
              or (r.state == "blocked") and "等待"
              or "出错"
  local level = (r.state == "blocked") and "timeSensitive" or "active"

  last[ctx.block_id] = sig
  send("Rex · " .. prefix .. " · " .. label, body, level)
end)
```

脚本里的几个关键点：

- **只处理三类状态** — `done`、`blocked`、`error`，`working` 会清空去重标记
- **锁屏判定** — 读 `IOConsoleLocked`，不锁屏直接跳过，避免坐在电脑前看文档也被判为离开
- **fail-closed** — 读不到锁屏状态就不发，宁可漏报也不误报
- **去重** — 同一 block 同一状态只发一次，新一轮开始后重置
- **pane 标题** — 通过 `rex.block.call` 取 terminal title，原样使用（包含 omp 的 `π`、转圈符等前缀）

### 2.4 用 LaunchAgent 常驻

脚本本身不会自己启动，用 LaunchAgent 让它登录即跑、断开重连。

`~/Library/LaunchAgents/com.example.rex-bark.plist`：

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN"
  "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>Label</key>
  <string>com.example.rex-bark</string>
  <key>ProgramArguments</key>
  <array>
    <string>/opt/homebrew/bin/rex</string>
    <string>do</string>
    <string>/Users/<you>/.config/rex/notify.lua</string>
    <string>--all</string>
  </array>
  <key>RunAtLoad</key>
  <true/>
  <key>KeepAlive</key>
  <true/>
  <key>ThrottleInterval</key>
  <integer>30</integer>
  <key>StandardOutPath</key>
  <string>/tmp/rex-bark.log</string>
  <key>StandardErrorPath</key>
  <string>/tmp/rex-bark.log</string>
  <key>EnvironmentVariables</key>
  <dict>
    <key>PATH</key>
    <string>/opt/homebrew/bin:/usr/bin:/bin:/usr/sbin:/sbin</string>
  </dict>
</dict>
</plist>
```

路径要按实际修改：

- `rex` 的位置用 `which rex` 确认，Homebrew Apple Silicon 一般是 `/opt/homebrew/bin/rex`
- 脚本路径必须是绝对路径，plist 不展开 `~`

启动并检查：

```bash
launchctl bootstrap gui/$(id -u) ~/Library/LaunchAgents/com.example.rex-bark.plist
launchctl print gui/$(id -u)/com.example.rex-bark | grep -E 'state =|pid ='
tail -f /tmp/rex-bark.log
```

日志里出现下面这行就说明监听正常：

```text
listening: 1 handler, every session; Ctrl-C to stop
```

### 2.5 验证

**电脑前（未锁屏）**：日志应该是：

```text
info: skip bark: screen unlocked state=done
```

手机不应该响。

**锁屏后**：在任意 Rex pane 里执行一个延迟事件，然后立刻锁屏：

```bash
sleep 20; printf '\033]7501;state=done:app=omp:title=%s:msg=%s\033\\' \
  "$(printf '锁屏测试' | base64)" "$(printf '完成通知' | base64)" > /dev/tty
```

20 秒后手机应收到 `Rex · 完成 · 锁屏测试`，日志里出现：

```text
info: bark code=0 title=Rex · 完成 · 锁屏测试
```

### 2.6 换成 ntfy

不想用 Bark 的话，保留 `rex.on` 和锁屏逻辑，把 `send` 换成 ntfy：

```lua
local NTFY_URL = "https://ntfy.sh/<你的随机topic>"

local function send(title, body, level)
  rex.exec({
    "curl", "-fsS", "-m", "8",
    "-H", "Title: " .. title,
    "-H", "Priority: " .. ((level == "timeSensitive") and "high" or "default"),
    "-H", "Tags: robot",
    "-d", body,
    NTFY_URL,
  }, { timeout = 10 })
end
```

iPhone 装 ntfy，订阅同一个 topic 即可。注意公共 ntfy.sh 的 topic 等于密码，务必用长随机串；更稳妥的做法是自建 ntfy。

---

## 三、点击通知打开 Rex（可选）

### 3.1 先说可行性

“收到通知自动打开 Rex”在 iOS 上做不到：

- 快捷指令的个人自动化触发条件只有时间、闹钟、睡眠、邮件、信息、App、Wi-Fi、蓝牙、专注模式、NFC、充电器、电量等，**没有“收到通知”这一项**
- 第三方 App 的通知内容不对快捷指令开放，也无法按标题过滤后启动别的 App

能做到的是**点击通知后跳转**，Bark 的 `url` 参数就是干这个的。

### 3.2 配置方式

先建一个快捷指令：

1. 打开“快捷指令”，新建一个快捷指令
2. 添加操作“打开 App”，选择 Rex
3. 命名为 `OpenRex`（用英文名，避免 URL 编码问题）

然后修改 `notify.lua` 顶部：

```lua
local SHORTCUT = "OpenRex"
```

脚本会自动在 Bark payload 里加上：

```text
shortcuts://run-shortcut?name=OpenRex
```

之后点击 Bark 通知，会运行这个快捷指令并打开 Rex。

不需要按标题是否包含 Rex 来过滤：这套脚本只给 Rex 事件发推送，带 `url` 的也只有这些通知。

如果 Rex 以后提供自己的 URL Scheme，把 `payload.url` 直接换成对应 scheme 即可，连快捷指令都省了。

---

## 四、踩过的坑

### 4.1 LaunchAgent 的 PATH 缺 `/usr/sbin`

最开始脚本用 `ioreg` 读取空闲时间，LaunchAgent 里只配了：

```text
PATH=/opt/homebrew/bin:/usr/bin:/bin
```

`ioreg` 实际在 `/usr/sbin/ioreg`，导致命令找不到，锁屏/空闲状态一直是 `nil`。当时的逻辑是“状态未知就当作离开”，结果在电脑前也每条都推，手机上被轰炸。

两个修正：

- 脚本里用绝对路径 `/usr/sbin/ioreg`，不依赖 PATH
- plist 的 PATH 补上 `/usr/sbin:/sbin`
- 状态未知时改为跳过（fail-closed），并把原因写进日志

排查时直接看日志：如果只有 `bark code=...` 没有任何 `skip bark`，说明本机的判定根本没生效。

### 4.2 空闲时间不等于离开

最初用键鼠空闲 180 秒作为“离开”的判据，问题是在电脑前看文档、开会超过 3 分钟就会被误判，通知照发。

改成锁屏判定后行为明确：

- 锁屏 = 离开，立刻推送（不用等 3 分钟）
- 不锁屏 = 在电脑前，静默

代价是人走了但没锁屏时不会推送。如果需要，可以加“锁屏或空闲超过 10 分钟”的兜底，但默认不建议，误报更烦人。

### 4.3 omp 默认就开了 Program Status

`terminal.programStatus` 默认是 `true`，所以 Rex 无需额外配置就能收到状态。如果你之前把它关了，记得打开：

```bash
omp config get terminal.programStatus
omp config set terminal.programStatus true
```

### 4.4 Bark 内容会让官方服务器可见

Bark 官方服务器会处理通知内容。任务标题、提问文本可能包含项目信息，介意的话自建 bark-server 或 ntfy，或者只推 `done` 和通用文案，不推具体消息。

---

## 五、最终检查清单

- `omp config get ask.notify`、`completion.notify` 确认没有和 Rex 重复
- 自定义扩展里的 `notifyMacOS` / `osascript` 调用已注释，并重启了 omp
- Rex > Settings > Notifications > Program Activity 已开启 tab 指示和系统通知
- `rex do ~/.config/rex/notify.lua --all` 常驻运行，日志有 `listening`
- 未锁屏时触发事件，日志是 `skip bark: screen unlocked`，手机不响
- 锁屏后触发事件，手机收到带 pane 标题的通知
- 可选：快捷指令 `OpenRex` 建好，点击 Bark 通知能打开 Rex

---

## 小结

这套方案的分工很清晰：

- **Rex 负责电脑端** — OSC 7501 原生状态，tab 指示、Dock 角标、macOS 通知都由它统一处理，不需要自己写 omp 通知
- **Bark 负责手机端** — Rex 暂无 iOS 推送，用一段 Lua 脚本把 `done/blocked/error` 桥接出去，锁屏才发
- **快捷指令只做点击跳转** — 自动打开在 iOS 上不可行，不要在这上面浪费时间

整套东西没有额外服务、没有模型调用，只有一个 LaunchAgent 和一个 Lua 脚本。真正需要注意的是两个坑：LaunchAgent 的 PATH，以及“空闲”和“离开”不是一回事。
---

## 关系

- **上层索引**：[index](../index.md)
- **依赖**：[OMP](../../10_交互层-Agent 产品与工具/CLI+TUI/OMP/OMP.md)
- **相关实践**：[工作日志自动汇总](../../40_场景实战/自动化/工作日志自动汇总.md)
- **相关实践**：[使用经验沉淀](../../10_交互层-Agent 产品与工具/CLI+TUI/OMP/使用经验沉淀.md)
