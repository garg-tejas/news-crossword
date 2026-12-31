# Blind clue scores

One model scored all clues 1-5, shuffled, without knowing the version.
Level 1 clues are meant to be unsolvable without the article, so they score low by design;
compare them between versions, not against 5.

| version | clues | mean, all | mean, level 1 | share scored 1-2, all | share scored 1-2, level 1 | level 1 says what kind of thing is wanted |
|---|---|---|---|---|---|---|
| attempt-5-trained | 48 | 2.71 | 1.79 | 46% | 88% | 100% |
| untrained | 48 | 3.54 | - | 2% | - | - |
| trained | 48 | 2.83 | 1.75 | 48% | 88% | 100% |
| trained-no-playbook | 48 | 2.83 | 1.83 | 48% | 92% | 100% |
