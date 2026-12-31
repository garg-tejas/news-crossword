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

The current engine (attempt 5) is in the main folders. For a like-for-like comparison, attempt 1's
trained creator was also run on attempt 4's six test days: 54% of plays landed on 5-6 words, against
89% for attempt 4 (`attempt-1/logs/evaluation_same_days_as_attempt_4.md`, `attempt-4/logs/evaluation.md`).
Attempts 2 and 3 were judged on their training rounds only.
