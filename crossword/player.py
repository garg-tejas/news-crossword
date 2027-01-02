"""The frozen player. It sees a public puzzle (no answers, topics or sources), a reading pack,
and a check(word_id, guess) -> bool button. Do not tune this to change training results."""
import hashlib
import re
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from pathlib import Path

from . import config

PERSONAS = {
    "sports_fan": {"who": "a keen sports fan who follows cricket, football and other sport",
                   "reads": "sports", "miss_limit": 3},
    "entertainment_fan": {"who": "an entertainment fan who follows films, music and celebrities",
                          "reads": "entertainment", "miss_limit": 4},
    "current_affairs_fan": {"who": "a current affairs follower who reads politics, business and tech",
                            "reads": "current_affairs", "miss_limit": 6},
}

SYSTEM = """You are {who}. You are doing a small crossword made from one day's news.
Below is everything you read today: the full articles on the topics you care about, and only the headlines of everything else.

Solve as that reader would: rely on what you read, ordinary general knowledge and the crossing letters. Do not pretend to know things. If you really do not know, give an empty guess instead of a wild one; you only have a check button, and several misses in a row will make you put the puzzle down.

Each turn, pick the ONE open clue you feel surest about and answer it. Reply with JSON only: {{"word": "<clue id>", "guess": "<LETTERS>"}}

{pack}"""


@dataclass(frozen=True)
class Word:
    id: str
    direction: str
    row: int
    col: int
    length: int
    clue: str

    def cells(self):
        dr, dc = (0, 1) if self.direction == "across" else (1, 0)
        return [(self.row + dr * i, self.col + dc * i) for i in range(self.length)]


def public_view(puzzle):
    """Strip a puzzle down to what a solver may see."""
    return tuple(Word(w["id"], w["direction"], w["row"], w["col"], len(w["answer"]), w["clue"])
                 for w in puzzle["words"])


def reading_pack(persona, edition):
    topic = PERSONAS[persona]["reads"]
    articles = sorted(edition["articles"], key=lambda a: a["id"])
    full = [f"## {a['headline']}\n{a['trail']}\n{a['body']}" for a in articles if a["topic"] == topic]
    heads = [f"- {a['headline']}" for a in articles if a["topic"] != topic]
    return "ARTICLES YOU READ IN FULL\n\n" + "\n\n".join(full) + "\n\nOTHER HEADLINES\n" + "\n".join(heads)


def play(persona, words, check, edition, llm):
    """One sitting. Returns attempts (word, guess, pattern, correct), gave_up and words_solved."""
    system = SYSTEM.format(who=PERSONAS[persona]["who"], pack=reading_pack(persona, edition))
    limit = PERSONAS[persona]["miss_limit"]
    filled, solved, last_pattern, wrong = {}, {}, {}, {}
    attempts, streak = [], 0

    def pattern(w):
        return "".join(filled.get(c, "_") for c in w.cells())

    def record(word, guess, correct, **extra):
        attempts.append({"word": word.id, "guess": guess, "pattern": pattern(word),
                         "correct": correct, **extra})
        if correct:
            solved[word.id] = guess
            filled.update(zip(word.cells(), guess))

    while streak < limit:
        unsolved = [w for w in words if w.id not in solved]
        complete = next((w for w in unsolved if "_" not in pattern(w)), None)
        if complete:  # crossings already spelt it out
            guess = pattern(complete)
            record(complete, guess, check(complete.id, guess), from_crossings=True)
            streak = 0
            continue
        open_words = [w for w in unsolved if last_pattern.get(w.id) != pattern(w)]
        if not open_words:
            break
        word, guess = _turn(llm, system, open_words, pattern, solved, wrong)
        last_pattern[word.id] = pattern(word)
        correct = len(guess) == word.length and check(word.id, guess)
        record(word, guess, correct)
        streak = 0 if correct else streak + 1
        if not correct and guess:
            wrong.setdefault(word.id, []).append(guess)
    return {"persona": persona, "attempts": attempts, "gave_up": streak >= limit,
            "words_solved": len(solved)}


def _turn(llm, system, open_words, pattern, solved, wrong):
    lines = ["Open clues (pattern shows letters you already have):"]
    for w in open_words:
        tried = f"  (you already tried {', '.join(wrong[w.id])}: wrong)" if w.id in wrong else ""
        lines.append(f"{w.id} [{w.length} letters] {pattern(w)}  {w.clue}{tried}")
    if solved:
        lines.append("Already solved: " + ", ".join(f"{k} {v}" for k, v in solved.items()))
    by_id = {w.id: w for w in open_words}

    def problem_with(reply):
        if reply["word"] not in by_id or not isinstance(reply["guess"], str):
            return f'"word" must be one of {", ".join(by_id)} and "guess" a string (empty to pass)'
        return None

    reply = llm.call_json("player", system, "\n".join(lines), ("word", "guess"), problem_with)
    return by_id[reply["word"]], re.sub(r"[^A-Z]", "", reply["guess"].upper())


def play_all(puzzle, edition, llm):
    """All three personas, independently and in parallel."""
    words = public_view(puzzle)
    answers = {w["id"]: w["answer"] for w in puzzle["words"]}

    def check(word_id, guess):
        return answers[word_id] == guess

    with ThreadPoolExecutor(len(config.PERSONAS)) as pool:
        return list(pool.map(lambda p: play(p, words, check, edition, llm), config.PERSONAS))


def fingerprint():
    """Hash of this file plus the player's model settings; must not change within a run."""
    cfg = config.ROLES["player"]
    data = Path(__file__).read_bytes() + f"|{cfg['model']}|{cfg['effort']}".encode()
    return hashlib.sha256(data).hexdigest()[:16]
