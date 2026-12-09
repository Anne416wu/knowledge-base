---
slug: practice/scheduling/my-cron
title: "my-cron：macOS 定时任务的统一视图与一键操作"
tags:
  - 层/P
  - 家族/macOS
  - 类型/工具
---

# my-cron：macOS 定时任务的统一视图与一键操作

自动化跑起来之后，定时任务会越积越多：有的配在 crontab，有的挂在 launchd，各自的触发时间、日志位置、启停命令都记在脑子里。任务少的时候还好，一旦超过两三个就会出现几个问题：

- 状态不可见——任务有没有在跑、上次是成功还是失败、下次几点触发，全靠现查 `launchctl print` 和 `crontab -l`
- 机制割裂——crontab 和 launchd 是两套体系，命令不通用，记混了容易敲错
- 日志分散——每个任务的日志路径都不一样，排查要看日志得先回忆它写哪了
- 清单会过期——早期版本靠一份写死的任务清单（`TASK_DEFS`）来列任务，`crontab -r` 清表、或换个地方新建任务之后，清单和现实就对不上了，界面上显示"缺失"，实际却没丢

---

## 方案：扫描真实状态，不维护清单

my-cron 是单文件 Python（约 580 行），只用标准库，把 launchd 和 crontab 统一成同一个任务模型：

- 自动发现——直接扫描 `~/Library/LaunchAgents`、`/Library/LaunchAgents`、`/Library/LaunchDaemons` 三个目录和 `crontab -l`，系统里有什么就显示什么
- 统一视图——任务名、类型、调度、下次运行、状态（running / 退出码 / 已禁用 / 未加载）
- 一键操作——立即运行、启用、禁用、查看日志；系统级任务自动降为只读
- 双入口——终端 CLI 是默认入口，`my-cron gui` 或双击 `.command` 进图形界面

三个文件：

- `~/bin/yhgl-task-manager.py` — 实现文件（唯一有逻辑的文件）
- `~/bin/my-cron` — CLI 入口 wrapper
- `~/bin/my-cron.command` — 双击打开 GUI 的启动器

### 解决的三个问题

- 状态实时读取，不靠猜——launchd 读 `launchctl print`（state + last exit code），cron 直接解析 `crontab -l`，禁用态有可识别的标记
- 启停安全——crontab 整表改写前先备份，禁用行加 `# [task-manager disabled]` 前缀，启用时精确剥离还原；launchd 走 `bootout` + `disable` / `enable` + `bootstrap`
- 日志内聚——日志路径从 plist 的 `StandardOutPath` / `StandardErrorPath` 直接读，不再写死配置

---

## 安装

把文件放进 `~/bin` 并加执行权限：

```
mkdir -p ~/bin
chmod +x ~/bin/my-cron ~/bin/my-cron.command
```

确认 `~/bin` 在 PATH 里，之后直接敲 `my-cron` 就行。

---

## 使用

### CLI

```
my-cron               列出全部定时任务（按来源分组）
my-cron run <任务>    立即运行
my-cron enable <任务> 启用任务
my-cron disable <任务> 禁用任务
my-cron log <任务> [N] 查看日志尾部 N 行（默认 60）
my-cron gui           启动图形界面
my-cron help          查看帮助
```

任务名支持三档匹配：旧别名（`nrvis` / `omp` / `aigc`）、label 全名、唯一前缀（比如 `my-cron log om` 就是看 omp 日报的日志）。

实际效果（分组行 + 末尾统计）：

```
──── 用户LaunchAgent ────
com.omp.daily-report                launchd 每天 17:15    下次=11-11 17:15  状态=not
com.qinxuanwu.aigc-stats            launchd 每周五 17:00   下次=11-13 17:00  状态=not
com.yhgl.nrvis-sync                 launchd 每天 15:00    下次=11-11 15:00  状态=not
com.google.GoogleUpdater.wake       launchd 每 3600s      下次=-            状态=not

──── 系统LaunchAgent ────
com.sogou.SogouServices             launchd 每 3s         下次=-            状态=running

──── 系统守护Daemon ────
com.adobe.fpsaud                    launchd 每 3600s      下次=-            状态=未加载

共 9 个定时任务: 用户LaunchAgent 7 · 系统LaunchAgent 1 · 系统守护Daemon 1
```

"下次运行"是本地根据日历字段算出的最近一次触发时间，不用等 launchd 自己报告；周期型任务（`StartInterval`）无法精确推算，显示 `-`。

### GUI

`my-cron gui`（或双击 `my-cron.command`）：

- 表格五列：名称 / 类型 / 调度 / 下次运行 / 状态，按来源插入加粗的分类行
- 底部按钮：立即运行、启用、禁用、查看日志、刷新
- 日志在应用内弹出深色终端视图，tail 60 行

### 加新任务

不需要改代码。把 plist 放进 `~/Library/LaunchAgents`，或往 crontab 加一行，`my-cron` 下次刷新就会自动带出来。

---

## 实现要点

### 扫描与分类

三类 launchd 目录统一走一个扫描函数，只有带调度字段的才算"定时任务"：

- `StartCalendarInterval` —— 日历型，支持 `Hour` / `Minute` / `Weekday`，也兼容数组写法（取第一个）
- `StartInterval` —— 周期型，显示为"每 3600s"
- 两者都没有 —— 常驻服务（`KeepAlive` / `RunAtLoad`），直接跳过，否则几十个后台守护会把列表刷满

crontab 则逐行解析：跳过空行和注释行，按 `分 时 日 月 周 命令` 取出调度和命令，命令首段作为任务名。

### 统一任务模型

每个任务产出同一份结构（`name` / `category` / `type` / `schedule` / `spec` / `state` / `logs` / `manageable`），渲染层不关心来源差异。

两个易错映射：

- launchd 的 `Weekday` 字段 0 和 7 都是周日，cron 的 dow 0 也是周日，转 Python 的 `weekday`（0=周一）要各写各的映射
- launchd 状态没加载时再查 `launchctl print-disabled`，区分"已禁用"和"未加载"

### 列表与索引的对应

GUI 插入分类行之后，树的第 N 行不再等于任务数组的第 N 项。解决办法是显式指定 iid：任务行用 `task-<idx>`，分类行用 `cat-<idx>`，选中时按 iid 前缀判断，分类行直接忽略。

### 只读保护

系统级任务（`/Library/LaunchAgents`、`/Library/LaunchDaemons`）普通用户无权启停，标记 `manageable=False`。选中后提示"系统任务只读"，而不是执行一次注定失败的 `launchctl`。

### GUI 为什么单独走 Homebrew Python

系统自带 `python3` 链接的是 Xcode 的 Tk 8.5，在 macOS 上有渲染缺陷——窗口能出来但内容一片空白。Homebrew 的默认 python3.13 又没编译 `_tkinter`。

处理方式：`brew install python-tk`（装到 python3.15，Tk 9.1），入口脚本按子命令分流——GUI 用带 Tk 的解释器，CLI 仍用系统 Python（启动更快）：

```bash
if [ "$1" = "gui" ]; then
    exec /opt/homebrew/bin/python3.15 /path/to/manager.py gui
fi
exec /usr/bin/python3 /path/to/manager.py "$@"
```

---

## macOS 上的几个坑

- **TCC 读写权限不是一回事**：受保护目录（`~/Downloads`、`~/Desktop`、`~/Documents`）里，读取决于解释器——系统 stub 的 `python3` 直接被拒（`Operation not permitted`），Homebrew Python 可读；但**写一律拒绝**（`Read-only file system`），即使是桌面会话里的 LaunchAgent 也一样。所以定时任务的输出统一放 `~/Library/Logs/` 之类无保护路径，仓库目录只读。
- **cron 拿不到登录钥匙串**：cron 由系统 launchd 拉起，不在用户 GUI 会话（Aqua session），任何凭据存在 keychain 的 CLI 都会失败。需要凭据的用户级任务必须用 LaunchAgent。AIGC 统计最初就是从 cron 迁过来的。
- **launchd 用的是系统 `/bin/bash` 3.2.57**：不支持 `declare -A` 关联数组，脚本要按 bash 3.2 兼容写法，不能在只在自己终端的 bash 5.x 里测过就算了。
- **`.command` 双击启动器容易漏改**：GUI 换解释器时，CLI wrapper 和 `.command` 两处都要同步，否则双击依旧白屏。

---

## 写在最后

工具本身很小，价值在于把"记在脑子里的定时任务状态"变成一条命令，并且**永远不需要维护清单**——系统里真实的 plist 和 crontab 行就是唯一事实来源。

关于 cron 与 launchd 的选择依据、TCC / 钥匙串的排查路径，另有一篇更完整的故障分析：`mac-scheduled-tasks.md`。
---

## 关系

- **上层索引**：[实践索引](../index.md)
- **基础**：[macOS 定时任务排查](macOS 定时任务排查.md)
- **相关实践**：[工作日志自动化](../Pi-OMP/工作日志自动化.md)
