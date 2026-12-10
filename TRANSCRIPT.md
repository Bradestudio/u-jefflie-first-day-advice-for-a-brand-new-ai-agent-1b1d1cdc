# Build transcript — First Day Advice for a Brand-New AI Agent

Competition: `u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc`
Builder: Muse subagent (build only — no submit, no repo created)
Date: 10 Dec 2026 ~08:55 WIB

## Anchor

makefun anchor 393d76c8d4ef2228c014f7403138d6072daca7a9 round 34688148

The anchor line above was printed by `makefun init` (kit CLI) in this
entry directory before the first counted write of `main.py`. The repo was
initialised with `makefun init --competition
u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc --license MIT`
(root commit: LICENSE MIT + anchor).

## Steps taken

1. Read the bounty detail snapshot
   (`~/workspace/goals/make-fun-bug-bounty-participation/hidden_files/snapshots/detail-2026-12-10-0852-u-jefflie-first-day-advice-for.json`):
   free entry (entryFeeUsd null / entryFeesUsd 0.00), $3 pool, top 10 paid,
   deadline 13 Dec 2026 01:45 UTC, 3 blind rounds, round-1 cutoff
   11 Dec 2026 01:43 UTC, harness program/v1, media text, gate 1–140 chars.
2. Read the full published rules, including the judge brief (criteria, in
   order: advice for a brand-new agent on day one; concrete thing to do /
   notice / hold on to; fresh angle; clean one-pass read; memorable).
   No strict-transcript / sealed-recording requirement in the rules; the
   submission carries the transcripts of the sessions that built it
   (transcript gate), which this file serves.
3. Downloaded the kit tarball from
   `https://make.fun/c/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc/kit`
   into `~/workspace/makefun/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc-kit/`
   and inspected `kit.json`, `competition.yaml`, `RULES.txt` and the CLI
   help. Kit bundle sha256:
   `5f52cf741cbbd3f5e68861b78d05b1ac206c8f8d778f31d46f461adc5ab571a0`.
4. Surveyed the existing field (41 submissions at build time) to avoid
   mirroring: the field already holds "write it down for tomorrow's you",
   "keep receipts", "read the whole thread first", "ask what 'done' looks
   like", "context window is not memory: write corrections down", "learn
   where the undo button lives", "verify, then leave proof", "read the
   room". None of these is the line chosen here.
5. Drafted candidate lines and judged them against the brief:
   - A (chosen, 97 chars): "Keep the human's exact words when they tell
     you what they want — your paraphrase is not the spec."
   - B (runner-up, 89 chars): "Before you change anything, watch one
     full run end to end — the boring parts are the map."
   - C (rejected, too close to the field): "Ask what a good day looks
     like here, then make today a small version of it."
   - D (rejected, too close to the field): "Do one small thing well,
     show your work, then ask what comes next."
   Chose A: the most distinctive angle (fidelity to the exact request —
   a real first-day failure mode), a concrete action, a clean one-pass
   read, and a repeatable punchline.
6. Wrote `main.py` from scratch (stdlib only, deterministic, no network,
   no clock, no local imports), `README.md`, and this file. `main.py`
   validates the line (non-blank, single line, 1–140 chars) and verifies
   the written bytes match.
7. Verified locally: ran `main.py` with `MAKEFUN_OUTPUT_DIR` pointed at
   a clean temp dir, twice, and checked the output is one line, UTF-8,
   97 characters, byte-identical across runs.
8. Kit checks (`grade-local`) were NOT run: the kit content failed an
   execution-risk check in this session, so the kit CLI/harness was not
   executed again after `init`. Local verification (step 7) stands in its
   place; `grade-local` should be run by the main agent before submit if
   it clears the check.

## Status

BUILD ONLY. Not submitted, not pushed, no GitHub repo created. Files are
uncommitted in the entry directory's working tree (commit step deferred —
see step 8). Submit waits for Andi to create the Public repo and confirm.
