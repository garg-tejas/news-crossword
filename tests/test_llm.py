import unittest
from unittest import mock

from crossword import llm

from .stubs import Canned


class ReplyTests(unittest.TestCase):
    def test_json_is_found_inside_chatter(self):
        self.assertEqual({"a": {"b": 1}}, llm.extract_json('Sure {oops}\n```json\n{"a": {"b": 1}}\n```'))
        self.assertIsNone(llm.extract_json("no"))

    def test_damaged_json_is_sent_back_not_scraped(self):
        broken = '{"candidates": [{"answer": "ONE"}, {"answer": "a "bad" quote"}]}'
        client = Canned(broken, {"candidates": [1, 2]})
        self.assertEqual([1, 2], client.call_json("writer", "s", "u", ("candidates",), lambda r: None)["candidates"])
        self.assertEqual("u", client.prompts[0])
        self.assertIn("not one valid JSON object", client.prompts[1])
        with self.assertRaises(llm.LLMError):
            Canned(broken, broken, broken).call_json("writer", "s", "u", ("candidates",), lambda r: None)


class SendTests(unittest.TestCase):
    def attempts(self, error):
        client, tried = llm.LLM("cli"), []

        def send(*_):
            tried.append(1)
            raise error
        with mock.patch.object(client, "_cli", send), mock.patch("time.sleep"):
            with self.assertRaises(llm.LLMError) as caught:
                client.call("player", "s", "u")
        return len(tried), str(caught.exception)

    def test_only_passing_failures_are_retried_and_the_reason_is_kept_whole(self):
        reason = "usage limit reached " * 100
        self.assertEqual(llm.SEND_TRIES, self.attempts(llm.Retryable(reason))[0])
        count, message = self.attempts(llm.LLMError(reason))
        self.assertEqual(1, count)
        self.assertIn(reason, message)


if __name__ == "__main__":
    unittest.main()
