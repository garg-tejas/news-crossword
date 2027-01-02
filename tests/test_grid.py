import random
import unittest

from crossword import grid
from crossword.pipeline import checker

from .stubs import CANDIDATES

POOL = [a for a, _ in CANDIDATES]


def as_puzzle(layout):
    rows, entries = grid.number(layout)
    words = [{"id": i, "answer": a, "row": r, "col": c, "direction": d, "clue": "x", "topic": "other",
              "source": {"url": "http://example.com", "published_date": "2026-01-01"}}
             for i, a, r, c, d in entries]
    return {"puzzle_id": "t", "news_date": "2026-01-01", "grid": rows, "words": words,
            "plays": [{"persona": p, "attempts": [], "gave_up": False, "words_solved": 0}
                      for p in ("sports_fan", "entertainment_fan", "current_affairs_fan")]}


class GridTests(unittest.TestCase):
    def test_layouts_pass_official_checker_over_many_seeds(self):
        total = 0
        for seed in range(40):
            for layout in grid.generate(POOL, random.Random(seed), 20, [1.0] * len(POOL)):
                self.assertEqual([], checker.check(as_puzzle(layout)))
                total += 1
        self.assertGreater(total, 300)

    def test_the_same_seed_gives_the_same_layouts(self):
        first, second = (grid.generate(POOL, random.Random(7), 50, [1.0] * len(POOL)) for _ in range(2))
        self.assertEqual(first, second)

    def test_numbering_is_standard(self):
        layout = [("CAT", 0, 0, "across"), ("COW", 0, 0, "down"), ("TEN", 0, 2, "down")]
        rows, entries = grid.number(layout)
        self.assertEqual("CAT######", rows[0])
        self.assertEqual([("1A", "CAT", 1, 1, "across"), ("1D", "COW", 1, 1, "down"),
                          ("2D", "TEN", 1, 3, "down")], entries)

    def test_illegal_adjacency_is_refused(self):
        board, used = {}, {}
        grid.place(board, used, "CAT", 0, 0, "across")
        self.assertIsNone(grid.can_place(board, used, "DOG", 1, 0, "across"))  # touches sideways
        self.assertIsNone(grid.can_place(board, used, "TON", 0, 2, "across"))  # same direction
        self.assertEqual(1, grid.can_place(board, used, "COW", 0, 0, "down"))


if __name__ == "__main__":
    unittest.main()
