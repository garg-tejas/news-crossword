"""Shared test helpers: a stub LLM that follows the real prompt formats."""
import json
import re
from pathlib import Path

from crossword.llm import LLM

FIXTURE = Path(__file__).parent / "fixtures" / "synthetic_edition.json"

# (answer, article id); each answer really occurs in that fixture article
CANDIDATES = [
    ("MARWOOD", "a01"), ("WICKET", "a01"), ("OAKES", "a01"), ("REYES", "a02"), ("PENALTY", "a02"),
    ("SATO", "a03"), ("LISBON", "a03"), ("CLAY", "a03"), ("OKAFOR", "a04"), ("LYON", "a04"),
    ("FERRAN", "a05"), ("JERSEY", "a05"), ("KIPROP", "a07"), ("OSAKA", "a07"),
    ("LANTERN", "a08"), ("ISLAND", "a08"), ("ORCHARD", "a09"), ("MAGPIE", "a09"), ("VALE", "a09"),
    ("CHOUX", "a10"), ("CARAMEL", "a10"), ("TIGER", "a11"), ("UKULELE", "a12"), ("TUSCANY", "a12"),
    ("PARROT", "a13"), ("BISCUIT", "a14"), ("RENT", "a15"), ("VELTRIX", "a16"), ("CORK", "a16"),
    ("CHIRP", "a17"), ("GENEVA", "a18"), ("PORT", "a18"), ("LAVA", "a19"), ("ASH", "a19"),
    ("POUND", "a20"), ("TRAM", "a21"), ("LEVY", "a21"), ("ROBOT", "a22"), ("WATER", "a23"),
    ("BEAVERS", "a24"), ("OTTERS", "a24"),
]


class Canned(LLM):
    """The real LLM class with scripted replies in place of the model, one per call."""

    def __init__(self, *replies):
        super().__init__("cli")
        self.replies, self.prompts = list(replies), []

    def call(self, role, system, user):
        self.prompts.append(user)
        reply = self.replies.pop(0)
        return reply if isinstance(reply, str) else json.dumps(reply)


class StubLLM(LLM):
    """Writer/verifier/rater/reflector replies, and a player that knows nothing but `knows`."""

    def __init__(self, knows=None):
        super().__init__("cli")
        self.knows, self.calls = knows or {}, []

    def call(self, role, system, user):
        self.calls.append((role, system, user))
        return json.dumps(getattr(self, role)(user))

    def player(self, user):
        ids = re.findall(r"^(\d+[AD]) \[\d+ letters\] \S+  (.*?)(?:  \(you already.*)?$", user, re.M)
        known = next(((wid, self.knows[clue]) for wid, clue in ids if clue in self.knows), (ids[0][0], ""))
        return dict(zip(("word", "guess"), known))

    def writer(self, user):
        return {"candidates": [
            {"answer": a, "article": art, "clues": {
                "1": f"Oblique hint that has number {i}", "2": f"Medium hint that has number {i}",
                "3": f"Direct hint that has number {i}"}} for i, (a, art) in enumerate(CANDIDATES)]}

    def verifier(self, user):
        return {"results": [{"i": i, "bad_clues": [], "scores": {k: 3 + i % 3 for k in "123"}}
                            for i in range(self.items(user))]}

    def rater(self, user):
        return {"ratings": [{"i": i, "guessable": i % 101} for i in range(self.items(user))]}

    def reflector(self, user):
        return {"diagnosis": "stub diagnosis", "edits": [
            {"op": "add", "text": "Prefer names that appear in headlines.", "reason": "r",
             "evidence": "e", "expectation": "x"}]}

    @staticmethod
    def items(user):
        return len(re.findall(r"^\d+\. ", user, re.M))
