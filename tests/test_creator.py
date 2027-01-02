import random
import unittest

from crossword import config, creator, learner, model, news
from crossword.llm import LLMError

from .stubs import CANDIDATES, FIXTURE, Canned


def cand(answer, article="a01", clues=None):
    return {"answer": answer, "article": article, "clues": clues or {"2": "A fine clue with plenty of words"}}


class RaterTests(unittest.TestCase):
    def test_a_partial_or_absurd_rating_is_asked_for_again(self):
        llm = Canned({"ratings": [{"i": 0, "guessable": 140}, {"i": 1, "guessable": 30}]},
                     {"ratings": [{"i": 0, "guessable": 90}, {"i": 1, "guessable": 30}, {"i": 2, "guessable": 5}]})
        c = [cand("WICKET", clues={"1": "a", "2": "b", "3": "c"})]
        creator.rate(llm, c)
        self.assertEqual({"1": 90, "2": 30, "3": 5}, c[0]["guessable"])
        self.assertIn("missing or malformed: [0, 2]", llm.prompts[1])


class VerifierTests(unittest.TestCase):
    def setUp(self):
        self.edition = news.load_edition("2026-01-01", None, FIXTURE)
        self.cands = [cand("WICKET", clues={"1": "thin", "2": "fine"})]

    def test_low_scored_clues_are_dropped_and_recorded(self):
        llm = Canned({"results": [{"i": 0, "bad_clues": [], "scores": {"1": 2, "2": 4}}]})
        kept, dropped = creator.verify(llm, self.edition, self.cands)
        self.assertEqual(({"2": "fine"}, {"2": 4}), (kept[0]["clues"], kept[0]["quality"]))
        self.assertEqual(["1"], dropped[0]["levels"])

    def test_an_unscored_clue_never_passes(self):
        partial = {"results": [{"i": 0, "bad_clues": [], "scores": {"2": 4}}]}
        with self.assertRaises(LLMError):
            creator.verify(Canned(partial, partial, partial), self.edition, self.cands)


class NobodyReadsOtherTests(unittest.TestCase):
    def test_readers_only_clue_is_dropped_for_other_topics(self):
        edition = news.load_edition("2026-01-01", None, FIXTURE)
        topics = {a["id"]: a["topic"] for a in edition["articles"]}
        answer, article = next((a, art) for a, art in CANDIDATES if topics[art] == "other")
        clue = "Something seen by a very patient crowd"
        kept, _ = creator.validate([cand(answer, article, {k: clue for k in "123"})], edition)
        self.assertEqual({"2", "3"}, set(kept[0]["clues"]))


class ValidatorTests(unittest.TestCase):
    def setUp(self):
        self.edition = news.load_edition("2026-01-01", None, FIXTURE)

    def why(self, item):
        kept, rejected = creator.validate([item], self.edition)
        return rejected[0]["why"] if rejected else None

    def test_accepts_literal_and_closed_up_answers(self):
        self.assertIsNone(self.why(cand("WICKET")))
        self.assertTrue(creator.appears("NIGHTGARDEN", "musical The Night Garden."))
        self.assertTrue(creator.appears("LIONS", "the Lions' win and Lions's"))

    def test_rejections(self):
        self.assertEqual("length", self.why(cand("AB")))
        self.assertEqual("not in article text", self.why(cand("ZEBRA")))
        self.assertEqual("not in article text", self.why(cand("WICK")))  # word boundary
        self.assertEqual("unknown article", self.why(cand("WICKET", "a99")))
        _, rejected = creator.validate([cand("WICKET"), cand("WICKET")], self.edition)
        self.assertEqual("duplicate", rejected[0]["why"])

    def test_clue_leaks(self):
        self.assertTrue(creator.clue_leaks("The last wicket fell", "WICKET"))
        self.assertTrue(creator.clue_leaks("Thick etiquette", "KETI"))     # across words
        self.assertTrue(creator.clue_leaks("Bowling side", "BOWLER"))      # stem
        self.assertFalse(creator.clue_leaks("Stumps and bails", "WICKET"))

    def test_rule_breaking_clues_are_recorded_and_never_trimmed(self):
        fine = "It fell to a very late appeal"
        long = "A clue that runs on and on " * 10
        kept, rejected = creator.validate([cand("WICKET", clues={"1": long, "2": "Marwood took one", "3": fine})],
                                          self.edition)
        self.assertEqual({"3": fine}, kept[0]["clues"])
        self.assertEqual([("1", long, "too long"), ("2", "Marwood took one", "too short")],
                         [(r["level"], r["clue"], r["why"]) for r in rejected])

    def test_letters_outside_ascii_are_spelt_out(self):
        self.assertTrue(creator.appears("ODEGAARD", "Martin Ødegaard’s pass"))
        self.assertTrue(creator.clue_leaks("Arsenal's Ødegaard", "ODEGAARD"))


class SelectionTests(unittest.TestCase):
    def test_no_level_is_used_more_than_the_cap(self):
        edition = news.load_edition("2026-01-01", None, FIXTURE)
        topics = {a["id"]: a["topic"] for a in edition["articles"]}
        pool = [{"answer": a, "article": art, "topic": topics[art], "quality": {"1": 3, "2": 3, "3": 3},
                 "guessable": {"1": 50, "2": 50, "3": 50},
                 "clues": {"1": "one", "2": "two", "3": "three"}} for a, art in CANDIDATES]
        state = learner.initial_state()
        weights = [state["model"]["mean"][n] for n in model.NAMES]
        weights[model.NAMES.index("intercept")] = -4.0  # everything looks hard: pull to level 3
        chosen = creator.select(edition, pool, weights, None, random.Random(1), attempts=300)
        used = list(chosen["levels"].values())
        self.assertEqual(config.MAX_SAME_LEVEL, used.count("3"))
        self.assertTrue(all(used.count(lv) <= config.MAX_SAME_LEVEL for lv in "123"))

    def test_swaps_and_infeasible_layouts(self):
        words = list("abcdefgh")
        options = {w: ["1", "3"] for w in words}
        start = creator.start_levels(words, options)
        moves = list(creator.neighbours(words, start, options))
        self.assertEqual(16, len(moves))  # 4 x 4 swaps; no single change keeps the cap
        self.assertIsNone(creator.start_levels(words, {w: ["3"] for w in words}))


def edit(op="add", text="Use vivid nouns.", **extra):
    return {"op": op, "text": text, "reason": "r", "evidence": "e", "expectation": "x", **extra}


class PlaybookGuardTests(unittest.TestCase):
    def test_cap_answer_names_and_unknown_ids(self):
        state = learner.initial_state()
        edits = [edit(text=f"Rule {i}") for i in range(10)]
        applied, rejected = learner.apply_edits(state, edits, ["WICKET"], 1)
        self.assertEqual((8, 2), (len(applied), len(rejected)))
        _, rejected = learner.apply_edits(state, [edit("revise", "Clue wickets obliquely", id="R1")],
                                          ["WICKET"], 2)
        self.assertIn("WICKET", rejected[0]["rejected"])
        self.assertEqual("Rule 0", state["playbook"][0]["text"])
        _, rejected = learner.apply_edits(state, [edit("remove", id="R77")], [], 2)
        self.assertEqual("no such rule", rejected[0]["rejected"])

    def test_a_long_rule_goes_back_for_rewording(self):
        problem = learner.malformed_edits({"edits": [edit(), edit(text="x" * 251), edit("hack")]})
        self.assertIn("edit 2 has 251 characters; reword it", problem)
        self.assertIn("edit 3 needs an op", problem)
        self.assertIsNone(learner.malformed_edits({"edits": [edit(), {"op": "remove", "id": "R1", "reason": "r"}]}))

    def test_remove_frees_a_slot_before_add(self):
        state = learner.initial_state()
        learner.apply_edits(state, [edit(text=f"Rule {i}") for i in range(8)], [], 1)
        applied, rejected = learner.apply_edits(state, [edit(), edit("remove", id="R2")], [], 2)
        self.assertEqual(([], 8), (rejected, len(state["playbook"])))
        self.assertEqual("R9", state["playbook"][-1]["id"])


if __name__ == "__main__":
    unittest.main()
