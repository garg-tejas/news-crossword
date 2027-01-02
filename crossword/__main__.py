"""python -m crossword {train,final,evaluate,ablate,render,check}"""
import argparse
import subprocess
import sys
from pathlib import Path

from . import config, pipeline, render


def comma_list(text):
    return [part.strip() for part in text.split(",")]


def main(argv=None):
    parser = argparse.ArgumentParser(prog="python -m crossword")
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--backend", choices=["auto", "cli", "api"], default="auto")
    common.add_argument("--root", default=config.PROJECT, help="where state/, runs/, logs/, final/ go")
    common.add_argument("--fixture", help="SYNTHETIC news file, for testing only; needs --root elsewhere")
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("train", parents=[common], help="run the self-improvement loop from v0")
    p.add_argument("--dates", type=comma_list, required=True, help="one news day per round, comma separated")
    p.add_argument("--run-name", default="train")
    p.add_argument("--resume", action="store_true")

    p = sub.add_parser("final", parents=[common], help="puzzles from the trained creator")
    p.add_argument("--dates", type=comma_list, help="three days, for final-1..3")
    p.add_argument("--only", type=int, choices=[1, 2, 3])
    p.add_argument("--date")
    p.add_argument("--state")
    p.add_argument("--force", action="store_true")

    p = sub.add_parser("evaluate", parents=[common], help="compare creator versions on the same days")
    p.add_argument("--dates", type=comma_list, required=True)
    p.add_argument("--states", type=comma_list, default=["v0", "v5"])
    p.add_argument("--replays", type=int, default=3)
    p.add_argument("--run-name", help="name it to be able to --resume")
    p.add_argument("--resume", action="store_true")

    p = sub.add_parser("ablate", parents=[common], help="copy a state with an empty playbook")
    p.add_argument("--state", required=True)
    p.add_argument("--out", required=True)

    p = sub.add_parser("render", help="puzzle JSON to playable HTML")
    p.add_argument("puzzle")
    p.add_argument("-o", "--out")

    p = sub.add_parser("check", help="run the official checker")
    p.add_argument("files", nargs="+")

    args = parser.parse_args(argv)
    if args.command == "check":
        return subprocess.run([sys.executable, str(config.CHECKER), *args.files]).returncode
    if args.command == "render":
        out = Path(args.out or Path(args.puzzle).with_suffix(".html"))
        out.write_text(render.render(pipeline.read(args.puzzle)), encoding="utf-8")
        print(out)
        return 0
    ctx = pipeline.Context(args.root, args.fixture, args.backend)
    if args.command == "ablate":
        print(pipeline.ablate(ctx, args.state, args.out))
    elif args.command == "train":
        pipeline.train(ctx, args.dates, args.run_name, args.resume)
    elif args.command == "final":
        if args.only and args.date and not args.dates:
            slots = {args.only: args.date}
        elif args.dates and len(args.dates) == 3 and not (args.only or args.date):
            slots = dict(enumerate(args.dates, 1))
        else:
            parser.error("give either --dates a,b,c or --only N --date D")
        pipeline.final(ctx, slots, args.state, args.force)
    else:
        if args.resume and not args.run_name:
            parser.error("--resume needs --run-name")
        print(pipeline.evaluate(ctx, args.dates, args.states, args.replays, args.run_name, args.resume))
    return 0


if __name__ == "__main__":
    sys.exit(main())
