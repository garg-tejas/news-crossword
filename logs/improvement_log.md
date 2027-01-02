# Improvement log

Written by code, one entry per round.

## Round 1 (2026-12-26): creator v0 -> v1

| persona | solved | predicted | P(5-6) predicted | in band | gave up |
|---|---|---|---|---|---|
| sports_fan | 8 | 4.79 | 0.491 | no | no |
| entertainment_fan | 8 | 4.79 | 0.494 | no | no |
| current_affairs_fan | 6 | 4.63 | 0.461 | yes | no |

Clue levels used (1 readers only, 3 open to all): 2 2 2 2 3 3 3 3

**Diagnosis:** The puzzle was too easy for two of the three readers: the sports and entertainment fans solved 8/8 against about 4.8 predicted, while the current affairs fan landed in band with 6/8. The solve model has already been refitted on this (intercept +0.98, own_topic up to +1.41), so overall difficulty is left to it. The clearest fairness problem is ROONEY. Its clue was meant for any well-informed person, but it offered only a role many people have held plus a reality show result, and the current affairs fan left it blank at both R____Y and R__N_Y. By contrast, the level 3 clues for HOKUSAI and BLOBBY tied the news to a lasting, distinctive fact, and all three readers solved them, two of them with no crossing letters for either word. CHIMNEY was the last word tried by everyone and was left blank once at _H_M___, but 'smoke stack' is a fair pointer and the other two solved it from the same letters, so one blank does not justify a rule.

**Solve model weights** (before -> after, posterior sd):

- intercept: +0.00 -> +0.98, sd 0.65  (still uncertain)
- own_topic: +1.00 -> +1.41, sd 0.87  (still uncertain)
- headline_self: +0.00 -> +0.70, sd 0.84  (still uncertain)
- headline_other: +0.00 -> +0.00, sd 0.70  (still uncertain)
- own_x_headline: +0.00 -> +0.04, sd 0.69  (still uncertain)
- clue_overlap: +0.00 -> +0.06, sd 0.70  (still uncertain)
- directness: +0.50 -> +0.58, sd 0.64  (still uncertain)
- off_x_directness: +0.00 -> +0.01, sd 0.84  (still uncertain)
- guessable: +0.00 -> +0.39, sd 0.72  (still uncertain)
- length: +0.00 -> -0.04, sd 0.48  (still uncertain)
- crossings: +0.00 -> -0.00, sd 0.48  (still uncertain)
- is_sports_fan: +0.00 -> +0.21, sd 0.47  (still uncertain)
- is_entertainment_fan: +0.00 -> +0.23, sd 0.47  (still uncertain)
- is_current_affairs_fan: +0.00 -> -0.19, sd 0.46  (still uncertain)

**Playbook changes:**

- added R1: "At level 3, pair the day's news with a lasting, widely known fact that points to this answer alone. A broad role many people have held plus a result only followers of the story saw gives other readers nothing to work with.". Reason: A level 3 clue is meant to be fair to any well-informed person, so it needs an identifying fact that does not depend on having followed that story. Evidence: ROONEY (level 3, 'Former England captain crowned winner of I'm a Celebrity') was left blank twice by the current affairs fan, even at R__N_Y. HOKUSAI ('Creator of The Great Wave') and BLOBBY ('Yellow-spotted pink menace of 1990s telly'), also level 3, were solved by all three readers. Expectation: When a level 3 clue has a person or other proper name as its answer, readers from outside that topic will not leave it blank once half or more of its letters are in place.

## Round 2 (2026-12-27): creator v1 -> v2

| persona | solved | predicted | P(5-6) predicted | in band | gave up |
|---|---|---|---|---|---|
| sports_fan | 5 | 5.73 | 0.569 | yes | no |
| entertainment_fan | 4 | 5.74 | 0.572 | no | no |
| current_affairs_fan | 5 | 5.6 | 0.573 | yes | no |

Clue levels used (1 readers only, 3 open to all): 1 1 1 1 2 2 2 3

**Diagnosis:** Two of three personas landed in band (sports 5, current affairs 5). Entertainment finished one short at 4, against a prediction of 5.74, so the puzzle ran slightly hard overall, which is for the refitted model to handle. The clear fairness failure was AXEL: all three readers left it blank, even at ___L and A___, because its level 2 clue asked for a pet's name that nobody could know without that story, and offered no second route to the word. FARAGE, GUSTO and LEYTON, all at level 1, were each solved only by the fan of their own topic, which is how that level should work; the entertainment fan's HENDON for LEYTON is an ordinary outsider's guess. CHIMNEYS, also level 1, was solved by all three, probably because 'Rooftop' helped once letters were in, but one case is too little for a rule. R1 was not tested, since the only level 3 answer was OCHE, which is not a proper name and was solved by everyone, so it stays unchanged.

**Solve model weights** (before -> after, posterior sd):

- intercept: +0.98 -> +0.44, sd 0.48  (still uncertain)
- own_topic: +1.41 -> +2.03, sd 0.75
- headline_self: +0.70 -> +0.78, sd 0.83  (still uncertain)
- headline_other: +0.00 -> +0.00, sd 0.70  (still uncertain)
- own_x_headline: +0.04 -> +0.02, sd 0.69  (still uncertain)
- clue_overlap: +0.06 -> +0.03, sd 0.69  (still uncertain)
- directness: +0.58 -> +0.52, sd 0.56  (still uncertain)
- off_x_directness: +0.01 -> +0.35, sd 0.70  (still uncertain)
- guessable: +0.39 -> +1.17, sd 0.64  (still uncertain)
- length: -0.04 -> +0.32, sd 0.45  (still uncertain)
- crossings: -0.00 -> +0.03, sd 0.47  (still uncertain)
- is_sports_fan: +0.21 -> +0.20, sd 0.44  (still uncertain)
- is_entertainment_fan: +0.23 -> +0.10, sd 0.44  (still uncertain)
- is_current_affairs_fan: -0.19 -> -0.20, sd 0.44  (still uncertain)

**Playbook changes:**

- added R2: "Avoid proposing a name that is known only from one story, such as a pet's or a private individual's, unless the word also has a familiar second sense that the clue can work into its account of the news.". Reason: Without a life outside the article, such a name cannot have a fair level 2 or 3 clue: readers who missed the story have nothing to reason from, and crossing letters do not help them confirm a guess. Evidence: AXEL (level 2, 'Prime ministerial bichon-poo whose planned arrival at No 10 worries Larry the cat's fans') was left blank by all three readers, by the sports and entertainment fans at ___L and by the current affairs fan at A___. The clue never used the word's familiar skating-jump sense. Expectation: No level 2 or 3 clue whose answer is a personal or pet name will be left blank by all three readers once at least one crossing letter is in place.

## Summary

Each round uses a different day's news, so these rows alone do not show that the creator improved; see evaluation.md for the same-day comparison.

| round | date | creator used | sports_fan | entertainment_fan | current_affairs_fan | personas in band (of 3) | mean distance to band |
|---|---|---|---|---|---|---|---|
| 1 | 2026-12-26 | v0 | 8 | 8 | 6 | 1 | 1.33 |
| 2 | 2026-12-27 | v1 | 5 | 4 | 5 | 2 | 0.33 |
