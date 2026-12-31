"""Blind check of clue quality: python tools/judge_clues.py OUT.md NAME=PUZZLE_GLOB NAME=PUZZLE_GLOB ...

Shuffles the clues of several creator versions together and has one model score each without knowing
where it came from. Reporting only: nothing here feeds back into the creator."""
import glob
import json
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from crossword.llm import LLM  # noqa: E402

SYSTEM = """You are a crossword editor reviewing clues from small daily news crosswords. The solver may not have read the story. For each numbered answer and clue, score 1-5 how good the clue is to meet as a solver:
5 = vivid, precise, satisfying; 4 = good; 3 = plain but complete; 2 = thin, vague or clumsy; 1 = meaningless without the article.
Reply with JSON only: {"scores": [{"i": 0, "score": 3}]}"""


def main(out, *groups):
    items = []
    for group in groups:
        name, pattern = group.split("=", 1)
        for path in sorted(glob.glob(pattern)):
            levels = {w["id"]: w["level"] for w in
                      json.loads(Path(path).with_name("prediction.json").read_text())["words"]}
            for w in json.loads(Path(path).read_text())["words"]:
                items.append((name, levels[w["id"]], w["answer"], w["clue"]))
    random.Random(0).shuffle(items)
    user = "\n".join(f"{i}. {a}: {c}" for i, (_, _, a, c) in enumerate(items))
    scores = {s["i"]: s["score"] for s in LLM().call_json("rater", SYSTEM, user, "scores")["scores"]}
    names = [g.split("=", 1)[0] for g in groups]
    lines = ["# Blind clue scores", "", "One model scored all clues 1-5, shuffled, without knowing the version.", "",
             "| version | clues | mean, all | mean, level 1 | share scored 1-2, all | share scored 1-2, level 1 |",
             "|---|---|---|---|---|---|"]
    for name in names:
        rows = [(lv, scores[i]) for i, (n, lv, _, _) in enumerate(items) if n == name and i in scores]
        first = [s for lv, s in rows if lv == "1"]
        level1 = (f"{sum(first) / len(first):.2f}", f"{sum(s < 3 for s in first) / len(first):.0%}") if first else ("-", "-")
        every = [s for _, s in rows]
        lines.append(f"| {name} | {len(every)} | {sum(every) / len(every):.2f} | {level1[0]} "
                     f"| {sum(s < 3 for s in every) / len(every):.0%} | {level1[1]} |")
    Path(out).write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main(*sys.argv[1:])
