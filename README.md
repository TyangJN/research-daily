# research-daily：每日科研调研

中文 | [English](README.en.md)

一个 Claude Code skill。每天看几个研究方向新出的论文、公司和研究者的博客与报告、社交平台上的讨论，挑出值得细看的几篇，读完原文后写成短文，发到 Discord。

目标是两件事：知道大家在做什么；偶尔找到一个大家还没做透的点。所以重点在过滤，不在多。

## 例子

12月14日发到 Discord 的一期，开头是当天的总结，下面每篇一条：

<img src="images/daily-post.png" width="640" alt="12月14日的调研：当天总结，以及 Lento 1.0 的问题、做法、结论、不足">

目录只有标题和一句话的结论，点标题跳到细写的那条。带 ⭐ 的是读者挑中的：

<img src="images/index-post.png" width="560" alt="目录：按方向列出的论文和博客">

存在本机的文件更完整，还包括没有细写的论文：[单篇写法和新旧对比](examples/单篇写法.md)，[一整期的样例](examples/2026-12-13_RUA.md)，[博客怎么写](examples/2026-12-14_博客.md)。

## 它每天做什么

1. 看你昨天的 ⭐ 和评论。点过 ⭐ 的放进单独的频道；评论用来改进自己，见下一节。
2. 查 arXiv、博客和报告、X、小红书，按每个方向定好的范围决定收不收。
3. 归到几个粗的大方向，每个方向写一句大家在解决什么问题。
4. 挑选。先问「读完它，我对这个方向的哪个看法会变」，答不上来就不细写。篇数不规定；同一个方向里说同一件事的只写一篇，不同方向互不影响。
5. 读全文，每篇写四段：问题、做法、结论、不足。结论写发现了什么规律、为什么，不堆数字。先讲明白，再缩短。
6. 找一个没读过原文的 agent 试读，让它用自己的话讲一遍。讲不出来就改。
7. 存成文件，发到 Discord，更新目录。

## 它怎么根据评论改进自己

你在每篇下面写评论就行，想到什么写什么。第二天它先处理评论，再写新的：

1. 把评论和原文对一遍。你的理解和原文不一样，说明介绍写得会让人误解；你问的东西介绍里没有，说明漏写了。
2. 改原来那篇介绍，再回你一条：改了哪里，原文是怎么说的，还有一两件你可能没注意到的事。
3. 把这次的毛病记成一条规矩。同一类毛病再次出现，才改 `SKILL.md`，一天最多改一条。改得不好，可以单独撤回那一次。

它不会只按你的喜好推荐。和你挑中的点有关的，最多占一半；每期还会专门找一篇和你的看法相反，或者你从没评论过的方向里的。

## 博客和报告

很多新结果只发在博客上，arXiv 里查不到。`blogs.txt` 里列了每天要看的来源，有 Anthropic、OpenAI、Google DeepMind、METR、Sakana AI、Free Systems、AI Village，以及几家机器人公司和实验室。加一个来源就加一行。

```bash
python3 scripts/blogs.py 2026-12-07 game
```

这条命令列出各个来源从那天起发的标题、日期和网址，只用 Python 自带的库。产品发布、客户案例、招聘不收。

## Discord 上怎么放

- **调研帖**：一个方向一个月一个，里面只有每天的几句总结和细写的内容。
- **目录帖**：一个月一个，只有标题和跳转链接。
- **挑中的点**：单独一个频道，只放你点过 ⭐ 的。

也可以再开一个英文论坛，摆法相同，每条和中文一一对应。译完用 `scripts/compare_numbers.py` 核对两边的数字。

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

需要：能联网的 Claude Code。发 Discord 用你自己的机器人，见下一节；不用 Discord 就只存文件。X 和小红书要在自己的电脑上登录后才能搜，没有登录就只用 arXiv 和博客。

## 建一个 Discord 机器人

免费。密钥存在 macOS 钥匙串里，不写进文件，也不用给 Claude 看。

1. 在 [Discord 开发者页面](https://discord.com/developers/applications) 点「New Application」，起个名字。
2. 左边点「Bot」，打开「Message Content Intent」并保存，这样它才读得到你写的评论。
3. 点「Reset Token」，复制密钥。在终端里运行 `security add-generic-password -U -a bot -s research-daily-discord -w`，它会问两次，都粘贴密钥。
4. 把论坛和频道的 ID 写进 `config.md` 的「机器人能动的地方」。
5. 运行 `python3 -I scripts/discord.py invite`，点开它给的链接，选你的服务器。私密频道要另外在频道权限里加上机器人。
6. 运行 `python3 -I scripts/discord.py check`，看它能不能用。

它只碰你写明的那几个频道，没有删除功能。

## 文件

| 文件 | 内容 |
| --- | --- |
| `SKILL.md` | 完整流程：怎么查、怎么挑、怎么写、怎么发、怎么自查 |
| `topics/` | 每个方向的范围、大方向、搜索词。现有 RUA（让通用大模型控制机器人）、多智能体博弈、多智能体社会模拟、游戏智能体 |
| `blogs.txt`、`scripts/blogs.py` | 每天要看的博客来源，以及列出新内容的小程序 |
| `scripts/discord.py` | 用你自己的机器人读写 Discord |
| `scripts/compare_numbers.py` | 核对中英文两份稿子的数字 |
| `examples/` | 样例 |
| `config.example.md` | 配置模板 |
| `en/` | 英文版的流程、方向页、配置模板和样例 |

`config.md`、`picks.md`（你挑过什么）和 `lessons.md`（哪些写法让你误解过）只留在本机，已经写进 `.gitignore`。

## 加一个方向要写什么

收什么、不收什么；三四个大方向，每个是一个过一个月仍然有人在做的问题；几条 arXiv 查询；常发相关博客的来源。可以照着 `topics/game.md` 写。
