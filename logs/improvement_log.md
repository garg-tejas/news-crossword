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

## Round 3 (2026-12-28): creator v2 -> v3

| persona | solved | predicted | P(5-6) predicted | in band | gave up |
|---|---|---|---|---|---|
| sports_fan | 6 | 5.93 | 0.727 | yes | no |
| entertainment_fan | 6 | 5.77 | 0.754 | yes | no |
| current_affairs_fan | 7 | 5.61 | 0.739 | no | no |

Clue levels used (1 readers only, 3 open to all): 1 1 1 2 3 3 3 3

**Diagnosis:** The sports and entertainment fans landed in band at 6 each. The current affairs fan reached 7 against a predicted 5.61, so the puzzle ran slightly easy for that reader, partly because they got the off-topic PLONKER from P_ON___. That is a difficulty matter for the refitted solve model, not the playbook. The level 3 clues worked as R1 intends: OCEAN, SPAIN, PASTY and COYOTES were solved by all three readers, often with no letters in place. The one fairness flaw was GRASS, where the entertainment and current affairs fans both entered CASES at ____S. Its clue called the answer only a 'browning souvenir', which never says what sort of thing is wanted, and the capitalised opening word may also have suggested the Browning gun name. By contrast, 'Insult' for PLONKER and 'ale maker' for PILOT named the category plainly. R2 was barely tested, as no answer was a name known only from one story, so both existing rules stay as they are.

**Solve model weights** (before -> after, posterior sd):

- intercept: +0.44 -> +0.58, sd 0.49  (still uncertain)
- own_topic: +2.03 -> +2.09, sd 0.74
- headline_self: +0.78 -> +0.83, sd 0.80  (still uncertain)
- headline_other: +0.00 -> +0.00, sd 0.70  (still uncertain)
- own_x_headline: +0.02 -> +0.04, sd 0.69  (still uncertain)
- clue_overlap: +0.03 -> +0.01, sd 0.69  (still uncertain)
- directness: +0.52 -> +0.51, sd 0.55  (still uncertain)
- off_x_directness: +0.35 -> +0.39, sd 0.71  (still uncertain)
- guessable: +1.17 -> +1.20, sd 0.60  (still uncertain)
- length: +0.32 -> +0.36, sd 0.44  (still uncertain)
- crossings: +0.03 -> +0.09, sd 0.46  (still uncertain)
- is_sports_fan: +0.20 -> +0.12, sd 0.44  (still uncertain)
- is_entertainment_fan: +0.10 -> +0.06, sd 0.44  (still uncertain)
- is_current_affairs_fan: -0.20 -> -0.03, sd 0.44  (still uncertain)

**Playbook changes:**

- added R3: "At level 1, name what kind of thing the answer is, such as a plant, an insult or a company, and not only the part it plays in the story. A loose role word like souvenir or item hides what is being asked and lets unrelated answers fit.". Reason: A level 1 clue may be closed to people who missed the article, but it should still tell them what sort of word is wanted, so that a miss feels fair and a wrong entry is not equally defensible. Evidence: GRASS (level 1, 'Browning souvenir that a reporter keeps in little labelled bags on a dresser') drew the same wrong answer, CASES, from both the entertainment and current affairs fans at ____S. PLONKER ('Insult whose repetition...') and PILOT ('Local ale maker...') stated their category, and neither drew a shared wrong answer. Expectation: Wrong guesses at level 1 clues will belong to the category the clue names, and no two readers will enter the same wrong answer from a different category.

## Round 4 (2026-12-29): creator v3 -> v4

| persona | solved | predicted | P(5-6) predicted | in band | gave up |
|---|---|---|---|---|---|
| sports_fan | 6 | 5.8 | 0.78 | yes | no |
| entertainment_fan | 6 | 5.74 | 0.768 | yes | no |
| current_affairs_fan | 7 | 5.87 | 0.766 | no | no |

Clue levels used (1 readers only, 3 open to all): 1 1 1 2 3 3 3 3

**Diagnosis:** The sports and entertainment fans landed in the band with 6 of 8, close to the predicted 5.8 and 5.74. The current affairs fan solved 7 against a predicted 5.87, so the puzzle was slightly too easy for that reader, which is a matter for the refitted solve model. All the misses were on level 1 clues outside the reader's own topic: PULP (sports fan at __L_), RIPLEY (sports fan at ______, entertainment fan at __P___) and RULLI (entertainment and current affairs fans at R__L_). Each of those was solved by the fan of its topic, RIPLEY and RULLI with no crossing letters, so level 1 worked as intended. The level 1 clues named their category (town, band, keeper) and no reader entered a wrong answer, which fits R3. All four level 3 answers (BRIGHTON, RUGBY, TORCH, NUNS) were solved by every reader, which fits R1, while R2 was not tested because no personal or pet name appeared at level 2 or 3. The news half of the TORCH clue ('UK advice says stock one, but says nothing of books') is cryptic because it never says what the advice is about, but everyone solved it, so one clue is not enough to justify a new rule and I am leaving the playbook unchanged.

**Solve model weights** (before -> after, posterior sd):

- intercept: +0.58 -> +0.74, sd 0.49  (still uncertain)
- own_topic: +2.09 -> +2.14, sd 0.73
- headline_self: +0.83 -> +0.71, sd 0.82  (still uncertain)
- headline_other: +0.00 -> +0.00, sd 0.70  (still uncertain)
- own_x_headline: +0.04 -> +0.04, sd 0.69  (still uncertain)
- clue_overlap: +0.01 -> +0.04, sd 0.69  (still uncertain)
- directness: +0.51 -> +0.50, sd 0.54  (still uncertain)
- off_x_directness: +0.39 -> +0.38, sd 0.73  (still uncertain)
- guessable: +1.20 -> +1.27, sd 0.58
- length: +0.36 -> +0.25, sd 0.44  (still uncertain)
- crossings: +0.09 -> +0.06, sd 0.46  (still uncertain)
- is_sports_fan: +0.12 -> +0.07, sd 0.44  (still uncertain)
- is_entertainment_fan: +0.06 -> +0.02, sd 0.43  (still uncertain)
- is_current_affairs_fan: -0.03 -> +0.10, sd 0.44  (still uncertain)

**Playbook changes:**

- none

## Round 5 (2026-12-30): creator v4 -> v5

| persona | solved | predicted | P(5-6) predicted | in band | gave up |
|---|---|---|---|---|---|
| sports_fan | 6 | 5.47 | 0.772 | yes | no |
| entertainment_fan | 7 | 6.04 | 0.692 | no | no |
| current_affairs_fan | 6 | 5.29 | 0.767 | yes | no |

Clue levels used (1 readers only, 3 open to all): 1 1 1 1 3 3 3 3

**Diagnosis:** The sports and current affairs fans landed in the band with 6 each, but the entertainment fan solved 7, so the puzzle was slightly too easy for that reader. All three readers beat their predictions (6, 7 and 6 against 5.47, 6.04 and 5.29), and the refitted solve model should handle that. The level 3 clues worked as R1 intends: COPPER, POUNDLAND, ALDI and LAMPARD each paired the news with a lasting fact, and every reader solved them. The one clear clue-writing fault was MACPHEE. Its job label, 'Dead-ball guru', is football jargon, and the entertainment fan entered ROUTINE at ______E, a thing rather than a person and an echo of the clue's own last word. SANDY was left blank at ___D_ by the sports and current affairs fans but solved by the entertainment fan, which is how a level 1 clue should behave. EFIRA was solved by both readers from outside its topic despite being level 1, but one case does not show that the clue leaked.

**Solve model weights** (before -> after, posterior sd):

- intercept: +0.74 -> +0.83, sd 0.50  (still uncertain)
- own_topic: +2.14 -> +2.11, sd 0.74
- headline_self: +0.71 -> +1.38, sd 0.76  (still uncertain)
- headline_other: +0.00 -> +0.00, sd 0.70  (still uncertain)
- own_x_headline: +0.04 -> +0.03, sd 0.69  (still uncertain)
- clue_overlap: +0.04 -> +0.05, sd 0.69  (still uncertain)
- directness: +0.50 -> +0.43, sd 0.54  (still uncertain)
- off_x_directness: +0.38 -> +0.29, sd 0.72  (still uncertain)
- guessable: +1.27 -> +1.27, sd 0.57
- length: +0.25 -> +0.10, sd 0.43  (still uncertain)
- crossings: +0.06 -> +0.07, sd 0.46  (still uncertain)
- is_sports_fan: +0.07 -> +0.04, sd 0.43  (still uncertain)
- is_entertainment_fan: +0.02 -> +0.08, sd 0.43  (still uncertain)
- is_current_affairs_fan: +0.10 -> +0.09, sd 0.43  (still uncertain)

**Playbook changes:**

- revised R3: "At level 1, say in plain words what kind of thing the answer is, such as a plant, an insult or a company. A loose role word like souvenir, or a topic's jargon for a job, hides what is being asked and lets unrelated answers fit." (was "At level 1, name what kind of thing the answer is, such as a plant, an insult or a company, and not only the part it plays in the story. A loose role word like souvenir or item hides what is being asked and lets unrelated answers fit."). Reason: The rule's expectation that wrong guesses stay within the named category failed this round. The clue did name a role, but in specialist jargon that a reader from outside the topic may not recognise as a person's job. Plain wording keeps the clue closed to non-readers while making clear what is wanted. Evidence: MACPHEE (level 1, 'Dead-ball guru tipped for a festive bonus after a tenth league goal from his routines') drew ROUTINE from the entertainment fan at ______E, a thing instead of a person. The current affairs fan left it blank at the same pattern. Earlier, GRASS, clued as a 'souvenir', drew CASES from two readers. Expectation: Wrong guesses at level 1 clues will belong to the category the clue names; in particular, no reader will enter a common noun for a thing when the answer is a person.

## Summary

Each round uses a different day's news, so these rows alone do not show that the creator improved; see evaluation.md for the same-day comparison.

| round | date | creator used | sports_fan | entertainment_fan | current_affairs_fan | personas in band (of 3) | mean distance to band |
|---|---|---|---|---|---|---|---|
| 1 | 2026-12-26 | v0 | 8 | 8 | 6 | 1 | 1.33 |
| 2 | 2026-12-27 | v1 | 5 | 4 | 5 | 2 | 0.33 |
| 3 | 2026-12-28 | v2 | 6 | 6 | 7 | 2 | 0.33 |
| 4 | 2026-12-29 | v3 | 6 | 6 | 7 | 2 | 0.33 |
| 5 | 2026-12-30 | v4 | 6 | 7 | 6 | 2 | 0.33 |
