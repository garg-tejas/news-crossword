# Improvement log

Written by code, one entry per round.

## Round 1 (2026-12-26): creator v0 -> v1

| persona | solved | predicted | P(5-6) predicted | in band | gave up |
|---|---|---|---|---|---|
| sports_fan | 8 | 4.61 | 0.457 | no | no |
| entertainment_fan | 8 | 4.76 | 0.485 | no | no |
| current_affairs_fan | 7 | 4.8 | 0.493 | no | no |

Clue levels used (1 readers only, 3 open to all): 2 2 2 2 3 3 3 3

**Diagnosis:** The puzzle was too easy: solves were 8, 8 and 7 against predictions of 4.6 to 4.8, so every persona finished above the band. Many answers fell with little or no crossing help. The sports fan got HAALAND and SULK from blank grids, the entertainment fan got LULAMBA from L______, and the current affairs fan got ELBA and TWIXMAS from blanks. That is a calibration miss, and the refit has already responded (intercept +1.13, guessable +0.86), so I leave difficulty to the model. The only miss was the current affairs fan leaving SUCHET blank at S_C__T. That clue offered only a character name from one TV special, so a non-reader had nothing about the actor to reason from. Separately, the LIPA clue printed 'Dua', which turns the clue into completing a name. With one puzzle played, I add only two rules, both on clue craft.

**Solve model weights** (before -> after, posterior sd):

- intercept: +0.00 -> +1.13, sd 0.72  (still uncertain)
- own_topic: +1.00 -> +1.38, sd 0.88  (still uncertain)
- headline_self: +0.00 -> +0.20, sd 0.81  (still uncertain)
- headline_other: +0.00 -> -0.18, sd 0.65  (still uncertain)
- own_x_headline: +0.00 -> +0.06, sd 0.68  (still uncertain)
- clue_overlap: +0.00 -> +0.08, sd 0.69  (still uncertain)
- directness: +0.50 -> +0.74, sd 0.65  (still uncertain)
- off_x_directness: +0.00 -> +0.35, sd 0.90  (still uncertain)
- guessable: +0.00 -> +0.86, sd 0.82  (still uncertain)
- length: +0.00 -> -0.07, sd 0.48  (still uncertain)
- crossings: +0.00 -> +0.00, sd 0.49  (still uncertain)
- is_sports_fan: +0.00 -> +0.18, sd 0.47  (still uncertain)
- is_entertainment_fan: +0.00 -> +0.13, sd 0.48  (still uncertain)
- is_current_affairs_fan: +0.00 -> -0.03, sd 0.47  (still uncertain)

**Playbook changes:**

- added R1: "When the answer is a person, don't let a level 2 or 3 clue rest only on a minor story detail such as a character name. Add a handle from their wider career: hinted at level 2, plain at level 3. Keep level 1 to the story.". Reason: A non-reader who knows the person well still has nothing to work with if the clue cites only an obscure detail from the article. Evidence: SUCHET (level 2) was clued only as 'Guest star as the mysterious Dr Caspian in the Ludwig Christmas special'. The current affairs fan left it blank even with S_C__T, the only miss of the round. Nothing in the clue pointed to the actor's well-known career. Expectation: When non-readers miss a person clued at level 2 or 3, they offer a plausible wrong name rather than leaving it blank with half or more of the letters in place.
- added R2: "Never print the other half of a person's name in the clue when the answer is their surname or first name. Describe them by what they did in the story or are known for, so the solver identifies a person instead of completing a name.". Reason: Printing half the name leaks the answer by accident and makes the rest of the clue, including the story detail, irrelevant. Evidence: The LIPA clue read 'Levitating singer Dua, whose odd Diet Coke recipe set TikTok talking'. 'Dua' alone settles the answer, so the song pun and the story detail did no work. All three personas solved it, though each also had at least one crossing letter. Expectation: No clue for a person's name contains another part of that name, and each such clue still points to one identifiable person through description alone.

## Round 2 (2026-12-27): creator v1 -> v2

| persona | solved | predicted | P(5-6) predicted | in band | gave up |
|---|---|---|---|---|---|
| sports_fan | 5 | 5.69 | 0.634 | yes | yes |
| entertainment_fan | 6 | 5.82 | 0.627 | yes | no |
| current_affairs_fan | 7 | 5.78 | 0.629 | no | no |

Clue levels used (1 readers only, 3 open to all): 1 1 1 1 2 3 3 3

**Diagnosis:** The sports fan (5) and entertainment fan (6) landed in band. The current affairs fan solved 7, one too many, which is a difficulty matter for the already refitted solve model. That fan got EXETER, a level 1 sports clue, only with E_E__R in place, and missed only HEAPS. The one clear fairness fault was EXETER: 'Team that clung on with 13 players' drew CHIEFS from the sports fan, the clue's own readership. CHIEFS is the same club's nickname and also has six letters, so the clue did not say which name it wanted. The other misses were blanks on level 1 clues outside the solver's topic (HEAPS, FARAGE, EUROSTAR), which is how level 1 is meant to work. R2 held, with no clue printing part of a person's name. R1 was barely tested, because the only person clued at level 2 or 3 was ROOT and everyone solved it, so both rules stay unchanged.

**Solve model weights** (before -> after, posterior sd):

- intercept: +1.13 -> +1.08, sd 0.60  (still uncertain)
- own_topic: +1.38 -> +1.66, sd 0.81
- headline_self: +0.20 -> +0.62, sd 0.74  (still uncertain)
- headline_other: -0.18 -> -0.21, sd 0.66  (still uncertain)
- own_x_headline: +0.06 -> +0.09, sd 0.68  (still uncertain)
- clue_overlap: +0.08 -> -0.01, sd 0.69  (still uncertain)
- directness: +0.74 -> +0.79, sd 0.59  (still uncertain)
- off_x_directness: +0.35 -> +0.80, sd 0.79  (still uncertain)
- guessable: +0.86 -> +0.73, sd 0.68  (still uncertain)
- length: -0.07 -> -0.16, sd 0.47  (still uncertain)
- crossings: +0.00 -> +0.14, sd 0.49  (still uncertain)
- is_sports_fan: +0.18 -> +0.01, sd 0.45  (still uncertain)
- is_entertainment_fan: +0.13 -> +0.12, sd 0.46  (still uncertain)
- is_current_affairs_fan: -0.03 -> +0.14, sd 0.46  (still uncertain)

**Playbook changes:**

- added R3: "If the answer is one of several names for the same thing (a team's place or nickname, a firm or its brand), word the clue so only one fits: ask for the city, the nickname or the brand, not just 'team' or 'company'. Reveal no more than that at level 1.". Reason: A solver who knows the story can identify the right subject and still enter a different valid name for it, which is unfair to the very reader the clue is meant to reward. Evidence: EXETER was clued as 'Team that clung on with 13 players and won by a single point'. The sports fan first answered CHIEFS, the same club's nickname and also six letters, and was marked wrong. They got EXETER only on a second try with the E in place. Expectation: No solver enters an alternative name for the correct team, company or organisation; wrong guesses on such answers name a different entity altogether.

## Round 3 (2026-12-28): creator v2 -> v3

| persona | solved | predicted | P(5-6) predicted | in band | gave up |
|---|---|---|---|---|---|
| sports_fan | 5 | 5.83 | 0.7 | yes | yes |
| entertainment_fan | 5 | 5.29 | 0.771 | yes | no |
| current_affairs_fan | 4 | 5.35 | 0.733 | no | no |

Clue levels used (1 readers only, 3 open to all): 1 1 1 1 3 3 3 3

**Diagnosis:** The puzzle was slightly too hard: the sports and entertainment fans landed in the band with 5 each, but the current affairs fan got 4 against a predicted 5.35. The clearest fault was one clue, not the overall mix. OCEAN, at level 3, opened with 'Blonde singer', meant as a nod to the album Blonde but naturally read as hair colour. Both non-entertainment personas entered KYLIE, a sensible answer to the clue as worded, and a fair clue there could have put the current affairs fan in the band. The other misses were all level 1 clues (TIELEMANS, ALUKO, WESTAWAY, CRANSTON) left blank by non-readers and solved by the matching fan, which is how level 1 should work. Overall difficulty is left to the refitted solve model, which now leans much more on guessability (+0.73 to +1.68). WESTAWAY, a quoted spokesman, was a dull answer for anyone who had not read the story, but one case is not enough for a rule.

**Solve model weights** (before -> after, posterior sd):

- intercept: +1.08 -> +0.62, sd 0.56  (still uncertain)
- own_topic: +1.66 -> +2.05, sd 0.75
- headline_self: +0.62 -> +0.47, sd 0.71  (still uncertain)
- headline_other: -0.21 -> -0.06, sd 0.66  (still uncertain)
- own_x_headline: +0.09 -> +0.11, sd 0.67  (still uncertain)
- clue_overlap: -0.01 -> +0.02, sd 0.69  (still uncertain)
- directness: +0.79 -> +0.43, sd 0.54  (still uncertain)
- off_x_directness: +0.80 -> +0.19, sd 0.69  (still uncertain)
- guessable: +0.73 -> +1.68, sd 0.58
- length: -0.16 -> -0.11, sd 0.45  (still uncertain)
- crossings: +0.14 -> +0.28, sd 0.47  (still uncertain)
- is_sports_fan: +0.01 -> -0.03, sd 0.44  (still uncertain)
- is_entertainment_fan: +0.12 -> +0.14, sd 0.45  (still uncertain)
- is_current_affairs_fan: +0.14 -> +0.05, sd 0.44  (still uncertain)

**Playbook changes:**

- added R4: "If a clue uses a title or nickname that also reads as a plain description, mark it as a title ('the album ...', 'the film ...'). Then reread the clue literally: if a better-known person of the same length fits, reword it.". Reason: An unmarked title that looks like an ordinary adjective gives solvers a false fact about the person. They can reason correctly from the clue and still be marked wrong. Evidence: OCEAN (level 3) was clued as 'Blonde singer whose surprise new track has Christmas dinner at KFC'. 'Blonde' is his album but reads as hair colour. The sports fan and the current affairs fan both answered KYLIE, a five-letter blonde singer with Christmas songs. Only the entertainment fan, who read the article, got it. Expectation: No two solvers enter the same wrong name for a person clue, and no wrong guess is explained by reading a title or nickname in the clue as a literal description.

## Round 4 (2026-12-29): creator v3 -> v4

| persona | solved | predicted | P(5-6) predicted | in band | gave up |
|---|---|---|---|---|---|
| sports_fan | 5 | 5.74 | 0.857 | yes | yes |
| entertainment_fan | 6 | 5.84 | 0.837 | yes | no |
| current_affairs_fan | 6 | 5.8 | 0.844 | yes | no |

Clue levels used (1 readers only, 3 open to all): 1 1 1 2 3 3 3 3

**Diagnosis:** All three personas landed in band (5, 6 and 6 against predictions of 5.74, 5.84 and 5.80), so difficulty needs no comment. The weights moved only slightly: own_topic rose from 2.05 to 2.30 and the intercept fell from 0.62 to 0.37. The one fairness flaw was ARTEX, where the sports and entertainment fans both entered CODEX from ____X. The clue asked for an 'AI tool', and CODEX is a better-known AI tool of the same length and ending, while the mech suit comparison does nothing to exclude it for a non-reader. The other misses were blanks. KAYLANE and KREMLYN are obscure names clued at level 1 and were closed to non-readers as intended, and the entertainment fan got KREMLYN from the story. The sports fan's blank on BOYLE came with only two of five letters in place, despite a plain career handle ('Trainspotting director'), so it does not count against R1. No clue printed half a name, and no one entered an alternative name for a correct team or misread a title, so R1 to R4 stand.

**Solve model weights** (before -> after, posterior sd):

- intercept: +0.62 -> +0.37, sd 0.53  (still uncertain)
- own_topic: +2.05 -> +2.30, sd 0.72
- headline_self: +0.47 -> +0.60, sd 0.70  (still uncertain)
- headline_other: -0.06 -> -0.04, sd 0.66  (still uncertain)
- own_x_headline: +0.11 -> +0.11, sd 0.67  (still uncertain)
- clue_overlap: +0.02 -> +0.06, sd 0.69  (still uncertain)
- directness: +0.43 -> +0.36, sd 0.53  (still uncertain)
- off_x_directness: +0.19 -> +0.10, sd 0.69  (still uncertain)
- guessable: +1.68 -> +1.57, sd 0.52
- length: -0.11 -> -0.08, sd 0.45  (still uncertain)
- crossings: +0.28 -> +0.23, sd 0.47  (still uncertain)
- is_sports_fan: -0.03 -> -0.14, sd 0.44  (still uncertain)
- is_entertainment_fan: +0.14 -> +0.15, sd 0.45  (still uncertain)
- is_current_affairs_fan: +0.05 -> +0.09, sd 0.44  (still uncertain)

**Playbook changes:**

- added R5: "For a product, firm or tool, think of the best-known rival of the same kind and length. If the clue fits it too, add a story detail that rules it out; at level 1, one that still does not single out the answer to non-readers.". Reason: R4 checks for better-known rivals only when the answer is a person. A bare category such as a type of tool can point just as firmly to a more famous product, so a solver reasons correctly from the clue and is still marked wrong. Evidence: ARTEX (level 1) was clued as 'AI tool likened to a mech suit that lets a would-be basketball star dunk perfectly'. The sports fan and the entertainment fan both answered CODEX from ____X, a better-known five-letter AI tool. Only the current affairs fan, who read the article, got it. Expectation: No two solvers enter the same better-known wrong name for a product, firm or tool, and any wrong guess on such an answer conflicts with at least one detail stated in the clue.

## Round 5 (2026-12-30): creator v4 -> v5

| persona | solved | predicted | P(5-6) predicted | in band | gave up |
|---|---|---|---|---|---|
| sports_fan | 6 | 5.55 | 0.785 | yes | no |
| entertainment_fan | 6 | 5.62 | 0.806 | yes | no |
| current_affairs_fan | 6 | 5.71 | 0.801 | yes | no |

Clue levels used (1 readers only, 3 open to all): 1 1 1 2 3 3 3 3

**Diagnosis:** All three personas solved 6 of 8, inside the band and close to the predicted 5.55 to 5.71, so difficulty needs no comment beyond the refit already done. All six misses were blanks on level 1 answers outside the solver's own topic: EFIRA and STOCKWELL for the sports fan, STOCKWELL and EZENWATA for the entertainment fan, EFIRA and EZENWATA for the current affairs fan. Each of those answers was solved by the persona who follows that topic, so level 1 worked as intended. Nobody entered a wrong word, which fits the expectations of R3, R4 and R5, though one round with no wrong guesses is only a light test of them. The one clue fault was COATES, which opened with 'Denise' and so broke R2. The sports and current affairs fans both solved it with no letters in place, but the transcript cannot show whether the first name or the Bet365 description did the work.

**Solve model weights** (before -> after, posterior sd):

- intercept: +0.37 -> +0.55, sd 0.54  (still uncertain)
- own_topic: +2.30 -> +2.28, sd 0.73
- headline_self: +0.60 -> +0.50, sd 0.71  (still uncertain)
- headline_other: -0.04 -> -0.03, sd 0.67  (still uncertain)
- own_x_headline: +0.11 -> +0.12, sd 0.67  (still uncertain)
- clue_overlap: +0.06 -> +0.04, sd 0.69  (still uncertain)
- directness: +0.36 -> +0.43, sd 0.53  (still uncertain)
- off_x_directness: +0.10 -> +0.23, sd 0.70  (still uncertain)
- guessable: +1.57 -> +1.70, sd 0.54
- length: -0.08 -> -0.05, sd 0.45  (still uncertain)
- crossings: +0.23 -> +0.12, sd 0.46  (still uncertain)
- is_sports_fan: -0.14 -> -0.10, sd 0.44  (still uncertain)
- is_entertainment_fan: +0.15 -> +0.15, sd 0.45  (still uncertain)
- is_current_affairs_fan: +0.09 -> +0.09, sd 0.44  (still uncertain)

**Playbook changes:**

- revised R2: "Never print any other part of a person's name in their clue, at any level. At level 3, make it plain through their job, best-known work or role in the story instead. Before submitting, cut any first name or surname of theirs." (was "Never print the other half of a person's name in the clue when the answer is their surname or first name. Describe them by what they did in the story or are known for, so the solver identifies a person instead of completing a name."). Reason: The rule was broken in a level 3 clue. The old wording did not say that it covers the plainest level, where giving a first name is the tempting shortcut. The revision says so and offers a fair alternative. Evidence: COATES (level 3) was clued as 'Denise, the Bet365 founder whose family long ran Stoke City'. The first name leaks half the answer, although 'Bet365 founder' and the Stoke City link already identify her fairly. All three personas solved it, two of them with no crossing letters. Expectation: No clue at any level, including level 3, contains another part of the answer person's name, and each level 3 person clue still identifies one person through role, work or story alone.

## Summary

Each round uses a different day's news, so these rows alone do not show that the creator improved; see evaluation.md for the same-day comparison.

| round | date | creator used | sports_fan | entertainment_fan | current_affairs_fan | personas in band (of 3) | mean distance to band |
|---|---|---|---|---|---|---|---|
| 1 | 2026-12-26 | v0 | 8 | 8 | 7 | 0 | 1.67 |
| 2 | 2026-12-27 | v1 | 5 | 6 | 7 | 2 | 0.33 |
| 3 | 2026-12-28 | v2 | 5 | 5 | 4 | 2 | 0.33 |
| 4 | 2026-12-29 | v3 | 5 | 6 | 6 | 3 | 0.00 |
| 5 | 2026-12-30 | v4 | 6 | 6 | 6 | 3 | 0.00 |
