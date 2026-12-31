import unittest

from crossword import llm


class SalvageTests(unittest.TestCase):
    BROKEN = """{"candidates": [{"answer": "ONE", "clues": {"1": "fine"}},
      {"answer": "TWO", "clues": {"1": "a "bad" quote"}},
      {"answer": "THREE", "clues": {"1": "fine"}}]}"""

    def test_one_bad_item_does_not_lose_the_list(self):
        found = llm.salvage(self.BROKEN, "candidates")["candidates"]
        self.assertEqual(["ONE", "THREE"], [c["answer"] for c in found if "answer" in c])
        self.assertIsNone(llm.salvage("no json here", "candidates"))

    def test_call_json_salvages_only_after_retries(self):
        client = llm.LLM("cli")
        calls = []
        client.call = lambda *a: calls.append(a) or self.BROKEN
        self.assertIn("candidates", client.call_json("writer", "s", "u", "candidates"))
        self.assertEqual(3, len(calls))


if __name__ == "__main__":
    unittest.main()
