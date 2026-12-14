# Direction: game agents

**In the title.** Game agents (language models that design and build games, play characters in them, or play and test them)

**Scope.**
- In: models that design mechanics, levels or stories, or build a playable game from scratch; models as NPCs (characters run by the game) that talk to players, remember and decide; models that play video games or test them in place of people; how real players respond to any of this.
- Out: board games treated purely as maths, reinforcement learning without a language model unless it is about NPCs or playtesting, video models whose output cannot be played, and work on rendering or animation alone.
- Next to other directions: if the point is how models compete, negotiate or deceive (Werewolf, Diplomacy), it belongs to game theory; if the point is whether the result resembles a real society, it belongs to social simulation. Write each item up once.

**Main questions.**
- Designing and building games: can a model make a game that is fun, and how do we tell?
- Playing a character: can a model as an NPC remember, stay consistent and still be interesting to the player?
- Playing and testing: how well do models play, and can they test a game the way people do?

**arXiv queries** (L stands for `(abs:LLM OR abs:LLMs OR abs:"language model" OR abs:"language models" OR abs:"vision-language" OR abs:agents)`)
- `(abs:NPC OR abs:NPCs OR abs:"non-player character" OR abs:"non-player characters" OR abs:"game characters" OR abs:"interactive fiction" OR abs:"interactive narrative" OR abs:"interactive storytelling") AND L`
- `(abs:"game design" OR abs:"game generation" OR abs:"game development" OR abs:"level design" OR abs:"level generation" OR abs:"playable games" OR abs:"game engine" OR abs:playtesting) AND L`
- `(abs:"video games" OR abs:"video game" OR abs:"game agents" OR abs:"game agent" OR abs:"game-playing" OR abs:Minecraft OR abs:Pokemon OR abs:"text-based games" OR abs:"open-world games") AND L`
- `(abs:gameplay OR abs:"player experience" OR abs:"role-playing game" OR abs:"role-playing games" OR abs:"game developers" OR abs:gamers OR abs:"AI teammate" OR abs:"AI companion" OR abs:Roblox OR abs:Godot OR abs:"Unreal Engine") AND L`

Run all four. Tried on 17 November to 14 December 2026: the first three returned 72 papers, 33 of them in scope; the fourth added 12 more, including the one on an AI teammate in a live game, the most relevant paper of the month. Expect about 12 in-scope papers a week. Common false matches: video world models, 3D modelling, robot simulation, hardware and security. Papers about NPCs are rare, only 3 in four weeks, so look out for them. All four together missed 3 (GameSWE, on mods for real games, for one); X and Xiaohongshu catch those.

**Blogs and reports.** `python3 -I scripts/blogs.py <date> game_agent`. Often useful: Sony AI, Inworld, Togelius, Hao AI Lab, Google DeepMind. These show no dates, so the script cannot read them; open them in a browser once a week: Ubisoft La Forge (https://www.ubisoft.com/en-us/studio/laforge/news), modl.ai (https://modl.ai/insights), Roblox (https://about.roblox.com/newsroom).

**X.** `(LLM OR agent) NPC game since:<date> min_faves:20`; `"game design" (LLM OR agents) arxiv since:<date>`; `(LLM OR agents) playtesting since:<date>`.

**Xiaohongshu.** "大模型 NPC", "AI 游戏 智能体 论文".
