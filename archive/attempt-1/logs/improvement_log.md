# Improvement log

Written by code, one entry per round.

## Round 1 (2026-12-26): creator v0 -> v1

| persona | solved | predicted | P(5-6) predicted | in band | gave up |
|---|---|---|---|---|---|
| sports_fan | 8 | 4.83 | 0.496 | no | no |
| entertainment_fan | 7 | 4.82 | 0.497 | no | no |
| current_affairs_fan | 5 | 4.67 | 0.47 | yes | no |

Clue levels used (1 oblique, 3 direct): 2 2 2 2 3 3 3 3

**Diagnosis:** The puzzle was too easy for two of three personas: sports solved 8/8 and entertainment 7/8, against about 4.8 predicted, while current affairs landed in band at 5/8. Much of the excess came from famous names whose clues gave away the other half of a fixed phrase or full name. The entertainment fan got HAALAND from a blank grid via 'Erling', and all three got ZELDA from 'The Legend of ___' with at most two letters showing. FIESTA's clue fitted several Ford models of the same length, so ESCORT and SIERRA were reasonable wrong guesses that cost misses without testing the story. LULAMBA was the opposite extreme: the sports fan got it with no letters, but both other fans left it blank, and its clue never said it was a horse. The solve model has already raised its intercept and directness weights, so these edits cover only clue craft and answer type, and one puzzle is thin evidence.

**Solve model weights** (before -> after, posterior sd):

- intercept: +0.00 -> +0.62, sd 0.66  (still uncertain)
- own_topic: +1.00 -> +1.50, sd 0.85  (still uncertain)
- headline_self: +0.00 -> -0.02, sd 0.72  (still uncertain)
- headline_other: +0.00 -> +0.00, sd 0.70  (still uncertain)
- own_x_headline: +0.00 -> +0.16, sd 0.67  (still uncertain)
- clue_overlap: +0.00 -> +0.36, sd 0.67  (still uncertain)
- directness: +0.50 -> +0.81, sd 0.60  (still uncertain)
- length: +0.00 -> +0.01, sd 0.49  (still uncertain)
- crossings: +0.00 -> +0.25, sd 0.47  (still uncertain)
- is_sports_fan: +0.00 -> +0.28, sd 0.46  (still uncertain)
- is_entertainment_fan: +0.00 -> +0.11, sd 0.46  (still uncertain)
- is_current_affairs_fan: +0.00 -> -0.24, sd 0.45  (still uncertain)

**Playbook changes:**

- added R1: "At levels 1 and 2, never give the other half of a famous name, title or fixed phrase (a first name, or a title with a blank). Point to the person or work through what happened in the story. Save name completion for level 3.". Reason: Name completion tests general recall, so off-topic solvers get the answer without crossings or any knowledge of the story. Keeping it at level 3 makes the levels differ in real difficulty. Evidence: HAALAND ('Erling, Manchester City's centre-forward') was solved by the entertainment fan with no letters and by the current affairs fan with one. ZELDA ('The Legend of ___') was solved by all three, twice from only the final A. Both were level 3, which shows how strong this device is. Expectation: Off-topic personas will solve famous-name answers clued at level 1 or 2 clearly less often than those clued at level 3 by name completion, and will rarely get them with no crossing letters.
- added R2: "Check each clue for rival answers of the same length, such as other models, teams or people in the same category. If one fits, add a story detail that rules it out, so a wrong guess reflects a gap in knowledge and not a vague clue.". Reason: Ambiguous clues draw reasonable wrong guesses, which use up the limited run of misses and feel unfair. Evidence: FIESTA ('Ford model once made at the Cologne plant') drew ESCORT from the current affairs fan and SIERRA from the entertainment fan, both six-letter Ford models. The current affairs fan missed it even though it was their own topic. Expectation: Wrong guesses that are same-length members of the clued category will become rare, and most remaining misses will be blanks.
- added R3: "For a name known mainly to followers of one topic, make the level 2 and 3 clues say plainly what it is (horse, player, band, minister) and its role in the story. Leave that category unstated only at level 1.". Reason: Without the category, an outsider cannot use crossing letters to narrow down a specialist name, so the word becomes an automatic miss. Evidence: LULAMBA's level 2 clue ('Five-year-old now being talked up for Cheltenham in March') never said it was a horse. The sports fan solved it with no letters, while the entertainment fan (_____B_) and current affairs fan (no letters) both left it blank. Expectation: Off-topic personas will attempt specialist names at levels 2 and 3 more often instead of leaving them blank, and will solve some of them once several crossings are in place.
- added R4: "Propose ordinary words central to a story as well as names, but do not let the clue define the word or name its category so narrowly that only one common answer fits. Clue it through the story's events or people.". Reason: A common word with a category-style clue can be solved without the story, which makes it free for every persona. Evidence: ROMANCE ('Genre with two new specialist bookshops in one market town') was solved by all three personas. The entertainment fan had no letters, and the other two had one letter each. Expectation: Ordinary-word answers will no longer be solved by all three personas with one letter or fewer, and off-topic solvers will usually need crossings.

## Round 2 (2026-12-27): creator v1 -> v2

| persona | solved | predicted | P(5-6) predicted | in band | gave up |
|---|---|---|---|---|---|
| sports_fan | 7 | 5.76 | 0.587 | no | no |
| entertainment_fan | 8 | 5.6 | 0.597 | no | no |
| current_affairs_fan | 8 | 5.61 | 0.605 | no | no |

Clue levels used (1 oblique, 3 direct): 1 1 1 1 3 3 3 3

**Diagnosis:** The puzzle was far too easy: the personas solved 7, 8 and 8 against predictions of about 5.6 to 5.8, and the only miss was the sports fan's blank on REFORM. The clue levels barely differed, with level 1 clues solved in 11 of 12 plays and level 3 in 12 of 12, and the directness weight fell from +0.81 to +0.42. Level 1 clues for ordinary words gave the answer away: CRATES was solved by both off-topic fans with no letters, and VINYL by the current affairs fan with no letters. Name completion at level 3 was free again: 'Henry, Exeter's match-winner' gave SLADE to both off-topic fans with no letters. Most answers were also widely known without reading the article, so topic knowledge counted for little. There were no wrong guesses, which is consistent with R2, and R3 was hardly tested, so I left both alone.

**Solve model weights** (before -> after, posterior sd):

- intercept: +0.62 -> +1.27, sd 0.58
- own_topic: +1.50 -> +1.62, sd 0.82  (still uncertain)
- headline_self: -0.02 -> -0.00, sd 0.67  (still uncertain)
- headline_other: +0.00 -> +0.00, sd 0.70  (still uncertain)
- own_x_headline: +0.16 -> +0.19, sd 0.66  (still uncertain)
- clue_overlap: +0.36 -> +0.51, sd 0.67  (still uncertain)
- directness: +0.81 -> +0.42, sd 0.45  (still uncertain)
- length: +0.01 -> -0.21, sd 0.46  (still uncertain)
- crossings: +0.25 -> +0.21, sd 0.46  (still uncertain)
- is_sports_fan: +0.28 -> +0.23, sd 0.44  (still uncertain)
- is_entertainment_fan: +0.11 -> +0.24, sd 0.44  (still uncertain)
- is_current_affairs_fan: -0.24 -> -0.15, sd 0.44  (still uncertain)

**Playbook changes:**

- revised R1: "Never give the other half of a famous name, title or fixed phrase (first name, initials, title with a blank) at any level. At level 3, be direct by stating the person's or work's role and what happened in the story." (was "At levels 1 and 2, never give the other half of a famous name, title or fixed phrase (a first name, or a title with a blank). Point to the person or work through what happened in the story. Save name completion for level 3."). Reason: Allowing name completion at level 3 produced words that nearly everyone solves without crossings, so the solve model gains no useful control from them. A plain role plus the story event is still direct but leaves some work for crossings. Evidence: SLADE ('Henry, Exeter's match-winner against Saracens') was solved by the entertainment and current affairs fans with no letters. LOWRY ('LS, the painter...') was solved by all three, with no letters by the entertainment fan and from only ___R_ by the sports fan. HAALAND and ZELDA showed the same pattern in round 1. Expectation: Off-topic personas will rarely solve person or title answers with no crossing letters, even at level 3, and will miss some of them.
- revised R4: "Clue ordinary words through the story's events or people. At levels 1 and 2, leave out the thing's use, its replacement, its well-known history and any pun on it, since these give it away without the story. Save them for level 3." (was "Propose ordinary words central to a story as well as names, but do not let the clue define the word or name its category so narrowly that only one common answer fits. Clue it through the story's events or people."). Reason: The earlier version's expectation was not borne out: ordinary words were still solved by all three personas with few or no letters, even at level 1. The clues avoided definitions but leaked the answer through associations and wordplay. Evidence: CRATES at level 1 ('swap these for pens, and not the writing kind') was solved by the sports and entertainment fans with no letters. VINYL at level 1 ('Once nearly obsolete, it is now spinning...') was solved by the current affairs fan with no letters and by the other two from only the final L. Expectation: Ordinary-word answers clued at level 1 will be missed by at least one off-topic persona more often than not, and will rarely be solved with no letters by off-topic personas.
- added R5: "Also propose names a reader of the full article would learn but others would not already know, such as a lesser-known person, place or company central to the story. Skip names mentioned only in passing.". Reason: When every candidate is widely known, general knowledge is enough and the solve model has no harder words to choose. Names learned from the article reward topic readers and give it a real source of difficulty. Evidence: EUROSTAR, LOWRY, VINYL and EZE are all familiar without the day's articles, and every persona solved all four. In round 1 the specialist name LULAMBA was solved by the on-topic sports fan with no letters and left blank by the other two. Expectation: Answers of this kind will be solved clearly more often by the on-topic persona than by the off-topic personas, and puzzles that include them will have fewer 7s and 8s.

## Round 3 (2026-12-28): creator v2 -> v3

| persona | solved | predicted | P(5-6) predicted | in band | gave up |
|---|---|---|---|---|---|
| sports_fan | 5 | 6.32 | 0.469 | yes | yes |
| entertainment_fan | 6 | 6.68 | 0.365 | yes | no |
| current_affairs_fan | 5 | 5.85 | 0.552 | yes | no |

Clue levels used (1 oblique, 3 direct): 1 1 1 1 2 2 2 2

**Diagnosis:** All three personas landed in the band (5, 6 and 5), each a little below prediction (6.32, 6.68 and 5.85), so the playbook needs only a small change. Both wrong guesses were same-length rivals that the clue allowed. The entertainment fan put CIDER for PILOT because 'local brew' reads as a drink, and the sports fan put PIPEFISH for DOLPHINS because 'Red Sea creatures' is a very broad label. The other six misses were blanks, mostly on names clued at level 1: both off-topic fans missed CRANSTON, and both missed INFANTINO, even with I___N_I_O in place. That fits R3, which leaves the category unstated only at level 1. PEREIRA, clued at level 2 with a clear football role, was solved by both off-topic fans from just the final A. R4 had mixed results: PILOT at level 1 beat two personas, but ANIME at level 1 was solved by all three, two of them with no letters, which is too little evidence to change the rule.

**Solve model weights** (before -> after, posterior sd):

- intercept: +1.27 -> +0.74, sd 0.51  (still uncertain)
- own_topic: +1.62 -> +2.05, sd 0.75
- headline_self: -0.00 -> +0.54, sd 0.56  (still uncertain)
- headline_other: +0.00 -> +0.00, sd 0.70  (still uncertain)
- own_x_headline: +0.19 -> +0.28, sd 0.64  (still uncertain)
- clue_overlap: +0.51 -> +0.52, sd 0.66  (still uncertain)
- directness: +0.42 -> +0.86, sd 0.37
- length: -0.21 -> -0.70, sd 0.41  (still uncertain)
- crossings: +0.21 -> +0.19, sd 0.42  (still uncertain)
- is_sports_fan: +0.23 -> +0.14, sd 0.41  (still uncertain)
- is_entertainment_fan: +0.24 -> +0.22, sd 0.42  (still uncertain)
- is_current_affairs_fan: -0.15 -> -0.18, sd 0.41  (still uncertain)

**Playbook changes:**

- revised R2: "Check each clue for same-length rivals, including any that fit a pun's surface reading or a broad category label. If one fits, narrow the label or add a story detail that rules it out, so misses reflect knowledge gaps." (was "Check each clue for rival answers of the same length, such as other models, teams or people in the same category. If one fits, add a story detail that rules it out, so a wrong guess reflects a gap in knowledge and not a vague clue."). Reason: The rule was active, but both wrong guesses this round were still rivals the clue allowed. It did not name the two sources seen here: a pun whose surface reading points to another answer, and a category label too broad to narrow the field. Evidence: PILOT ('Local brew that was grounded until a rule change let it onto the bar') drew CIDER from the entertainment fan at _I___. DOLPHINS ('Red Sea creatures filmed for over a decade...') drew PIPEFISH from the sports fan at _____I__. Expectation: Fewer than one wrong guess per puzzle, across all three personas combined, will be a same-length answer that fits the clue's surface reading or category label; remaining misses will be mostly blanks.

## Round 4 (2026-12-29): creator v3 -> v4

| persona | solved | predicted | P(5-6) predicted | in band | gave up |
|---|---|---|---|---|---|
| sports_fan | 4 | 5.7 | 0.631 | no | yes |
| entertainment_fan | 6 | 6.03 | 0.554 | yes | no |
| current_affairs_fan | 5 | 5.51 | 0.66 | yes | no |

Clue levels used (1 oblique, 3 direct): 1 1 1 1 2 2 3 3

**Diagnosis:** The sports fan fell one short of the band (4, predicted 5.7), while the entertainment fan (6) and current affairs fan (5) landed in it. The puzzle split sharply by clue level. The level 2 and 3 words YIPS, RUBBLE and NESO were solved by all three personas, often with no letters, while the level 1 names KAYLANE, EISENBERG and BINFACE were solved only by their own-topic fan and left blank in all five off-topic attempts. Crossings did not rescue those names: the current affairs fan left BINFACE blank even at B___A_E, and the crossings weight fell from +0.19 to +0.02. The sports fan's three straight blanks (GUPTA at __P__, MAGPIES with no letters, BINFACE at B_____E) ended the game before EISENBERG was tried, so part of the shortfall is the give-up rule. The only wrong guess was PIGEONS for MAGPIES at __G___S, another same-length member of the class the clue named. R1, R4 and R5 are left alone: R1's level 3 claim about names was not tested, and MAGPIES (R4) and KAYLANE and EISENBERG (R5) behaved as those rules expect.

**Solve model weights** (before -> after, posterior sd):

- intercept: +0.74 -> +0.50, sd 0.47  (still uncertain)
- own_topic: +2.05 -> +2.55, sd 0.69
- headline_self: +0.54 -> +0.78, sd 0.49  (still uncertain)
- headline_other: +0.00 -> +0.00, sd 0.70  (still uncertain)
- own_x_headline: +0.28 -> +0.23, sd 0.65  (still uncertain)
- clue_overlap: +0.52 -> +0.45, sd 0.66  (still uncertain)
- directness: +0.86 -> +1.12, sd 0.34
- length: -0.70 -> -0.81, sd 0.39
- crossings: +0.19 -> +0.02, sd 0.41  (still uncertain)
- is_sports_fan: +0.14 -> +0.03, sd 0.40  (still uncertain)
- is_entertainment_fan: +0.22 -> +0.28, sd 0.40  (still uncertain)
- is_current_affairs_fan: -0.18 -> -0.19, sd 0.40  (still uncertain)

**Playbook changes:**

- revised R2: "If a clue names a class (animals, drinks, jobs) or its pun suggests one, list other members of the same length. If any fits, add a story detail true only of the answer. Wordplay alone does not rule out a rival." (was "Check each clue for same-length rivals, including any that fit a pun's surface reading or a broad category label. If one fits, narrow the label or add a story detail that rules it out, so misses reflect knowledge gaps."). Reason: The expectation of fewer than one rival guess per puzzle was not met: there was one again. The recurring failure is specific, a clue naming a class with several members of the same length, so the check should target that directly. Evidence: MAGPIES ('Birds that joined a union and landed a writer in a flap') drew PIGEONS from the entertainment fan at __G___S. Earlier, DOLPHINS drew PIPEFISH and PILOT drew CIDER in the same way. Expectation: Over the next three puzzles, at most one wrong guess in total will be a same-length member of the class the clue names or suggests; other misses will be mostly blanks.
- revised R3: "For a name known mainly to followers of one topic, make level 2 and 3 clues say plainly what it is (horse, player, band, minister) and its role in the story. At level 1 stay oblique, but hint at the field so crossing letters can help." (was "For a name known mainly to followers of one topic, make the level 2 and 3 clues say plainly what it is (horse, player, band, minister) and its role in the story. Leave that category unstated only at level 1."). Reason: The level 2 and 3 part looks sound, but allowing level 1 to hide the category altogether can make these names automatic misses for outsiders, whatever letters they have. A hint at the field keeps the clue oblique while giving crossings something to work with. Evidence: All five off-topic attempts at level 1 names were blank, including BINFACE at B___A_E, whose clue never signalled an election candidate or a TV moment. GUPTA at level 2, labelled 'Metals tycoon', was solved off-topic at __P_A. KAYLANE's clue did hint at football and was still blank at ______E, so the evidence is suggestive rather than firm. Expectation: Off-topic personas will solve some level 1 specialist names when at least half the letters are in place, instead of leaving all of them blank, while on-topic personas will still solve most of them.

## Round 5 (2026-12-30): creator v4 -> v5

| persona | solved | predicted | P(5-6) predicted | in band | gave up |
|---|---|---|---|---|---|
| sports_fan | 5 | 5.5 | 0.709 | yes | yes |
| entertainment_fan | 7 | 5.74 | 0.676 | no | no |
| current_affairs_fan | 5 | 5.88 | 0.661 | yes | no |

Clue levels used (1 oblique, 3 direct): 1 1 1 1 3 3 3 3

**Diagnosis:** The sports and current affairs fans landed in band on 5, but the entertainment fan solved 7 against a predicted 5.74. Five words (CAICEDO, COWS, COATES, PRIEST, LIDL) were solved by all three personas, so they did not separate readers. PRIEST at level 1 was too easy because 'cassock' gives the answer without the story: the entertainment fan got it off-topic with no letters. LIDL drew ALDI from two personas with no letters, because the only distinguishing detail was a market share figure that a non-reader cannot use. OPENREACH at level 1 was left blank by everyone, including the on-topic fan. Its clue never hinted at telecoms, which R3 already asks for, so that looks like a lapse in following the rule. EFIRA and ACASTER worked as intended: the on-topic fan solved both and the other two left them blank, which supports R5.

**Solve model weights** (before -> after, posterior sd):

- intercept: +0.50 -> +0.56, sd 0.43  (still uncertain)
- own_topic: +2.55 -> +2.36, sd 0.62
- headline_self: +0.78 -> +0.51, sd 0.45  (still uncertain)
- headline_other: +0.00 -> +0.00, sd 0.70  (still uncertain)
- own_x_headline: +0.23 -> +0.30, sd 0.63  (still uncertain)
- clue_overlap: +0.45 -> +0.49, sd 0.64  (still uncertain)
- directness: +1.12 -> +0.89, sd 0.30
- length: -0.81 -> -0.95, sd 0.37
- crossings: +0.02 -> +0.10, sd 0.38  (still uncertain)
- is_sports_fan: +0.03 -> -0.02, sd 0.39  (still uncertain)
- is_entertainment_fan: +0.28 -> +0.42, sd 0.39  (still uncertain)
- is_current_affairs_fan: -0.19 -> -0.26, sd 0.39  (still uncertain)

**Playbook changes:**

- revised R2: "If a clue names or suggests a class (animals, shops, jobs), list its same-length members. If any rival fits, add a story detail that rules it out even for someone who has not read the article. A bare figure, date or pun does not do this." (was "If a clue names a class (animals, drinks, jobs) or its pun suggests one, list other members of the same length. If any fits, add a story detail true only of the answer. Wordplay alone does not rule out a rival."). Reason: The expectation of at most one same-class wrong guess over three puzzles failed in the first puzzle, which had two. The clue did carry a detail true only of the answer, but it was a statistic that non-readers could not use to tell the rivals apart. Evidence: LIDL ('Discount chain now on 8.5% of the market, says Worldpanel') drew ALDI from both the sports and entertainment fans at ____. Both switched to LIDL once they had _I__, so the clue itself did not separate the two. Expectation: Over the next three puzzles, at most one wrong guess in total will be a same-length member of the class the clue names or suggests.
- revised R4: "Clue ordinary words through the story's events or people. At levels 1 and 2, leave out the thing's use, clothing, tools, setting, replacement, known history and any pun on it: these give it away without the story. Save them for level 3." (was "Clue ordinary words through the story's events or people. At levels 1 and 2, leave out the thing's use, its replacement, its well-known history and any pun on it, since these give it away without the story. Save them for level 3."). Reason: The rule did not cover trademark clothing, tools or settings, which reveal a job or object as surely as its use does. A level 1 clue leaked its answer this way, so the solve model got an easy word where it expected a harder one. Evidence: PRIEST at level 1 ('A cassock proved a cunning cover for a banned man') was solved by all three personas: by the sports and entertainment fans with no letters, and by the current affairs fan from only __I___. Expectation: Off-topic personas will rarely solve ordinary-word answers clued at level 1 with no letters in place, and at least one off-topic persona will miss such answers more often than not.

## Summary

Each round uses a different day's news, so these rows alone do not show that the creator improved; see evaluation.md for the same-day comparison.

| round | date | creator used | sports_fan | entertainment_fan | current_affairs_fan | personas in band (of 3) | mean distance to band |
|---|---|---|---|---|---|---|---|
| 1 | 2026-12-26 | v0 | 8 | 7 | 5 | 1 | 1.00 |
| 2 | 2026-12-27 | v1 | 7 | 8 | 8 | 0 | 1.67 |
| 3 | 2026-12-28 | v2 | 5 | 6 | 5 | 3 | 0.00 |
| 4 | 2026-12-29 | v3 | 4 | 6 | 5 | 2 | 0.33 |
| 5 | 2026-12-30 | v4 | 5 | 7 | 5 | 2 | 0.33 |
