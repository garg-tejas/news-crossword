"""One small LLM interface: call(role, system, user) -> text. Backends: claude CLI or Messages API."""
import hashlib, itertools, json, os, random, subprocess, tempfile, threading, time, urllib.error, urllib.request
from pathlib import Path

from . import config

SEND_TRIES = 3


class LLMError(RuntimeError):
    pass


class Retryable(LLMError):
    """A failure that may pass by itself: a timeout, a rate limit, an overloaded server."""


def extract_json(text):
    """First JSON object found in the text, or None."""
    decoder = json.JSONDecoder()
    for i, ch in enumerate(text):
        if ch == "{":
            try:
                return decoder.raw_decode(text[i:])[0]
            except ValueError:
                continue
    return None


def incomplete(rows, count, valid):
    """What is wrong with a reply that owes one valid row per numbered item, or None."""
    if not isinstance(rows, list):
        return "the rows are not a list"
    done = {row["i"] for row in rows if isinstance(row, dict) and "i" in row and valid(row)}
    missing = [i for i in range(count) if i not in done]
    return f"these items are missing or malformed: {missing}" if missing else None


class LLM:
    def __init__(self, backend="auto", log_path=None):
        if backend == "auto":
            backend = "api" if os.environ.get("ANTHROPIC_API_KEY") else "cli"
        if backend == "api" and not os.environ.get("ANTHROPIC_API_KEY"):
            raise SystemExit("the API backend needs ANTHROPIC_API_KEY")
        self.backend, self.log_path = backend, log_path
        self._lock = threading.Lock()

    def call(self, role, system, user):
        cfg = config.ROLES[role]
        send = self._api if self.backend == "api" else self._cli
        for attempt in itertools.count(1):
            start = time.time()
            try:
                text, meta = send(cfg, system, user)
                self._log(role, cfg, system, user, time.time() - start, attempt, meta)
                return text
            except LLMError as exc:
                self._log(role, cfg, system, user, time.time() - start, attempt, {"error": str(exc)})
                if attempt == SEND_TRIES or not isinstance(exc, Retryable):
                    raise LLMError(f"{role} call failed after {attempt} attempt(s): {exc}") from exc
                time.sleep(2 ** attempt + random.random())

    def call_json(self, role, system, user, keys, problem_with):
        """The reply's JSON object, holding all `keys`. problem_with(reply) says what is wrong with it, or None; an
        unusable reply goes back to the model with that reason rather than being patched up here."""
        prompt = user
        for _ in range(config.REPLY_TRIES):
            reply = extract_json(self.call(role, system, prompt))
            if isinstance(reply, dict) and all(k in reply for k in keys):
                problem = problem_with(reply)
                if not problem:
                    return reply
            else:
                problem = f"it was not one valid JSON object with {' and '.join(keys)} (are quotes escaped?)"
            self._write({"role": role, "asked_again_because": problem})
            prompt = (f"{user}\n\nAn earlier reply could not be used: {problem}. "
                      "Reply again, complete and in the format asked for.")
        raise LLMError(f"{role} gave no usable reply in {config.REPLY_TRIES} tries: {problem}")

    def _cli(self, cfg, system, user):
        with tempfile.TemporaryDirectory() as prompts, tempfile.TemporaryDirectory() as empty:
            sysfile = Path(prompts) / "system.txt"
            sysfile.write_text(system, encoding="utf-8")
            cmd = ["claude", "-p", "--model", cfg["model"], "--effort", cfg["effort"],
                   "--output-format", "json", "--system-prompt-file", str(sysfile), "--tools", "",
                   "--setting-sources", "", "--strict-mcp-config", "--no-session-persistence",
                   "--disable-slash-commands"]
            try:
                proc = subprocess.run(cmd, input=user, capture_output=True, text=True, cwd=empty,
                                      timeout=cfg["timeout"], encoding="utf-8")
            except subprocess.TimeoutExpired as exc:
                raise Retryable(f"no reply in {cfg['timeout']} s") from exc
            except FileNotFoundError as exc:
                raise LLMError("the claude command is not installed") from exc
        out = extract_json(proc.stdout)
        if proc.returncode or not out or out.get("is_error"):
            reason = (out or {}).get("result") or proc.stderr or proc.stdout
            raise Retryable(f"claude CLI failed (exit {proc.returncode}): {reason}")
        usage = out.get("usage", {})
        tokens_in = sum(usage.get(k, 0) for k in
                        ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens"))
        return out["result"], {"tokens_in": tokens_in, "tokens_out": usage.get("output_tokens"),
                               "cost_usd": out.get("total_cost_usd")}

    def _api(self, cfg, system, user):
        body = {"model": cfg["model"], "max_tokens": cfg["max_tokens"],
                "output_config": {"effort": cfg["effort"]},
                "system": [{"type": "text", "text": system, "cache_control": {"type": "ephemeral"}}],
                "messages": [{"role": "user", "content": user}]}
        request = urllib.request.Request(
            "https://api.anthropic.com/v1/messages", data=json.dumps(body).encode(),
            headers={"x-api-key": os.environ["ANTHROPIC_API_KEY"], "anthropic-version": "2023-06-01",
                     "content-type": "application/json"})
        try:
            with urllib.request.urlopen(request, timeout=cfg["timeout"]) as response:
                out = json.load(response)
        except urllib.error.HTTPError as exc:
            kind = Retryable if exc.code == 429 or exc.code >= 500 else LLMError
            raise kind(f"HTTP {exc.code}: {exc.read().decode(errors='replace')}") from exc
        except OSError as exc:
            raise Retryable(f"connection failed: {exc}") from exc
        if out.get("stop_reason") != "end_turn":
            raise LLMError(f"stopped early: {out.get('stop_reason')}")
        usage = out.get("usage", {})
        tokens_in = sum(usage.get(k) or 0 for k in
                        ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens"))
        text = "".join(b["text"] for b in out["content"] if b["type"] == "text")
        return text, {"tokens_in": tokens_in, "tokens_out": usage.get("output_tokens"), "cost_usd": None}

    def _log(self, role, cfg, system, user, seconds, attempt, meta):
        self._write({"role": role, "model": cfg["model"], "backend": self.backend, "attempt": attempt,
                     "prompt_sha": hashlib.sha256((system + "\0" + user).encode()).hexdigest()[:16],
                     "seconds": round(seconds, 2), **meta})

    def _write(self, entry):
        if not self.log_path:
            return
        with self._lock:
            Path(self.log_path).parent.mkdir(parents=True, exist_ok=True)
            with open(self.log_path, "a", encoding="utf-8") as f:
                f.write(json.dumps(entry) + "\n")
