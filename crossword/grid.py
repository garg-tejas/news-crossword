"""Pure-algorithm layout: 8 connected words on 9x9 with no unintended runs."""
import time

SIZE, WORDS = 9, 8


def cells(row, col, direction, length):
    dr, dc = (0, 1) if direction == "across" else (1, 0)
    return [(row + dr * i, col + dc * i) for i in range(length)]


def can_place(board, used, word, row, col, direction):
    """board: cell->letter, used: cell->set of directions. Returns crossings, or None if illegal.
    Coordinates are 0-based."""
    dr, dc = (0, 1) if direction == "across" else (1, 0)
    end_r, end_c = row + dr * (len(word) - 1), col + dc * (len(word) - 1)
    if row < 0 or col < 0 or end_r >= SIZE or end_c >= SIZE:
        return None
    if (row - dr, col - dc) in board or (end_r + dr, end_c + dc) in board:
        return None
    crossings = 0
    for i, ch in enumerate(word):
        r, c = row + dr * i, col + dc * i
        if (r, c) in board:
            if board[r, c] != ch or direction in used[r, c]:
                return None
            crossings += 1
        elif (r - dc, c - dr) in board or (r + dc, c + dr) in board:
            return None  # a new letter may not touch a sideways neighbour
    return crossings


def place(board, used, word, row, col, direction):
    for cell, ch in zip(cells(row, col, direction, len(word)), word):
        board[cell] = ch
        used.setdefault(cell, set()).add(direction)


def _build(pool, weights, rng):
    """One randomised greedy attempt. Returns [(word, row, col, direction)] or None."""
    board, used, placed = {}, {}, []
    first = rng.choices(pool, weights=[w * len(a) for a, w in zip(pool, weights)])[0]
    direction = rng.choice(("across", "down"))
    across = rng.randrange(SIZE - len(first) + 1)
    other = rng.randrange(SIZE)
    row, col = (other, across) if direction == "across" else (across, other)
    place(board, used, first, row, col, direction)
    placed.append((first, row, col, direction))
    chosen = {first}
    while len(placed) < WORDS:
        order = sorted(zip(pool, weights), key=lambda p: -rng.random() ** (1 / p[1]))
        for word, _ in order:
            if word in chosen or any(word in w or w in word for w in chosen):
                continue
            options = []
            for (r, c), letter in board.items():
                if len(used[r, c]) == 2:
                    continue
                d = "down" if "across" in used[r, c] else "across"
                for i, ch in enumerate(word):
                    if ch == letter:
                        start = (r - i, c) if d == "down" else (r, c - i)
                        crossings = can_place(board, used, word, *start, d)
                        if crossings:
                            options.append((crossings, start, d))
            if options:
                _, (r, c), d = rng.choices(options, weights=[o[0] ** 3 for o in options])[0]
                place(board, used, word, r, c, d)
                placed.append((word, r, c, d))
                chosen.add(word)
                break
        else:
            return None
    return placed


def generate(pool, rng, seconds=5.0, limit=2000, weights=None):
    """Many distinct valid layouts with varied word subsets."""
    weights = weights or [1.0] * len(pool)
    seen, layouts = set(), []
    deadline = time.monotonic() + seconds
    while len(layouts) < limit and time.monotonic() < deadline and len(pool) >= WORDS:
        layout = _build(pool, weights, rng)
        if layout and frozenset(layout) not in seen:
            seen.add(frozenset(layout))
            layouts.append(layout)
    return layouts


def crossing_counts(layout):
    count = {}
    for word, r, c, d in layout:
        for cell in cells(r, c, d, len(word)):
            count[cell] = count.get(cell, 0) + 1
    return {word: sum(count[x] > 1 for x in cells(r, c, d, len(word))) for word, r, c, d in layout}


def number(layout):
    """Standard numbering. Returns (grid rows, [(id, word, row1, col1, direction)])."""
    board = {}
    for word, r, c, d in layout:
        board.update(zip(cells(r, c, d, len(word)), word))
    grid = ["".join(board.get((r, c), "#") for c in range(SIZE)) for r in range(SIZE)]
    starts = sorted({(r, c) for _, r, c, _ in layout})
    numbers = {cell: i for i, cell in enumerate(starts, 1)}
    entries = [(f"{numbers[r, c]}{d[0].upper()}", word, r + 1, c + 1, d) for word, r, c, d in layout]
    entries.sort(key=lambda e: (numbers[e[2] - 1, e[3] - 1], e[4]))
    return grid, entries
