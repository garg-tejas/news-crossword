# Improvement log

Written by code, one entry per round.

## Round 1 (2026-12-26): creator v0 -> v1

| persona | solved | predicted | P(5-6) predicted | in band | gave up |
|---|---|---|---|---|---|
| sports_fan | 7 | 4.68 | 0.474 | no | no |
| entertainment_fan | 8 | 4.43 | 0.421 | no | no |
| current_affairs_fan | 7 | 4.42 | 0.419 | no | no |

Clue levels used (1 readers only, 3 open to all): 1 2 2 2 2 3 3 3

**Diagnosis:** The puzzle was too easy overall: the fans solved 7, 8 and 7 of 8 against predictions of about 4.4 to 4.7. The refitted model has already responded (intercept, directness and off-topic directness all rose), so I leave difficulty to it. DOKU, MOYES and LULAMBA were each solved by all three fans, mostly with no crossing letters, so those clues gave readers plenty to work with. The only misses were LUDWIG, left blank at _U__I_ by the sports and current affairs fans. That is expected for a level 1 clue, but its label 'Sitcom-style hit' is a loose description of a detective comedy-drama and could mislead. Separately, the ROMANTASY clue is a pure definition with nothing from the bookshop story, which breaks the fixed requirement, and the PICKLE clue opens with a dictionary gloss before reaching the news.

**Solve model weights** (before -> after, posterior sd):

- intercept: +0.00 -> +1.04, sd 0.77  (still uncertain)
- own_topic: +1.00 -> +1.35, sd 0.89  (still uncertain)
- headline_self: +0.00 -> +0.29, sd 0.78  (still uncertain)
- headline_other: +0.00 -> -0.33, sd 0.66  (still uncertain)
- own_x_headline: +0.00 -> +0.13, sd 0.67  (still uncertain)
- clue_overlap: +0.00 -> +0.14, sd 0.69  (still uncertain)
- directness: +0.50 -> +0.96, sd 0.64  (still uncertain)
- off_x_directness: +0.00 -> +0.98, sd 0.84  (still uncertain)
- guessable: +0.00 -> +0.36, sd 0.68  (still uncertain)
- length: +0.00 -> +0.04, sd 0.48  (still uncertain)
- crossings: +0.00 -> +0.11, sd 0.48  (still uncertain)
- is_sports_fan: +0.00 -> +0.03, sd 0.47  (still uncertain)
- is_entertainment_fan: +0.00 -> +0.17, sd 0.47  (still uncertain)
- is_current_affairs_fan: +0.00 -> +0.06, sd 0.47  (still uncertain)

**Playbook changes:**

- added R1: "For common nouns, genres, foods and other dictionary words, build the clue on a concrete detail from the story: who, where or what happened. A short gloss may support it, but if the clue would work unchanged on any other day, rewrite it.". Reason: Dictionary words tempt the writer into bare definitions, which break the fixed requirement and are dull to solve. Evidence: ROMANTASY was clued 'Book genre blending love stories with dragons and magic', with no mention of the town or its new bookshops. PICKLE opened with 'Gherkin in vinegar' before reaching the drinks craze. Expectation: Every clue for a dictionary word contains at least one detail traceable to that day's article, and none reads as a standalone definition.
- added R2: "When the answer is a title or a name, say accurately what kind of thing it is (TV detective drama, novel, winger, trainer). Avoid loose labels such as '-style hit', and make clear whether the title or a character is wanted.". Reason: A vague or inaccurate label hides what is being asked for, which is unfair even in a clue meant only for article readers. Evidence: LUDWIG was clued as a 'Sitcom-style hit' with a 'puzzle-setter', though it is a detective comedy-drama. Two fans left it blank at _U__I_. Level 1 may explain those misses, but the label did not help. Expectation: Wrong guesses on title and name answers are of the right kind of thing, and no transcript shows a solver misled about the category wanted.

## Round 2 (2026-12-27): creator v1 -> v2

| persona | solved | predicted | P(5-6) predicted | in band | gave up |
|---|---|---|---|---|---|
| sports_fan | 6 | 5.43 | 0.647 | yes | no |
| entertainment_fan | 6 | 5.64 | 0.67 | yes | no |
| current_affairs_fan | 6 | 5.81 | 0.619 | yes | no |

Clue levels used (1 readers only, 3 open to all): 1 1 1 1 2 3 3 3

**Diagnosis:** All three personas solved 6 of 8, inside the band and close to the predicted 5.43 to 5.81, so overall difficulty needs no comment beyond the refit. The clearest fairness problem was ITOJE: 'Captain penalised for cynically delaying a try in a festive thriller' never named the sport or signalled a surname, and both non-sports fans wrote STALL at _T___, answering the action instead of the person. SIEMENS was left blank by two solvers at _____N_. It was a level 1 clue, so misses are expected, but 'Manufacturer' with an unexplained 'selection' gave no hint of the industry. The current affairs fan's DOMBEYS for DICKENS looks like a solver slip, since the clue plainly asked for an author. LARRY was solved by everyone, but its clue, 'Famous No 10 cat who has seen a string of prime ministers', has nothing from that day's story, a gap R1 misses because it covers only dictionary words.

**Solve model weights** (before -> after, posterior sd):

- intercept: +1.04 -> +0.97, sd 0.63  (still uncertain)
- own_topic: +1.35 -> +1.72, sd 0.81
- headline_self: +0.29 -> +0.41, sd 0.72  (still uncertain)
- headline_other: -0.33 -> -0.24, sd 0.64  (still uncertain)
- own_x_headline: +0.13 -> +0.10, sd 0.67  (still uncertain)
- clue_overlap: +0.14 -> +0.07, sd 0.69  (still uncertain)
- directness: +0.96 -> +0.78, sd 0.58  (still uncertain)
- off_x_directness: +0.98 -> +1.02, sd 0.70  (still uncertain)
- guessable: +0.36 -> +0.32, sd 0.55  (still uncertain)
- length: +0.04 -> +0.23, sd 0.46  (still uncertain)
- crossings: +0.11 -> +0.45, sd 0.44  (still uncertain)
- is_sports_fan: +0.03 -> +0.06, sd 0.45  (still uncertain)
- is_entertainment_fan: +0.17 -> +0.17, sd 0.45  (still uncertain)
- is_current_affairs_fan: +0.06 -> +0.01, sd 0.45  (still uncertain)

**Playbook changes:**

- revised R1: "Tie every clue, for names as well as dictionary words, to a concrete detail from the day's story: who, where or what happened. A familiar description may support it, but if the clue would work unchanged on any other day, rewrite it." (was "For common nouns, genres, foods and other dictionary words, build the clue on a concrete detail from the story: who, where or what happened. A short gloss may support it, but if the clue would work unchanged on any other day, rewrite it."). Reason: The rule covered only dictionary words, but well-known names also tempt the writer into standing descriptions that ignore the day's story and break the fixed requirement. Evidence: LARRY was clued 'Famous No 10 cat who has seen a string of prime ministers', with no mention of the pet dog plan in the headline. By contrast, the RABADA clue paired a familiar description with the Centurion bat mishap. Expectation: Every clue, including those for famous names, contains at least one detail traceable to that day's article, and none could be reused unchanged on another day.
- revised R2: "Say accurately what kind of thing the answer is, including its field (cricket umpire, TV detective drama, car maker). Avoid loose labels, and make clear whether a title, a surname or a character is wanted, so no action in the clue reads as the answer." (was "When the answer is a title or a name, say accurately what kind of thing it is (TV detective drama, novel, winger, trainer). Avoid loose labels such as '-style hit', and make clear whether the title or a character is wanted."). Reason: A bare role such as captain or manufacturer hides the field, and a vivid verb can then be mistaken for the thing being asked for. Naming the kind and field is fair at every level and does not single out the answer. Evidence: For ITOJE, both the entertainment and current affairs fans guessed STALL from 'cynically delaying a try'; the clue named no sport. SIEMENS was clued only as 'Manufacturer' and was left blank twice at _____N_. Expectation: Wrong guesses on name and title answers are of the right kind (a person for a person, a company for a company), with no solver entering a verb or common noun where a name is wanted.

## Round 3 (2026-12-28): creator v2 -> v3

| persona | solved | predicted | P(5-6) predicted | in band | gave up |
|---|---|---|---|---|---|
| sports_fan | 8 | 5.91 | 0.648 | no | no |
| entertainment_fan | 6 | 5.47 | 0.727 | yes | no |
| current_affairs_fan | 6 | 5.41 | 0.724 | yes | no |

Clue levels used (1 readers only, 3 open to all): 1 1 1 1 3 3 3 3

**Diagnosis:** The entertainment and current affairs fans each solved 6/8, inside the band, but the sports fan solved 8/8 against a predicted 5.91, so the puzzle was too easy for that persona. Four of the eight words were sports stories, and the sports fan also got OCEAN and HEINEKEN, both level 1 clues outside their topic, with help from crossings (____N and H___E___). That is a matter of selection and difficulty, so I leave it to the refitted solve model. The four misses were all on level 1 sports names: both non-sports fans entered HAALAND for HAVERTZ at H______ and left MAHREZ blank at __H___. The sports fan solved both, so those clues were fair to article readers and closed to others, as level 1 intends. Both rules held: every clue carries a detail that appears to come from its story (R1), and the only wrong entry was a footballer for a footballer, with no verb or common noun offered for a name (R2). I see no fairness fault that one puzzle's evidence would justify a new rule for, so I am making no edits.

**Solve model weights** (before -> after, posterior sd):

- intercept: +0.97 -> +1.19, sd 0.56
- own_topic: +1.72 -> +1.78, sd 0.80
- headline_self: +0.41 -> +0.85, sd 0.69  (still uncertain)
- headline_other: -0.24 -> -0.30, sd 0.64  (still uncertain)
- own_x_headline: +0.10 -> +0.09, sd 0.68  (still uncertain)
- clue_overlap: +0.07 -> +0.19, sd 0.68  (still uncertain)
- directness: +0.78 -> +0.75, sd 0.58  (still uncertain)
- off_x_directness: +1.02 -> +1.02, sd 0.68  (still uncertain)
- guessable: +0.32 -> -0.05, sd 0.38  (still uncertain)
- length: +0.23 -> +0.23, sd 0.46  (still uncertain)
- crossings: +0.45 -> +0.50, sd 0.44  (still uncertain)
- is_sports_fan: +0.06 -> +0.24, sd 0.44  (still uncertain)
- is_entertainment_fan: +0.17 -> +0.10, sd 0.44  (still uncertain)
- is_current_affairs_fan: +0.01 -> -0.03, sd 0.44  (still uncertain)

**Playbook changes:**

- none

## Round 4 (2026-12-29): creator v3 -> v4

| persona | solved | predicted | P(5-6) predicted | in band | gave up |
|---|---|---|---|---|---|
| sports_fan | 7 | 5.78 | 0.678 | no | no |
| entertainment_fan | 6 | 6.11 | 0.602 | yes | no |
| current_affairs_fan | 7 | 5.62 | 0.714 | no | no |

Clue levels used (1 readers only, 3 open to all): 1 1 1 1 2 3 3 3

**Diagnosis:** The puzzle ran slightly easy: the sports and current affairs fans solved 7 of 8, one above the band, while the entertainment fan landed on 6. The solve model has already been refitted on this, so difficulty is left to it. There were no wrong guesses at all. The only misses were blanks on RULLI (entertainment and current affairs fans at ___L_) and AUSTEN (sports and entertainment fans at A_____). Both are level 1 clues that state the kind of answer clearly and stayed closed to some or all outsiders, so they look fair, and R2's expectation held. The one craft lapse was DOWMAN: its clue rests entirely on a past scoring record, while the headline is about Arteta hinting at playing him more, so it could run unchanged on another day despite R1. MUSK and ZELDA were solved by everyone at level 1, but mostly with crossing letters in place, which is too little evidence for a new rule.

**Solve model weights** (before -> after, posterior sd):

- intercept: +1.19 -> +1.23, sd 0.58
- own_topic: +1.78 -> +1.91, sd 0.79
- headline_self: +0.85 -> +0.70, sd 0.68  (still uncertain)
- headline_other: -0.30 -> -0.43, sd 0.65  (still uncertain)
- own_x_headline: +0.09 -> +0.08, sd 0.68  (still uncertain)
- clue_overlap: +0.19 -> +0.08, sd 0.68  (still uncertain)
- directness: +0.75 -> +0.55, sd 0.57  (still uncertain)
- off_x_directness: +1.02 -> +0.83, sd 0.65  (still uncertain)
- guessable: -0.05 -> +0.39, sd 0.33  (still uncertain)
- length: +0.23 -> +0.01, sd 0.45  (still uncertain)
- crossings: +0.50 -> +0.46, sd 0.44  (still uncertain)
- is_sports_fan: +0.24 -> +0.25, sd 0.43  (still uncertain)
- is_entertainment_fan: +0.10 -> -0.02, sd 0.43  (still uncertain)
- is_current_affairs_fan: -0.03 -> +0.07, sd 0.43  (still uncertain)

**Playbook changes:**

- revised R1: "Tie every clue, names included, to what happened in that day's story. Career records, past feats and familiar descriptions may support it but are not the day's news; if the clue would work unchanged another day, rewrite it." (was "Tie every clue, for names as well as dictionary words, to a concrete detail from the day's story: who, where or what happened. A familiar description may support it, but if the clue would work unchanged on any other day, rewrite it."). Reason: The rule was mostly followed, but a past record slipped through because it looks like a concrete event. Saying that records and old feats are only background closes that gap. Evidence: DOWMAN was clued 'Arsenal wonderkid who became the Premier League's youngest ever goalscorer against Everton', with nothing about the headline news that Arteta hinted at playing him more. FLEMING, by contrast, paired a familiar description with his anger at the South Africa defeat. Expectation: Every clue contains a detail of that day's news, and no clue about a person rests only on a career record, past feat or standing description.

## Round 5 (2026-12-30): creator v4 -> v5

| persona | solved | predicted | P(5-6) predicted | in band | gave up |
|---|---|---|---|---|---|
| sports_fan | 7 | 6.31 | 0.521 | no | no |
| entertainment_fan | 6 | 5.5 | 0.714 | yes | no |
| current_affairs_fan | 7 | 5.75 | 0.714 | no | no |

Clue levels used (1 readers only, 3 open to all): 1 1 1 1 2 3 3 3

**Diagnosis:** The puzzle was slightly too easy: the sports and current affairs fans solved 7 and the entertainment fan solved 6, against predictions of 6.31, 5.75 and 5.5. That is for the solve model, which has already been refitted. R2 held up: the two wrong guesses were the right kind of thing (PEUGEOT for RENAULT at ______T, TZOLIS for MBEUMO at ______), and nobody entered a verb or common noun for a name. The other misses were blanks on level 1 clues outside the solver's topic (LAMPARD twice at _____R_, RENAULT once), which is how level 1 is meant to work. R1's expectation was not met: COATES was clued only as 'Britain's richest businesswoman, a betting tycoon from Stoke', with nothing about the £276m pay and dividends in the headline. RUSHMORE and MONET, also level 3, show the better pattern of a familiar description plus the day's news.

**Solve model weights** (before -> after, posterior sd):

- intercept: +1.23 -> +1.40, sd 0.56
- own_topic: +1.91 -> +1.95, sd 0.78
- headline_self: +0.70 -> +0.62, sd 0.70  (still uncertain)
- headline_other: -0.43 -> -0.36, sd 0.65  (still uncertain)
- own_x_headline: +0.08 -> +0.06, sd 0.68  (still uncertain)
- clue_overlap: +0.08 -> +0.05, sd 0.69  (still uncertain)
- directness: +0.55 -> +0.54, sd 0.57  (still uncertain)
- off_x_directness: +0.83 -> +0.84, sd 0.65  (still uncertain)
- guessable: +0.39 -> +0.33, sd 0.33  (still uncertain)
- length: +0.01 -> -0.09, sd 0.45  (still uncertain)
- crossings: +0.46 -> +0.33, sd 0.45  (still uncertain)
- is_sports_fan: +0.25 -> +0.23, sd 0.43  (still uncertain)
- is_entertainment_fan: -0.02 -> -0.03, sd 0.42  (still uncertain)
- is_current_affairs_fan: +0.07 -> +0.16, sd 0.42  (still uncertain)

**Playbook changes:**

- revised R1: "Every clue, level 3 and names included, must include a detail of that day's news. A familiar description, career record or past feat may sit beside it, never replace it; if the clue would work unchanged another day, rewrite it." (was "Tie every clue, names included, to what happened in that day's story. Career records, past feats and familiar descriptions may support it but are not the day's news; if the clue would work unchanged another day, rewrite it."). Reason: The slip came in a level 3 clue, where a well-known description feels sufficient on its own. Naming level 3 and saying the description may accompany the news but never replace it closes that gap. Evidence: COATES was clued 'Britain's richest businesswoman, a betting tycoon from Stoke', a standing description that omits the headline news of her £276m pay and dividends. RUSHMORE ('joined by Trump via AI') and MONET ('heading to Tate Modern in 2027') paired familiar facts with the story, and all three personas solved both. Expectation: Every level 3 clue pairs its familiar description with a detail of that day's news, and no clue at any level could be reused unchanged on another day.

## Summary

Each round uses a different day's news, so these rows alone do not show that the creator improved; see evaluation.md for the same-day comparison.

| round | date | creator used | sports_fan | entertainment_fan | current_affairs_fan | personas in band (of 3) | mean distance to band |
|---|---|---|---|---|---|---|---|
| 1 | 2026-12-26 | v0 | 7 | 8 | 7 | 0 | 1.33 |
| 2 | 2026-12-27 | v1 | 6 | 6 | 6 | 3 | 0.00 |
| 3 | 2026-12-28 | v2 | 8 | 6 | 6 | 2 | 0.67 |
| 4 | 2026-12-29 | v3 | 7 | 6 | 7 | 1 | 0.67 |
| 5 | 2026-12-30 | v4 | 7 | 6 | 7 | 1 | 0.67 |
