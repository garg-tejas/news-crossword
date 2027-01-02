# A crossword engine that learns: write-up

*Draft. The final three puzzles are not made yet; their results go in the last section.*

## How it works
**Creator.** A writer model proposes about 75 answers from the day's news, each with three clues: one only a reader of the article can solve, one in between, one open to anybody. Code and a second model check fairness and facts; a third rates how guessable each clue is. A plain search then picks the valid grid and clues most likely to put every persona on 5 or 6.

**Player.** One fixed prompt and model, three personas. It answers one clue at a time and learns only right or wrong. A hash check stops the run if it changes.

**Learning.** After each round, two things update from the play transcripts: a *solve model* (a small Bayesian logistic regression for "will this persona solve this word?"), which controls difficulty, and a *playbook* of up to eight clue-writing rules, which covers fairness and fun only.

## Key choices
| Choice | Why | Rejected |
|---|---|---|
| Statistics for difficulty, language model for craft | Hitting 5-6 is a numbers problem; good clues are not | Letting both steer difficulty: they over-corrected |
| Code builds the grid | Always valid, thousands compared | Asking a model to draw it |
| One play per puzzle, no rehearsal | Learning must come from how the player plays | Testing drafts on the player until one fits |
| Small, fast model as player | Called most, and should not know everything | One large model throughout |

## Did it improve?
Training days differ, so the rounds alone prove nothing. Instead, the untrained and trained creators made puzzles for the same ten unseen days, 14-23 November, each played three times.

| Creator | Mean solved | Plays landing on 5-6 | Prediction error (words) |
|---|---|---|---|
| v0, untrained | 7.30 | 12% | 2.56 |
| v5, trained | 5.99 | 91% | 0.38 |
| v5 without its playbook | 5.82 | 80% | 0.58 |

The gain is 79 points (rough 95% interval 61 to 94), and v5 was better on all ten days. Most of it comes from the solve model; the playbook's 11 points could be luck (interval -3 to 27).

I built eight versions and ship the seventh. I changed the engine between versions, never between rounds, and each training run started untrained; all are in `archive/`. Three taught me most:
- **Version 4 hit 89-94%, and I rejected it.** It got there with clues like "Zanara is one" for MACAW. Only 11% of its reader-only clues said what kind of thing was wanted; now all do.
- **Version 6 scored 80% on days I had already used, then 57% on new ones.** Since then, only untouched days count as proof.
- **Version 8 had better clues but missed the target.** Exact clues to little-known answers raised the clue score from 3.0 to as much as 3.4 out of 5, but only 67-72% of plays landed on 5-6, even on days I had tuned on. I kept version 7.

## What the creator learned
- **Reading the article matters most** (weight 1.0 to 2.3), and **the guessability rating can be trusted** (0 to 1.7).
- **The winning recipe:** about five words open to all, plus one that only each persona's reading unlocks. Nobody told it this. On the test days, fans solved 98% of the reader-only words on their own topic; the others solved 5%.
- **Craft rules, each from a real miss:** after two personas answered CODEX for ARTEX, it now checks for better-known rivals.

## Where the player is unlike a person
It remembers every article perfectly, knows more trivia than a casual reader, never gets bored, and always picks its surest clue. So "5 or 6 solved" is a difficulty target for this player, not proof that people will enjoy the puzzle.

## Limits
- Difficulty is lopsided: most words are easy for everyone, the rest nearly closed unless you read the story.
- Hitting the target costs some charm. A blind judge scores the reader-only clues 1.5 out of 5, all trained clues 3.0, and the untrained creator's 3.4.
- A few clues still print a first name, despite the creator's own rule.

## Final run
*To be added after the 2 January 2027 edition is available.*
