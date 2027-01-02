# Blind clue scores

One model scored all clues 1-5, shuffled, without knowing the version.
Level 1 clues are meant to be unsolvable without the article, so they score low by design;
compare them between versions, not against 5.

| version | clues | mean, all | mean, level 1 | share scored 1-2, all | share scored 1-2, level 1 | level 1 says what kind of thing is wanted |
|---|---|---|---|---|---|---|
| v0_untrained | 80 | 3.46 | - | 6% | - | - |
| v5_trained | 80 | 3.06 | 2.21 | 40% | 79% | 97% |
| v5_no_playbook | 80 | 2.95 | 1.95 | 42% | 87% | 100% |
| attempt7_trained | 80 | 3.14 | 1.87 | 35% | 90% | 97% |
| attempt4_trained | 48 | 2.75 | 1.05 | 40% | 100% | 11% |
