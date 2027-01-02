"""The creator: writer -> code validators -> verifier -> features -> grid + clue selection."""
import hashlib
import itertools
import random
import re
import threading
import unicodedata
from concurrent.futures import ThreadPoolExecutor

from . import config, grid, model

SEARCH_LOCK = threading.Lock()

WRITER = """You set the clues for a small daily news crossword. Readers are three different people: a sports fan, an entertainment fan and a current affairs fan. Each reads full articles only on their own topic and just headlines for the rest.

From today's articles, propose about {n} candidate answers spread across sports, entertainment and current affairs (a few from other is fine). {focus} Nothing obscure to someone who read the article, and nothing it mentions only in passing. This is a breakfast-table puzzle: no answers or clues about deaths, violence, abuse or illness.

Rules for every candidate:
- answer: {lo}-{hi} letters A-Z, one word or a name that is naturally written closed up. It must literally appear in the text of the article you cite.
- clues come in levels, defined by who can solve them with no crossing letters. {levels}
- every clue, at every level, must name the kind of thing wanted in plain words ("midfielder", "sitcom", "animal", "retailer"), not just "he", "it" or "one", and must read as a complete, vivid little scene on its own: who or what did what, and the odd or telling detail. At least {min_words} words. Someone who has not read the story should understand what is being asked and be curious about it, even when they cannot answer. Too thin: "He says he missed it." Better: "Goalkeeper who slept through his own transfer announcement".
- house style: as in any newspaper crossword, a surname alone is a normal answer, so describe the person and never write "surname", "by surname" or "first name" in a clue. Vary how clues open.
- every clue, at every level, must be about this story: say what the answer is or does in the news. A dictionary definition that would work on any day is not allowed.
- every clue must be answerable from that article, have one clear answer, be at most {cap} characters, and never contain the answer or part of its stem. Clues should be good fun: prefer a joke, a double meaning, a neat contrast or an odd picture to a summary of the story, as long as the meaning stays exact.
{playbook}
Reply with JSON only:
{{"candidates": [{{"answer": "...", "article": "a01", "clues": {shape}}}]}}"""

# Two batches, so that the selection always has both kinds of answer to work with.
FOCUS = {
    "open": """This batch is for answers OPEN TO ALL: lively, well-known names, places, titles, teams and things that most well-informed people would recognise.""",
    "readers": """This batch is for answers that REWARD READERS: names somebody who read the article will remember, but that even a champion quizzer would not have heard of before today, so they could not produce them with half the letters filled in. Comb the stories for the small, particular names they dwell on: a village, street, pub, cafe, farm, boat, horse or dog; a fictional character; a song, album, play, book or podcast title; a small company, product, project or nickname; and, for at most a quarter of the batch, a person whose part in the story is striking or funny (never an analyst, official, spokesperson or squad player who is merely quoted or named). No famous member of its kind, and no everyday words: outsiders can work those out. Spread them evenly over the three topics.""",
}
LEVELS = {
    "open": """Write two:
  "2" in between: says plainly what sort of thing the answer is plus a story detail; a non-reader can get it with some crossing letters.
  "3" open to all: a well-informed person gets it without having read the article.""",
    "readers": """Write two:
  "1" readers only: hard because the answer is little known, never because the clue holds back. Be exact and generous: say what the answer is (its country, trade, maker, period or look) and add the best detail of the story, so that an outsider can picture it, learns something, and is pleased to meet the answer afterwards. Too vague: "Place where a coach read the papers". Better: "Basque cafe where a jobless coach read the papers daily, hoping for a call". If the answer does have some fame, rely on details found only in this story, not on its record.
  "2" in between: the same, plus an honest hint to the word itself (its meaning, sound, origin or a famous namesake) that lets an outsider work it out with some crossing letters.""",
}
SHAPES = {"open": '{"2": "...", "3": "..."}', "readers": '{"1": "...", "2": "..."}'}

VERIFIER = """You fact-check crossword clues against their source articles. You are not solving the puzzle.
For each numbered candidate, judge each of its clues: is it accurate, supported by the article, tied to that story (a bare dictionary definition that would work on any day fails), and pointing unambiguously to the given answer? Also fail a clue that is unfair: imagine a reader who read the whole article this morning and sees only the clue and the answer length; if it is too vague for them to settle on this answer over other people or things in the story, it fails. A surname alone is a normal answer and need not be announced. Being hard or impossible for people who did not read the article is fine, and intended for level 1. List the levels of clues that fail. Then score each clue 1-5 as a crossword editor would, for a solver who may not have read the story:
5 = vivid, precise and satisfying, with a clear sense of what is wanted; 4 = good; 3 = plain but complete; 2 = thin, vague, clumsy, or never says what kind of thing is wanted (only "he", "it" or "one"); 1 = meaningless without the article.
Reply with JSON only:
{"results": [{"i": 0, "bad_clues": ["1"], "scores": {"1": 2, "2": 4, "3": 3}, "reason": "short, only if something is bad"}]}"""

EDITOR = """You are the puzzle editor of a daily newspaper, choosing which clues to print. Readers meet each clue cold, and most have not read the story behind it. For each numbered answer and clue, give marks out of 10 for the pleasure of meeting it, and of learning the answer afterwards even if they did not get it:
9-10 = a delight: a sharp picture, joke or double meaning, exact about what is wanted, and the answer lands with a click; 7-8 = lively and clear; 5-6 = sound but plain; 3-4 = flat, vague or clumsy, or the answer is just a name that means nothing to them; 1-2 = baffling.
Be sparing with high marks and use the whole range.
Reply with JSON only: {"marks": [{"i": 0, "mark": 6}]}"""

RATER = """You estimate how guessable crossword clues are for strong quizzers. For each numbered item you see an answer and one clue. Imagine 100 champion quizzers with an encyclopaedic memory for people, places, sport, music, film and business, who have NOT read the news story behind it. They see only the clue and the number of letters. How many would write this exact answer? Think about how well known the answer is, how strongly the clue points to it, and which other answers fit equally well. Use the whole range from 0 to 100.
Reply with JSON only: {"ratings": [{"i": 0, "guessable": 40}]}"""

STOPWORDS = set("the a an of to in on at for and or with from by is was are be as that this its his her "
                "their it he she they who what which after before over under new one".split())


def ascii_fold(text):
    return unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()


def tokens(text):
    text = re.sub(r"['’]s\b", " ", text)
    return [t for t in re.sub(r"[^A-Z ]", " ", re.sub(r"['’]", "", ascii_fold(text).upper())).split()]


def appears(answer, text, span=3):
    """Answer equals a run of up to `span` whole words written closed up."""
    words = tokens(text)
    for i in range(len(words)):
        joined = ""
        for word in words[i:i + span]:
            joined += word
            if joined == answer:
                return True
    return False


def clue_leaks(clue, answer):
    """The checker's substring rule, plus obvious shared stems."""
    letters = re.sub(r"[^a-z]", "", ascii_fold(clue).lower())
    a = answer.lower()
    if a in letters:
        return True
    stem = max(4, len(a) - 2)
    for word in (t.lower() for t in tokens(clue)):
        if len(word) >= stem and len(a) >= 4 and word[:stem] == a[:stem]:
            return True
        if len(word) >= 4 and a.startswith(word) and len(word) >= len(a) - 3:
            return True
    return False


def article_text(article):
    return f"{article['headline']}\n{article['trail']}\n{article['body']}"


def validate(raw, edition):
    """Code checks on the writer's proposals. Returns (kept candidates, rejections)."""
    articles = {a["id"]: a for a in edition["articles"]}
    lo, hi = config.ANSWER_LEN
    kept, rejected, seen = [], [], set()
    for item in raw:
        if not isinstance(item, dict):
            continue
        answer = re.sub(r"[^A-Z]", "", ascii_fold(str(item.get("answer", ""))).upper())
        article = articles.get(item.get("article"))
        clues = item.get("clues") if isinstance(item.get("clues"), dict) else {}
        why = None
        if not lo <= len(answer) <= hi:
            why = "length"
        elif answer in seen:
            why = "duplicate"
        elif not article:
            why = "unknown article"
        elif not appears(answer, article_text(article)):
            why = "not in article text"
        good = {}
        # nobody reads "other" articles in full, so a readers-only clue from one is unfair to everyone
        for level in "23" if article and article["topic"] == "other" else "123":
            clue = str(clues.get(level, "")).strip()
            if (len(clue.split()) >= config.CLUE_MIN_WORDS and len(clue) <= config.CLUE_MAX_CHARS
                    and not clue_leaks(clue, answer)):
                good[level] = clue
        if not why and not good:
            why = "no clue survived (leak or length)"
        if why:
            rejected.append({"answer": answer, "why": why})
            continue
        seen.add(answer)
        kept.append({"answer": answer, "article": article["id"], "topic": article["topic"],
                     "clues": good})
    return kept, rejected


def write_candidates(llm, edition, playbook):
    rules = ""
    if playbook:
        rules = "\nYour playbook, learned from how earlier puzzles were solved. Follow it:\n" + \
                "".join(f"- {r['text']}\n" for r in playbook)
    user = "\n\n".join(f"[{a['id']}] ({a['topic']}) {article_text(a)}" for a in edition["articles"])

    def batch(name):
        system = WRITER.format(n=config.CANDIDATES_WANTED[name], lo=config.ANSWER_LEN[0],
                               hi=config.ANSWER_LEN[1], cap=config.CLUE_MAX_CHARS,
                               min_words=config.CLUE_MIN_WORDS, focus=FOCUS[name], levels=LEVELS[name], shape=SHAPES[name],
                               playbook=rules)
        return llm.call_json("writer", system, user, "candidates")["candidates"]

    with ThreadPoolExecutor(len(FOCUS)) as pool:
        return [c for found in pool.map(batch, FOCUS) for c in found]


def verify(llm, edition, candidates):
    articles = {a["id"]: a for a in edition["articles"]}
    used = sorted({c["article"] for c in candidates})
    user = "ARTICLES\n\n" + "\n\n".join(f"[{i}] {article_text(articles[i])}" for i in used)
    user += "\n\nCANDIDATES\n" + "\n".join(
        f"{i}. {c['answer']} (article {c['article']}) " +
        " | ".join(f"{k}: {v}" for k, v in c["clues"].items()) for i, c in enumerate(candidates))
    results = llm.call_json("verifier", VERIFIER, user, "results")["results"]
    verdicts = {r.get("i"): r for r in results if isinstance(r, dict)}
    kept, dropped = [], []
    for i, cand in enumerate(candidates):
        verdict = verdicts.get(i)
        if not verdict:
            dropped.append({"answer": cand["answer"], "why": "verifier gave no verdict"})
            continue
        given = verdict.get("scores") if isinstance(verdict.get("scores"), dict) else {}
        scores = {k: min(5, max(1, given[k])) if isinstance(given.get(k), (int, float)) else 3
                  for k in cand["clues"]}
        bad = {str(x) for x in verdict.get("bad_clues") or []}
        bad |= {k for k, v in scores.items() if v < config.MIN_CLUE_SCORE}
        clues = {k: v for k, v in cand["clues"].items() if k not in bad}
        if bad:
            dropped.append({"answer": cand["answer"], "levels": sorted(bad),
                            "why": verdict.get("reason", "")})
        if clues:
            kept.append({**cand, "clues": clues, "quality": {k: scores[k] for k in clues}})
    return kept, dropped


def rate(llm, candidates):
    """How guessable is each clue without the article? A judgement by a separate model that sees the
    answer, not a trial solve by the player. The solve model learns how far to trust it."""
    items = [(c, level) for c in candidates for level in c["clues"]]
    user = "\n".join(f"{i}. {c['answer']} ({len(c['answer'])}): {c['clues'][level]}"
                     for i, (c, level) in enumerate(items))
    ratings = {r.get("i"): r.get("guessable") for r in
               llm.call_json("rater", RATER, user, "ratings")["ratings"] if isinstance(r, dict)}
    for i, (c, level) in enumerate(items):
        value = ratings.get(i)
        value = min(100, max(0, value)) if isinstance(value, (int, float)) else 50
        c.setdefault("guessable", {})[level] = value
    return candidates


def edit(llm, candidates):
    """Marks for how good each clue is to meet, read cold. Replaces the fact-checker's coarse score."""
    items = [(c, level) for c in candidates for level in c["clues"]]
    user = "\n".join(f"{i}. {c['answer']}: {c['clues'][level]}" for i, (c, level) in enumerate(items))
    marks = {m.get("i"): m.get("mark") for m in
             llm.call_json("rater", EDITOR, user, "marks")["marks"] if isinstance(m, dict)}
    for i, (c, level) in enumerate(items):
        if isinstance(marks.get(i), (int, float)):
            c["quality"][level] = min(10, max(1, marks[i])) / 2
    return candidates


def features(edition, cand, level, persona, crossings):
    """Feature vector for one (candidate, clue variant, persona)."""
    from .player import PERSONAS
    articles = {a["id"]: a for a in edition["articles"]}
    head = articles[cand["article"]]["headline"]
    head_words = {t[:5] for t in tokens(head)}
    content = [t for t in tokens(cand["clues"][level]) if len(t) > 2 and t.lower() not in STOPWORDS]
    overlap = sum(t[:5] in head_words for t in content) / len(content) if content else 0.0
    return model.vector(
        persona, own_topic=PERSONAS[persona]["reads"] == cand["topic"],
        headline_self=appears(cand["answer"], head),
        headline_other=any(appears(cand["answer"], a["headline"]) for a in edition["articles"]
                           if a["id"] != cand["article"]),
        clue_overlap=overlap, directness=int(level), length=len(cand["answer"]), crossings=crossings,
        guessable=cand.get("guessable", {}).get(level, 50))


def spread_ok(cands):
    return all(sum(c["topic"] == t for c in cands) >= 2
               for t in ("sports", "entertainment", "current_affairs"))


def start_levels(words, options):
    """A level per word with no level used more than MAX_SAME_LEVEL times, or None."""
    levels = {}

    def assign(i):
        if i == len(words):
            return True
        for level in sorted(options[words[i]], key=lambda lv: lv != "2"):  # try medium first
            if list(levels.values()).count(level) < config.MAX_SAME_LEVEL:
                levels[words[i]] = level
                if assign(i + 1):
                    return True
                del levels[words[i]]
        return False

    return levels if assign(0) else None


def neighbours(words, levels, options):
    """Single level changes and pairwise swaps that keep the cap on each level."""
    used = list(levels.values())
    for a in words:
        for level in options[a]:
            if level != levels[a] and used.count(level) < config.MAX_SAME_LEVEL:
                yield {**levels, a: level}
    for a, b in itertools.combinations(words, 2):
        if levels[a] != levels[b] and levels[b] in options[a] and levels[a] in options[b]:
            yield {**levels, a: levels[b], b: levels[a]}


def search_levels(words, options, score):
    """Hill climb from a feasible assignment. Returns (score, levels) or None."""
    levels = start_levels(words, options)
    if levels is None:
        return None
    current, improved = score(levels), True
    while improved:
        improved = False
        for candidate in neighbours(words, levels, options):
            value = score(candidate)
            if value > current + 1e-12:
                current, levels, improved = value, candidate, True
                break
    return current, levels


def select(edition, candidates, weights, cov, rng, seconds=config.LAYOUT_SECONDS,
           limit=config.MAX_LAYOUTS):
    """Pick layout and clue variants maximising the summed P(each persona solves 5 or 6)."""
    by_answer = {c["answer"]: c for c in candidates}
    layouts = grid.generate(list(by_answer), rng, seconds, limit,
                            [max(c["quality"].values()) ** 2 for c in by_answer.values()])
    if not layouts:
        raise RuntimeError(f"no 8-word layout from {len(by_answer)} candidates")
    spread = [l for l in layouts if spread_ok([by_answer[p[0]] for p in l])]
    cache = {}

    def probs(answer, level, crossings):
        key = answer, level, crossings
        if key not in cache:
            cache[key] = [model.predict(weights, features(edition, by_answer[answer], level, p,
                                                          crossings), cov) for p in config.PERSONAS]
        return cache[key]

    best = None
    for layout in spread or layouts:
        words = [p[0] for p in layout]
        crossings = grid.crossing_counts(layout)
        options = {}
        for a in words:  # a clue must not hand over another answer in the same grid
            options[a] = [lv for lv, clue in by_answer[a]["clues"].items()
                          if not any(appears(o, clue) for o in words if o != a)]
        if not all(options.values()):
            continue
        bonus = (config.W_CROSSINGS * min(1.0, (sum(crossings.values()) / 2 - 7) / 4)
                 - config.W_SAME_ARTICLE * (8 - len({by_answer[a]["article"] for a in words})))

        def score(levels):
            rows = [probs(a, levels[a], crossings[a]) for a in words]
            dead = sum(max(r) < config.DEAD_BELOW for r in rows)
            quality = (sum(by_answer[a]["quality"][levels[a]] for a in words) / 8 - 1) / 4
            return (sum(model.p_in_band([r[i] for r in rows]) for i in range(len(config.PERSONAS)))
                    + bonus + config.W_QUALITY * quality - config.W_DEAD * dead)

        found = search_levels(words, options, score)
        if found and (best is None or found[0] > best[0]):
            best = found[0], layout, found[1], crossings
    if best is None:
        raise RuntimeError("no layout had usable clues within the clue level cap")
    score_value, layout, levels, crossings = best
    prediction = {}
    for i, persona in enumerate(config.PERSONAS):
        row = [probs(a, levels[a], crossings[a])[i] for a in levels]
        prediction[persona] = {"expected_solved": round(sum(row), 2),
                               "p_in_band": round(model.p_in_band(row), 3)}
    word_probs = {a: dict(zip(config.PERSONAS,
                              (round(p, 3) for p in probs(a, levels[a], crossings[a]))))
                  for a in levels}
    return {"layout": layout, "levels": levels, "crossings": crossings, "score": round(score_value, 3),
            "prediction": prediction, "word_probs": word_probs, "layouts_tried": len(layouts),
            "topic_spread_met": bool(spread)}


def make_puzzle(llm, state, edition, puzzle_id, seconds=config.LAYOUT_SECONDS):
    """Full creator pipeline. Returns (puzzle without plays, artefacts for learning and review)."""
    proposed = write_candidates(llm, edition, state["playbook"])
    valid, rejected = validate(proposed, edition)
    candidates, dropped = verify(llm, edition, valid)
    with ThreadPoolExecutor(2) as pool:  # separate fields, so the two can run side by side
        list(pool.map(lambda step: step(llm, candidates), (rate, edit)))
    seed = hashlib.sha256(f"{edition['date']}|{state['version']}|{puzzle_id}".encode()).hexdigest()
    weights = [state["model"]["mean"][n] for n in model.NAMES]
    with SEARCH_LOCK:  # one timed search at a time, so each gets its full CPU budget
        chosen = select(edition, candidates, weights, state["model"]["cov"], random.Random(seed), seconds)
    by_answer = {c["answer"]: c for c in candidates}
    articles = {a["id"]: a for a in edition["articles"]}
    rows, entries = grid.number(chosen["layout"])
    words, detail = [], []
    for wid, answer, row, col, direction in entries:
        cand, level = by_answer[answer], chosen["levels"][answer]
        article = articles[cand["article"]]
        words.append({"id": wid, "answer": answer, "direction": direction, "row": row, "col": col,
                      "clue": cand["clues"][level], "topic": cand["topic"],
                      "source": {"title": article["headline"], "url": article["url"],
                                 "published_date": article["published_date"]}})
        detail.append({"id": wid, "answer": answer, "level": level, "quality": cand["quality"][level], "guessable": cand["guessable"][level],
                       "crossings": chosen["crossings"][answer], "p": chosen["word_probs"][answer],
                       "x": {p: features(edition, cand, level, p, chosen["crossings"][answer])
                             for p in config.PERSONAS}})
    puzzle = {"puzzle_id": puzzle_id, "news_date": edition["date"], "grid": rows, "words": words}
    artefacts = {
        "candidates": {"proposed": len(proposed), "rejected_by_code": rejected,
                       "rejected_by_verifier": dropped, "pool": candidates},
        "prediction": {**{k: chosen[k] for k in ("prediction", "score", "layouts_tried",
                                                 "topic_spread_met")}, "words": detail},
    }
    return puzzle, artefacts
