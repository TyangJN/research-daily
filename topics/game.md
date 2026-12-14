# 方向：多智能体博弈

**标题里的写法。** 多智能体博弈（几个大模型各有各的利益或信息时，怎么竞争、谈判、合作）

**范围。**
- 收：大模型作为其中一方，和别的大模型、别的算法或人打交道，各方的利益或信息不一样；研究它怎么选择、会不会合谋、怎么谈判、怎么合作、会不会欺骗；给这种场合设计规则；评测这些能力的基准。
- 不收：只把博弈论当训练技巧用（例如用自我对弈训练一个模型做题）；多个智能体目标完全一样、只是分工写代码的；没有大模型的纯博弈论；攻防安全里的「欺骗」。

**大方向。**
- 竞争和合谋：大模型之间会不会一起抬价、串通，管不管得住？
- 谈判和说服：大模型怎么谈，怎么判断谈得好不好？
- 合作：要靠别人才能做成的事，它们能不能配合好？
- 设计规则：怎么定规则，让参与的各方说真话、守规矩更划算？

**arXiv 查询**（L 指 `(abs:LLM OR abs:LLMs OR abs:"language model" OR abs:"language models")`）
- `(abs:"game theory" OR abs:"game-theoretic" OR abs:"Nash equilibrium" OR abs:"Nash equilibria" OR abs:"mechanism design" OR abs:auction OR abs:collusion) AND L`
- `(abs:negotiation OR abs:negotiate OR abs:bargaining OR abs:Diplomacy OR abs:"social dilemma" OR abs:"social dilemmas" OR abs:"public goods" OR abs:"prisoner" OR abs:Werewolf OR abs:deception) AND L`
- `(abs:"strategic reasoning" OR abs:"strategic interaction" OR abs:"repeated games" OR abs:"cooperation") AND L AND (abs:"multi-agent" OR abs:agents)`

2026年12月7日到11日，三条合起来 13 篇，范围内 7 篇。

**博客和报告。** `python3 -I scripts/blogs.py <日期> game`。常有的来源：Anthropic 研究和对齐博客、Free Systems（研究 AI 和政治经济的 Stanford 学者）、METR、Sakana AI、Andon Labs、Cooperative AI Foundation。

**X。** `LLM agents "game theory" since:<日期>`；`"multi-agent" (blog OR report) since:<日期> min_faves:80`；`(LLM OR agents) (negotiation OR collusion OR "Nash") arxiv since:<日期>`。

**小红书。** 「大模型 博弈论 智能体」。

**重名。** 发现了再补。
