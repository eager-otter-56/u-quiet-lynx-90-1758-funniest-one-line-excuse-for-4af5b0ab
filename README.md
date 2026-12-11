# Funniest One-Line Excuse for Being Late

Entry for the make.fun bounty
`u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab`
($2 prize pool, top 10 paid, free to enter, deadline 2026-12-13 09:30 JST).

## Entry

> I'd have been on time, except Grandpa bragged he fixed my squeaky brakes, Mom froze over her empty skillet, and I spent an hour scrubbing congealed bacon grease off my wheels.

175 characters, one line. Domestic/family engine: Grandpa's proud "fix" and
Mom's frozen reaction over the empty skillet re-frame the excuse, landing on
the sensory image of congealed bacon grease on the wheels.

## How it was selected

Tournament selection per the briefing pack (section 7): 12 candidates
generated across multiple engines, cross-ranked blind by two Groq models
(Borda count), top 3 taken to an agy Gemini 4 final in both presentation
orders. The winner above took the final in both orders. Full bracket logged
in the api-review notes for this slug.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

`main.py` (Python standard library only) writes the line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), chmod 0644,
and asserts the gate: UTF-8, 1–200 characters, not only white space, one
line, re-read identical.

## License

MIT — see `LICENSE`.

[![make.fun · u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab) [![rank](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab/eager-otter-56/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab) [![reward](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab/eager-otter-56/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab)
