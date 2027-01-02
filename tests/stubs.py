"""Shared test helpers: a stub LLM that follows the real prompt formats."""
import json
import re
from pathlib import Path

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


class StubLLM:
    """Writer/verifier/reflector replies, and a player that knows nothing but `knows`."""

    def __init__(self, knows=None, edits=None):
        self.knows, self.edits, self.calls = knows or {}, edits, []

    def call(self, role, system, user):
        self.calls.append((role, system, user))
        if role == "player":
            ids = re.findall(r"^(\d+[AD]) \[\d+ letters\] \S+  (.*?)(?:  \(you already.*)?$", user, re.M)
            for wid, clue in ids:
                if clue in self.knows:
                    return json.dumps({"word": wid, "guess": self.knows[clue]})
            return json.dumps({"word": ids[0][0], "guess": ""})
        return json.dumps(self.call_json(role, system, user, None))

    def call_json(self, role, system, user, key):
        if role != "player":
            self.calls.append((role, system, user))
        if role == "writer":
            return {"candidates": [
                {"answer": a, "article": art, "clues": {
                    "1": f"Oblique hint that has number {i}", "2": f"Medium hint that has number {i}",
                    "3": f"Direct hint that has number {i}"}} for i, (a, art) in enumerate(CANDIDATES)]}
        if role == "verifier":
            n = len(re.findall(r"^\d+\. ", user, re.M))
            return {"results": [{"i": i, "bad_clues": [], "scores": {k: 3 + i % 3 for k in "123"}} for i in range(n)]}
        if role == "rater":
            n = len(re.findall(r"^\d+\. ", user, re.M))
            return {"ratings": [{"i": i, "guessable": i % 101} for i in range(n)],
                    "marks": [{"i": i, "mark": 1 + i % 10} for i in range(n)]}
        edits = self.edits if self.edits is not None else [
            {"op": "add", "text": "Prefer names that appear in headlines.", "reason": "r",
             "evidence": "e", "expectation": "x"}]
        return {"diagnosis": "stub diagnosis", "edits": edits}
