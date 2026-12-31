# Improvement log

Written by code, one entry per round.

## Round 1 (2026-12-26): creator v0 -> v1

| persona | solved | predicted | P(5-6) predicted | in band | gave up |
|---|---|---|---|---|---|
| sports_fan | 6 | 4.72 | 0.478 | yes | no |
| entertainment_fan | 6 | 4.75 | 0.483 | yes | no |
| current_affairs_fan | 7 | 4.59 | 0.454 | no | no |

Clue levels used (1 readers only, 3 open to all): 2 2 2 2 3 3 3 3

**Diagnosis:** The puzzle landed slightly easy: the sports and entertainment fans solved 6/8 (in band), and the current affairs fan solved 7/8 (one over). The model had predicted about 4.6 to 4.8 for each. It has since raised its intercept and its weight on guessability, so overall difficulty is left to it. Most clues worked well: HEIST, ZELDA, EGAN, EMERY and ARIRANG were solved by all three personas. Two misses point to fairness problems. The LIPA clue asked for a 'pop star' without signalling that only a surname was wanted, and the entertainment fan entered MIKA, a real pop star who fits the length and the crossings. RAYBON, a character's surname from a new show, left two personas blank even with three letters in place, because nothing in the clue or grid lets a non-viewer work it out.

**Solve model weights** (before -> after, posterior sd):

- intercept: +0.00 -> +0.72, sd 0.61  (still uncertain)
- own_topic: +1.00 -> +1.65, sd 0.83  (still uncertain)
- headline_self: +0.00 -> +0.68, sd 0.80  (still uncertain)
- headline_other: +0.00 -> +0.00, sd 0.70  (still uncertain)
- own_x_headline: +0.00 -> +0.07, sd 0.68  (still uncertain)
- clue_overlap: +0.00 -> +0.04, sd 0.69  (still uncertain)
- directness: +0.50 -> +0.47, sd 0.63  (still uncertain)
- off_x_directness: +0.00 -> -0.37, sd 0.81  (still uncertain)
- guessable: +0.00 -> +0.96, sd 0.61  (still uncertain)
- length: +0.00 -> -0.01, sd 0.47  (still uncertain)
- crossings: +0.00 -> +0.03, sd 0.47  (still uncertain)
- is_sports_fan: +0.00 -> -0.05, sd 0.46  (still uncertain)
- is_entertainment_fan: +0.00 -> -0.01, sd 0.46  (still uncertain)
- is_current_affairs_fan: +0.00 -> +0.24, sd 0.46  (still uncertain)

**Playbook changes:**

- added R1: "If the answer is only part of a person's name, level 2 and 3 clues should signal that, ideally by giving the other part. A bare role such as 'pop star' or 'manager' needs a detail that rules out others of the same length.". Reason: A role-only clue for a surname hides what is being asked for and lets a rival name of the same length fit. Evidence: LIPA was clued as 'Pop star whose TikTok helped make sour cucumbers trendy', with no hint that a surname was wanted. The entertainment fan had _I_A and entered MIKA; the sports fan had _I__ and left it blank. EGAN, clued with 'John,', was solved by all three. Expectation: Wrong entries on partial-name answers with level 2 or 3 clues will not be a different real person who fits both the clue's role and the crossing letters.
- added R2: "Avoid proposing names of fictional characters who are not known beyond their own show, film or book. Prefer the title, the performer, or a word central to the story, which a reader can reason towards from the clue and crossings.". Reason: An arbitrary character name gives non-viewers nothing to deduce, so crossings do not help and the miss feels unfair rather than fun. Evidence: RAYBON, clued as 'Lee, the citizen journalist Ethan Hawke plays in The Lowdown', was left blank by the sports fan at ___B_N and by the current affairs fan at _A_B_N. Only the entertainment fan solved it. Expectation: Entertainment answers will no longer be left blank by off-topic solvers who already have half or more of the letters because the answer is an obscure character name.

## Round 2 (2026-12-27): creator v1 -> v2

| persona | solved | predicted | P(5-6) predicted | in band | gave up |
|---|---|---|---|---|---|
| sports_fan | 6 | 5.61 | 0.716 | yes | no |
| entertainment_fan | 7 | 5.62 | 0.612 | no | no |
| current_affairs_fan | 7 | 5.73 | 0.636 | no | no |

Clue levels used (1 readers only, 3 open to all): 1 1 1 2 2 3 3 3

**Diagnosis:** The puzzle ran slightly easy: the sports fan was in band with 6, but the entertainment and current affairs fans each solved 7 against predictions of about 5.6 and 5.7. That is a difficulty matter for the solve model, which has already been refitted (crossings +0.03 to +0.35, directness +0.47 to +0.17). R1 held up: SLADE, DOWMAN, MARKRAM and FARAGE were all clued with the other half of the name, and all three personas solved them with no rival names entered. R2 was not really tested, since no fictional character appeared, but nothing contradicts it. The only misses were blanks on level 1 clues outside the solver's topic: SIEMENS at ___M___ (sports and entertainment fans) and OPRAH at __R_H (sports and current affairs fans). Both clues were fair to their own readers, who solved them with no crossing letters, so they worked as level 1 should. RIHANNA, also level 1, was solved off-topic at R___N_A, which reflects helpful crossings on a famous name rather than a leaking clue. With no wrong entries and no sign of an unfair clue, one puzzle does not justify changing the playbook.

**Solve model weights** (before -> after, posterior sd):

- intercept: +0.72 -> +0.93, sd 0.57  (still uncertain)
- own_topic: +1.65 -> +2.02, sd 0.78
- headline_self: +0.68 -> +0.83, sd 0.77  (still uncertain)
- headline_other: +0.00 -> +0.00, sd 0.70  (still uncertain)
- own_x_headline: +0.07 -> +0.06, sd 0.68  (still uncertain)
- clue_overlap: +0.04 -> +0.11, sd 0.69  (still uncertain)
- directness: +0.47 -> +0.17, sd 0.57  (still uncertain)
- off_x_directness: -0.37 -> -0.19, sd 0.68  (still uncertain)
- guessable: +0.96 -> +0.93, sd 0.41
- length: -0.01 -> +0.12, sd 0.46  (still uncertain)
- crossings: +0.03 -> +0.35, sd 0.44  (still uncertain)
- is_sports_fan: -0.05 -> -0.07, sd 0.45  (still uncertain)
- is_entertainment_fan: -0.01 -> +0.04, sd 0.44  (still uncertain)
- is_current_affairs_fan: +0.24 -> +0.27, sd 0.44  (still uncertain)

**Playbook changes:**

- none

## Round 3 (2026-12-28): creator v2 -> v3

| persona | solved | predicted | P(5-6) predicted | in band | gave up |
|---|---|---|---|---|---|
| sports_fan | 5 | 5.49 | 0.652 | yes | yes |
| entertainment_fan | 7 | 5.96 | 0.616 | no | no |
| current_affairs_fan | 5 | 5.86 | 0.657 | yes | no |

Clue levels used (1 readers only, 3 open to all): 1 1 1 1 2 3 3 3

**Diagnosis:** The sports and current affairs fans landed in band with 5 each, while the entertainment fan got 7 against 5.96 predicted, so the puzzle was slightly too easy for that one persona. That is a calibration matter for the already refitted solve model. All four level 3 or 2 answers (HEINEKEN, BITCOIN, RAYA, ANIME) were solved by everyone, and every miss was on a level 1 clue. Those clues worked as intended: each on-topic fan solved their own (MAHREZ, CRANSTON and BUBLE, WIGAN), and only the entertainment fan solved one off topic, WIGAN from ___A_. The only wrong entry, the sports fan's FRIGHTEN at _R___T_N, was a pattern-filling guess that ignored the clue's 'He', not a fair rival answer. R1 and R2 both held: RAYA, clued with 'David', was solved by all three, and no obscure character names appeared. The one craft flaw was the BITCOIN clue, which called it a 'digital coin' and so printed the last four letters of the answer.

**Solve model weights** (before -> after, posterior sd):

- intercept: +0.93 -> +0.94, sd 0.57  (still uncertain)
- own_topic: +2.02 -> +2.38, sd 0.75
- headline_self: +0.83 -> +0.65, sd 0.79  (still uncertain)
- headline_other: +0.00 -> +0.00, sd 0.70  (still uncertain)
- own_x_headline: +0.06 -> +0.05, sd 0.69  (still uncertain)
- clue_overlap: +0.11 -> +0.10, sd 0.69  (still uncertain)
- directness: +0.17 -> +0.12, sd 0.56  (still uncertain)
- off_x_directness: -0.19 -> +0.24, sd 0.65  (still uncertain)
- guessable: +0.93 -> +1.03, sd 0.41
- length: +0.12 -> +0.07, sd 0.45  (still uncertain)
- crossings: +0.35 -> +0.26, sd 0.44  (still uncertain)
- is_sports_fan: -0.07 -> -0.09, sd 0.44  (still uncertain)
- is_entertainment_fan: +0.04 -> +0.18, sd 0.44  (still uncertain)
- is_current_affairs_fan: +0.27 -> +0.14, sd 0.44  (still uncertain)

**Playbook changes:**

- added R3: "Never use a word in a clue that appears inside the answer or shares its root, including half of a compound answer. Describe that part another way, or use a different detail from the story.". Reason: Repeating part of the answer leaks it by accident and takes away the fun of working it out. Evidence: BITCOIN was clued as 'The best-known digital coin, far below its $125,000 peak', which prints 'coin', the last four letters of the answer. All three solvers got it, though it was also highly guessable (95/100), so the flaw is the leak itself and not the solve count. Expectation: No clue in the next puzzle will contain a word of four or more letters that also appears within its own answer or shares its root.

## Round 4 (2026-12-29): creator v3 -> v4

| persona | solved | predicted | P(5-6) predicted | in band | gave up |
|---|---|---|---|---|---|
| sports_fan | 6 | 5.84 | 0.674 | yes | no |
| entertainment_fan | 5 | 5.54 | 0.723 | yes | no |
| current_affairs_fan | 4 | 5.55 | 0.741 | no | no |

Clue levels used (1 readers only, 3 open to all): 1 1 1 1 3 3 3 3

**Diagnosis:** The sports fan (6/8) and entertainment fan (5/8) landed in the band, while the current affairs fan finished one short at 4/8 against a predicted 5.55. That overall shortfall is for the refitted solve model, not the playbook. The level 1 clues for RULLI, BRAZIL and TOSCA worked as intended: each was solved by its own-topic reader and left blank by the other two. AUSTEN was the exception. The current affairs fan, whose topic it was, left it blank at A_S___, and nobody else solved it either. Its clue pointed to relatives who run 'one of the contests' in a story about a writer accused of using AI, so the answer looks like a side detail that even a reader would not retain. All four level 3 answers were solved by everyone, no wrong names were entered, and no clue repeated part of its answer, so R1 to R3 stand.

**Solve model weights** (before -> after, posterior sd):

- intercept: +0.94 -> +0.84, sd 0.57  (still uncertain)
- own_topic: +2.38 -> +2.36, sd 0.71
- headline_self: +0.65 -> +0.59, sd 0.80  (still uncertain)
- headline_other: +0.00 -> +0.00, sd 0.70  (still uncertain)
- own_x_headline: +0.05 -> +0.04, sd 0.69  (still uncertain)
- clue_overlap: +0.10 -> +0.06, sd 0.67  (still uncertain)
- directness: +0.12 -> +0.27, sd 0.56  (still uncertain)
- off_x_directness: +0.24 -> +0.53, sd 0.65  (still uncertain)
- guessable: +1.03 -> +1.09, sd 0.43
- length: +0.07 -> +0.08, sd 0.46  (still uncertain)
- crossings: +0.26 -> +0.11, sd 0.44  (still uncertain)
- is_sports_fan: -0.09 -> +0.05, sd 0.43  (still uncertain)
- is_entertainment_fan: +0.18 -> +0.18, sd 0.43  (still uncertain)
- is_current_affairs_fan: +0.14 -> -0.02, sd 0.43  (still uncertain)

**Playbook changes:**

- added R4: "Don't propose an answer that its article mentions only in passing, such as a name attached to a side detail. Prefer people, places, titles or words the story dwells on, so someone who read it can recall the answer from a level 1 clue.". Reason: A level 1 clue is fair only if reading the article pays off. If the answer is incidental to the story, even readers cannot recall it and the clue is closed to everyone. Evidence: AUSTEN, clued at level 1 as 'Her relatives run one of the contests caught up in the Kailum Graves row', came from a story about a writer accused of using AI. The current affairs fan, its own-topic reader, left it blank at A_S___, and the other two also left it blank. The other level 1 answers (RULLI, BRAZIL, TOSCA) were each solved by their own-topic reader. Expectation: No level 1 answer in the next puzzle will be left blank or missed by the persona whose topic it belongs to because it was only a side detail in the article.

## Round 5 (2026-12-30): creator v4 -> v5

| persona | solved | predicted | P(5-6) predicted | in band | gave up |
|---|---|---|---|---|---|
| sports_fan | 6 | 5.82 | 0.78 | yes | no |
| entertainment_fan | 5 | 5.85 | 0.749 | yes | no |
| current_affairs_fan | 6 | 5.67 | 0.767 | yes | no |

Clue levels used (1 readers only, 3 open to all): 1 1 1 2 3 3 3 3

**Diagnosis:** All three personas landed in the band (6, 5, 6), close to the predictions of 5.82, 5.85 and 5.67, so overall difficulty needs no comment. Two of the three level 1 clues worked as intended: SULEYMAN and CHIESA were each solved only by their own-topic reader, and both clues open with or centre on 'He'. The flaw was MADONNA, which nobody solved, and all three wrong entries were the wrong kind of answer. The sports fan put MARIMBA and the current affairs fan CELESTA, both instruments drawn from 'percussion', while the entertainment fan put EROTICA, a Madonna title. That last entry suggests the article reader may have had the right artist in mind but thought the clue wanted the work, because the answer was tucked into 'of hers'. This looks like unclear wording more than a side-detail problem, so R4 stays as it is, and nothing in this round counts against R1, R2 or R3.

**Solve model weights** (before -> after, posterior sd):

- intercept: +0.84 -> +0.84, sd 0.60  (still uncertain)
- own_topic: +2.36 -> +2.33, sd 0.71
- headline_self: +0.59 -> +0.68, sd 0.81  (still uncertain)
- headline_other: +0.00 -> +0.00, sd 0.70  (still uncertain)
- own_x_headline: +0.04 -> +0.04, sd 0.69  (still uncertain)
- clue_overlap: +0.06 -> +0.12, sd 0.68  (still uncertain)
- directness: +0.27 -> +0.32, sd 0.57  (still uncertain)
- off_x_directness: +0.53 -> +0.64, sd 0.66  (still uncertain)
- guessable: +1.09 -> +1.16, sd 0.45
- length: +0.08 -> -0.00, sd 0.46  (still uncertain)
- crossings: +0.11 -> +0.16, sd 0.44  (still uncertain)
- is_sports_fan: +0.05 -> +0.10, sd 0.44  (still uncertain)
- is_entertainment_fan: +0.18 -> +0.05, sd 0.43  (still uncertain)
- is_current_affairs_fan: -0.02 -> +0.06, sd 0.43  (still uncertain)

**Playbook changes:**

- added R5: "Phrase every clue so it is plain whether a person, work, place or thing is wanted. At level 1, opening with 'She' or 'This city' is enough. Don't bury the answer in a phrase like 'of hers' while another noun looks like the target.". Reason: If the clue's most prominent noun is not the answer, solvers look for the wrong kind of thing, and even someone who read the article can miss through misreading. Showing the kind of answer keeps the clue fair without identifying it to non-readers. Evidence: MADONNA, clued as 'A writer's new favourite of hers has percussion seemingly made of crystal', drew MARIMBA, CELESTA and EROTICA: two instruments and a song title, no performers. SULEYMAN ('He foresees...') and CHIESA ('He now boasts...') were each solved by their own-topic reader. Expectation: Wrong entries in the next puzzle will be the same kind of thing as the answer (a person for a person, a title for a title), not a different category suggested by another noun in the clue.

## Summary

Each round uses a different day's news, so these rows alone do not show that the creator improved; see evaluation.md for the same-day comparison.

| round | date | creator used | sports_fan | entertainment_fan | current_affairs_fan | personas in band (of 3) | mean distance to band |
|---|---|---|---|---|---|---|---|
| 1 | 2026-12-26 | v0 | 6 | 6 | 7 | 2 | 0.33 |
| 2 | 2026-12-27 | v1 | 6 | 7 | 7 | 1 | 0.67 |
| 3 | 2026-12-28 | v2 | 5 | 7 | 5 | 2 | 0.33 |
| 4 | 2026-12-29 | v3 | 6 | 5 | 4 | 2 | 0.33 |
| 5 | 2026-12-30 | v4 | 6 | 5 | 6 | 3 | 0.00 |
