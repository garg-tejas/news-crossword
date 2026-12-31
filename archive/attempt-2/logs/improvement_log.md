# Improvement log

Written by code, one entry per round.

## Round 1 (2026-12-26): creator v0 -> v1

| persona | solved | predicted | P(5-6) predicted | in band | gave up |
|---|---|---|---|---|---|
| sports_fan | 8 | 4.83 | 0.499 | no | no |
| entertainment_fan | 8 | 4.82 | 0.494 | no | no |
| current_affairs_fan | 7 | 4.69 | 0.472 | no | no |

Clue levels used (1 oblique, 3 direct): 2 2 2 2 3 3 3 3

**Diagnosis:** The puzzle was too easy for everyone: 8/8, 8/8 and 7/8 against about 4.8 expected. The model has already been refitted on this (intercept +0.00 to +1.41), so difficulty is left to it. Most answers were household names or everyday words that fans got off-topic with few or no letters: the current affairs fan solved ELBA, NASDAQ and EMERY from blank grids, and the entertainment fan got NASDAQ from N_____. The only miss was the current affairs fan leaving ISAK blank at __A_. That clue offered a first name, a club and a garbled match detail ('missed from yards out'), so a non-fan had little to reason from. The NASDAQ clue was solved but reads awkwardly ('cited in the question of an AI crash'), which is a fun problem rather than a fairness one. With one miss in 24 attempts, only one fairness rule and one tentative style rule are justified.

**Solve model weights** (before -> after, posterior sd):

- intercept: +0.00 -> +1.41, sd 0.66
- own_topic: +1.00 -> +1.31, sd 0.89  (still uncertain)
- headline_self: +0.00 -> +0.51, sd 0.86  (still uncertain)
- headline_other: +0.00 -> +0.00, sd 0.70  (still uncertain)
- own_x_headline: +0.00 -> +0.03, sd 0.69  (still uncertain)
- clue_overlap: +0.00 -> +0.05, sd 0.69  (still uncertain)
- directness: +0.50 -> +0.53, sd 0.62  (still uncertain)
- off_x_directness: +0.00 -> -0.02, sd 0.47  (still uncertain)
- length: +0.00 -> +0.03, sd 0.49  (still uncertain)
- crossings: +0.00 -> +0.15, sd 0.48  (still uncertain)
- is_sports_fan: +0.00 -> +0.18, sd 0.47  (still uncertain)
- is_entertainment_fan: +0.00 -> +0.19, sd 0.47  (still uncertain)
- is_current_affairs_fan: +0.00 -> -0.01, sd 0.47  (still uncertain)

**Playbook changes:**

- added R1: "When the answer is a person's surname, don't rest the clue on a first name plus a passing incident. Add a lasting identifier too, such as role, nationality, former club or best-known work, so a non-fan has a second way in.". Reason: A first name and a minor event only help someone who already knows the person or read the report. Others have nothing to reason from, even with a crossing letter. Evidence: ISAK, clued as 'Alexander who missed from yards out for Liverpool at Hull', was the round's only miss: the current affairs fan left it blank at __A_. EMERY's clue gave a role (manager) and a ground (Villa Park), and all three solved it, two of them off-topic. Expectation: When off-topic solvers miss surname answers, they will more often offer a plausible name than leave a blank, because the clue tells them what kind of person to look for.
- added R2: "Write each clue as one natural phrase that makes sense on its own. Say plainly what happened in the story; don't compress it into vague links like 'cited in' or clip a detail until it loses its meaning.". Reason: Over-compressed story details read as filler. They tie the clue to the story in name only and give the solver neither help nor enjoyment. Evidence: 'Exchange index cited in the question of an AI crash' (NASDAQ) and 'missed from yards out' (ISAK) are both garbled. 'Genre for which Cirencester now claims to be a capital' (ROMANCE) is clear, specific and more fun. Expectation: Story details in clues will be understandable without the article, and no miss will be traceable to garbled or unclear clue wording.

## Round 2 (2026-12-27): creator v1 -> v2

| persona | solved | predicted | P(5-6) predicted | in band | gave up |
|---|---|---|---|---|---|
| sports_fan | 8 | 6.25 | 0.488 | no | no |
| entertainment_fan | 8 | 6.33 | 0.47 | no | no |
| current_affairs_fan | 7 | 6.22 | 0.487 | no | no |

Clue levels used (1 oblique, 3 direct): 1 1 1 1 2 2 2 2

**Diagnosis:** The puzzle was too easy overall: the fans solved 8, 8 and 7 against predictions of about 6.2 to 6.3. That is for the refitted solve model to correct, not the playbook. The only miss was SINATRA, which the current affairs fan left blank at S_N__R_. The clue gave a first name and a role ('Frank, the crooner'), as R1 asks, but then trailed into 'recalled from the start of the last 19-year record sales streak', which is hard to parse without the article. That goes against R2's expectation, and LOWRY's clue ('to whose door collector Monty Bloom was sent by Theodore Major') is similarly tangled, though all three solved it. In both cases the answer is a side detail of its story, and the clue strains to explain the link. R1's expectation also failed on this one miss, since the solver left a blank instead of offering a name, but a single miss that may be down to the wording is too little to change R1.

**Solve model weights** (before -> after, posterior sd):

- intercept: +1.41 -> +1.80, sd 0.56
- own_topic: +1.31 -> +1.34, sd 0.88  (still uncertain)
- headline_self: +0.51 -> +0.57, sd 0.83  (still uncertain)
- headline_other: +0.00 -> +0.00, sd 0.70  (still uncertain)
- own_x_headline: +0.03 -> +0.03, sd 0.69  (still uncertain)
- clue_overlap: +0.05 -> -0.03, sd 0.69  (still uncertain)
- directness: +0.53 -> +0.05, sd 0.55  (still uncertain)
- off_x_directness: -0.02 -> -0.23, sd 0.45  (still uncertain)
- length: +0.03 -> -0.05, sd 0.48  (still uncertain)
- crossings: +0.15 -> -0.07, sd 0.47  (still uncertain)
- is_sports_fan: +0.18 -> +0.25, sd 0.46  (still uncertain)
- is_entertainment_fan: +0.19 -> +0.25, sd 0.46  (still uncertain)
- is_current_affairs_fan: -0.01 -> -0.05, sd 0.46  (still uncertain)

**Playbook changes:**

- revised R2: "Write each clue as one natural phrase that makes sense without the article. If the answer is only a side detail of the story, state its link to the story in plain words; don't chain names, dates or figures the solver can't untangle." (was "Write each clue as one natural phrase that makes sense on its own. Say plainly what happened in the story; don't compress it into vague links like 'cited in' or clip a detail until it loses its meaning."). Reason: The original rule did not prevent tangled clues. The weak spot is answers that are incidental to their story, where the writer packs in background to justify the link and the clue stops reading naturally. Evidence: SINATRA's 'recalled from the start of the last 19-year record sales streak' never says plainly what the link is, and it was the round's only miss (blank at S_N__R_). LOWRY's clue strings together two unfamiliar names in a passive construction. SPROUTS and LARRY, which are central to their stories, had clear and playful clues that all three solved. Expectation: Clues for answers that are side details of a story will state a link that can be understood without the article, and no miss will be traceable to a tangled or unexplained story reference.

## Round 3 (2026-12-28): creator v2 -> v3

| persona | solved | predicted | P(5-6) predicted | in band | gave up |
|---|---|---|---|---|---|
| sports_fan | 8 | 7.07 | 0.227 | no | no |
| entertainment_fan | 8 | 7.16 | 0.196 | no | no |
| current_affairs_fan | 8 | 6.8 | 0.323 | no | no |

Clue levels used (1 oblique, 3 direct): 2 2 2 2 3 3 3 3

**Diagnosis:** The puzzle was too easy for everyone: all three personas solved 8/8, against predictions of 7.07, 7.16 and 6.8. The solve model already expected results above the band and has since been refitted (intercept +1.80 to +2.04, directness +0.05 to +0.38), so difficulty is left to it. With no misses or blanks, the round gives no evidence of unfair clues, and it can't test R1's expectation about how solvers miss. The surname clues did follow R1: ARBELOA, BURNHAM and RAYA each had a role or former post, and off-topic solvers got them, including ARBELOA from a blank grid by the current affairs fan. The one craft fault is POUNDLAND, whose clue opens with 'Poundstretcher' and so prints the first five letters of the answer. All three solved it, but they also had crossing letters, so the leak's effect on solving can't be isolated.

**Solve model weights** (before -> after, posterior sd):

- intercept: +1.80 -> +2.04, sd 0.58
- own_topic: +1.34 -> +1.31, sd 0.89  (still uncertain)
- headline_self: +0.57 -> +0.62, sd 0.82  (still uncertain)
- headline_other: +0.00 -> +0.00, sd 0.70  (still uncertain)
- own_x_headline: +0.03 -> +0.03, sd 0.69  (still uncertain)
- clue_overlap: -0.03 -> +0.10, sd 0.68  (still uncertain)
- directness: +0.05 -> +0.38, sd 0.56  (still uncertain)
- off_x_directness: -0.23 -> -0.08, sd 0.45  (still uncertain)
- length: -0.05 -> +0.02, sd 0.47  (still uncertain)
- crossings: -0.07 -> +0.01, sd 0.47  (still uncertain)
- is_sports_fan: +0.25 -> +0.24, sd 0.46  (still uncertain)
- is_entertainment_fan: +0.25 -> +0.23, sd 0.47  (still uncertain)
- is_current_affairs_fan: -0.05 -> +0.05, sd 0.46  (still uncertain)

**Playbook changes:**

- added R3: "Don't let a clue print a distinctive part of its answer. Check names of rivals, partners, places and brands for a shared word or stem. If the story's key name overlaps with the answer, describe that party instead of naming it.". Reason: A shared stem hands over part of the answer by accident, so the solver copies letters instead of working from the story. It is easy to miss when the overlapping name is the story's main subject. Evidence: POUNDLAND was clued as 'Poundstretcher's rival retailer, where 10,000 jobs were saved', which prints POUND, the first five of its nine letters. A description such as 'struggling discount chain' would have kept the story link without the leak. All three personas solved it, though crossing letters also helped. Expectation: No clue at any level will contain a word that shares a distinctive stem with its answer, and clues for answers with similarly named rivals or partners will still state the story link clearly.

## Summary

Each round uses a different day's news, so these rows alone do not show that the creator improved; see evaluation.md for the same-day comparison.

| round | date | creator used | sports_fan | entertainment_fan | current_affairs_fan | personas in band (of 3) | mean distance to band |
|---|---|---|---|---|---|---|---|
| 1 | 2026-12-26 | v0 | 8 | 8 | 7 | 0 | 1.67 |
| 2 | 2026-12-27 | v1 | 8 | 8 | 7 | 0 | 1.67 |
| 3 | 2026-12-28 | v2 | 8 | 8 | 8 | 0 | 2.00 |
