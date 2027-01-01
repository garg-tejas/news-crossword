# Earlier attempts

Kept so the development history is honest. The engine was changed by hand between attempts, never
between the rounds of a run; each attempt restarted from its untrained v0.

- **attempt-1**: complete. Trained puzzles beat v0 on unseen days, but the playbook made oblique clues
  much harder while the solve model still averaged in earlier rounds, so puzzles overshot into too hard.
- **attempt-2**: stopped by hand during round 4. New fairness instructions made the writer put an
  identifying fact in every clue, even oblique ones. Rounds 1-3 were solved almost completely, and the
  solve model could not correct it because no hard clues were on offer.
- **attempt-3**: complete training, not compared on unseen days. Clue levels were redefined by who can
  solve them, which made better clues, but puzzles stayed a little easy (8/7/7, 6/5/5, 8/8/8, 7/7/6,
  7/6/6). Oblique clues to famous answers were solved by everyone, and the solve model could not see fame.

- **attempt-4**: complete. Difficulty was right, 89% of plays on 5-6 words, but its reader-only clues were
  poor to meet as a solver ("Zanara is one"): a blind judge gave them 1.3 out of 5.

- **attempt-5**: complete. Every clue says what kind of answer it wants, but famous members of small groups
  (NVIDIA, NAIROBI) leaked once crossing letters were in, so only 67% of plays landed on 5-6 words.

- **attempt-6**: complete. Asked for reader-only answers in their own batch. A trial on already-used days gave
  80%, but untouched days gave 57%: the trial was luck. The solve model still could not tell a
  reader-only clue that outsiders never get from one they get half the time.

The shipped engine (attempt 7) is in the main folders. It asks for more reader-only answers, and lets the
solve model use the guessability rating on a scale that separates "never" from "sometimes". Trained creators
on days they had not seen:

| test days | version | plays on 5-6 words |
|---|---|---|
| 8-13 December | attempt 1 | 54% |
| 8-13 December | attempt 4 | 89% |
| 1-6 December | attempt 4 | 94% |
| 1-6 December | attempt 5 | 67% |
| 24-29 November | attempt 5 | 70% |
| 24-29 November | attempt 6 | 57% |
| 14-23 November | attempt 7 | 91% |

Attempt 7 was not run on the same days as the others, so compare it with them loosely. Attempt 4 was
close on accuracy but only 11% of its reader-only clues said what kind of answer was wanted, against 100% for
attempt 7 (`logs/clue_quality.md`). Attempts 2 and 3 were judged on their training rounds only.
