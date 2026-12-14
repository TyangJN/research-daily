# research-daily：每日科研调研

一个 Claude Code skill。每天看几个研究方向新出的论文和讨论，挑出值得细看的几篇，读完原文后写成短文，发到 Discord。

目标是两件事：知道大家在做什么；偶尔找到一个大家还没做透的点。所以重点在过滤，不在多。

## 它每天做什么

1. 看你昨天给哪几篇点了 ⭐，把它们放进单独的频道。
2. 搜 arXiv、X、小红书，按每个方向定好的范围决定收不收。
3. 把论文归到几个粗的大方向，每个方向写一句大家在解决什么问题。
4. 挑选。先问「读完它，我对这个方向的哪个看法会变」，答不上来就不细写。篇数不规定；同一个方向里说同一件事的只写一篇，不同方向互不影响。
5. 读全文，每篇写四段：问题、做法、结果、不足。每个数字都要能在原文里找到。
6. 存成文件，发到 Discord，更新目录。

## Discord 上长什么样

- **调研帖**：一个方向一个月一个，里面只有每天的几句总结和细写的论文。
- **目录帖**：一个月一个，只有论文名和跳转链接。
- **挑中的点**：单独一个频道，只放你点过 ⭐ 的。

不用 Discord 也可以，只存文件。

## 怎么用

```bash
git clone https://github.com/TyangJN/research-daily.git ~/.claude/skills/research-daily
cd ~/.claude/skills/research-daily
cp config.example.md config.md
```

1. 填 `config.md`：文件存在哪、跑哪些方向、Discord 的频道 ID。
2. 在 `topics/` 里留下你要的方向。加新方向就复制 `_template.md`，或者直接对 Claude 说「加一个方向：……」。
3. 在 Claude Code 里说「写今天的调研」。
4. 想每天自动跑，就让 Claude 建一个定时任务。arXiv 在北京时间周一到周五早上 9 点左右放新论文（美国夏令时是 8 点），定在这之后。

需要：能联网的 Claude Code。发 Discord 需要一个能调用 Discord API 的工具，我用的是 Zapier 连接器。X 和小红书要在自己的电脑上登录后才能搜，没有登录就只用 arXiv。

## 文件

| 文件 | 内容 |
| --- | --- |
| `SKILL.md` | 完整流程：怎么查、怎么挑、怎么写、怎么发、怎么自查 |
| `topics/` | 每个方向的范围、大方向、搜索词。现有 RUA（让通用大模型控制机器人）、多智能体博弈、多智能体社会模拟 |
| `examples/` | 一整期的样例 |
| `config.example.md` | 配置模板 |

`config.md` 和 `picks.md`（你挑过什么）只留在本机，已经写进 `.gitignore`。

## 加一个方向要写什么

收什么、不收什么；三四个大方向，每个是一个过一个月仍然有人在做的问题；几条 arXiv 查询。可以照着 `topics/game.md` 写。
