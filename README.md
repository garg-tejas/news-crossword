# News crossword engine that learns

A creator builds a 9x9, 8-word crossword from one day's news. A frozen player solves it as three
readers. The creator learns only from how they solved it. Python 3.13, standard library only.

**Result:** on ten unseen days, 12% of plays landed on the 5-6 word target before training and 91%
after ([comparison](logs/evaluation.md), [clue quality](logs/clue_quality.md),
[improvement log](logs/improvement_log.md), [write-up](WRITEUP.md)). Earlier versions of the engine are in [archive/](archive/README.md).

## Run

Needs either `ANTHROPIC_API_KEY` or a logged-in `claude` CLI. News comes from the Guardian Content
API (set `GUARDIAN_API_KEY`; free developer key from https://open-platform.theguardian.com/access/).

```sh
python -m unittest
python -m crossword train --dates D1,D2,D3,D4,D5      # one command, all five rounds from v0
python -m crossword final --dates A,B,C               # final/final-1..3.json, no learning
python -m crossword final --only 3 --date 2027-01-02  # or one slot, once that day is over (UTC)
python -m crossword evaluate --dates X,Y,Z --states v0,v5 --replays 3 --run-name eval1  # add --resume to continue
python -m crossword ablate --state v5 --out state/v5_no_playbook.json  # then add it to --states
python -m crossword render final/final-1.json         # playable HTML
python -m crossword check final/*.json                # the official checker
python tools/judge_clues.py OUT.md NAME='GLOB' ...    # blind clue scores, reporting only
```

`train` refuses to overwrite an earlier run; `--resume` continues an interrupted one (finished rounds
are skipped, and a puzzle already played is not played again).

## How it works

```
news.py ── edition ──> creator.py: writer LLM -> code checks -> fact check -> guessability rating
                          |                                                       |
                          |        grid.py (8-word layouts) + model.py  <─────────┘
                          v
                       puzzle ──> player.py (3 personas, frozen) ──> plays
                          ^                                            |
                          └── learner.py: refit solve model, edit playbook (guarded)
```

The creator state (`state/creator_vN.json`) has two learned parts:

- **Solve model** (numbers): a Bayesian logistic regression for "persona solves word", refit on every
  play so far. The creator searches layouts and clue variants to maximise the sum over personas of
  P(solves 5 or 6). This is what controls difficulty. Probabilities account for posterior
  uncertainty (they stay nearer 0.5 while the weights are poorly known). Older rounds count a little
  less (0.8 per round), since playbook edits change what the writer produces.
- **Playbook** (words): at most 8 general rules for the writer, edited after each round by a
  reflector LLM. It covers fairness and fun only; difficulty belongs to the solve model. Code rejects rules naming that puzzle's answers. The reflector cannot change the
  checks, the player, the target or the thresholds.

Each answer gets three clues, defined by who can solve them: 1 only people who read the article, 2 in
between, 3 any well-informed person. A separate rater model, which sees the answer and clue but is
not the player, estimates how guessable each clue is without the article. v0 gives that rating no
weight; the creator has to learn from the plays whether it is worth trusting.

v0 has an empty playbook and a mild prior: readers do better on their own topic and with more direct
clues. Everything else starts at zero.

Every clue must name the kind of thing it wants, run to at least six words, and score 3 or more out of 5
from the fact-checker, which judges each clue separately.

Selection rules that are fixed for every version: at most 4 of the 8 words at any one clue level (so
each round mixes easy and hard and says something about clue level), and a penalty for each word
that even the best-placed persona would probably miss.

`evaluate` is the evidence for improvement: the same days for each version, repeated plays, a paired
bootstrap by day, and how far each version's predictions were from what happened. `ablate` removes
the playbook from a copy of a state, to separate its effect from the weights'.

Models and constants are in `crossword/config.py`. Every round leaves its candidates, prediction,
plays and resulting state in `runs/`, and `logs/improvement_log.md` is written by the code.

## Player

`player.py` receives only clue ids, positions, lengths and clue text, its persona's reading pack
(own-topic articles in full, every other headline) and a right/wrong check. Within one puzzle it sees
its own solved words and wrong guesses; nothing carries across puzzles. A word can be retried only
after its letter pattern changes. A word completely spelt by crossings counts as solved. A hash of
`player.py` and its model settings is recorded and must not change during a run or before the final.

## Choices and limits

- A word never attempted because the persona gave up counts as unsolved at weight 0.3.
- The model treats words as independent, which crossings and give-ups are not.
- The `claude` CLI backend adds its own context (environment, date, account details) to every call.
  The player gets no tools and runs in an empty directory. The API backend sends only our prompts.
- The API backend has no refusal fallback: a silent model switch would change the frozen player.
