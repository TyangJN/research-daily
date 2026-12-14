# 方向：RUA

**标题里的写法。** RUA（让通用大模型控制机器人）

**范围。** RUA = Robot-Use Agent：通用大模型在机器人执行任务的过程中，通过工具调用或写代码来控制它，做法类似让大模型操作电脑。
- 收：这样控制机器人的系统；为这件事专门训练的模型；评测它的基准；研究它的行为和安全的论文。标题里不一定写 RUA，例如 CARIO、Kinex。
- 判断办法：看执行任务时由谁决定下一步动作。由大模型决定，或者由大模型写的程序决定，VLA（视觉-语言-动作模型）只是它调用的工具，收。由 VLA 或别的策略决定，大模型只在旁边监视、给参考、造数据、改训练代码或改权重，不收。
- 也不收：只做导航、自动驾驶、无人机调度的；机器人世界模型；大模型只做高层任务规划、不管怎么执行的。

**大方向。** 每天都用这四个，各回答一个问题：
- 减少耗时和开销：怎么让它更快、更省？
- 做更难的操作：它现在做不了的动作，怎么让它能做？
- 从经验里改进：试出来的办法，怎么留到下一次、用到别的机器人上？
- 测试能力和安全：它到底做得怎么样，靠不靠得住？

四个都放不下的论文连续出现，再加新方向，并告诉用户。

**arXiv 查询**（接口和日期写法见 SKILL.md 的「怎么查」）
- 主查询：`abs:"robot-use" OR ti:"robot-use" OR abs:"robot use agent"`。会误配到「the robot uses……」，逐条看摘要。
- 补充，用来找没写 robot-use 的：`(abs:"coding agent" OR abs:"coding agents") AND cat:cs.RO`、`abs:"recursive self-improvement" AND cat:cs.RO`、`abs:harness AND cat:cs.RO`、`abs:"code-as-policies" AND cat:cs.RO`、`(abs:agentic OR abs:agent) AND (abs:LLM OR abs:VLM) AND cat:cs.RO`。这几条不能省：2026年12月7日到10日，主查询只找到 13 篇，加上补充又找到十几篇范围内的。

**博客和报告。** `python3 -I scripts/blogs.py <日期> rua`。常有的来源：Anthropic 对齐博客、FastRUA、Skild、Physical Intelligence。具身公司的博客多半讲 VLA，按上面的「判断办法」分。

**X。** `"robot-use" since:<日期> min_faves:5`（热门）和 `"robot-use" agent since:<日期>`（最新）。帖子里常有作者刚发布、但 arXiv 编号更早的论文，例如 RoboVerify，用户没看过就收。

**小红书。** 「Robot-Use Agent」「RUA 机器人」。多数是旧论文的解读，有新论文再记。

**重名。** RoboEscape 有两篇（2612.14646、2612.02012）；FlashRUA（2612.13580）和 Fast-RUA（2612.06021）是两篇不同的论文。
