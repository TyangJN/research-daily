# Direction: multi-agent game theory

**In the title.** Multi-agent game theory (how language models compete, negotiate and cooperate when their interests or information differ)

**Scope.**
- In: a language model as one party dealing with other models, algorithms or people whose interests or information differ; how it chooses, colludes, negotiates, cooperates or deceives; rules designed for such settings; benchmarks of these abilities.
- Out: game theory used only as a training technique, agents with one shared goal that merely split the work, game theory without language models, and "deception" in the security sense.

**Main questions.**
- Competition and collusion: do models raise prices or collude together, and can it be controlled?
- Negotiation and persuasion: how do they negotiate, and how do we tell whether they do it well?
- Cooperation: can they work together on something that needs others?
- Rule design: which rules make honesty pay?

**arXiv queries** (L stands for `(abs:LLM OR abs:LLMs OR abs:"language model" OR abs:"language models")`)
- `(abs:"game theory" OR abs:"game-theoretic" OR abs:"Nash equilibrium" OR abs:"Nash equilibria" OR abs:"mechanism design" OR abs:auction OR abs:collusion) AND L`
- `(abs:negotiation OR abs:negotiate OR abs:bargaining OR abs:Diplomacy OR abs:"social dilemma" OR abs:"social dilemmas" OR abs:"public goods" OR abs:"prisoner" OR abs:Werewolf OR abs:deception) AND L`
- `(abs:"strategic reasoning" OR abs:"strategic interaction" OR abs:"repeated games" OR abs:"cooperation") AND L AND (abs:"multi-agent" OR abs:agents)`

**Blogs and reports.** `python3 -I scripts/blogs.py <date> game`. Often useful: Anthropic's research and alignment blogs, Free Systems, METR, Sakana AI, Andon Labs, the Cooperative AI Foundation.

**X.** `LLM agents "game theory" since:<date>`; `"multi-agent" (blog OR report) since:<date> min_faves:80`; `(LLM OR agents) (negotiation OR collusion OR "Nash") arxiv since:<date>`.

**Xiaohongshu.** "大模型 博弈论 智能体".
