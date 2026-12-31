# Improvement log

Written by code, one entry per round.

## Round 1 (2026-12-26): creator v0 -> v1

| persona | solved | predicted | P(5-6) predicted | in band | gave up |
|---|---|---|---|---|---|
| sports_fan | 8 | 4.82 | 0.495 | no | no |
| entertainment_fan | 8 | 4.52 | 0.44 | no | no |
| current_affairs_fan | 8 | 4.55 | 0.445 | no | no |

Clue levels used (1 readers only, 3 open to all): 2 2 2 2 3 3 3 3

**Diagnosis:** The puzzle was too easy for everyone: all three personas solved 8/8, against predictions of 4.5 to 4.8. Outsiders often answered with no crossing letters: the current affairs fan got MOYES and ELBA blind, and the entertainment fan got HAWKE, COLOGNE and MOYES blind. All eight clues were level 2 or 3, and the model has already responded by raising its intercept and guessable weights, so difficulty is left to it. The only miss was the entertainment fan's IDRI for ELBA: they had identified the right person, but the clue never said which part of the name was wanted. On fun, all eight answers were proper names, and three were football managers clued by a similar club-and-boss formula, which made the solve repetitive. One puzzle is a small sample, so I am adding only two modest rules.

**Solve model weights** (before -> after, posterior sd):

- intercept: +0.00 -> +0.83, sd 0.88  (still uncertain)
- own_topic: +1.00 -> +1.13, sd 0.95  (still uncertain)
- headline_self: +0.00 -> +0.55, sd 0.88  (still uncertain)
- headline_other: +0.00 -> +0.00, sd 0.70  (still uncertain)
- own_x_headline: +0.00 -> +0.04, sd 0.69  (still uncertain)
- clue_overlap: +0.00 -> +0.08, sd 0.70  (still uncertain)
- directness: +0.50 -> +0.62, sd 0.67  (still uncertain)
- off_x_directness: +0.00 -> +0.21, sd 0.93  (still uncertain)
- guessable: +0.00 -> +1.08, sd 0.79  (still uncertain)
- length: +0.00 -> -0.01, sd 0.49  (still uncertain)
- crossings: +0.00 -> +0.02, sd 0.49  (still uncertain)
- is_sports_fan: +0.00 -> +0.06, sd 0.49  (still uncertain)
- is_entertainment_fan: +0.00 -> +0.08, sd 0.49  (still uncertain)
- is_current_affairs_fan: +0.00 -> +0.07, sd 0.49  (still uncertain)

**Playbook changes:**

- added R1: "When the answer is only part of a person's name, make clear which part is wanted, e.g. by giving the other part in the clue if the level allows it, or by adding 'surname' or 'first name'. Never leave solvers to guess which half fits.". Reason: A solver who has identified the right person should not miss because the clue hides which part of the name goes in the grid. Evidence: The entertainment fan answered IDRI for 2D ELBA with no crossings. They knew the actor, but 'Luther star who fronts a tear-jerking film' did not say a surname was wanted. Expectation: No wrong guess in the transcripts will be the other half, or a clipped form, of the correct person's name.
- added R2: "When several candidates are the same kind of person or thing, do not clue them with one repeated formula such as job plus employer. Build each clue on a different vivid detail from its own story: a quote, a mishap, an odd image.". Reason: Repeated clue shapes make the solve feel like filling in a staff list. A distinctive story detail is more fun and ties each clue firmly to the day's news. Evidence: MARESCA, EMERY and MOYES were all football managers introduced by club and role. The livelier part of each clue, such as the 'sacked in the morning' chant, came second to the job title. Expectation: Clues for same-kind answers in one puzzle will each rest on a different story detail, and no solver will enter one such answer in another's slot.

## Round 2 (2026-12-27): creator v1 -> v2

| persona | solved | predicted | P(5-6) predicted | in band | gave up |
|---|---|---|---|---|---|
| sports_fan | 6 | 5.64 | 0.744 | yes | no |
| entertainment_fan | 6 | 5.61 | 0.734 | yes | no |
| current_affairs_fan | 6 | 5.6 | 0.734 | yes | no |

Clue levels used (1 readers only, 3 open to all): 1 1 1 2 3 3 3 3

**Diagnosis:** All three personas solved 6 of 8, inside the band and close to the predicted 5.6 or so, so difficulty needs no comment beyond leaving it to the model. The level 1 clues worked as intended: the sports fan got TORP, the entertainment fan got HEAPS and the current affairs fan got SUMPTER, while nobody solved one outside their own topic. Five of the six misses were blanks, which suggests those clues were closed to outsiders rather than misleading. The exception was the entertainment fan's CHIP at ___P for TORP. 'Passer whose flipped ball over the top...' never said a surname was wanted, and a chip is a kind of flipped pass, so an ordinary word looked plausible. The other two level 1 clues said 'by surname' and drew no wrong guesses. R2 held up: HAVERTZ, MARKRAM and TORP each rested on a different incident, and none was entered in another's slot.

**Solve model weights** (before -> after, posterior sd):

- intercept: +0.83 -> +0.99, sd 0.68  (still uncertain)
- own_topic: +1.13 -> +1.96, sd 0.85
- headline_self: +0.55 -> +0.55, sd 0.88  (still uncertain)
- headline_other: +0.00 -> +0.00, sd 0.70  (still uncertain)
- own_x_headline: +0.04 -> +0.02, sd 0.69  (still uncertain)
- clue_overlap: +0.08 -> +0.11, sd 0.69  (still uncertain)
- directness: +0.62 -> +0.55, sd 0.65  (still uncertain)
- off_x_directness: +0.21 -> +0.93, sd 0.83  (still uncertain)
- guessable: +1.08 -> +0.84, sd 0.51  (still uncertain)
- length: -0.01 -> -0.02, sd 0.48  (still uncertain)
- crossings: +0.02 -> -0.00, sd 0.49  (still uncertain)
- is_sports_fan: +0.06 -> +0.06, sd 0.47  (still uncertain)
- is_entertainment_fan: +0.08 -> +0.10, sd 0.47  (still uncertain)
- is_current_affairs_fan: +0.07 -> +0.09, sd 0.47  (still uncertain)

**Playbook changes:**

- revised R1: "If the answer is a person's name or part of one, the clue must say so: give the other part if the level allows, or add 'surname' or 'first name'. A bare role noun can be misread as asking for an ordinary word." (was "When the answer is only part of a person's name, make clear which part is wanted, e.g. by giving the other part in the clue if the level allows it, or by adding 'surname' or 'first name'. Never leave solvers to guess which half fits."). Reason: The old rule covered confusion between the two halves of a name. This round showed a related fault: a clue that does not signal a name at all, so a solver reasonably enters a common word. Saying that a surname is wanted names the kind of answer without giving away who it is. Evidence: 5D TORP was clued as 'Passer whose flipped ball over the top...' with no surname signal, and the entertainment fan entered CHIP at ___P. HEAPS and SUMPTER, both marked 'by surname', drew only blanks from solvers who did not know them. Expectation: No wrong guess in the transcripts will be an ordinary word entered where a person's name was wanted, or the other half or a clipped form of the correct person's name.

## Round 3 (2026-12-28): creator v2 -> v3

| persona | solved | predicted | P(5-6) predicted | in band | gave up |
|---|---|---|---|---|---|
| sports_fan | 6 | 5.69 | 0.76 | yes | no |
| entertainment_fan | 6 | 5.74 | 0.763 | yes | no |
| current_affairs_fan | 6 | 5.66 | 0.754 | yes | no |

Clue levels used (1 readers only, 3 open to all): 1 1 1 2 3 3 3 3

**Diagnosis:** All three personas solved 6 of 8, in band and close to the predicted 5.66 to 5.74, so nothing here calls for a difficulty change. The only wrong entry was the sports fan's TRYST for PILOT. It fits 'Brewery' and the final T but ignores 'a plane's captain', so the clue did rule it out and I see a misreading, not a fault. The other misses were blanks on two level 1 answers in non-English spelling: ERUPCJA (sports and current affairs fans) and GETXO (entertainment and current affairs fans). Being closed to non-readers is what level 1 intends, but 'Film title' and 'Town' did not warn that the answer was not an English word or name, so crossing letters like ___P___ and G_T__ gave solvers little to reason from. R1 had one real test, ZIRKZEE clued with 'Surname', and all three solved it; R2 also held, with no same-kind answers confused, so both stay as they are.

**Solve model weights** (before -> after, posterior sd):

- intercept: +0.99 -> +0.85, sd 0.55  (still uncertain)
- own_topic: +1.96 -> +2.21, sd 0.79
- headline_self: +0.55 -> +0.65, sd 0.84  (still uncertain)
- headline_other: +0.00 -> +0.00, sd 0.70  (still uncertain)
- own_x_headline: +0.02 -> +0.02, sd 0.69  (still uncertain)
- clue_overlap: +0.11 -> +0.00, sd 0.69  (still uncertain)
- directness: +0.55 -> +0.37, sd 0.62  (still uncertain)
- off_x_directness: +0.93 -> +0.71, sd 0.73  (still uncertain)
- guessable: +0.84 -> +0.72, sd 0.45  (still uncertain)
- length: -0.02 -> +0.03, sd 0.47  (still uncertain)
- crossings: -0.00 -> +0.12, sd 0.47  (still uncertain)
- is_sports_fan: +0.06 -> +0.05, sd 0.45  (still uncertain)
- is_entertainment_fan: +0.10 -> +0.08, sd 0.45  (still uncertain)
- is_current_affairs_fan: +0.09 -> +0.08, sd 0.45  (still uncertain)

**Playbook changes:**

- added R3: "If the answer is a foreign-language word or title, or a place whose spelling would surprise an English reader, the clue must signal it by naming the language, country or region. At level 1, give that signal but no fact that singles out the answer.". Reason: A solver who is not told the answer is non-English cannot tell whether odd crossing letters are right or a mistake. Naming the language or country states the kind of thing wanted, which level 1 allows, without identifying it. Evidence: 3D ERUPCJA was clued only as 'Film title' and left blank by the sports fan and by the current affairs fan at ___P___. 1A GETXO was clued only as 'Town' and left blank by the entertainment fan at G____ and the current affairs fan at G_T__. Expectation: Every clue for a non-English answer will name its language, country or region, and no wrong guess in such a slot will be an ordinary English word or a place or title from a different country.

## Round 4 (2026-12-29): creator v3 -> v4

| persona | solved | predicted | P(5-6) predicted | in band | gave up |
|---|---|---|---|---|---|
| sports_fan | 7 | 5.38 | 0.716 | no | no |
| entertainment_fan | 7 | 5.92 | 0.679 | no | no |
| current_affairs_fan | 7 | 5.46 | 0.758 | no | no |

Clue levels used (1 readers only, 3 open to all): 1 1 1 1 3 3 3 3

**Diagnosis:** The puzzle was too easy for everyone: all three personas solved 7 of 8, against predictions of 5.4 to 5.9. The solve model has already been refitted on this, so I leave difficulty to it. There were no wrong guesses. The only misses were blanks: UXBRIDGE at ______G_ (sports and current affairs fans) and FINCH at _I_C_ (entertainment fan). Both clues named the kind of thing wanted and withheld the identifying fact, so these look like fair level 1 misses. The three surname clues (DICKENS, BROOK, DOWMAN) all signalled a surname and drew no misreadings, which fits R1, while R3 was not tested because no answer was foreign or a surprising foreign place name. The one craft fault was PRINTER: 'Machine that puts documents on paper' is a dictionary definition that gives the answer alone, with the banking hub story only tacked on.

**Solve model weights** (before -> after, posterior sd):

- intercept: +0.85 -> +1.23, sd 0.54
- own_topic: +2.21 -> +2.08, sd 0.78
- headline_self: +0.65 -> +0.64, sd 0.84  (still uncertain)
- headline_other: +0.00 -> +0.00, sd 0.70  (still uncertain)
- own_x_headline: +0.02 -> +0.02, sd 0.69  (still uncertain)
- clue_overlap: +0.00 -> +0.03, sd 0.69  (still uncertain)
- directness: +0.37 -> +0.32, sd 0.62  (still uncertain)
- off_x_directness: +0.71 -> +0.50, sd 0.70  (still uncertain)
- guessable: +0.72 -> +0.61, sd 0.48  (still uncertain)
- length: +0.03 -> -0.03, sd 0.45  (still uncertain)
- crossings: +0.12 -> +0.21, sd 0.46  (still uncertain)
- is_sports_fan: +0.05 -> +0.11, sd 0.44  (still uncertain)
- is_entertainment_fan: +0.08 -> +0.06, sd 0.43  (still uncertain)
- is_current_affairs_fan: +0.08 -> +0.14, sd 0.43  (still uncertain)

**Playbook changes:**

- added R4: "Do not write a dictionary definition and tack the story on after it. Let the story detail carry the clue, with just a short category word (machine, bird, town) to say what is wanted. If an everyday noun has no lively story detail, do not propose it.". Reason: When a definition already gives the answer, the story becomes decoration and the clue is dull. It also breaks the spirit of the requirement that every clue be about the day's story. A short category word keeps the clue fair without replacing the story. Evidence: 3A PRINTER was clued 'Machine that puts documents on paper, a rare sight in Britain's shared banking hubs'. The first half is a plain definition, and the sports and entertainment fans both solved it with no crossing letters. By contrast, 2D FINCH used only 'Bird' plus a story detail about a codename. Expectation: No clue will contain a phrase that would serve as a dictionary definition of its answer with the story removed, and every clue will still name the kind of thing wanted.

## Round 5 (2026-12-30): creator v4 -> v5

| persona | solved | predicted | P(5-6) predicted | in band | gave up |
|---|---|---|---|---|---|
| sports_fan | 6 | 5.97 | 0.6 | yes | no |
| entertainment_fan | 5 | 5.56 | 0.665 | yes | no |
| current_affairs_fan | 6 | 5.65 | 0.662 | yes | no |

Clue levels used (1 readers only, 3 open to all): 1 1 1 1 2 2 3 3

**Diagnosis:** All three personas landed in the band (6, 5 and 6 solved), close to predictions of 5.97, 5.56 and 5.65, so nothing here calls for a difficulty change. Each fan solved the level 1 clues on their own topic (SPICES and MARZIPAN, SANDY, COATES), and most of the misses were off-topic level 1 clues, as intended. Two of the wrong guesses say little about the clues: RATNER was a sensible rival tycoon for COATES at ____E_, and DORIS did not even fit the crossing letters ___D_. The third shows a small wording fault: 'Sweet stuff of the forgotten figurine' was meant to ask for a material, but the entertainment fan entered an object, LOLLIPOP, which fitted _____P__. The MAKEUP clue opened with 'Cosmetics', a straight synonym, so all three could solve it with the robot story as decoration, which is the fault R4 was meant to stop. R1 held, since no ordinary word was entered for a name, and R3 was barely tested, so I am only tightening R4.

**Solve model weights** (before -> after, posterior sd):

- intercept: +1.23 -> +1.27, sd 0.55
- own_topic: +2.08 -> +2.23, sd 0.77
- headline_self: +0.64 -> +0.73, sd 0.81  (still uncertain)
- headline_other: +0.00 -> +0.00, sd 0.70  (still uncertain)
- own_x_headline: +0.02 -> +0.03, sd 0.69  (still uncertain)
- clue_overlap: +0.03 -> +0.06, sd 0.69  (still uncertain)
- directness: +0.32 -> +0.38, sd 0.62  (still uncertain)
- off_x_directness: +0.50 -> +0.79, sd 0.70  (still uncertain)
- guessable: +0.61 -> +0.60, sd 0.48  (still uncertain)
- length: -0.03 -> +0.06, sd 0.44  (still uncertain)
- crossings: +0.21 -> +0.28, sd 0.46  (still uncertain)
- is_sports_fan: +0.11 -> +0.12, sd 0.43  (still uncertain)
- is_entertainment_fan: +0.06 -> -0.02, sd 0.43  (still uncertain)
- is_current_affairs_fan: +0.14 -> +0.21, sd 0.43  (still uncertain)

**Playbook changes:**

- revised R4: "Let the story detail carry the clue, with a short category word for what is wanted: broader than the answer, never a synonym or definition, and exact in kind (a material is not an object). Skip everyday nouns with no lively story detail." (was "Do not write a dictionary definition and tack the story on after it. Let the story detail carry the clue, with just a short category word (machine, bird, town) to say what is wanted. If an everyday noun has no lively story detail, do not propose it."). Reason: The old wording banned definitions but let a one-word synonym pass as the category word, which leaves the story as decoration. It also did not ask for the category to be precise, so a solver could reasonably enter the wrong kind of thing. Evidence: 6A MAKEUP was clued 'Cosmetics a San Francisco reporter hoped a robot would apply', where the first word is a synonym of the answer, and all three personas solved it. 2D MARZIPAN was clued 'Sweet stuff of the forgotten figurine', and the entertainment fan entered LOLLIPOP, an object rather than a material, at _____P__. Expectation: No clue will contain a synonym or definition of its answer, and no wrong guess for an ordinary noun will be a different kind of thing from the answer, such as an object where a material was wanted.

## Summary

Each round uses a different day's news, so these rows alone do not show that the creator improved; see evaluation.md for the same-day comparison.

| round | date | creator used | sports_fan | entertainment_fan | current_affairs_fan | personas in band (of 3) | mean distance to band |
|---|---|---|---|---|---|---|---|
| 1 | 2026-12-26 | v0 | 8 | 8 | 8 | 0 | 2.00 |
| 2 | 2026-12-27 | v1 | 6 | 6 | 6 | 3 | 0.00 |
| 3 | 2026-12-28 | v2 | 6 | 6 | 6 | 3 | 0.00 |
| 4 | 2026-12-29 | v3 | 7 | 7 | 7 | 0 | 1.00 |
| 5 | 2026-12-30 | v4 | 6 | 5 | 6 | 3 | 0.00 |
