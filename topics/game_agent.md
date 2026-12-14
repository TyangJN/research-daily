# 方向：游戏智能体

**标题里的写法。** 游戏智能体（让大模型设计和制作游戏、当游戏里的角色、玩游戏和试玩）

**范围。**
- 收：让大模型设计玩法、关卡、剧情，或者从头做出一个能玩的游戏；大模型当 NPC（游戏里由程序控制的角色），和玩家说话、记事、做决定；大模型玩电子游戏，或者代替人试玩、找问题；玩家对这些的真实反应。
- 不收：只把棋牌当数学题解的；没有大模型的强化学习打游戏，除非它讲的是 NPC 或试玩；只生成游戏画面、不能玩的视频模型；只讲图形渲染和动作动画的。
- 和别的方向分开：重点是几个大模型怎么竞争、谈判、欺骗的（狼人杀、外交），放多智能体博弈；重点是像不像真实社会的，放多智能体社会模拟。一篇只写一次。

**大方向。**
- 设计和制作游戏：大模型能不能自己做出一个好玩的游戏？怎么判断它好不好玩？
- 当游戏里的角色：大模型当 NPC，能不能记得住事、不说错话，又让玩家觉得有意思？
- 玩游戏和试玩：大模型玩得怎么样？能不能像真人一样试玩，替人找出问题？

**arXiv 查询**（L 指 `(abs:LLM OR abs:LLMs OR abs:"language model" OR abs:"language models" OR abs:"vision-language" OR abs:agents)`）
- `(abs:NPC OR abs:NPCs OR abs:"non-player character" OR abs:"non-player characters" OR abs:"game characters" OR abs:"interactive fiction" OR abs:"interactive narrative" OR abs:"interactive storytelling") AND L`
- `(abs:"game design" OR abs:"game generation" OR abs:"game development" OR abs:"level design" OR abs:"level generation" OR abs:"playable games" OR abs:"game engine" OR abs:playtesting) AND L`
- `(abs:"video games" OR abs:"video game" OR abs:"game agents" OR abs:"game agent" OR abs:"game-playing" OR abs:Minecraft OR abs:Pokemon OR abs:"text-based games" OR abs:"open-world games") AND L`
- `(abs:gameplay OR abs:"player experience" OR abs:"role-playing game" OR abs:"role-playing games" OR abs:"game developers" OR abs:gamers OR abs:"AI teammate" OR abs:"AI companion" OR abs:Roblox OR abs:Godot OR abs:"Unreal Engine") AND L`

四条都要跑。用 11月17日到12月14日试过：前三条一共 72 篇，收进来 33 篇；第四条再多收 12 篇，包括讲 NPC 的那篇 When Agent Responses Shape What Follows，漏了它就漏掉这个月最对口的一篇。每周大约 12 篇能收。常误配到：视频世界模型、三维建模、机器人仿真、硬件和安全类论文。讲 NPC 的很少，四周只有 3 篇，格外留意。四条合起来漏了 3 篇（例如给真实游戏写模组的 GameSWE），靠小红书和 X 补。

**博客和报告。** `python3 -I scripts/blogs.py <日期> game_agent`。常有的来源：Sony AI、Inworld、Togelius（研究游戏 AI 的学者）、Hao AI Lab、Google DeepMind。下面几家的网页没有日期，脚本看不了，每周一用浏览器看一次：Ubisoft La Forge（https://www.ubisoft.com/en-us/studio/laforge/news）、modl.ai（https://modl.ai/insights）、Roblox（https://about.roblox.com/newsroom）。

**X。** `(LLM OR agent) NPC game since:<日期> min_faves:20`；`"game design" (LLM OR agents) arxiv since:<日期>`；`(LLM OR agents) playtesting since:<日期>`。

**小红书。** 「大模型 NPC」「AI 游戏 智能体 论文」。

**重名。** 发现了再补。
