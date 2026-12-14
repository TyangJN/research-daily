# research-daily: a daily research digest

[中文](README.md) | English

A Claude Code skill. Every day it checks a few research directions for new papers, blog posts and reports from companies and researchers, and discussion on social platforms. It picks the few worth a closer look, reads the originals, writes a short piece on each, and posts them to Discord.

It has two goals: to know what people are working on, and now and then to find a question nobody has worked through yet. So the point is filtering, not volume.

## Example

The issue of 14 December on Discord. The screenshots are from the Chinese version; the English version uses the same layout. At the top is the summary of the day, then one message per item:

<img src="images/daily-post.png" width="640" alt="The 14 December digest in Chinese: a summary of the day, then Lento 1.0 with its problem, approach, results and weaknesses">

The same item in English:

> **[Lento 1.0](https://arxiv.org/abs/2612.18627)** (11 December)
>
> **Problem**: Small open models run fast but succeed far less often than GPT-6 Astra at controlling robots. They are usually trained to write free-form code with a large set of tools. The same action can then be written in many ways, and with limited training data a small model does not learn it.
>
> **Approach**: Give the model only five operations: find an object, move to a place, move by a distance, open or close the gripper, finish. It writes a short piece of code in a fixed format, sees the result, and writes the next. The authors trained an open model on 6,584 simulated runs, keeping the parts where a failure was corrected.
>
> **Results**:
> - Same training runs, only the interface changed: 24.5% average success on four simulated benchmarks with free-form code, 51.0% with the five operations.
> - GPT-6 Astra, not trained on these runs, hardly changes: 76.9% with free-form code, 74.8% with the five operations.
> - On a real robot, 40 runs: Lento succeeds in 82.5% with 0.89 seconds of delay per step; GPT-6 Astra in 97.5% with 11.1 seconds. Neither delay includes network upload.
>
> **Weaknesses**: One of the four benchmarks goes the other way, 22.5% with free-form code and 16.0% with the five operations. The authors say the operations suit only two-finger grippers, not dexterous hands, cloth folding or assembly that needs force control.

The index holds only titles and one line each. A title jumps to the full item, and ⭐ marks what the reader picked:

<img src="images/index-post.png" width="560" alt="The index in Chinese: papers and blog posts listed by direction">

More samples in English: [one paper and two blog posts](en/examples/2026-12-14.md).

## What it does each day

1. Looks at what you starred yesterday and puts it in a separate channel.
2. Checks arXiv, blogs and reports, X and Xiaohongshu (a Chinese social platform), and decides what is in scope for each direction.
3. Sorts everything under a few broad questions, with one line on what people are trying to solve.
4. Chooses what to write up. The first test is "which of my beliefs about this direction would this change?" If there is no answer, it is not written up. The number is not fixed.
5. Reads the original in full and writes four sections: problem, approach, results, weaknesses. Every number has to be found in the original.
6. Saves a file, posts to Discord, updates the index.

## Blogs and reports

Many results appear only on blogs and never reach arXiv. `blogs.txt` lists the sources to check every day: Anthropic, OpenAI, Google DeepMind, METR, Sakana AI, Free Systems, AI Village, and several robotics companies and labs. To add one, add a line.

```bash
python3 scripts/blogs.py 2026-12-07 game
```

This prints the titles, dates and links each source has published since that day. It uses only the Python standard library. Product launches, customer stories and hiring posts are left out of the digest.

## How it is laid out on Discord

- **Digest post**: one per direction per month, with only the short daily summary and the written-up items.
- **Index post**: one per month, with only titles and links.
- **Picks**: a separate channel with only what you starred.

You can also keep a second forum in another language, with the same layout and one matching message per item. `scripts/compare_numbers.py` checks that the numbers in the two versions agree.

Discord is optional. You can keep just the files.

## Setup

```bash
git clone https://github.com/TyangJN/research-daily.git ~/.claude/skills/research-daily
cd ~/.claude/skills/research-daily
cp -R en/. .
cp config.example.md config.md
```

The third line replaces the Chinese files with the English ones.

1. Fill in `config.md`: where to save files, which directions to run, your Discord channel IDs.
2. Keep the directions you want in `topics/`. To add one, copy `_template.md`, or tell Claude "add a direction: …".
3. In Claude Code, say "write today's digest".
4. To run it every day, ask Claude to create a scheduled task. New arXiv papers appear at 20:00 US Eastern time, Sunday to Thursday, so schedule it after that.

You need Claude Code with web access. Posting to Discord needs a tool that can call the Discord API; I use the Zapier connector. X and Xiaohongshu can only be searched when you are signed in on your own computer. Without them it uses arXiv and blogs.

## Files

| File | What it is |
| --- | --- |
| `SKILL.md` (English: `en/SKILL.md`) | The full process: searching, choosing, writing, posting, checking |
| `topics/` (`en/topics/`) | Scope, main questions and queries per direction. Included: language models controlling robots (RUA), multi-agent game theory, multi-agent social simulation |
| `blogs.txt`, `scripts/blogs.py` | The blog sources, and the script that lists what is new |
| `scripts/compare_numbers.py` | Checks that the numbers agree between two language versions |
| `examples/` (`en/examples/`) | Samples |
| `config.example.md` (`en/config.example.md`) | Settings template |

`config.md` and `picks.md` (what you picked) stay on your machine and are listed in `.gitignore`.
