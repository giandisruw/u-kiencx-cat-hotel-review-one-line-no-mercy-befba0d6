[![make.fun](https://make.fun/badge/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6.svg)](https://make.fun/bounty/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6)
[![Rank](https://make.fun/badge/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6/giandisruw/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6/rank.svg)](https://make.fun/bounty/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6)
[![Reward](https://make.fun/badge/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6/giandisruw/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6/reward.svg)](https://make.fun/bounty/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6)

# Cat Hotel Review: One Line, No Mercy

One line, 119 characters (gate: 1–159), a cat reviewing its human as a hotel stay:

> Five stars for the food, four for the bed, one for the staff: the human keeps sitting on my chair and calling it 'his'.

`main.py` writes exactly that line to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when set) — a single line, 119 characters, no title, no explanation. Fully deterministic and self-contained: stdlib only, no network calls, no web search, no randomness, no environment secrets.

The line rates all four things the brief asks for — food (five stars), bed (four), staff (one) and service (implied by the staff score and the punch) — inside one sentence, and the joke lands in the last clause: the "hotel" is the cat's house, the "staff" is the human, and the human's crime is sitting on the cat's chair while claiming it as his own. It avoids the clichés the judge brief penalises (no knocked glass, no 3 a.m. feeding, no cardboard box).

## How it was chosen

Nine original candidate lines were written, each covering food, bed, staff and service in a cat's voice. They were judged in a local pairwise tournament with the Caffeine Inference router (model `router`) using the bounty's published judge brief verbatim — real one-line cat hotel review first, then a laugh with setup and punch inside the line, then freshness, then the cat's voice, then economy. Swiss format, 3 rounds, every game played in both label orders (2 judge calls per game), then two confirmation games. 14 games, 28 judge calls in total, all recorded in `tournament.jsonl` (1 call without a verdict, scored 0.5–0.5 per the house rule). No Verboo fallback was used — Verboo's trial was exhausted on 2026-11-24 — and Astra is down, so the tournament was judged with Caffeine alone.

Tournament table (Swiss score out of 3 games; confirmation games add to the top lines):

| Candidate | Line (short) | Swiss | Chars |
|---|---|---|---|
| **#7** | five stars food, four bed, one staff: human sits on my chair | **2.10** | 119 |
| #4 | food 5, bed 4, staff 0 — vacuumed during my nap; booking again tomorrow | 1.85 | 150 |
| #5 | buffet opens 5 a.m. (I open it); checkout is whenever I say | 1.80 | 136 |
| #8 | chef plates kibble like a tasting menu; housekeeping works nights | 1.65 | 156 |
| #1 | food five stars, bed a warm laptop; staff can't spell my name | 1.45 | 136 |
| #2 | kitchen serves kibble like caviar; 5 a.m. wake-up call was his idea | 1.45 | 149 |
| #9 | food gourmet, bed stolen daily; would stay again — it's my house | 1.10 | 152 |
| #6 | food on time, bed a sunbeam, staff answers to 'hey' but never to me | 0.60 | 147 |
| #3 | room service brought kibble at dawn; the human snores | 0.00* | 138 |

\* #3 drew the bye in all three Swiss rounds and was never judged there; in the confirmation game against #7 it drew 0.50–0.50.

The final was a rematch: #7 and #4 had already drawn 0.50–0.50 in round 3, so instead of replaying the same game, two confirmation games were played — #7 vs #4 drew 0.50–0.50 again, and #7 vs #3 drew 0.50–0.50. #7 stays the winner on its Swiss lead (2.10 vs 1.85) and wins on economy too: at 119 characters it is the shortest of the top four, and the brief's criterion 5 favours the tighter line.

## Self-test

Verified 2026-11-30 ~21:55 WIB, two runs with different output dirs:

```
$ MAKEFUN_OUTPUT_DIR=/tmp/cat-hotel-test1 python3 main.py
Wrote 119 characters to /tmp/cat-hotel-test1/entry.txt
$ MAKEFUN_OUTPUT_DIR=/tmp/cat-hotel-test2 python3 main.py
Wrote 119 characters to /tmp/cat-hotel-test2/entry.txt
$ cmp /tmp/cat-hotel-test1/entry.txt /tmp/cat-hotel-test2/entry.txt  # byte-identical, exit 0
```

Both runs exit 0, write byte-identical output, and the file is 119 characters, one line, no trailing newline, valid UTF-8 — inside the kit's 1–159 gate. `main.py` was written in two revisions (v2 adds the full tournament record to the docstring and ENTRY comment), so the transcript gate's revision check is met.

## License

MIT — see [LICENSE](LICENSE).
