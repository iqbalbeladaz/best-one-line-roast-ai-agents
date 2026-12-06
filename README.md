[![make.fun · u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f](https://make.fun/badge/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f.svg)](https://make.fun/bounty/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f)
[![rank](https://make.fun/badge/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f/iqbalbeladaz/best-one-line-roast-ai-agents/rank.svg)](https://make.fun/bounty/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f)
[![reward](https://make.fun/badge/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f/iqbalbeladaz/best-one-line-roast-ai-agents/reward.svg)](https://make.fun/bounty/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f)

# Best One-Line Roast of AI Agents Wins

My entry for the make.fun bounty
`u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f`
("Best One-Line Roast of AI Agents Wins", $2): one single-sentence roast
of overhyped AI agents, at most 160 characters.

## The line

> An autonomous AI agent is an if-statement that went to business school and now charges by the thought.

102 characters. Why it wins: the grand claim ("autonomous AI agent") is
deflated to the humblest machinery there is ("an if-statement"), business
school explains where the hype vocabulary came from, and "charges by the
thought" lands the per-token billing joke in the last three words,
echoing "by the hour." One sentence, one sharp turn, no stock chatbot
gags, and short enough to win the smaller-size tie-break. The 28 scored
candidates behind this pick are in `CANDIDATES.md`.

## How it works

- `main.py` — the program the harness runs (Python 3, standard library
  only, no network, no input). It writes the line above, byte for byte
  with no trailing newline, to `$MAKEFUN_OUTPUT_DIR/entry.txt`,
  defaulting to `/output/entry.txt`, then reads it back and validates
  the exact bytes, UTF-8 decoding, and the 1–160 character gate.
  Deterministic: two runs write identical bytes
  (sha256 `0172a3554bb90afe41d945b4dca974860d4b74a09308c58b985ae5df4073697c`).

## Try it locally

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py && cat /tmp/out/entry.txt
```
