"""The learn step: refit the solve model, then let a reflector edit the playbook under guards."""
import copy
import json
import re

from . import config, model

REFLECTOR = """You improve a crossword CREATOR. Its puzzles are solved by three fixed reader personas (sports, entertainment, current affairs fans; each reads full articles only on their topic; they give up after 3, 4 and 6 misses in a row). Success: every persona solves exactly 5 or 6 of 8 words. Fewer means too hard, more means too easy.

How the creator works: a writer model proposes candidate answers, each with three clues defined by who can solve them without crossing letters (1: only people who read the article; 2: in between; 3: any well-informed person), following your playbook. A statistical solve model, refitted separately from the play data, then chooses the grid, words and clue levels to hit the band (never more than {same} of the 8 words at one level). So the playbook is for what statistics cannot capture: which answers are worth proposing and how to write clues that are fair and fun at every level.

You get the latest play transcripts, predicted versus actual results, how the solve model's weights moved, and the current playbook with each rule's record. Diagnose what actually happened, citing transcript evidence, then edit the playbook. Change only what the evidence supports; one puzzle is a small sample, and no edit at all is fine. Retire or revise rules whose expectation is not borne out.

House style you cannot change: a surname alone is a normal answer, and clues never announce "surname" or "first name".

Fixed requirement you cannot relax: every clue, at every level, is about that day's story, never a bare dictionary definition.

Division of labour: the solve model alone controls difficulty by choosing among the candidates, and it needs a varied pool to choose from. So never write a rule that sets quotas or shares of the pool (headline words, topics, clue levels). The playbook is only for FAIRNESS and FUN: a clue that admits a rival answer, gives nothing to work with, hides what it is asking for, leaks its answer by accident, or is dull; and answers not worth proposing. If a puzzle was too easy or too hard overall, say so in the diagnosis and leave it to the model, which has already been refitted on it. Never add or revise a rule in order to make puzzles harder or easier, never blur the three levels (a level 1 clue must stay fair to article readers and closed to everyone else, naming the kind of thing wanted but no fact that singles out the answer), and state each expectation as a fairness outcome, not a solve count.

Rules must be general (about kinds of words and clues). Never mention any answer or story from a particular day in "text" or "expectation", or code discards the edit ("evidence" may cite them). At most {cap} rules; each text at most {rule_chars} characters, as a complete sentence or two.

Reply with JSON only:
{{"diagnosis": "3-6 sentences", "edits": [
 {{"op": "add", "text": "...", "reason": "...", "evidence": "...", "expectation": "a testable prediction"}},
 {{"op": "revise", "id": "R1", "text": "...", "reason": "...", "evidence": "...", "expectation": "..."}},
 {{"op": "remove", "id": "R2", "reason": "..."}}]}}"""

FIELDS = ("text", "reason", "evidence", "expectation")
OPS = ("remove", "revise", "add")  # applied in this order, so that a removal frees a slot for an addition


def initial_state():
    prior = {n: m for n, (m, _) in model.PRIOR.items()}
    sd = {n: s for n, (_, s) in model.PRIOR.items()}
    return {"version": 0, "model": {"mean": prior, "sd": sd, "cov": model.prior_cov()},
            "playbook": [], "next_rule_id": 1,
            "observations": [], "history": []}


def observations(prediction_words, plays):
    """One row per (word, persona). A word never tried (persona gave up) is weak evidence of
    'unsolved': the solver picks what it is surest of first, so the leftovers were not easy."""
    rows = []
    for play in plays:
        tried = {a["word"] for a in play["attempts"]}
        solved = {a["word"] for a in play["attempts"] if a["correct"]}
        for word in prediction_words:
            rows.append({"persona": play["persona"], "x": word["x"][play["persona"]],
                         "y": int(word["id"] in solved),
                         "w": 1.0 if word["id"] in tried else config.UNATTEMPTED_WEIGHT})
    return rows


def refit(state, new_rows, round_no):
    """Refit on every play so far, older rounds counting less (ROUND_DECAY)."""
    state["observations"] += [{**r, "round": round_no} for r in new_rows]
    mean, cov = model.fit([(r["x"], r["y"], r["w"] * config.ROUND_DECAY ** (round_no - r["round"]))
                                 for r in state["observations"]])
    state["model"] = {"mean": dict(zip(model.NAMES, (round(v, 4) for v in mean))),
                      "sd": {n: round(cov[i][i] ** 0.5, 4) for i, n in enumerate(model.NAMES)},
                      "cov": [[round(v, 6) for v in row] for row in cov]}


def distance_to_band(solved):
    low, high = config.TARGET_BAND
    return max(low - solved, 0, solved - high)


def names_answer(text, answers):
    for answer in answers:
        if re.search(rf"\b{answer}(?:'?S)?\b", text, re.IGNORECASE):
            return answer
    return None


def malformed_edits(reply):
    """What the reflector must put right before its edits can be used, or None."""
    if not isinstance(reply["edits"], list):
        return "edits is not a list"
    problems = []
    for n, edit in enumerate(reply["edits"], 1):
        if not isinstance(edit, dict) or edit.get("op") not in OPS:
            problems.append(f"edit {n} needs an op out of {', '.join(OPS)}")
            continue
        wanted = ("reason",) if edit["op"] == "remove" else FIELDS
        if not all(isinstance(edit.get(f), str) and edit[f].strip() for f in wanted):
            problems.append(f"edit {n} needs {', '.join(wanted)}")
        elif edit["op"] != "remove" and len(edit["text"]) > config.RULE_MAX_CHARS:
            problems.append(f"the text of edit {n} has {len(edit['text'])} characters; reword it to fit "
                            f"{config.RULE_MAX_CHARS} without losing its point")
    return "; ".join(problems) or None


def apply_edits(state, edits, answers, round_no):
    """Guarded playbook edits. Returns (applied, rejected) records."""
    applied, rejected = [], []
    rules = state["playbook"]
    for edit in sorted(edits, key=lambda e: OPS.index(e["op"])):
        op = edit["op"]
        old = next((r for r in rules if r["id"] == edit.get("id")), None)
        why = None
        if op != "add" and not old:
            why = "no such rule"
        elif op != "remove" and (hit := names_answer(f"{edit['text']} {edit['expectation']}", answers)):
            why = f"mentions the puzzle answer {hit}"
        elif op == "add" and len(rules) >= config.MAX_RULES:
            why = f"playbook already has {config.MAX_RULES} rules"
        if why:
            rejected.append({**edit, "rejected": why})
            continue
        if op == "remove":
            rules.remove(old)
            applied.append({"op": op, "id": old["id"], "text": old["text"],
                            "reason": edit["reason"]})
        elif op == "revise":
            before = old["text"]
            old.update({f: edit[f].strip() for f in FIELDS}, revised_round=round_no)
            applied.append({"op": op, "id": old["id"], "before": before, **{f: old[f] for f in FIELDS}})
        else:
            rule = {"id": f"R{state['next_rule_id']}", "added_round": round_no,
                    **{f: edit[f].strip() for f in FIELDS}}
            state["next_rule_id"] += 1
            rules.append(rule)
            applied.append({"op": op, "id": rule["id"], **{f: rule[f] for f in FIELDS}})
    return applied, rejected


def track_record(rule, history, this_round):
    """Puzzle-level outcomes since the rule went live (it first shapes the round after it was added)."""
    rows = [h for h in history + [this_round]
            if h["round"] > rule.get("revised_round", rule["added_round"])]
    return [{"round": h["round"], "solved": h["solved"], "predicted": h["predicted"]} for h in rows]


def reflection_input(state, edition, puzzle, prediction, plays, before, this_round):
    by_url = {a["url"]: a for a in edition["articles"]}
    levels = {w["id"]: f"{w['level']}, guessable {w['guessable']}/100" for w in prediction["words"]}
    lines = [f"ROUND {this_round['round']}", "", "WORDS"]
    for w in puzzle["words"]:
        lines.append(f"{w['id']} {w['answer']} [{w['topic']}, clue level {levels[w['id']]}] "
                     f"clue: {w['clue']} | headline: {by_url[w['source']['url']]['headline']}")
    lines += ["", "PLAYS (in order; blank means the solver declined to guess)"]
    for play in plays:
        steps = []
        for a in play["attempts"]:
            guess = a["guess"] or "(blank)"
            mark = "from crossings" if a.get("from_crossings") else "right" if a["correct"] else "wrong"
            steps.append(f"{a['word']} {a['pattern']} {guess} {mark}")
        lines.append(f"{play['persona']}: solved {play['words_solved']}/8"
                     f"{', GAVE UP' if play['gave_up'] else ''}: " + "; ".join(steps))
    lines += ["", "PREDICTED " + json.dumps(prediction["prediction"]), "",
              "SOLVE MODEL WEIGHTS (before -> after this round, posterior sd)"]
    for name in model.NAMES:
        lines.append(f"{name}: {before['mean'][name]:+.2f} -> {state['model']['mean'][name]:+.2f} "
                     f"(sd {state['model']['sd'][name]:.2f})")
    lines += ["", "PLAYBOOK"]
    for rule in state["playbook"]:
        record = track_record(rule, state["history"], this_round)
        lines.append(json.dumps({**rule, "record_while_active": record}))
    if not state["playbook"]:
        lines.append("(empty)")
    return "\n".join(lines)


def learn(llm, state, edition, puzzle, prediction, plays, round_no):
    """Returns (new state, log entry)."""
    new = copy.deepcopy(state)
    before = copy.deepcopy(state["model"])
    refit(new, observations(prediction["words"], plays), round_no)
    this_round = {
        "round": round_no, "date": puzzle["news_date"],
        "solved": {p["persona"]: p["words_solved"] for p in plays},
        "predicted": {k: v["expected_solved"] for k, v in prediction["prediction"].items()},
    }
    system = REFLECTOR.format(cap=config.MAX_RULES, rule_chars=config.RULE_MAX_CHARS,
                              same=config.MAX_SAME_LEVEL)
    user = reflection_input(new, edition, puzzle, prediction, plays, before, this_round)
    reply = llm.call_json("reflector", system, user, ("diagnosis", "edits"), malformed_edits)
    applied, rejected = apply_edits(new, reply["edits"], [w["answer"] for w in puzzle["words"]], round_no)
    new["version"] = state["version"] + 1
    new["history"].append(this_round)
    low, high = config.TARGET_BAND
    entry = {
        **this_round,
        "creator_version_used": state["version"], "creator_version_saved": new["version"],
        "in_band": {k: low <= v <= high for k, v in this_round["solved"].items()},
        "gave_up": {p["persona"]: p["gave_up"] for p in plays},
        "p_in_band_predicted": {k: v["p_in_band"] for k, v in prediction["prediction"].items()},
        "clue_levels_used": sorted(w["level"] for w in prediction["words"]),
        "diagnosis": reply["diagnosis"],
        "weights": {n: [before["mean"][n], new["model"]["mean"][n], new["model"]["sd"][n]]
                    for n in model.NAMES},
        "rule_changes": applied, "rejected_edits": rejected, "playbook_size": len(new["playbook"]),
    }
    return new, entry


def render_log(entries, synthetic=False):
    out = ["# Improvement log", "", "Written by code, one entry per round."]
    if synthetic:
        out += ["", "**SYNTHETIC FIXTURE NEWS. Not a real result.**"]
    for e in entries:
        out += ["", f"## Round {e['round']} ({e['date']}): creator v{e['creator_version_used']} -> "
                f"v{e['creator_version_saved']}", "",
                "| persona | solved | predicted | P(5-6) predicted | in band | gave up |",
                "|---|---|---|---|---|---|"]
        for p in config.PERSONAS:
            out.append(f"| {p} | {e['solved'][p]} | {e['predicted'][p]} | {e['p_in_band_predicted'][p]} "
                       f"| {'yes' if e['in_band'][p] else 'no'} | {'yes' if e['gave_up'][p] else 'no'} |")
        out += ["", f"Clue levels used (1 readers only, 3 open to all): {' '.join(e['clue_levels_used'])}", "",
                f"**Diagnosis:** {e['diagnosis']}"]
        out += ["", "**Solve model weights** (before -> after, posterior sd):", ""]
        for name, (a, b, sd) in e["weights"].items():
            unsure = "  (still uncertain)" if abs(b) < 2 * sd else ""
            out.append(f"- {name}: {a:+.2f} -> {b:+.2f}, sd {sd:.2f}{unsure}")
        out += ["", "**Playbook changes:**", ""]
        for c in e["rule_changes"]:
            if c["op"] == "remove":
                out.append(f"- removed {c['id']}: \"{c['text']}\" because {c['reason']}")
            else:
                verb = "added" if c["op"] == "add" else "revised"
                was = f" (was \"{c['before']}\")" if c["op"] == "revise" else ""
                out.append(f"- {verb} {c['id']}: \"{c['text']}\"{was}. Reason: {c['reason']} "
                           f"Evidence: {c['evidence']} Expectation: {c['expectation']}")
        for c in e["rejected_edits"]:
            out.append(f"- REJECTED by code ({c['rejected']}): {c.get('text') or c['id']}")
        if not e["rule_changes"] and not e["rejected_edits"]:
            out.append("- none")
    out += ["", "## Summary", "",
            "Each round uses a different day's news, so these rows alone do not show that the creator "
            "improved; see evaluation.md for the same-day comparison.", "",
            "| round | date | creator used | " + " | ".join(config.PERSONAS)
            + " | personas in band (of 3) | mean distance to band |",
            "|" + "---|" * (5 + len(config.PERSONAS))]
    for e in entries:
        solved = [e["solved"][p] for p in config.PERSONAS]
        distances = [distance_to_band(s) for s in solved]
        out.append(f"| {e['round']} | {e['date']} | v{e['creator_version_used']} | "
                   + " | ".join(map(str, solved))
                   + f" | {distances.count(0)} | {sum(distances) / len(distances):.2f} |")
    return "\n".join(out) + "\n"
