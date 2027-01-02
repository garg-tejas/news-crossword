"""Model choices and the settings that shape the experiment."""
from pathlib import Path

PROJECT = Path(__file__).resolve().parent.parent
CHECKER = PROJECT / "starter" / "check_puzzle.py"

# role -> model, thinking effort, max output tokens (API backend), timeout in seconds
ROLES = {
    "player":    {"model": "claude-haiku-5-5",  "effort": "low",    "max_tokens": 4000,  "timeout": 180},
    "writer":    {"model": "claude-sonnet-5-6", "effort": "medium", "max_tokens": 20000, "timeout": 900},
    "verifier":  {"model": "claude-sonnet-5-6", "effort": "low",    "max_tokens": 16000, "timeout": 600},
    "rater":     {"model": "claude-sonnet-5-6", "effort": "low",    "max_tokens": 16000, "timeout": 600},
    "reflector": {"model": "claude-opus-5-6",   "effort": "high",   "max_tokens": 16000, "timeout": 600},
}

PERSONAS = ("sports_fan", "entertainment_fan", "current_affairs_fan")
TARGET_BAND = (5, 6)

REPLY_TRIES = 3              # a model whose reply is unusable is told why and asked again this often

CANDIDATES_WANTED = {"open": 28, "readers": 48}  # two batches: open to all, and rewarding readers
ANSWER_LEN = (3, 9)          # the checker's minimum, and the width of the grid
CLUE_MAX_CHARS = 100         # the writer is told both clue limits; a clue outside them is dropped whole
CLUE_MIN_WORDS = 6           # shorter clues give a solver too little to work with
MIN_CLUE_SCORE = 3           # verifier's 1-5 score per clue; weaker ones are dropped
MAX_RULES = 8                # the reflector is told both playbook limits
RULE_MAX_CHARS = 250

LAYOUT_ATTEMPTS = 5000       # random grids tried per puzzle: a count, so a seed always gives one result
EVAL_WORKERS = 3             # puzzles evaluated at once
ROUND_DECAY = 0.8            # evidence weight per round of age: the playbook changes the clues
UNATTEMPTED_WEIGHT = 0.3     # evidence weight of a word the persona never tried
# selection bonuses, small next to the sum of three P(in band) terms (0..3)
W_QUALITY, W_CROSSINGS, W_SAME_ARTICLE = 0.40, 0.05, 0.10
W_DEAD, DEAD_BELOW = 0.25, 0.35   # penalty per word that even the best-placed persona will likely miss
MAX_SAME_LEVEL = 4                # at most this many of the 8 words at any one clue level

# articles per topic, always in full: about what a keen reader gets through in a morning
EDITION_CAPS = {"sports": 12, "entertainment": 12, "current_affairs": 14, "other": 4}
MIN_ARTICLES = 16            # below this a day cannot fill a balanced puzzle
