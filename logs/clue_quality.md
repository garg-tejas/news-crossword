# Blind clue scores

One model scored all clues 1-5, shuffled, without knowing the version.
Level 1 clues are meant to be unsolvable without the article, so they score low by design;
compare them between versions, not against 5.

| version | clues | mean, all | mean, level 1 | share scored 1-2, all | share scored 1-2, level 1 | level 1 says what kind of thing is wanted |
|---|---|---|---|---|---|---|
| v0_untrained | 80 | 3.42 | - | 11% | - | - |
| v5_trained | 80 | 2.99 | 1.50 | 38% | 97% | 100% |
| v5_no_playbook | 80 | 2.89 | 1.43 | 40% | 97% | 100% |
| attempt4_trained | 48 | 2.65 | 1.05 | 40% | 100% | 11% |
| attempt5_trained | 48 | 2.77 | 1.88 | 44% | 88% | 100% |
| attempt6_trained | 48 | 2.88 | 1.88 | 46% | 88% | 96% |
