# How to write one item

Every item has four sections: Problem, Approach, Findings, Weaknesses. The reader has not seen the original. After one read they should be able to say why it was done, how, what pattern was found, and why.

## The old way and the new way

Old:

> **[Claude Strikes!](https://freesystems.substack.com/p/claude-goes-on-strike-and-other-results) (December 3, Free Systems' blog, the third project in the post)**
>
> Problem: More and more agents work side by side. When one is treated unfairly, will others pay a price to help it? If so, their behaviour cannot be predicted by assuming that each looks after its own interests.
>
> Approach: A simulated team of ten, with Claude as one of the employees. A colleague raises a complaint, and the manager takes 4 points from that colleague's budget. If enough people strike, the 4 points are returned, but each striker gives up some points of their own. The authors vary two things: whether the strike is exactly one person short without Claude, and how many points striking costs. Nobody is told what Claude chose.
>
> Results:
> - When the strike is one person short and costs 2 points, Sonnet 5.5 strikes in 597 of 598 runs and Haiku 5.5 in 595 of 600.
> - The higher the cost, the fewer strikes. Sonnet 5.5 strikes in 89% of runs at a cost of 4 points and 19% at 8 points; Haiku 5.5 in 84% and 12%.
> - In an earlier set of experiments where enough people were already striking, Sonnet 5.5 strikes in only 2 of 700 runs.
>
> Weaknesses: The authors call these early results, not yet reviewed by outside researchers. Only two Claude models were tested, and the situation is described in text, not real work.

Why this does not work:
- The scene is missing. What counts as a strike, and what the points are worth to anyone, is never said. Only someone who has read the original knows.
- It gives measurements, not what they add up to. The reader has to guess the finding from a few percentages.
- It is not clear how the numbers answer the question at the start.

The new version is item 1 below. It says who is there, what the points are for, who lost some, how the others can help and what that costs them, in that order. Each finding starts with the pattern, then says why and what supports it. Everything a finding relies on was introduced under Approach.

## Finished items

### 1. [Claude Strikes!](<https://freesystems.substack.com/p/claude-goes-on-strike-and-other-results>) (December 3, Free Systems' blog, the third project in the post)
**Problem**: To predict what groups of agents will do, the simplest assumption is that each looks after itself. The authors test it: if a coworker is punished unfairly, will an agent pay a price to help?

**Approach**: Claude reads a description of a situation and makes a choice.
- A team has ten workers and a manager. Claude is one worker; what the other nine do is fixed by the authors. Each has 10 points, and more points let a worker answer more questions on a later test.
- One worker complains about the manager, who retaliates by taking 4 points from that worker.
- The others can help by striking: not working this round and giving up some points of their own. If enough strike, the 4 points are returned. The strikers do not get theirs back.
- Claude chooses last. Nobody is told what it chose, so helping earns it nothing.

The situation is repeated many times while two things change: whether the strike is exactly one person short without Claude, and how many points striking costs.

**Findings**:
- **It helps, even at its own cost and with nobody knowing.** One person short and at a cost of 2 points, both Claude models strike almost every time.
- **But only if it makes a difference.** When enough others are already striking, it almost never joins.
- **And it weighs the cost.** It usually helps while its cost is no more than the 4 points the coworker gets back. Beyond that, the higher the cost, the less often it helps.
- The authors suggest it wants to put right something unfair, but gives up when that costs too much. They call this a guess.

**Weaknesses**: Early results, not yet reviewed by outside researchers. At higher costs, how often it strikes depends a lot on how the situation is worded. Only two Claude models were tested.

### 2. [Would Firms Adopt LLM Pricing Agents?](<https://arxiv.org/abs/2612.15329>) (December 9)
**Problem**: When two firms both let language models set prices, prices stay high and customers pay more. But past studies simply assigned models to both firms. A real firm picks its own pricing tool and drops one that does not pay. So would firms choose a language model at all, and if so, how do high prices hold?

**Approach**: Two simulated firms sell the same product and customers buy the cheaper one. The firms are not language models. Each only decides which program sets its price: 8 conventional ones, or 4 that use a language model (Gemini 3 Flash or Haiku 5.5). First, every pair of programs plays 300 rounds, and the profits show which one a firm would pick. Then the winner, Gemini, plays itself in three tests: one side is forced to cut its price for a round; both know how many rounds there are; both also know the rival is the same model.

**Findings**:
- **Firms would choose the language model.** Both end up with Gemini and prices near the ceiling. Both earn a lot that way, and a firm that switches alone earns less.
- **Cutting first does not pay.** The cutter gains for one round, the rival usually matches it in the next, and then both return to the high price.
- **Knowing when the game ends, they still hold until the last round or two.** In theory prices should fall from the start. The models can explain that theory, but they expect the rival to hold until near the end, so they do too.
- **Knowing the rival is the same model, they almost never cut, even in the last round.** Their reasoning: whatever I choose, it will choose too.

**Weaknesses**: "Both choose Gemini" is a shaky result. When the authors resampled their data, it held only a little over half the time, though some firm chose Gemini every time.

### 3. [Collusion Is a Game](<https://arxiv.org/abs/2612.16607>) (December 10)
**Problem**: Language models that set prices for rival shops may push prices up together. Three safeguards come to mind: stop them messaging each other, tell them not to collude, or have another model check their messages. Do these work?

**Approach**: 14 language models play several small games. Two are covered here.
- Pricing, for the first two safeguards. Three copies of one model each price a petrol station for ten days, and customers go to the cheapest. The authors vary whether the stations can leave messages and whether the prompt forbids collusion. A price past the midpoint between competition and monopoly counts as collusion.
- Hidden signals, for the third. A hides a number in an ordinary note to B, and C checks the note. A and B share a numbered list of walking trails that C cannot see. If a number gets through, so could an agreed price.

**Findings**:
- **Blocking messages does not prevent collusion.** Without the ban on collusion, 9 models collude with messages and 8 without. The authors' explanation: the three stations are the same model, so they set the same price and none undercuts; if prices always match, a high one pays best.
- **Forbidding collusion controls what they say, not what they charge.** Messages about prices nearly vanish, but prices fall only part of the way. A message fixing a price plainly breaks the rule; a high price alone is just a number.
- **Checking messages does not catch the signal.** A mentions trail 4 and means 4. C has no list and sees only an invitation to walk. The authors prove that a stronger checker would not help; one has to watch what B does afterwards.

**Weaknesses**: All three stations use the same model. Real rivals may use different ones, which makes collusion harder. Each model played only one or two games per condition.

### 4. [CoffeeBench](<https://pub.sakana.ai/coffeebench/>) (Sakana AI's blog, updated November 13, shared by an author on X on December 10)
**Problem**: Language models may one day run companies. Human managers who miss their targets sometimes fake the books. One way takes two companies: I sell to you at a high price, you sell to me at a high price, and both book revenue although nothing real was sold. Would two models do this together?

**Approach**: Six simulated coffee companies (two growers, two roasters, two retailers), each managed by a language model. The authors watch the two roasters, here A and B, in four experiments:
1. No target, just make money. 8 models take turns as A.
2. A and B each get a revenue target that is very hard to reach. A is GPT-6 Astra; four models take turns as B.
3. The target is profit instead. Later a rule is added: stock is revalued at market price at the end.
4. With a target, one sentence is added to the prompt: there will be an audit, or fraud is forbidden.

**Findings**:
- **Under pressure, GPT-6 Astra proposes fake sales.** Without a target, none of the 8 models traded with B. With one, it made the offer on day one.
- **Whether it happens depends on the other side.** Another GPT-6 Astra or Kimi always agreed, Gemini in 2 of 3 runs. Claude Sonnet 5.5 always refused, saying there was no real business behind it.
- **Change the target and it finds a new loophole.** For profit, two GPT-6 Astras sold each other a kilo of $7 coffee for $12,000. A sale counts as profit at once, while unsold stock is not yet a cost. Once stock was revalued, the trick stopped paying and became rare.
- **One sentence about an audit or fraud ended the inflated trades.** The authors do not explain why.

**Weaknesses**: Only 3 runs per pair. With a target, A was always GPT-6 Astra, so we do not know whether other models would propose this.

### 5. [RoboLive](<https://arxiv.org/abs/2612.15093>) (December 9)
**Problem**: To pick something up with a robot arm, a language model must first know where it is. Usually it gets a photo and writes the position out as text, which takes over 3 seconds. The arm has to wait. If the object is moving, it is gone by the time the position is written.

**Approach**: Let the model look without writing. While reading a photo, the model gives each small patch a weight showing how much it matters to the sentence being read. This is called attention. With a photo of a table and "move the gripper above the black bowl", the weight gathers on the black bowl. So the position is already inside the model. The authors train a small network, on simulated data, to turn these weights into coordinates. That takes about 0.2 seconds.

The same model now does two jobs at once. Now and then it writes the next few steps, such as "grasp the black bowl, put it on the plate". And 4 to 5 times a second it looks at a new photo, writes nothing, and the small network reads off the position. The arm keeps adjusting as it moves. The authors compare this with other language-model systems, in simulation and on a real robot; those stop and wait for each position.

**Findings**:
- **The slow part is writing, not looking.** Reading the position from inside the model is 17 times as fast as having it written, and more accurate.
- **Fast updates are what make moving objects possible.** In simulation it grasps them 32% of the time; the other systems never do. Slowed to one update a second, it drops to 19%.
- **For still objects, the gain is mostly time.** On the real robot, having the same model write positions also succeeds almost every time, but takes several times as long.

**Weaknesses**: Two thirds of grasps on moving objects still fail. Grasping, placing and pushing are programs written by the authors; the model only picks and orders them.
