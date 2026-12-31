import json
import unittest

from crossword import news, player

from .stubs import FIXTURE, StubLLM

PUZZLE = {"words": [
    {"id": "1A", "answer": "CAT", "direction": "across", "row": 1, "col": 1, "clue": "pet",
     "topic": "other", "source": {"url": "http://secret-url.example", "title": "SECRET TITLE"}},
    {"id": "1D", "answer": "COW", "direction": "down", "row": 1, "col": 1, "clue": "moo",
     "topic": "other", "source": {"url": "http://secret-url.example", "title": "SECRET TITLE"}},
    {"id": "2D", "answer": "TEN", "direction": "down", "row": 1, "col": 3, "clue": "number",
     "topic": "other", "source": {"url": "http://secret-url.example", "title": "SECRET TITLE"}},
]}
ANSWERS = {w["id"]: w["answer"] for w in PUZZLE["words"]}


def check(word, guess):
    return ANSWERS[word] == guess


class Scripted:
    def __init__(self, *replies):
        self.replies, self.prompts = list(replies), []

    def call(self, role, system, user):
        self.prompts.append(user)
        return self.replies.pop(0)


def reply(word, guess):
    return json.dumps({"word": word, "guess": guess})


class PlayerTests(unittest.TestCase):
    def setUp(self):
        self.edition = news.load_edition("2026-01-01", None, FIXTURE)
        self.words = player.public_view(PUZZLE)

    def run_persona(self, llm, persona="sports_fan"):
        return player.play(persona, self.words, check, self.edition, llm)

    def test_gives_up_at_the_miss_limit(self):
        for persona, limit in (("sports_fan", 3), ("entertainment_fan", 4)):
            words = player.public_view({"words": [dict(PUZZLE["words"][0], id=f"{i}A", row=i)
                                                  for i in range(1, 7)]})
            llm = Scripted(*[reply(f"{i}A", "") for i in range(1, 7)])
            result = player.play(persona, words, lambda w, g: False, self.edition, llm)
            self.assertTrue(result["gave_up"])
            self.assertEqual(limit, len(result["attempts"]))

    def test_retry_only_after_pattern_changes(self):
        llm = Scripted(reply("1D", "CUB"), reply("1A", "CAT"), reply("1D", "COW"), reply("2D", "TEN"))
        result = self.run_persona(llm)
        self.assertNotIn("1D [", llm.prompts[1])          # same pattern: not offered again
        self.assertIn("1D [3 letters] C__", llm.prompts[2])
        self.assertIn("already tried CUB", llm.prompts[2])
        self.assertEqual((3, False), (result["words_solved"], result["gave_up"]))

    def test_stops_when_nothing_is_eligible(self):
        result = self.run_persona(Scripted(reply("1A", ""), reply("1D", ""), reply("2D", "")),
                                  "current_affairs_fan")
        self.assertEqual((3, False), (len(result["attempts"]), result["gave_up"]))

    def test_wrong_length_is_a_miss_and_garbage_becomes_blank(self):
        llm = Scripted(reply("1A", "CATS"), "nonsense", reply("9Z", "X"), reply("2D", "t-e n!"),
                       reply("1A", "cat"), reply("1D", "cow"))
        result = self.run_persona(llm)
        self.assertEqual(["CATS", "", "TEN"], [a["guess"] for a in result["attempts"][:3]])
        self.assertEqual("1D", result["attempts"][1]["word"])
        self.assertFalse(result["attempts"][0]["correct"])

    def test_word_spelt_by_crossings_counts(self):
        words = player.public_view({"words": [
            dict(PUZZLE["words"][0], id="1A"),
            {"id": "X", "answer": "C", "direction": "down", "row": 1, "col": 1, "clue": "letter"}]})
        result = player.play("sports_fan", words, lambda w, g: g in ("CAT", "C"), self.edition,
                             Scripted(reply("1A", "CAT")))
        self.assertEqual(2, result["words_solved"])

    def test_nothing_secret_reaches_the_player(self):
        llm = StubLLM()
        for word in self.words:
            self.assertEqual({"id", "direction", "row", "col", "length", "clue"}, set(vars(word)))
        answers = {"ZEBRAQ": "1A"}
        puzzle = {"words": [dict(PUZZLE["words"][0], answer="ZEBRAQ", clue="striped")]}
        player.play_all(puzzle, self.edition, llm)
        sent = " ".join(system + user for _, system, user in llm.calls)
        for secret in [*answers, "SECRET TITLE", "secret-url", "example.com", '"topic"']:
            self.assertNotIn(secret, sent)

    def test_reading_pack_follows_persona(self):
        pack = player.reading_pack("sports_fan", self.edition)
        self.assertIn("four for thirty", pack)        # sport body
        self.assertNotIn("lighthouse keeper, and", pack)
        self.assertNotIn("widowed", pack)             # film body not read
        self.assertIn("'Lantern' wins top prize", pack)


if __name__ == "__main__":
    unittest.main()
