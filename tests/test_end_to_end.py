import json
import tempfile
import unittest
from pathlib import Path

from crossword import config, learner, pipeline, player, render
from crossword.llm import LLMError

from .stubs import FIXTURE, StubLLM


class NoReflector(StubLLM):
    def reflector(self, user):
        raise LLMError("boom")


class EndToEndTests(unittest.TestCase):
    def test_train_final_evaluate(self):
        with tempfile.TemporaryDirectory() as tmp:
            ctx = pipeline.Context(tmp, FIXTURE, llm=StubLLM(), layout_attempts=200)
            v0 = (config.PROJECT / "state" / "creator_v0.json").read_bytes()
            entries = pipeline.train(ctx, ["2026-01-01", "2026-01-02"])
            self.assertEqual([1, 2], [e["round"] for e in entries])
            state = ctx.state("v2")
            self.assertEqual(48, len(state["observations"]))
            self.assertLess(state["model"]["mean"]["intercept"], 0)  # nobody solved anything
            log = (Path(tmp) / "logs" / "improvement_log.md").read_text()
            self.assertIn("SYNTHETIC", log)
            self.assertIn("added R1", log)
            self.assertIn("## Summary", log)
            self.assertIn("| 2 | 2026-01-02 | v1 | 0 | 0 | 0 | 0 | 5.00 |", log)
            puzzle = Path(tmp) / "runs" / "train" / "round-2" / "puzzle.json"
            self.assertEqual([], pipeline.checker.check(json.loads(puzzle.read_text())))
            writer_prompts = [s for r, s, _ in ctx._llm.calls if r == "writer"]
            self.assertNotIn("playbook", writer_prompts[0])
            self.assertIn("Prefer names that appear in headlines", writer_prompts[2])

            with self.assertRaises(SystemExit):
                pipeline.train(ctx, ["2026-01-01", "2026-01-02"])          # no silent re-run
            with self.assertRaises(SystemExit):
                pipeline.train(ctx, ["2026-01-01", "2026-01-03"], resume=True)
            calls = len(ctx._llm.calls)
            pipeline.train(ctx, ["2026-01-01", "2026-01-02"], resume=True)
            self.assertEqual(calls, len(ctx._llm.calls))

            with self.assertRaises(SystemExit):
                pipeline.final(ctx, {1: "2026-01-02"})                     # training date
            paths = pipeline.final(ctx, {3: "2026-01-05"})
            self.assertEqual("final-3", json.loads(paths[0].read_text())["puzzle_id"])
            ablated = Path(tmp) / "state" / "v2_no_playbook.json"
            pipeline.ablate(ctx, "v2", ablated)
            self.assertEqual([], ctx.state(ablated)["playbook"])
            self.assertEqual(2, ctx.latest_version())
            with self.assertRaises(SystemExit):
                pipeline.final(ctx, {1: "2026-01-07"}, str(ablated))
            args = (ctx, ["2026-01-06"], ["v0", "v2", str(ablated)])
            report = pipeline.evaluate(*args, replays=2, run_name="e")
            self.assertIn("v2_no_playbook minus v0", report)
            self.assertIn("calibration error", report)
            self.assertIn("ABLATION of v2", report)
            run = Path(tmp) / "runs" / "e" / "2026-01-06"
            self.assertTrue((run / "v2_no_playbook" / "replays.json").exists())
            with self.assertRaises(SystemExit):
                pipeline.evaluate(*args, replays=2, run_name="e")                 # needs --resume
            with self.assertRaises(SystemExit):
                pipeline.evaluate(*args, replays=3, run_name="e", resume=True)    # would mix
            calls = len(ctx._llm.calls)
            self.assertEqual(report, pipeline.evaluate(*args, replays=2, run_name="e", resume=True))
            self.assertEqual(calls, len(ctx._llm.calls))
            (run / "v0" / "replays.json").unlink()      # interrupted after the puzzle was played
            puzzle = (run / "v0" / "puzzle.json").read_bytes()
            pipeline.evaluate(*args, replays=2, run_name="e", resume=True)
            self.assertEqual(puzzle, (run / "v0" / "puzzle.json").read_bytes())
            self.assertEqual(["player"], sorted({r for r, _, _ in ctx._llm.calls[calls:]}))
            self.assertEqual(state, ctx.state("v2"))
            self.assertEqual(v0, (config.PROJECT / "state" / "creator_v0.json").read_bytes())
            self.assertIn("Synthetic", render.render(json.loads(paths[0].read_text())))

    def test_a_failed_reflection_stops_the_run_and_resume_learns_from_the_same_play(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(LLMError):
                pipeline.train(pipeline.Context(tmp, FIXTURE, llm=NoReflector(), layout_attempts=200), ["2026-01-01"])
            self.assertFalse((Path(tmp) / "state" / "creator_v1.json").exists())
            ctx = pipeline.Context(tmp, FIXTURE, llm=StubLLM(), layout_attempts=200)
            pipeline.train(ctx, ["2026-01-01"], resume=True)
            self.assertEqual(["reflector"], [role for role, _, _ in ctx._llm.calls])
            self.assertEqual(24, len(ctx.state("v1")["observations"]))

    def test_fixture_cannot_write_into_project(self):
        with self.assertRaises(SystemExit):
            pipeline.Context(config.PROJECT, FIXTURE)

    def test_committed_states_match_the_code(self):
        states = config.PROJECT / "state"
        self.assertEqual(learner.initial_state(), pipeline.read(states / "creator_v0.json"))
        self.assertEqual(player.fingerprint(), pipeline.read(states / "creator_v5.json")["player_hash"])


if __name__ == "__main__":
    unittest.main()
