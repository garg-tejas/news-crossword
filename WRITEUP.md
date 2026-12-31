# A crossword engine that learns: write-up

*Draft. The final three puzzles are not made yet; their results go in the last section.*

## How it works
**Creator.** A writer model reads the day's news and proposes about 40 answers, each with an oblique, a medium and a direct clue. Code rejects leaks and answers that are not in the article; a second model fact-checks the clues. A plain search then builds up to 2,500 valid grids and picks the grid and clue levels most likely to put every persona on 5 or 6.

**Player.** One fixed prompt and model, three personas. Each reads full articles on its own topics and headlines for the rest, answers one clue at a time, and learns only right or wrong. It is handed an object with no answers, topics or sources in it, so it cannot leak them. A hash check stops the run if the player changes.

**Learning.** After each round two things update from the play transcripts:
1. *Solve model:* a small Bayesian logistic regression for "will this persona solve this word?", using own topic, answer in headline, clue directness, length and crossings. It keeps its uncertainty, so little data does not produce confident choices.
2. *Playbook:* a reflector model edits at most eight clue-writing rules, each with evidence and a testable expectation, and revises those that fail.

## Key choices
| Choice | Why | Rejected |
|---|---|---|
| Statistics for difficulty, language model for clue craft | Hitting 5-6 is a numbers problem; good clues are not | A prompt that rewrites itself, which is hard to measure |
| Code builds the grid | Always valid, and thousands can be compared | Asking a model to draw it |
| One play per puzzle, no rehearsal | The brief allows learning only from how the player plays | Testing drafts on the player until one lands in band |
| Guardian API | Full text with exact dates, including past days | News feeds: no full text or reliable history |
| Small, fast model as player; larger ones for writing and reflecting | The player is called most and should not know everything | One large model throughout |

## Did it improve?
Training rounds use different days, so they cannot prove it. Instead the untrained (v0) and trained (v5) creators each made puzzles for the same six unseen days (19-24 December), and each puzzle was played three times.

| Creator | Mean solved | Plays landing on 5-6 | Prediction error (words) |
|---|---|---|---|
| v0, untrained | 7.11 | 13% | 2.34 |
| v5, trained | 4.91 | 59% | 1.10 |
| v5 without its playbook | 6.11 | 59% | 0.76 |

v5 beats v0 by 46 points (rough 95% interval 26 to 70), and was better on all six days. **The gain comes from the solve model.** The playbook made puzzles harder without landing more of them: both parts pushed against "too easy", so together they overshot. v5 now leans slightly hard, especially for the sports and entertainment fans.

## What the creator learned
- Reading the full article matters most (weight +1.0 to +2.4). Direct clues help and long answers hurt.
- It started with puzzles everyone could finish and moved to a mix: words anyone can get, plus a few that only one persona's reading unlocks.
- Its rules include: never give half of a famous name; rule out same-length rivals (LIDL drew ALDI); do not leak an ordinary word through its associations (a cassock gives away PRIEST).

## Where the player is unlike a person
It remembers every article perfectly, knows far more trivia than a casual reader, never gets bored, and picks its surest clue each time. It can also miss wordplay a person would enjoy. So "5 or 6 solved" is a difficulty target for this player, not proof that people will find the puzzle fun.

## Limits
Six days is a small test. Some words are solved by nobody (CORENSWET, BADENOCH), which is unsatisfying. The news is UK-centred.

## Final run
*To be added after the 2 January 2027 edition is available.*
