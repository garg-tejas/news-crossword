import random
import unittest

from crossword import config, creator, learner, model, news

from .stubs import CANDIDATES, FIXTURE


def cand(answer, article="a01", clues=None):
    return {"answer": answer, "article": article, "clues": clues or {"2": "A fine clue with plenty of words"}}


class RaterTests(unittest.TestCase):
    def test_editor_marks_set_quality_and_missing_ones_keep_the_checker_score(self):
        class Editor:
            def call_json(self, *_):
                return {"marks": [{"i": 0, "mark": 14}, {"i": 1, "mark": "fine"}]}
        c = [{"answer": "ABC", "clues": {"1": "x", "2": "y"}, "quality": {"1": 3, "2": 4}}]
        creator.edit(Editor(), c)
        self.assertEqual({"1": 5.0, "2": 4}, c[0]["quality"])

    def test_ratings_are_clamped_and_missing_ones_are_neutral(self):
        class Rater:
            def call_json(self, *args):
                return {"ratings": [{"i": 0, "guessable": 140}, {"i": 1, "guessable": "high"}]}
        c = [cand("WICKET", clues={"1": "a", "2": "b", "3": "c"})]
        creator.rate(Rater(), c)
        self.assertEqual({"1": 100, "2": 50, "3": 50}, c[0]["guessable"])


class ThinClueTests(unittest.TestCase):
    def test_short_and_low_scored_clues_are_dropped(self):
        edition = news.load_edition("2026-01-01", None, FIXTURE)
        fine = "Fielder's prize after a very long wait"
        kept, _ = creator.validate([cand("WICKET", clues={"1": "Marwood took one", "2": fine})], edition)
        self.assertEqual({"2": fine}, kept[0]["clues"])

        class Verifier:
            def call_json(self, *args):
                return {"results": [{"i": 0, "bad_clues": [], "scores": {"1": 2, "2": 4}}]}
        kept, dropped = creator.verify(Verifier(), edition, [cand("WICKET", clues={"1": "thin", "2": fine})])
        self.assertEqual(({"2": fine}, {"2": 4}), (kept[0]["clues"], kept[0]["quality"]))
        self.assertEqual(["1"], dropped[0]["levels"])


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

    def test_clue_leaks_and_cap(self):
        self.assertTrue(creator.clue_leaks("The last wicket fell", "WICKET"))
        self.assertTrue(creator.clue_leaks("Thick etiquette", "KETI"))     # across words
        self.assertTrue(creator.clue_leaks("Bowling side", "BOWLER"))      # stem
        self.assertFalse(creator.clue_leaks("Stumps and bails", "WICKET"))
        kept, _ = creator.validate([cand("WICKET", clues={"1": "x" * 200, "2": "Wickets", "3": "It fell to a very late appeal"})],
                                   self.edition)
        self.assertEqual({"3": "It fell to a very late appeal"}, kept[0]["clues"])


class SelectionTests(unittest.TestCase):
    def test_no_level_is_used_more_than_the_cap(self):
        edition = news.load_edition("2026-01-01", None, FIXTURE)
        topics = {a["id"]: a["topic"] for a in edition["articles"]}
        pool = [{"answer": a, "article": art, "topic": topics[art], "quality": {"1": 3, "2": 3, "3": 3},
                 "clues": {"1": "one", "2": "two", "3": "three"}} for a, art in CANDIDATES]
        state = learner.initial_state()
        weights = [state["model"]["mean"][n] for n in model.NAMES]
        weights[model.NAMES.index("intercept")] = -4.0  # everything looks hard: pull to level 3
        chosen = creator.select(edition, pool, weights, None, random.Random(1), seconds=2, limit=50)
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
        _, rejected = learner.apply_edits(state, [edit("remove", id="R77"), {"op": "hack"}], [], 2)
        self.assertEqual(2, len(rejected))

    def test_remove_frees_a_slot_before_add(self):
        state = learner.initial_state()
        learner.apply_edits(state, [edit(text=f"Rule {i}") for i in range(8)], [], 1)
        applied, rejected = learner.apply_edits(state, [edit(), edit("remove", id="R2")], [], 2)
        self.assertEqual(([], 8), (rejected, len(state["playbook"])))
        self.assertEqual("R9", state["playbook"][-1]["id"])


if __name__ == "__main__":
    unittest.main()
