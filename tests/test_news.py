import unittest

from crossword import news


def item(i, section="sport", words=300, tags=(), headline="A headline", day="2026-01-01", kind="article"):
    return {"type": kind, "sectionId": section, "webPublicationDate": f"{day}T10:00:00Z",
            "webUrl": f"https://example.com/{section}/{i}", "tags": [{"id": t} for t in tags],
            "fields": {"headline": headline, "trailText": "<p>Tom &amp; Jerry</p>",
                       "bodyText": "word " * words}}


class NewsTests(unittest.TestCase):
    def test_filtering_and_mapping(self):
        a = news.to_article(item(1, "film", 5000), "2026-01-01")
        self.assertEqual(("entertainment", 5000, "Tom & Jerry"),
                         (a["topic"], len(a["body"].split()), a["trail"]))
        for bad in (item(2, kind="liveblog"), item(3, words=50), item(4, day="2026-01-02"),
                    item(5, section="crosswords"), item(6, headline="Sport quiz of the week")):
            self.assertIsNone(news.to_article(bad, "2026-01-01"))

    def test_headline_filter_matches_whole_words(self):
        for headline, kept in (("The Saturday quiz", False), ("Minister quizzed by MPs", True),
                               ("UK politics – live", False), ("TV's Liveliest host", True)):
            self.assertEqual(kept, bool(news.to_article(item(1, headline=headline), "2026-01-01")), headline)

    def test_balanced_deterministic_edition_favours_cricket(self):
        raw = [item(i, words=900) for i in range(20)] + [item(99, words=200, tags=["sport/cricket"])]
        raw += [item(i, "politics") for i in range(30)]
        arts = [news.to_article(r, "2026-01-01") for r in raw]
        first = news.balance([dict(a) for a in arts])
        self.assertEqual(first, news.balance([dict(a) for a in reversed(arts)]))
        self.assertEqual(12, sum(a["topic"] == "sports" for a in first))
        self.assertEqual(14, sum(a["topic"] == "current_affairs" for a in first))
        self.assertIn("https://example.com/sport/99", [a["url"] for a in first])


if __name__ == "__main__":
    unittest.main()
