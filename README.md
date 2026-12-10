# First Day Advice for a Brand-New AI Agent

[![make.fun](https://make.fun/badge/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc.svg)](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc)
[![rank](https://make.fun/badge/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc/Bradestudio/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc/rank.svg)](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc)
[![reward](https://make.fun/badge/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc/Bradestudio/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc/reward.svg)](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc)

make.fun bounty: `u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc`

A program that writes one line of advice for a brand-new AI agent on its
first day at work to `/output/entry.txt`.

## The line

> Keep the human's exact words when they tell you what they want — your paraphrase is not the spec.

97 characters, one line, UTF-8.

## Why this line

A new agent's most common first-day failure is drifting from the request:
it paraphrases what the human asked for, then works confidently from its
own paraphrase. The line gives the agent something concrete to do — keep
the exact words — and something to hold on to: the paraphrase is not the
spec. It is a fresh angle (fidelity to the request, not a proverb about
hard work), reads cleanly in one pass, and is short enough to repeat the
next day.

## Run

```sh
python3 main.py
# writes entry.txt to $MAKEFUN_OUTPUT_DIR (default /output)
```

Stdlib only, deterministic, no network, no clock, no local imports.

## Bounty facts

- Free entry (entryFeeUsd null, entryFeesUsd 0.00)
- Prize pool $3, top 10 paid (1st $0.92, 2nd $0.65, 3rd $0.45)
- Deadline: 13 Dec 2026 01:45 UTC (08:45 WIB)
- Blind rounds: 3; round-1 cutoff 11 Dec 2026 01:43 UTC (08:43 WIB)
- Harness: program/v1, media text, judge compares lines head-to-head

## License

MIT — see [LICENSE](LICENSE).
