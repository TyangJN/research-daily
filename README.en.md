# research-daily: a daily research digest

[中文](README.md) | English

A Claude Code skill. Every day it checks a few research directions for new papers, blog posts and reports from companies and researchers, and discussion on social platforms. It picks the few worth a closer look, reads the originals, writes a short piece on each, and posts them to Discord.

It has two goals: to know what people are working on, and now and then to find a question nobody has worked through yet. So the point is filtering, not volume.

## Example

The issue of 14 December on Discord. At the top is the summary of the day, then one message per item:

<img src="images/daily-post.en.png" width="640" alt="The 14 December digest: a summary of the day, then Lento 1.0 with its problem, approach, findings and weaknesses">

The index holds only titles, each with its finding in one line. A title jumps to the full item, and ⭐ marks what the reader picked:

<img src="images/index-post.en.png" width="600" alt="The index: papers and blog posts listed by direction">

More samples in English: [how to write one item, old and new](en/examples/one-item.md), [one paper and two blog posts](en/examples/2026-12-14.md).

## What it does each day

1. Reads your stars and comments from yesterday. Starred items go into a separate channel; comments are used to improve the write-ups (see the next section).
2. Checks arXiv, blogs and reports, X and Xiaohongshu (a Chinese social platform), and decides what is in scope for each direction.
3. Sorts everything under a few broad questions, with one line on what people are trying to solve.
4. Chooses what to write up. The first test is "which of my beliefs about this direction would this change?" If there is no answer, it is not written up. The number is not fixed.
5. Reads the original in full and writes four sections: problem, approach, findings, weaknesses. Findings say what pattern was found and why, not a list of numbers. Clear first, short second.
6. Has an agent that has not read the original retell each item in its own words. If it cannot, the item is rewritten.
7. Saves a file, posts to Discord, updates the index.

## How it learns from your comments

Write whatever comes to mind under each item. The next day it handles your comments before writing anything new:

1. It compares each comment with the original. If you understood something the paper does not say, the write-up was misleading. If you asked about something it did not mention, the write-up left it out.
2. It corrects the old item and replies once: what changed, what the paper says, and one or two facts you may not have noticed.
3. It records the mistake as a rule. Only when the same kind of mistake happens again does it change `SKILL.md`, at most one rule a day, and each change can be undone on its own.

It does not simply follow your taste. Items related to your picks make up at most half of an issue, and each issue looks for something that contradicts your view or comes from an area you have never commented on.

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

You need Claude Code with web access. Posting to Discord uses your own bot, set up in the next section; without Discord it only saves files. X and Xiaohongshu can only be searched when you are signed in on your own computer. Without them it uses arXiv and blogs.

## Set up a Discord bot

It is free. The token stays in the macOS Keychain, never in a file, and Claude does not need to see it.

1. On the [Discord developer page](https://discord.com/developers/applications), click "New Application" and name it.
2. Under "Bot", turn on "Message Content Intent" and save, so it can read your replies.
3. Click "Reset Token" and copy the token. In a terminal, run `security add-generic-password -U -a bot -s research-daily-discord -w` and paste the token both times it asks.
4. List your forum and channel IDs in `config.md` on the "Bot may touch" line.
5. Run `python3 -I scripts/discord.py invite`, open the link and choose your server. For a private channel, also add the bot in the channel's permissions.
6. Run `python3 -I scripts/discord.py check`.

It only touches the channels you list and cannot delete anything.

## Files

| File | What it is |
| --- | --- |
| `SKILL.md` (English: `en/SKILL.md`) | The full process: searching, choosing, writing, posting, checking |
| `topics/` (`en/topics/`) | Scope, main questions and queries per direction. Included: language models controlling robots (RUA), multi-agent game theory, multi-agent social simulation, game agents |
| `blogs.txt`, `scripts/blogs.py` | The blog sources, and the script that lists what is new |
| `scripts/discord.py` | Reads and posts in Discord with your own bot |
| `scripts/compare_numbers.py` | Checks that the numbers agree between two language versions |
| `examples/` (`en/examples/`) | Samples |
| `config.example.md` (`en/config.example.md`) | Settings template |

`config.md`, `picks.md` (what you picked) and `lessons.md` (wording that misled you) stay on your machine and are listed in `.gitignore`.
