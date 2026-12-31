# A crossword engine that learns: write-up

*Draft. The final three puzzles are not made yet; their results go in the last section.*

## How it works
**Creator.** A writer model reads the day's news and proposes about 40 answers with three clues each: one only a reader of the article can solve, one in between, one open to anybody. Code rejects leaks and answers not in the article, a second model checks facts and drops weak clues, and a third rates how guessable each clue is without the article. A plain search builds up to 2,500 valid grids and picks the grid and clues most likely to put every persona on 5 or 6.

**Player.** One fixed prompt and model, three personas. Each reads full articles on its own topics and headlines for the rest, answers one clue at a time, and learns only right or wrong. It is never handed answers, topics or sources. A hash check stops the run if the player changes.

**Learning.** After each round, two things update from the play transcripts:
1. *Solve model:* a small Bayesian logistic regression for "will this persona solve this word?" It controls difficulty, and keeps track of how unsure it is.
2. *Playbook:* up to eight clue-writing rules, edited by a reflector model, each with evidence and a testable expectation. It covers fairness and fun only.

## Key choices
| Choice | Why | Rejected |
|---|---|---|
| Statistics for difficulty, language model for craft | Hitting 5-6 is a numbers problem; good clues are not | Letting both steer difficulty: they over-corrected |
| Code builds the grid | Always valid, thousands compared | Asking a model to draw it |
| One play per puzzle, no rehearsal | Learning must come from how the player plays | Testing drafts on the player until one fits |
| Guardian API | Full text with exact dates | News feeds: no full text or history |
| Small, fast model as player | Called most, and should not know everything | One large model throughout |

## Did it improve?
Training days differ, so the rounds alone prove nothing. Instead, the untrained (v0) and trained (v5) creators made puzzles for the same six unseen days, 1-6 December, each played three times.

| Creator | Mean solved | Plays landing on 5-6 | Prediction error (words) |
|---|---|---|---|
| v0, untrained | 7.80 | 2% | 3.15 |
| v5, trained | 6.17 | 67% | 0.52 |
| v5 without its playbook | 5.65 | 67% | 0.70 |

The gain is 65 points (rough 95% interval 46 to 85), and v5 was better on all six days. It comes from the solve model; the playbook is for craft and does not change the hit rate.

This is my fifth version of the engine. I changed it between versions, never between rounds, and each restarted untrained; all are in `archive/`. The fourth scored higher, 94% on these same days, and I replaced it anyway. It hit the target with clues like "Zanara is one" for MACAW, which are no fun to meet. A blind judge found that 5% of its reader-only clues said what kind of answer was wanted; now all do. Fairer clues let outsiders in more often, and that costs accuracy.

## What the creator learned
- **Reading the article matters most** (weight 1.0 to 1.9), and clue level matters more to outsiders than to fans (0 to 0.8).
- **The winning recipe:** about four words open to all, plus four that mostly one persona's reading unlocks. Nobody told it this.
- **Craft rules:** tie every clue to that day's news; say exactly what kind of thing is wanted.

## Where the player is unlike a person
It remembers every article perfectly, knows more trivia than a casual reader, never gets bored, and always picks its surest clue. So "5 or 6 solved" is a difficulty target for this player, not proof that people will enjoy the puzzle.

## Limits
Six days is a small test. Trained puzzles still lean slightly easy, and the blind judge rates reader-only clues below the open ones. The news is UK-centred.

## Final run
*To be added after the 2 January 2027 edition is available.*
