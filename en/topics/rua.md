# Direction: RUA

**In the title.** RUA (general-purpose language models controlling robots)

**Scope.** RUA = Robot-Use Agent: a general-purpose model controls the robot while the task runs, through tool calls or code, much as such models operate a computer.
- In: systems that work this way, models trained for it, benchmarks for it, and studies of its behaviour and safety. The title may not say RUA.
- Test: who decides the next action while the task runs? If it is the language model, or a program it wrote, with a VLA (vision-language-action model) as one of its tools, it is in. If a VLA or another policy decides and the language model only monitors, advises, generates data or edits training code, it is out.
- Also out: navigation only, driving, drone scheduling, robot world models, and high-level planning that ignores execution.

**Main questions.**
- Less time and cost: how can it be faster and cheaper?
- Harder manipulation: how can it do what it cannot do now?
- Learning from experience: how does a solution carry over to the next run or another robot?
- Testing ability and safety: how well does it really do, and can it be trusted?

**arXiv queries.**
- Main: `abs:"robot-use" OR ti:"robot-use" OR abs:"robot use agent"`. It also matches "the robot uses …", so read the abstracts.
- For papers that do not say robot-use: `(abs:"coding agent" OR abs:"coding agents") AND cat:cs.RO`, `abs:"recursive self-improvement" AND cat:cs.RO`, `abs:harness AND cat:cs.RO`, `abs:"code-as-policies" AND cat:cs.RO`, `(abs:agentic OR abs:agent) AND (abs:LLM OR abs:VLM) AND cat:cs.RO`. Do not skip these: they found about half of the papers in scope.

**Blogs and reports.** `python3 -I scripts/blogs.py <date> rua`. Often useful: Anthropic's alignment blog, FastRUA, Skild, Physical Intelligence. Most robotics company posts are about VLAs, so apply the test above.

**X.** `"robot-use" since:<date> min_faves:5` (top) and `"robot-use" agent since:<date>` (latest).

**Xiaohongshu.** "Robot-Use Agent", "RUA 机器人".

**Same names.** There are two papers called RoboEscape (2612.14646, 2612.02012). FlashRUA (2612.13580) and Fast-RUA (2612.06021) are different papers.
