---
slug: practice/scheduling/macos-cron
title: "macOS 定时任务为什么“不执行”：从 cron 到 launchd 的完整排查"
tags:
  - 层/P
  - 家族/macOS
  - 类型/排障
---

# macOS 定时任务为什么"不执行"：从 cron 到 launchd 的完整排查与统一管理

## 背景

团队里越来越多的自动化任务跑在 Mac 上：代码统计、数据同步、日报生成。它们分散在两种机制里——老的 `crontab` 和 macOS 原生的 `launchd`。平时看起来都正常，一到"该出数据的时候没出数据"，排查就开始靠猜：

- `crontab -l` 里明明有行，到点就是没反应
- 手动跑一遍完全正常，定时跑就是失败
- 日志文件停在几周前，没有任何报错

本文记录一次真实的排查全过程：三个层层嵌套的坑、一个容易被误判的细节，以及事后对"任务可见性"的处理。工具本身的实现另文展开。

---

## 一、先别怀疑 cron"没执行"

第一反应往往是 cron 服务挂了。实际验证方法很简单：加一个不带任何特殊字符的探针。

```text
* * * * * /bin/echo ALIVE >> /tmp/cron_alive.log
```

一分钟内看到 `ALIVE` 写入，就说明 cron 服务本身正常，任务确实被拉起了，问题在后面。

> 踩坑提示：探针里如果带 `%`（比如 `date +%H:%M`），在 crontab 中必须写成 `\%`。crontab 会把未转义的 `%` 之后的内容当作标准输入丢弃，命令直接变成残缺的非法语法——看起来就像"cron 没执行"。我第一次就因此误判了半小时。

确认 cron 正常后，依次验证后续环节，每一步都能独立证伪：

1. 命令里的日期参数是否正确展开
2. cron 的环境变量（`PATH` 极简，通常只有 `/usr/bin:/bin:/usr/sbin:/sbin`）
3. 解释器能否访问目标文件
4. 程序依赖的外部 CLI 能否正常工作

---

## 二、第一个坑：解释器被 TCC 拦住

日志里出现的是这条：

```text
/usr/bin/python3: can't open file 'script.py': [Errno 1] Operation not permitted
```

文件明明存在，权限也是 `644`，却报 `Operation not permitted`。这不是文件权限（`chmod`），而是 macOS 的 **TCC**（Transparency, Consent, and Control）——`~/Downloads`、`~/Desktop`、`~/Documents` 属于受保护目录，进程访问需要用户授权。

关键差异在于**用哪个解释器**：

- `/usr/bin/python3`（本质是 Xcode 的 Python stub）——在非 GUI 会话下读取 `~/Downloads` 直接被拒
- `/opt/homebrew/bin/python3.13`——同样路径、同样进程上下文，读取正常

所以在定时任务里，不要用系统自带的 `python3`，显式写 Homebrew 的绝对路径。

---

## 三、第二个坑：cron 拿不到钥匙串

统计跑完了，推送失败：

```text
keychain not initialized: The keychain master key may have been cleaned up
```

原因是 `cron` 由系统 `launchd` 以 root 身份拉起，**不属于用户的 GUI 会话（Aqua session）**，因此无法访问已解锁的登录钥匙串。任何把凭据存在 keychain 的工具（本文场景是 `lark-cli` 的 appSecret）在 cron 下都会失败。

这不是配置错误，是架构限制：**登录钥匙串只在图形会话解锁后可读**。

---

## 四、第三个坑：换到 launchd 后写不了文件

结论很明确——macOS 上跑需要凭据的用户级定时任务，应该用 **LaunchAgent**（`gui/$UID` 会话域），而不是 cron。

配置文件放在 `~/Library/LaunchAgents/`，用 `StartCalendarInterval` 描述日历计划：

```text
Weekday = 5        # 周五
Hour = 17
Minute = 0
```

加载与触发：

```text
launchctl bootstrap gui/$(id -u) ~/Library/LaunchAgents/com.example.task.plist
launchctl kickstart gui/$(id -u)/com.example.task
```

换成 LaunchAgent 后钥匙串可以访问了，但冒出新问题：

```text
OSError: [Errno 30] Read-only file system: 'temp_patches'
```

TCC 对受保护目录的限制是分操作类型的：**读放行，写仍然拒绝**。即使是用户 GUI 会话里的进程，往 `~/Downloads` 写文件也要额外授权。

解决办法不是迁走整个工作区，而是**把写入路径换成非受保护目录**。给脚本加一个输出目录参数：

```text
--output-dir /Users/<user>/Library/Logs/<app>
```

临时文件、CSV 报表、运行日志全部落在 `~/Library/Logs/` 下，仓库目录只读不写。改动很小，问题彻底消失。

---

## 五、任务一多，先解决"看得见"

坑踩完之后还有一层现实问题：任务分散在 crontab 和三个 launchd 目录，"我现在有哪些定时任务、下次几点跑、日志在哪"没有统一答案。

一个关键结论是：**不要维护任务清单**。任何写死的清单（哪怕只是 3 条）都会在 `crontab -r`、换个目录新建任务、或者别的工具改动配置之后过期，界面显示"缺失"，其实任务还在。正确做法是扫描系统真实状态：

- `~/Library/LaunchAgents`、`/Library/LaunchAgents`、`/Library/LaunchDaemons` 三个目录的 plist
- `crontab -l` 的全部可执行行

并且按字段区分类型——有 `StartCalendarInterval` 是日历型，只有 `StartInterval` 是周期型（`每 3600s`），两者都没有的是常驻服务，不该混进定时任务列表。

```text
──── 用户LaunchAgent ────
com.example.friday-report    launchd 每周五 17:00   下次=11-13 17:00  状态=not
com.example.vendor-agent     launchd 每 3600s       下次=-            状态=not

──── 系统LaunchAgent ────
com.example.system-agent     launchd 每 3s          下次=-            状态=running
```

按这个思路做出来的小工具是 `my-cron`，安装、用法和实现细节见另一篇：`my-cron.md`。

---

## 六、排查清单

遇到"定时任务没执行"，按这个顺序走，每一步都能独立证伪，避免在错误的层面上反复猜测：

1. **cron/launchd 服务是否活着** — 加无特殊字符探针，看是否有输出
2. **任务是否被触发** — 看日志文件的时间戳，而不是看内容是否存在
3. **参数是否正确展开** — 日期、路径、引号，crontab 里 `%` 必须转义
4. **环境变量** — `PATH` 极简，所有外部命令用绝对路径，或在配置里显式声明 `PATH`
5. **解释器能不能访问文件** — 受保护目录用 Homebrew Python，不用系统 stub
6. **凭据是否可用** — 依赖 keychain 的任务必须跑在 GUI 会话（LaunchAgent），cron 不行
7. **能不能写入** — TCC 下受保护目录只读，输出统一放 `~/Library/Logs/` 之类的非保护路径

---

## 总结

- macOS 上 **cron 与用户图形会话隔离**，拿不到钥匙串，写不了受保护目录；需要凭据的用户级任务用 **LaunchAgent**
- TCC 的读写权限**不是一回事**，读通过不代表能写，输出目录要和仓库目录分离
- 系统的 `python3` 是 Xcode stub，定时任务里一律用 Homebrew 的绝对路径
- 任务管理不要维护清单，**直接扫描真实状态**（plist 字段 + crontab 行），才不会出现"清单里没有就不显示"的盲区
- 排查要逐环节验证，`%` 转义、探针语法这类细节足以让人误判整个服务已挂
---

## 关系

- **上层索引**：[实践索引](../index.md)
- **延伸**：[my-cron](my-cron.md)
- **相关实践**：[工作日志自动化](../Pi-OMP/工作日志自动化.md)
