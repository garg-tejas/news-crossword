"""train / final / evaluate / ablate: the orchestration around creator, player and learner."""
import hashlib
import importlib.util
import json
import random
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path

from . import config, creator, learner, news, player
from .llm import LLM

_spec = importlib.util.spec_from_file_location("check_puzzle", config.CHECKER)
checker = importlib.util.module_from_spec(_spec)
_write_bytecode, sys.dont_write_bytecode = sys.dont_write_bytecode, True  # leave starter/ untouched
_spec.loader.exec_module(checker)
sys.dont_write_bytecode = _write_bytecode


def read(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def write(path, data):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    tmp.replace(path)


class Context:
    """Where things live, and which news and LLM to use."""

    def __init__(self, root=config.PROJECT, fixture=None, backend="auto", llm=None,
                 layout_attempts=config.LAYOUT_ATTEMPTS):
        self.root = Path(root).resolve()
        if fixture and (self.root == config.PROJECT or config.PROJECT in self.root.parents):
            raise SystemExit("synthetic fixture runs need --root pointing outside the project")
        self.fixture, self.backend, self._llm = fixture, backend, llm
        self.layout_attempts = layout_attempts

    def llm(self, run_dir):
        return self._llm or LLM(self.backend, log_path=Path(run_dir) / "calls.jsonl")

    def edition(self, day):
        return news.load_edition(day, self.root / "data", self.fixture)

    def state_path(self, version):
        return self.root / "state" / f"creator_v{version}.json"

    def state(self, name):
        """'v3', a version number or a file path."""
        text = str(name)
        if re.fullmatch(r"v?\d+", text):
            version = int(text.lstrip("v"))
            path = self.state_path(version)
            if version == 0 and not path.exists():
                path = config.PROJECT / "state" / "creator_v0.json"
        else:
            path = Path(text)
        return read(path)

    def latest_version(self):
        found = (re.fullmatch(r"creator_v(\d+)", p.stem)
                 for p in (self.root / "state").glob("*.json"))
        versions = [int(m[1]) for m in found if m]
        return max(versions, default=0)


def one_puzzle(ctx, llm, state, edition, puzzle_id, out):
    """Create, play once, verify with the official checker, save."""
    puzzle, artefacts = creator.make_puzzle(llm, state, edition, puzzle_id, ctx.layout_attempts)
    plays = player.play_all(puzzle, edition, llm)
    puzzle["plays"] = [{"persona": p["persona"],
                        "attempts": [{"word": a["word"], "guess": a["guess"]} for a in p["attempts"]],
                        "gave_up": p["gave_up"], "words_solved": p["words_solved"]} for p in plays]
    write(out / "candidates.json", artefacts["candidates"])
    write(out / "prediction.json", artefacts["prediction"])
    write(out / "plays.json", plays)
    errors = checker.check(puzzle)
    if errors:
        write(out / "puzzle_invalid.json", puzzle)
        raise RuntimeError(f"official checker failed for {puzzle_id}: {errors}")
    write(out / "puzzle.json", puzzle)
    return puzzle, artefacts["prediction"], plays


def train(ctx, dates, run_name="train", resume=False):
    if len(set(dates)) != len(dates):
        raise SystemExit("training dates must all differ")
    run = ctx.root / "runs" / run_name
    log_md, log_jsonl = ctx.root / "logs" / "improvement_log.md", ctx.root / "logs" / "improvement_log.jsonl"
    manifest = {"dates": dates, "player_hash": player.fingerprint(), "roles": config.ROLES,
                "synthetic": bool(ctx.fixture)}
    if run.exists():
        if not resume:
            raise SystemExit(f"{run} exists; pass --resume to continue it, or use another --run-name")
        old = read(run / "manifest.json")
        if any(old[k] != manifest[k] for k in manifest):
            raise SystemExit("dates, player, models or news source differ from that run; refusing to mix")
    else:
        leftovers = [p for p in (ctx.state_path(v) for v in range(1, len(dates) + 1)) if p.exists()]
        leftovers += [p for p in (log_md, log_jsonl) if p.exists()]
        if leftovers:
            raise SystemExit("results of an earlier run exist, move them away first: "
                             + ", ".join(str(p) for p in leftovers))
        write(run / "manifest.json", manifest)
    editions = [ctx.edition(d) for d in dates]  # fail on news problems before spending on models
    llm = ctx.llm(run)
    state = ctx.state("v0")
    if not ctx.state_path(0).exists():
        write(ctx.state_path(0), state)
    entries = []
    for number, edition in enumerate(editions, 1):
        out = run / f"round-{number}"
        if (out / "state_after.json").exists():
            state = read(out / "state_after.json")
            entries.append(read(out / "log_entry.json"))
            write(ctx.state_path(number), state)
            continue
        if (out / "puzzle.json").exists():  # already played once: learn from that play, do not replay
            puzzle, prediction, plays = (read(out / f) for f in
                                         ("puzzle.json", "prediction.json", "plays.json"))
        else:
            print(f"round {number}: creating and playing {edition['date']}", flush=True)
            puzzle, prediction, plays = one_puzzle(ctx, llm, state, edition, f"train-{number}", out)
        if player.fingerprint() != manifest["player_hash"]:
            raise RuntimeError("the player changed during the run")
        state, entry = learner.learn(llm, state, edition, puzzle, prediction, plays, number)
        state["player_hash"] = manifest["player_hash"]
        entries.append(entry)
        write(out / "log_entry.json", entry)
        write(ctx.state_path(number), state)
        write(out / "state_after.json", state)
        log_md.parent.mkdir(parents=True, exist_ok=True)
        log_md.write_text(learner.render_log(entries, bool(ctx.fixture)), encoding="utf-8")
        log_jsonl.write_text("".join(json.dumps(e) + "\n" for e in entries), encoding="utf-8")
        print(f"round {number}: solved {entry['solved']}", flush=True)
    return entries


def final(ctx, slots, state_name=None, force=False):
    """slots: {1: date, ...}. No learning happens here."""
    state = ctx.state(state_name or f"v{ctx.latest_version()}")
    if not state["version"]:
        raise SystemExit("no trained creator found; run train first (or pass --state)")
    if state.get("ablation"):
        raise SystemExit("an ablated state is for evaluate only")
    if state["player_hash"] != player.fingerprint():
        raise SystemExit("the player differs from the one this creator learned against")
    print(f"using creator v{state['version']} ({len(state['history'])} rounds of training)")
    seen = {h["date"] for h in state["history"]}
    others = {}
    for k in (1, 2, 3):
        path = ctx.root / "final" / f"final-{k}.json"
        if path.exists() and k not in slots:
            others[k] = read(path)["news_date"]
    if seen & set(slots.values()):
        raise SystemExit(f"dates used in training cannot be final dates: {sorted(seen & set(slots.values()))}")
    if len(set(slots.values()) | set(others.values())) != len(slots) + len(others):
        raise SystemExit("the three final puzzles need three different days")
    llm = ctx.llm(ctx.root / "runs" / "final")
    paths = []
    for k, day in sorted(slots.items()):
        path = ctx.root / "final" / f"final-{k}.json"
        if path.exists() and not force:
            raise SystemExit(f"{path} exists; --force would re-roll an already played puzzle")
        out = ctx.root / "runs" / "final" / f"final-{k}"
        puzzle, _, plays = one_puzzle(ctx, llm, state, ctx.edition(day), f"final-{k}", out)
        write(out / "meta.json", {"creator_version": state["version"], "date": day,
                                  "player_hash": player.fingerprint(), "synthetic": bool(ctx.fixture)})
        write(path, puzzle)
        paths.append(path)
        print(f"{path}: solved " + ", ".join(f"{p['persona']}={p['words_solved']}" for p in plays))
    return paths


METRICS = {
    "mean solved": lambda s: s,
    "share in band": lambda s: float(learner.distance_to_band(s) == 0),
    "mean distance to band": learner.distance_to_band,
}


def bootstrap(differences, draws=4000, seed=0):
    """95% interval for the mean of per-day paired differences."""
    rng = random.Random(seed)
    means = sorted(sum(rng.choices(differences, k=len(differences))) / len(differences)
                   for _ in range(draws))
    return means[int(0.025 * draws)], means[int(0.975 * draws)]


def state_label(name):
    """'v5' or '5' -> 'v5'; a file path -> its stem. Used for directories and tables."""
    text = str(name)
    return f"v{int(text.lstrip('v'))}" if re.fullmatch(r"v?\d+", text) else Path(text).stem


def ablate(ctx, state_name, out):
    """A copy of a state with an empty playbook, to separate the playbook from the weights."""
    out = Path(out)
    if out.exists():
        raise SystemExit(f"{out} exists")
    if re.fullmatch(r"creator_v\d+", out.stem):
        raise SystemExit("an ablation must not be named like a real creator state")
    state = ctx.state(state_name)
    note = f"ABLATION of {state_label(state_name)}: {len(state['playbook'])} playbook rules removed"
    write(out, {**state, "playbook": [], "ablation": note})
    return note


def evaluate(ctx, dates, state_names, replays=3, run_name=None, resume=False):
    """Same days, several creator versions, repeated plays. Writes no creator state."""
    labels = [state_label(n) for n in state_names]
    if len(set(labels)) != len(labels) or len(set(dates)) != len(dates):
        raise SystemExit("evaluate needs distinct dates and distinctly named states")
    states = {label: ctx.state(name) for label, name in zip(labels, state_names)}
    run = ctx.root / "runs" / (run_name or "eval-" + datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S"))
    manifest = {"dates": dates, "replays": replays, "player_hash": player.fingerprint(),
                "synthetic": bool(ctx.fixture), "roles": config.ROLES,
                "states": {k: hashlib.sha256(json.dumps(v, sort_keys=True).encode()).hexdigest()[:16]
                           for k, v in states.items()}}
    if run.exists():
        if not resume:
            raise SystemExit(f"{run} exists; pass --resume to continue it, or use another --run-name")
        if read(run / "manifest.json") != manifest:
            raise SystemExit("dates, states, replays, player or models differ from that run")
    else:
        write(run / "manifest.json", manifest)
    llm = ctx.llm(run)
    results = {label: {} for label in labels}    # label -> day -> [(persona, solved)]
    predicted = {label: {} for label in labels}  # label -> day -> {persona: expected solved}
    editions = {day: ctx.edition(day) for day in dates}

    def one(job):
        day, label = job
        out = run / day / label
        rounds = read(out / "replays.json") if (out / "replays.json").exists() else []
        if len(rounds) < replays:
            if (out / "puzzle.json").exists():  # already played: never re-roll it
                puzzle = read(out / "puzzle.json")
                rounds = rounds or [read(out / "plays.json")]
            else:
                puzzle, _, plays = one_puzzle(ctx, llm, states[label], editions[day], f"eval-{label}", out)
                rounds = [plays]
            write(out / "replays.json", rounds)
            while len(rounds) < replays:
                rounds.append(player.play_all(puzzle, editions[day], llm))
                write(out / "replays.json", rounds)
        results[label][day] = [(p["persona"], p["words_solved"]) for r in rounds for p in r]
        predicted[label][day] = {k: v["expected_solved"]
                                 for k, v in read(out / "prediction.json")["prediction"].items()}
        print(f"eval {day} {label}: {[s for _, s in results[label][day]]}", flush=True)

    with ThreadPoolExecutor(config.EVAL_WORKERS) as pool:  # jobs share nothing but the call log
        list(pool.map(one, [(day, label) for day in dates for label in labels]))
    report = evaluation_report(results, predicted, dates, labels, replays, bool(ctx.fixture),
                               {h["date"] for s in states.values() for h in s["history"]},
                               [s["ablation"] for s in states.values() if s.get("ablation")])
    write(run / "results.json", results)
    path = ctx.root / "logs" / "evaluation.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(report, encoding="utf-8")
    return report


def calibration_error(results, predicted):
    """Mean |predicted expected solves - actual mean solves| over (day, persona)."""
    errors = []
    for day, expected in predicted.items():
        for persona, value in expected.items():
            actual = [s for p, s in results[day] if p == persona]
            errors.append(abs(value - sum(actual) / len(actual)))
    return sum(errors) / len(errors)


def evaluation_report(results, predicted, dates, names, replays, synthetic, trained_dates, notes):
    out = ["# Controlled comparison", "", f"Same days for every creator version; each puzzle played "
           f"{replays} times by all three personas. Days: {', '.join(dates)}."]
    if synthetic:
        out += ["", "**SYNTHETIC FIXTURE NEWS. Not a real result.**"]
    for note in notes:
        out += ["", note]
    overlap = sorted(set(dates) & trained_dates)
    if overlap:
        out += ["", f"Warning: {', '.join(overlap)} were also training days."]

    def mean(name, fn, day=None, persona=None):
        values = [fn(s) for d in dates if day in (None, d) for p, s in results[name][d]
                  if persona in (None, p)]
        return sum(values) / len(values)

    columns = [f"solved: {p}" for p in config.PERSONAS] + list(METRICS) + ["calibration error"]
    out += ["", "| creator | " + " | ".join(columns) + " |", "|" + "---|" * (1 + len(columns))]
    for name in names:
        cells = [f"{mean(name, METRICS['mean solved'], persona=p):.2f}" for p in config.PERSONAS]
        cells += [f"{mean(name, fn):.2f}" for fn in METRICS.values()]
        cells.append(f"{calibration_error(results[name], predicted[name]):.2f}")
        out.append(f"| {name} | " + " | ".join(cells) + " |")
    out += ["", "Calibration error: mean absolute gap, in words, between the creator's predicted solves "
            "and the actual mean, per day and persona (lower is better)."]
    base = names[0]
    for name in names[1:]:
        out += ["", f"## {name} minus {base} (paired by day, bootstrap 95% interval)", ""]
        for label, fn in METRICS.items():
            diffs = [mean(name, fn, day=d) - mean(base, fn, day=d) for d in dates]
            low, high = bootstrap(diffs)
            out.append(f"- {label}: {sum(diffs) / len(diffs):+.2f}  [{low:+.2f}, {high:+.2f}]  "
                       f"per day: {', '.join(f'{x:+.2f}' for x in diffs)}")
    out += ["", f"Caveat: the interval resamples only {len(dates)} day(s) (one puzzle per version per "
            "day), so treat it as rough. Replays reduce player noise, not puzzle-to-puzzle noise."]
    return "\n".join(out) + "\n"
