# Improvement log

Written by code, one entry per round.

## Round 1 (2026-12-26): creator v0 -> v1

| persona | solved | predicted | P(5-6) predicted | in band | gave up |
|---|---|---|---|---|---|
| sports_fan | 8 | 4.61 | 0.459 | no | no |
| entertainment_fan | 8 | 4.63 | 0.461 | no | no |
| current_affairs_fan | 8 | 4.96 | 0.516 | no | no |

Clue levels used (1 readers only, 3 open to all): 2 2 2 2 3 3 3 3

**Diagnosis:** The puzzle was far too easy: all three personas solved 8/8 with no misses, against predictions of 4.6 to 5.0. The solve model has already been refitted on this (intercept +1.18, guessable +0.97), so overall difficulty is left to it. No clue drew a rival answer or a wrong guess, so there is no sign of unfairness to solvers. The one craft fault is that several level 2 clues stacked independent giveaways and so read like level 3. YEW had a churchyard tree plus a sound-alike, TWIXMAS had the festive in-between days plus a hidden chocolate bar, and DELILAH had Samson's barber plus a Tom Jones hit. Off-topic personas filled YEW and TWIXMAS with no crossing letters, while DELILAH always had one or two letters in place, so its evidence is weaker. With only one puzzle to go on, one narrow rule is enough.

**Solve model weights** (before -> after, posterior sd):

- intercept: +0.00 -> +1.18, sd 0.80  (still uncertain)
- own_topic: +1.00 -> +1.39, sd 0.88  (still uncertain)
- headline_self: +0.00 -> +0.00, sd 1.00  (still uncertain)
- headline_other: +0.00 -> +0.00, sd 0.70  (still uncertain)
- own_x_headline: +0.00 -> +0.00, sd 0.70  (still uncertain)
- clue_overlap: +0.00 -> +0.04, sd 0.70  (still uncertain)
- directness: +0.50 -> +0.67, sd 0.66  (still uncertain)
- off_x_directness: +0.00 -> +0.21, sd 0.93  (still uncertain)
- guessable: +0.00 -> +0.97, sd 0.74  (still uncertain)
- length: +0.00 -> -0.10, sd 0.47  (still uncertain)
- crossings: +0.00 -> -0.03, sd 0.49  (still uncertain)
- is_sports_fan: +0.00 -> +0.10, sd 0.48  (still uncertain)
- is_entertainment_fan: +0.00 -> +0.10, sd 0.48  (still uncertain)
- is_current_affairs_fan: +0.00 -> +0.10, sd 0.48  (still uncertain)

**Playbook changes:**

- added R1: "In a level 2 clue, pair the story with one outside hint only: a definition, a namesake, a sound-alike or a hidden word. Stacking two gives the answer away by accident and turns it into a level 3 clue. Keep the hint that is most fun.". Reason: Stacked hints leak the answer and blur level 2 into level 3, so the clue no longer matches its label. Evidence: YEW (churchyard tree + sounds like its customer) was solved from ___ by the entertainment and current affairs fans. TWIXMAS (in-between days + hidden chocolate bar) was solved from a blank grid entry by the entertainment fan. DELILAH combined Samson's barber with a Tom Jones song. Expectation: Level 2 clues will each carry a single outside hint alongside the story, will still point to one answer with no rival guesses in the transcripts, and will read as clearly distinct from the level 3 clue for the same word.

## Round 2 (2026-12-27): creator v1 -> v2

| persona | solved | predicted | P(5-6) predicted | in band | gave up |
|---|---|---|---|---|---|
| sports_fan | 5 | 5.83 | 0.606 | yes | yes |
| entertainment_fan | 4 | 5.76 | 0.601 | no | yes |
| current_affairs_fan | 5 | 5.87 | 0.598 | yes | no |

Clue levels used (1 readers only, 3 open to all): 1 1 1 1 2 2 2 3

**Diagnosis:** The puzzle ran a little too hard: the sports and current affairs fans landed on 5, but the entertainment fan got only 4 against 5.76 predicted. That is for the solve model, which has already been refitted on it. Most off-topic misses were level 1 clues working as intended: SUNDAY, CLOCKWORK and PBLUNITED were each solved only by the fan of that topic. The fairness problem was DRAYTON, a level 2 clue rated 82 guessable. Both non-sports fans left it blank, even with __A___N showing, because its only outside help was a charade built on the rare word 'dray'. PBLUNITED is also a weak answer, since initials fused to a word look like nonsense in the grid and the clue never hinted at an abbreviation. R1 held up: NEO and CHELSEA each used one namesake hint, and all three fans solved them without a rival guess.

**Solve model weights** (before -> after, posterior sd):

- intercept: +1.18 -> +0.40, sd 0.64  (still uncertain)
- own_topic: +1.39 -> +2.14, sd 0.77
- headline_self: +0.00 -> +0.23, sd 0.76  (still uncertain)
- headline_other: +0.00 -> +0.00, sd 0.70  (still uncertain)
- own_x_headline: +0.00 -> +0.10, sd 0.68  (still uncertain)
- clue_overlap: +0.04 -> -0.07, sd 0.69  (still uncertain)
- directness: +0.67 -> +0.83, sd 0.59  (still uncertain)
- off_x_directness: +0.21 -> +1.16, sd 0.81  (still uncertain)
- guessable: +0.97 -> +0.97, sd 0.61  (still uncertain)
- length: -0.10 -> -0.16, sd 0.44  (still uncertain)
- crossings: -0.03 -> -0.16, sd 0.48  (still uncertain)
- is_sports_fan: +0.10 -> +0.11, sd 0.46  (still uncertain)
- is_entertainment_fan: +0.10 -> -0.03, sd 0.45  (still uncertain)
- is_current_affairs_fan: +0.10 -> +0.02, sd 0.46  (still uncertain)

**Playbook changes:**

- added R2: "If a level 2 clue builds the answer from parts, every part must be an everyday word with an obvious definition. If a part is rare or old-fashioned, drop the wordplay and use a namesake, sound-alike or plain association instead.". Reason: Wordplay that depends on an obscure part gives outsiders nothing to work with, so a level 2 clue behaves like a level 1 clue with decoration. Evidence: DRAYTON ('a horse-drawn cart plus a heavy weight') was rated 82 guessable, but the entertainment fan left it blank at __A____ and the current affairs fan at __A___N. The familiar namesake hints for CHELSEA and NEO were solved by all three fans. Expectation: When a level 2 clue uses wordplay, solvers who did not read the article will offer a real attempt built from its parts, not a blank, and no transcript will show a solver stuck on an obscure component.
- added R3: "Avoid answers that fuse initials or an abbreviation to a full word, or that look like a random string once spaces and punctuation go. Prefer a real word or name from the same story. If you must use one, have the clue signal the short form.". Reason: Fused strings do not look like words, so crossing letters mislead solvers and the finished entry is unsatisfying. The solver is also never told that an abbreviation is wanted. Evidence: PBLUNITED was clued only as an 'alliance of five Old Trafford fan groups', with no sign that the entry starts with initials. The entertainment fan had P_L______ and the current affairs fan P________, and both left it blank. This is one case, so the rule is provisional. Expectation: Entries will be recognisable as words or names once filled, and any abbreviated answer will have a clue that signals the short form, so no solver is left unsure what form of answer is wanted.

## Round 3 (2026-12-28): creator v2 -> v3

| persona | solved | predicted | P(5-6) predicted | in band | gave up |
|---|---|---|---|---|---|
| sports_fan | 6 | 5.79 | 0.784 | yes | no |
| entertainment_fan | 7 | 5.7 | 0.782 | no | no |
| current_affairs_fan | 7 | 5.73 | 0.794 | no | no |

Clue levels used (1 readers only, 3 open to all): 1 1 1 2 3 3 3 3

**Diagnosis:** The sports fan landed in band at 6/8, but the entertainment and current affairs fans each got 7/8, so the puzzle ran slightly easy against predictions of about 5.7. That is the solve model's job, and it has already been refitted. The four level 3 words (QANTAS, NARUTO, OCEAN, HOWE) were solved by everyone, as intended. Two clues did not match their labels. TRIONDA, at level 2, gave both a definition ('World Cup ball') and the meaning of its name ('three waves'), and both off-topic fans solved it from _R_____. SINGHATEH, at level 1, gave his club and first name, and both off-topic fans completed it from partial letters, though the crossings may explain much of that. The only misses were blanks on CAIN and DALICE by off-topic readers, which is how level 1 should behave, and no transcript shows a rival answer.

**Solve model weights** (before -> after, posterior sd):

- intercept: +0.40 -> +0.65, sd 0.60  (still uncertain)
- own_topic: +2.14 -> +2.13, sd 0.76
- headline_self: +0.23 -> +0.03, sd 0.77  (still uncertain)
- headline_other: +0.00 -> +0.00, sd 0.70  (still uncertain)
- own_x_headline: +0.10 -> +0.10, sd 0.68  (still uncertain)
- clue_overlap: -0.07 -> -0.13, sd 0.69  (still uncertain)
- directness: +0.83 -> +0.72, sd 0.57  (still uncertain)
- off_x_directness: +1.16 -> +0.83, sd 0.77  (still uncertain)
- guessable: +0.97 -> +1.08, sd 0.58  (still uncertain)
- length: -0.16 -> +0.09, sd 0.43  (still uncertain)
- crossings: -0.16 -> +0.29, sd 0.45  (still uncertain)
- is_sports_fan: +0.11 -> +0.01, sd 0.45  (still uncertain)
- is_entertainment_fan: -0.03 -> +0.05, sd 0.45  (still uncertain)
- is_current_affairs_fan: +0.02 -> +0.11, sd 0.45  (still uncertain)

**Playbook changes:**

- revised R1: "In a level 2 clue, pair the story with one outside hint only: a definition, a namesake, a sound-alike, a hidden word or what the name means. Saying exactly what the answer is already counts as that hint, so add no second one. Keep the most fun one." (was "In a level 2 clue, pair the story with one outside hint only: a definition, a namesake, a sound-alike or a hidden word. Stacking two gives the answer away by accident and turns it into a level 3 clue. Keep the hint that is most fun."). Reason: The rule was active but a stacked clue still got through, probably because the writer did not count a plain identification, or the meaning of a name, as an outside hint. This closes that gap without changing the rule's aim. Evidence: TRIONDA's level 2 clue combined 'World Cup ball' with 'a name hinting at three waves'. It was rated 95 guessable, close to the level 3 clues at 97 to 99, and the entertainment and current affairs fans both solved it from _R_____. Expectation: No level 2 clue will both identify the answer outright and add wordplay or a name meaning, and each will read as clearly distinct from the level 3 clue for the same word, with no rival answers in the transcripts.
- added R4: "In a level 1 clue for a person, give their role in the story but not their first name. A first name beside a club, job or book title singles them out to anyone who knows the field. Use a detail from the article that its readers will remember.". Reason: A level 1 clue should name the kind of thing wanted without a fact that singles out the answer. A first name is a lookup key, not a story detail, and it is less fun than something the reader recalls from the article. Evidence: SINGHATEH's level 1 clue gave 'Sparta Prague player, Ebrima by name', and two fans who had not read the article completed it from S_N__A_EH and S_N__A__H. DALICE's clue also gave a first name ('Haitian David'), though both off-topic fans left it blank. The crossings may explain part of the first case, so this rule is provisional. Expectation: Level 1 clues for people will rest on a remembered story detail and carry no first name. Readers of the article will still name the person without rival guesses, and the clue will still make plain what kind of person is wanted.

## Round 4 (2026-12-29): creator v3 -> v4

| persona | solved | predicted | P(5-6) predicted | in band | gave up |
|---|---|---|---|---|---|
| sports_fan | 6 | 5.74 | 0.805 | yes | no |
| entertainment_fan | 6 | 5.68 | 0.71 | yes | no |
| current_affairs_fan | 6 | 5.65 | 0.716 | yes | no |

Clue levels used (1 readers only, 3 open to all): 1 1 1 1 2 3 3 3

**Diagnosis:** All three fans solved 6 of 8, in band and close to the predicted 5.65 to 5.74, so difficulty needs no comment beyond what the refitted model already has. The clearest fairness fault was the FROGS clue, 'Red ___, the group handing icy poles and water'. The entertainment fan (from _____) and the current affairs fan (from ____S) both answered CROSS, a better-known five-letter fit that suits the story and even shares the final S. DICKINSON's level 2 clue located the answer exactly as half of a stadium name and also gave the poet's first name; it was rated 99 guessable, level with the level 3 clues, and the entertainment fan got it with no letters, so R1's expectation was not met. The misses on ARTEX and KREMLYN were blanks by off-topic fans on level 1 clues, while the on-topic fan solved each, which is how level 1 should work. The entertainment fan's POUNDSTRETCHER did not fit the grid length and was corrected with more crossings, so it does not justify a rule. R2, R3 and R4 were barely tested, with no clue built from parts, no fused abbreviation and no level 1 clue for a person, so I leave them unchanged.

**Solve model weights** (before -> after, posterior sd):

- intercept: +0.65 -> +0.63, sd 0.61  (still uncertain)
- own_topic: +2.13 -> +2.28, sd 0.74
- headline_self: +0.03 -> -0.03, sd 0.79  (still uncertain)
- headline_other: +0.00 -> +0.00, sd 0.70  (still uncertain)
- own_x_headline: +0.10 -> +0.08, sd 0.68  (still uncertain)
- clue_overlap: -0.13 -> +0.01, sd 0.69  (still uncertain)
- directness: +0.72 -> +0.66, sd 0.55  (still uncertain)
- off_x_directness: +0.83 -> +0.87, sd 0.71  (still uncertain)
- guessable: +1.08 -> +1.31, sd 0.53
- length: +0.09 -> +0.31, sd 0.42  (still uncertain)
- crossings: +0.29 -> +0.29, sd 0.44  (still uncertain)
- is_sports_fan: +0.01 -> +0.02, sd 0.45  (still uncertain)
- is_entertainment_fan: +0.05 -> +0.04, sd 0.44  (still uncertain)
- is_current_affairs_fan: +0.11 -> +0.09, sd 0.44  (still uncertain)

**Playbook changes:**

- revised R1: "In a level 2 clue, pair the story with one outside hint only: a definition, namesake, sound-alike, hidden word or meaning. Saying exactly what the answer is uses up that hint. Describe a namesake without giving the rest of their name." (was "In a level 2 clue, pair the story with one outside hint only: a definition, a namesake, a sound-alike, a hidden word or what the name means. Saying exactly what the answer is already counts as that hint, so add no second one. Keep the most fun one."). Reason: The rule was active, but a clue still both pinpointed the answer and added a namesake. Giving the namesake's other name turns the hint into a simple name completion, so the level 2 clue reads like a level 3 one and leaves nothing to work out. Evidence: DICKINSON's level 2 clue, 'Second half of Everton's stadium name, shared with the American poet Emily', was rated 99 guessable against 94 to 99 for the level 3 clues. The entertainment fan solved it from _________ with no letters. TRIONDA's stacked level 2 clue showed a similar fault earlier. Expectation: Level 2 clues will carry a single outside hint, and namesakes will be described rather than part-named. Each will read as clearly distinct from the level 3 clue for the same word, with no rival answers in the transcripts.
- added R5: "Before leaving a gap in a phrase or name, check whether a more familiar word of the same length also fits both the gap and the story. If one does, add a story detail that rules it out, or ask for the answer another way.". Reason: A gap invites the best-known completion. If that word also suits the story and the length, a solver who reasons well is marked wrong, which is unfair at any level. Evidence: For 'Red ___, the group handing icy poles and water to sweltering fans', the entertainment fan answered CROSS from _____ and the current affairs fan answered CROSS from ____S. The answer was FROGS, and nothing in the clue ruled out the better-known aid group. This is one clue, but two of three solvers fell for the same rival. Expectation: No transcript will show a solver entering a familiar phrase completion that fits the clue, the length and the story but is not the answer. Wrong guesses on gap clues will not converge on one shared rival.

## Round 5 (2026-12-30): creator v4 -> v5

| persona | solved | predicted | P(5-6) predicted | in band | gave up |
|---|---|---|---|---|---|
| sports_fan | 6 | 5.72 | 0.834 | yes | no |
| entertainment_fan | 6 | 5.62 | 0.841 | yes | no |
| current_affairs_fan | 5 | 5.58 | 0.813 | yes | no |

Clue levels used (1 readers only, 3 open to all): 1 1 1 2 2 3 3 3

**Diagnosis:** All three fans landed in the band (6, 6 and 5, against predictions of 5.72, 5.62 and 5.58), so overall difficulty needs no comment beyond what the refitted model already holds. The level 1 clues for people were fair: each fan solved the one from their own topic (IBEH, EMMELINE, LILLEY), and every off-topic attempt failed. The clear clue fault was JOLIE at level 2. It gave her job, her role and the film title, then added the French meaning of her name; it was rated 99 guessable, above all three level 3 clues, and every fan solved it with no letters. MAYO shows the level working better: one story detail plus one described association, solved by two fans and left blank by the current affairs fan at ____. The entertainment fan's DIGGER for LILLEY suggests that the quoted jargon ('the hard stuff', 'a hockey stick') may have obscured that a person's name was wanted, but one off-topic miss is too little to justify a rule.

**Solve model weights** (before -> after, posterior sd):

- intercept: +0.63 -> +0.52, sd 0.59  (still uncertain)
- own_topic: +2.28 -> +2.44, sd 0.73
- headline_self: -0.03 -> +0.09, sd 0.79  (still uncertain)
- headline_other: +0.00 -> +0.00, sd 0.70  (still uncertain)
- own_x_headline: +0.08 -> +0.10, sd 0.68  (still uncertain)
- clue_overlap: +0.01 -> -0.03, sd 0.69  (still uncertain)
- directness: +0.66 -> +0.64, sd 0.54  (still uncertain)
- off_x_directness: +0.87 -> +0.87, sd 0.72  (still uncertain)
- guessable: +1.31 -> +1.36, sd 0.51
- length: +0.31 -> +0.31, sd 0.42  (still uncertain)
- crossings: +0.29 -> +0.29, sd 0.44  (still uncertain)
- is_sports_fan: +0.02 -> +0.05, sd 0.45  (still uncertain)
- is_entertainment_fan: +0.04 -> +0.10, sd 0.44  (still uncertain)
- is_current_affairs_fan: +0.09 -> -0.03, sd 0.44  (still uncertain)

**Playbook changes:**

- revised R1: "In a level 2 clue, add just one outside hint to the story: a namesake, sound-alike, hidden word or meaning. If the story half alone names the answer to outsiders, use a different story detail. Describe a namesake; never part-name it." (was "In a level 2 clue, pair the story with one outside hint only: a definition, namesake, sound-alike, hidden word or meaning. Saying exactly what the answer is uses up that hint. Describe a namesake without giving the rest of their name."). Reason: The rule was active, but a level 2 clue still read like a level 3 one. The old wording limited the outside hints without making the writer check whether the story half already gave the answer away. When it does, the added hint is redundant and there is nothing to work out. Evidence: JOLIE's level 2 clue, 'Actress, her name French for 'pretty', who plays an opera diva in BBC Two's film Maria', was rated 99 guessable against 95 to 97 for the level 3 clues, and all three fans solved it from _____. MAYO's level 2 clue, with a little-known official and one sandwich-spread hint, was rated 80 and stayed distinct. Expectation: In level 2 clues, the story half will not identify the answer to a general reader by itself, so the single outside hint will do real work. Each will read as clearly distinct from the level 3 clue for the same word, with no rival answers in the transcripts.

## Summary

Each round uses a different day's news, so these rows alone do not show that the creator improved; see evaluation.md for the same-day comparison.

| round | date | creator used | sports_fan | entertainment_fan | current_affairs_fan | personas in band (of 3) | mean distance to band |
|---|---|---|---|---|---|---|---|
| 1 | 2026-12-26 | v0 | 8 | 8 | 8 | 0 | 2.00 |
| 2 | 2026-12-27 | v1 | 5 | 4 | 5 | 2 | 0.33 |
| 3 | 2026-12-28 | v2 | 6 | 7 | 7 | 1 | 0.67 |
| 4 | 2026-12-29 | v3 | 6 | 6 | 6 | 3 | 0.00 |
| 5 | 2026-12-30 | v4 | 6 | 6 | 5 | 3 | 0.00 |
