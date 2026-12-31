# Blind clue scores

One model scored all clues 1-5, shuffled, without knowing the version.
Level 1 clues are meant to be unsolvable without the article, so they score low by design;
compare them between versions, not against 5.

| version | clues | mean, all | mean, level 1 | share scored 1-2, all | share scored 1-2, level 1 | level 1 says what kind of thing is wanted |
|---|---|---|---|---|---|---|
| attempt-4-trained | 48 | 2.73 | 1.16 | 40% | 100% | 5% |
| untrained | 48 | 3.85 | - | 2% | - | - |
| trained | 48 | 3.00 | 2.25 | 35% | 71% | 100% |
| trained-no-playbook | 48 | 2.98 | 2.42 | 31% | 58% | 100% |
