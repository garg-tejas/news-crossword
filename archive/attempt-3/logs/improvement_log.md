# Improvement log

Written by code, one entry per round.

## Round 1 (2026-12-26): creator v0 -> v1

| persona | solved | predicted | P(5-6) predicted | in band | gave up |
|---|---|---|---|---|---|
| sports_fan | 8 | 4.8 | 0.491 | no | no |
| entertainment_fan | 7 | 4.69 | 0.471 | no | no |
| current_affairs_fan | 7 | 4.8 | 0.495 | no | no |

Clue levels used (1 oblique, 3 direct): 2 2 2 2 3 3 3 3

**Diagnosis:** The puzzle was too easy for everyone: 8/8, 7/8 and 7/8 against about 4.7 to 4.8 predicted. That is a calibration miss, and the refit has already responded (intercept +0.00 to +1.12, directness +0.50 to +0.83), so I leave difficulty to the model. The only failure was ARSENAL, left blank by both non-sports fans even with _R___AL in place. Its clue, 'Champions heading to Crystal Palace short of clean sheets', never says it wants a football club, and Crystal Palace can be read as a place. Separately, some clues barely touch the news: EMERY's is a standing job description with no event from the match, and LIPA's attaches a song credit to a passing mention in a drinks story. Those were solved easily, so the concern there is dullness and weak story links, not solvability.

**Solve model weights** (before -> after, posterior sd):

- intercept: +0.00 -> +1.12, sd 0.65  (still uncertain)
- own_topic: +1.00 -> +1.42, sd 0.87  (still uncertain)
- headline_self: +0.00 -> -0.46, sd 0.78  (still uncertain)
- headline_other: +0.00 -> +0.00, sd 0.70  (still uncertain)
- own_x_headline: +0.00 -> +0.09, sd 0.68  (still uncertain)
- clue_overlap: +0.00 -> +0.10, sd 0.70  (still uncertain)
- directness: +0.50 -> +0.83, sd 0.64  (still uncertain)
- off_x_directness: +0.00 -> +0.55, sd 0.86  (still uncertain)
- length: +0.00 -> -0.21, sd 0.49  (still uncertain)
- crossings: +0.00 -> -0.24, sd 0.48  (still uncertain)
- is_sports_fan: +0.00 -> +0.19, sd 0.47  (still uncertain)
- is_entertainment_fan: +0.00 -> +0.03, sd 0.47  (still uncertain)
- is_current_affairs_fan: +0.00 -> +0.06, sd 0.46  (still uncertain)

**Playbook changes:**

- added R1: "Make plain what kind of thing the answer is (person, club, place, product, title) through a noun or unmistakable phrasing. Don't rely on a loose label or a name with two meanings. Signal the type only; at level 1 don't add identifying facts.". Reason: A solver who cannot tell what category is wanted has nothing to work with, even with crossing letters. That is a fairness fault, not a matter of difficulty. Evidence: ARSENAL, clued as 'Champions heading to Crystal Palace short of clean sheets', was left blank by the entertainment and current affairs fans at _R___AL. The clue never says club or team, and Crystal Palace can read as a venue. Expectation: When a solver leaves a word blank with several crossing letters in place, the clue will already have stated the kind of answer wanted, so blanks reflect not knowing the story rather than not knowing what is being asked.
- added R2: "Build each clue on something that happened in the story: an action, result, dispute or odd detail involving the answer. Avoid a bare job title or biography that would fit any day, and skip answers the article only mentions in passing.". Reason: Clues must be about the day's story. A standing description, or a trivia fact with the news attached, is dull and makes the story link feel token. Evidence: EMERY's clue, 'Aston Villa's Spanish boss Unai', contains nothing from the match report. LIPA's clue says only that the singer is 'mentioned in' the gherkin craze. By contrast, TUSCANY's clue uses the winery robbery and ties the answer to the news. Expectation: Every published clue will contain at least one detail specific to that day's article, and none could be reused unchanged on another day.

## Round 2 (2026-12-27): creator v1 -> v2

| persona | solved | predicted | P(5-6) predicted | in band | gave up |
|---|---|---|---|---|---|
| sports_fan | 6 | 5.54 | 0.643 | yes | no |
| entertainment_fan | 5 | 5.45 | 0.65 | yes | no |
| current_affairs_fan | 5 | 5.7 | 0.63 | yes | no |

Clue levels used (1 oblique, 3 direct): 1 1 1 1 3 3 3 3

**Diagnosis:** All three personas landed in band (6, 5, 5), close to the predictions, so overall difficulty needs no playbook change. The clearest fairness fault was BOLLYWOOD. Its level 1 clue, 'Industry whose new blockbuster lost a whole sequence after a legal notice', fits HOLLYWOOD equally well, with the same length and nearly the same letters. The sports fan entered HOLLYWOOD at __L_Y__O_, and the current affairs fan tried CELLULOID and then HOLLYWOOD. KYLIE is a second, weaker signal: at level 3 it was left blank by the entertainment fan at _Y___ and by the current affairs fan. The clue gives the surname without saying a first name is wanted, and 'a Doctor's collection' is a cryptic pointer to the story. The blanks on TIELEMANS and EUROSTAR look fair under R1, since the clues say 'Player' and 'Company' and the solvers simply had not read those stories. R1 and R2 therefore stay as they are.

**Solve model weights** (before -> after, posterior sd):

- intercept: +1.12 -> +0.58, sd 0.58  (still uncertain)
- own_topic: +1.42 -> +1.32, sd 0.74  (still uncertain)
- headline_self: -0.46 -> +0.09, sd 0.73  (still uncertain)
- headline_other: +0.00 -> +0.00, sd 0.70  (still uncertain)
- own_x_headline: +0.09 -> +0.36, sd 0.65  (still uncertain)
- clue_overlap: +0.10 -> +0.26, sd 0.69  (still uncertain)
- directness: +0.83 -> +0.39, sd 0.55  (still uncertain)
- off_x_directness: +0.55 -> +0.91, sd 0.66  (still uncertain)
- length: -0.21 -> -0.47, sd 0.43  (still uncertain)
- crossings: -0.24 -> -0.23, sd 0.48  (still uncertain)
- is_sports_fan: +0.19 -> +0.24, sd 0.44  (still uncertain)
- is_entertainment_fan: +0.03 -> -0.03, sd 0.44  (still uncertain)
- is_current_affairs_fan: +0.06 -> -0.07, sd 0.44  (still uncertain)

**Playbook changes:**

- added R3: "Before proposing an answer, look for a rival of the same kind and length that also fits the clue, above all one sharing most of its letters. Word the clue so the rival is wrong on the story's facts; if you can't without giving it away, skip the answer.". Reason: A clue with two defensible answers punishes sound reasoning. When the rival shares nearly all its letters, crossings may not expose the mistake either. Evidence: BOLLYWOOD was clued as 'Industry whose new blockbuster lost a whole sequence after a legal notice'. The sports fan answered HOLLYWOOD at __L_Y__O_ and the current affairs fan answered HOLLYWOOD at __L____O_. Nothing in the clue rules that out. Expectation: When a solver enters a wrong word, it will conflict with something stated in the clue. No wrong entry will be an equally valid answer of the same kind and length, and no two solvers will converge on the same rival.
- added R4: "If the answer is only part of a name, make clear which part is wanted, such as 'first name of' or 'singer Ms X, familiarly'. Refer to the story in plain words, not a coy allusion that only makes sense once the article is known.". Reason: A solver given half a name may not realise the other half is the answer, and a cryptic story reference adds confusion rather than help. This rests on one clue, so it should be checked against the next rounds. Evidence: KYLIE was clued as 'Ms Minogue, whose I Should Be So Lucky started a Doctor's collection'. The entertainment fan left it blank at _Y___ and the current affairs fan also left it blank, although the clue gives the surname and a famous song. Expectation: When a clue supplies part of a name, solvers who leave it blank or miss it will not do so because the wanted part was unstated or the story reference was unreadable; wrong entries will be names of the right type.

## Round 3 (2026-12-28): creator v2 -> v3

| persona | solved | predicted | P(5-6) predicted | in band | gave up |
|---|---|---|---|---|---|
| sports_fan | 8 | 5.72 | 0.635 | no | no |
| entertainment_fan | 8 | 5.5 | 0.674 | no | no |
| current_affairs_fan | 8 | 5.58 | 0.654 | no | no |

Clue levels used (1 oblique, 3 direct): 1 1 1 2 3 3 3 3

**Diagnosis:** All three personas solved 8/8 against predictions of about 5.5 to 5.7, so the puzzle was far too easy overall. That is for the solve model, which has already been refitted (intercept +0.58 to +1.00). There were no wrong entries or lasting blanks, so the transcripts show no rival-answer or unclear-category fault. Even the level 1 answers fell to non-readers with few letters: the current affairs fan got INFANTINO from ________O and the sports fan got DOLPHINS from _______S. Their clues name only a type and a story event, so this looks like inference from crossings and general knowledge, not a wording leak. The one clear craft fault is KIKI, clued as 'Studio Ghibli's broomstick courier', which contains nothing from that day's article and could run on any day. WHAM is a milder case: it came from a story headlined on Bing Crosby's album record, with the news added as a short tag.

**Solve model weights** (before -> after, posterior sd):

- intercept: +0.58 -> +1.00, sd 0.61  (still uncertain)
- own_topic: +1.32 -> +1.21, sd 0.79  (still uncertain)
- headline_self: +0.09 -> +0.70, sd 0.73  (still uncertain)
- headline_other: +0.00 -> +0.00, sd 0.70  (still uncertain)
- own_x_headline: +0.36 -> +0.24, sd 0.65  (still uncertain)
- clue_overlap: +0.26 -> +0.20, sd 0.69  (still uncertain)
- directness: +0.39 -> +0.47, sd 0.56  (still uncertain)
- off_x_directness: +0.91 -> +0.57, sd 0.66  (still uncertain)
- length: -0.47 -> -0.12, sd 0.44  (still uncertain)
- crossings: -0.23 -> -0.02, sd 0.44  (still uncertain)
- is_sports_fan: +0.24 -> +0.21, sd 0.44  (still uncertain)
- is_entertainment_fan: -0.03 -> +0.02, sd 0.45  (still uncertain)
- is_current_affairs_fan: -0.07 -> +0.02, sd 0.44  (still uncertain)

**Playbook changes:**

- revised R2: "Every clue, level 3 included, needs a detail of what happened in the story: an action, result, dispute or oddity involving the answer. Fame or biography alone fits any day. Skip answers the article only mentions in passing." (was "Build each clue on something that happened in the story: an action, result, dispute or odd detail involving the answer. Avoid a bare job title or biography that would fit any day, and skip answers the article only mentions in passing."). Reason: The rule's expectation that no clue could be reused on another day was not met. The lapse came in a level 3 clue, where a famous description can seem enough by itself, so the rule now says it covers that level too. This is about keeping clues tied to the news, not about difficulty. Evidence: KIKI (level 3) was clued as 'Studio Ghibli's broomstick courier', with no trace of the feelgood-movie article. By contrast, POPOVIC (level 3), 'Tony, who is quitting as Australia's football coach for a club job', is just as accessible but built on the day's news. Expectation: Every published clue, including each level 3 clue, will contain at least one detail specific to that day's article, and none could be reused unchanged on another day.

## Round 4 (2026-12-29): creator v3 -> v4

| persona | solved | predicted | P(5-6) predicted | in band | gave up |
|---|---|---|---|---|---|
| sports_fan | 7 | 5.77 | 0.576 | no | no |
| entertainment_fan | 7 | 5.68 | 0.574 | no | no |
| current_affairs_fan | 6 | 5.75 | 0.594 | yes | no |

Clue levels used (1 oblique, 3 direct): 1 1 1 1 2 2 2 2

**Diagnosis:** The puzzle ran a little easy: the sports and entertainment fans solved 7 against predictions of about 5.7, while the current affairs fan landed in band with 6. That overall lean is for the refitted solve model, not the playbook. There were no wrong entries, only blanks, so this round shows no rival-answer problem. The blanks fell on two level 1 clues. TOSCA was left blank twice at T__C_ by both the sports and current affairs fans: its clue says 'Title role' without mentioning opera, and stations refuse to broadcast a performance, not a role. KAYLANE was left blank at _A__A__ by the entertainment and current affairs fans: its clue says only 'Player', and Kansas City has teams in several sports. Not knowing the story is expected at level 1, but both clues also left the field unstated, which R1 does not clearly forbid.

**Solve model weights** (before -> after, posterior sd):

- intercept: +1.00 -> +1.29, sd 0.54
- own_topic: +1.21 -> +1.46, sd 0.78  (still uncertain)
- headline_self: +0.70 -> +0.52, sd 0.65  (still uncertain)
- headline_other: +0.00 -> +0.00, sd 0.70  (still uncertain)
- own_x_headline: +0.24 -> +0.13, sd 0.67  (still uncertain)
- clue_overlap: +0.20 -> +0.18, sd 0.68  (still uncertain)
- directness: +0.47 -> +0.51, sd 0.56  (still uncertain)
- off_x_directness: +0.57 -> +0.73, sd 0.66  (still uncertain)
- length: -0.12 -> +0.08, sd 0.44  (still uncertain)
- crossings: -0.02 -> +0.13, sd 0.45  (still uncertain)
- is_sports_fan: +0.21 -> +0.26, sd 0.44  (still uncertain)
- is_entertainment_fan: +0.02 -> +0.11, sd 0.44  (still uncertain)
- is_current_affairs_fan: +0.02 -> -0.05, sd 0.43  (still uncertain)

**Playbook changes:**

- revised R1: "Make plain what kind of thing the answer is, and its field: which sport, art form or trade. A bare 'player', 'role' or 'service' is too loose. The noun must fit the verb literally. At level 1 add no identifying facts beyond that." (was "Make plain what kind of thing the answer is (person, club, place, product, title) through a noun or unmistakable phrasing. Don't rely on a loose label or a name with two meanings. Signal the type only; at level 1 don't add identifying facts."). Reason: R1 asked for a type noun, and both blanked clues technically had one, yet solvers still could not tell which field to search. Naming the field, and using a noun that makes literal sense in the sentence, tells solvers what is being asked without revealing who or what it is. Evidence: TOSCA, clued as 'Title role that some southern US TV stations refused to broadcast', never mentions opera and was blank at T__C_ for the sports and current affairs fans. KAYLANE, clued as 'Player signed by Kansas City', names no sport and was blank at _A__A__ for the entertainment and current affairs fans. Expectation: Every clue will let a reader who has not seen the article name both the type of answer and its field. Any word left blank with several crossing letters in place will have a clue that stated both, so the blank reflects not knowing the story.

## Round 5 (2026-12-30): creator v4 -> v5

| persona | solved | predicted | P(5-6) predicted | in band | gave up |
|---|---|---|---|---|---|
| sports_fan | 7 | 6.1 | 0.546 | no | no |
| entertainment_fan | 6 | 5.79 | 0.582 | yes | no |
| current_affairs_fan | 6 | 5.95 | 0.562 | yes | no |

Clue levels used (1 oblique, 3 direct): 1 1 1 1 2 2 2 2

**Diagnosis:** The entertainment and current affairs fans landed in band with 6 each. The sports fan was one over with 7, which I leave to the refitted solve model. Two of the three blanks came from clues that were loose about what was wanted. ROEFS was clued only as 'Footballer' although the story is about a goalkeeper saving a penalty, and two fans left it blank at __E__. CANNES was clued as 'Festival' without saying film, and the current affairs fan left it blank at _A____. WANG drew KARP from the sports fan and GATE from the entertainment fan, but the current affairs fan, who had read the article, got it with no letters. That is how a level 1 clue should behave, so R3 stays as it is, though KARP is a same-length tech boss worth watching for. COWS had the opposite problem: 'Farm animals' plus 'milked' gives the answer without the story, and the entertainment fan got it with no letters. The 'Surname of' wording in FRY and WANG made the wanted part clear, so R4 is holding up.

**Solve model weights** (before -> after, posterior sd):

- intercept: +1.29 -> +1.39, sd 0.56
- own_topic: +1.46 -> +1.62, sd 0.79
- headline_self: +0.52 -> +0.65, sd 0.67  (still uncertain)
- headline_other: +0.00 -> +0.12, sd 0.67  (still uncertain)
- own_x_headline: +0.13 -> +0.08, sd 0.68  (still uncertain)
- clue_overlap: +0.18 -> +0.20, sd 0.68  (still uncertain)
- directness: +0.51 -> +0.59, sd 0.57  (still uncertain)
- off_x_directness: +0.73 -> +0.93, sd 0.67  (still uncertain)
- length: +0.08 -> +0.01, sd 0.42  (still uncertain)
- crossings: +0.13 -> +0.32, sd 0.43  (still uncertain)
- is_sports_fan: +0.26 -> +0.32, sd 0.43  (still uncertain)
- is_entertainment_fan: +0.11 -> +0.09, sd 0.43  (still uncertain)
- is_current_affairs_fan: -0.05 -> -0.07, sd 0.43  (still uncertain)

**Playbook changes:**

- revised R1: "Name the answer's exact kind and field, in the role it has in the story: 'defender', not 'footballer'; 'jazz festival', not 'festival'. The noun must fit the verb literally. At level 1 add no other identifying facts." (was "Make plain what kind of thing the answer is, and its field: which sport, art form or trade. A bare 'player', 'role' or 'service' is too loose. The noun must fit the verb literally. At level 1 add no identifying facts beyond that."). Reason: The expectation that every clue names both type and field was not fully met. Clues now give a type noun, but it can still be broader than the story supports, leaving solvers unsure what they are looking for. Asking for the exact role is a clearer instruction than asking for a type and field. Evidence: ROEFS was clued as 'Footballer who gratefully collected a tame spot-kick', which never says goalkeeper, and the entertainment and current affairs fans left it blank at __E__. CANNES was clued as 'Festival where a three-hour-plus philosophical drama earned a shared acting prize', which never says film, and the current affairs fan left it blank at _A____. Expectation: Every clue will use the most specific accurate noun for the answer's role in the story, so a reader who has not seen the article can say exactly what kind of person, place or thing is wanted. No blank will trace back to a broader noun than the story allowed.
- added R5: "Don't let the clue's own wording hand over the answer: avoid pairing a category with a verb or quoted phrase that only one common word completes. Point to who said or did it and why it mattered, so the story does the work.". Reason: A clue that can be finished from everyday word association makes the news detail decorative and gives the solver no satisfaction. This rests on one clue, so it should be checked against the next rounds. Evidence: COWS was clued as 'Farm animals Gucci's top clients were said to be milked like'. 'Farm animals' and 'milked' settle the answer without the Gucci story, and the entertainment fan, whose topic it was not, entered it at ____ with no crossing letters. Expectation: No published clue will still point to its answer once the story details are removed and only the category and verb or quoted phrase are left.

## Summary

Each round uses a different day's news, so these rows alone do not show that the creator improved; see evaluation.md for the same-day comparison.

| round | date | creator used | sports_fan | entertainment_fan | current_affairs_fan | personas in band (of 3) | mean distance to band |
|---|---|---|---|---|---|---|---|
| 1 | 2026-12-26 | v0 | 8 | 7 | 7 | 0 | 1.33 |
| 2 | 2026-12-27 | v1 | 6 | 5 | 5 | 3 | 0.00 |
| 3 | 2026-12-28 | v2 | 8 | 8 | 8 | 0 | 2.00 |
| 4 | 2026-12-29 | v3 | 7 | 7 | 6 | 1 | 0.67 |
| 5 | 2026-12-30 | v4 | 7 | 6 | 6 | 2 | 0.33 |
