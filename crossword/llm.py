"""One small LLM interface: call(role, system, user) -> text. Backends: claude CLI or Messages API."""
import hashlib, json, os, random, subprocess, tempfile, threading, time, urllib.error, urllib.request
from pathlib import Path

from . import config


class LLMError(RuntimeError):
    pass


def extract_json(text):
    """First JSON object found in the text, or None."""
    decoder = json.JSONDecoder()
    for i, ch in enumerate(text or ""):
        if ch == "{":
            try:
                return decoder.raw_decode(text[i:])[0]
            except ValueError:
                continue
    return None


def salvage(text, key):
    """Recover {key: [items]} when one bad quote spoils a long list: keep each item that parses."""
    start = (text or "").find(f'"{key}"')
    decoder, items, i = json.JSONDecoder(), [], start
    while start >= 0 and (i := text.find("{", i)) >= 0:
        try:
            item, i = decoder.raw_decode(text, i)
            items.append(item)
        except ValueError:
            i += 1
    return {key: items} if items else None


class LLM:
    def __init__(self, backend="auto", log_path=None, retries=3):
        if backend == "auto":
            backend = "api" if os.environ.get("ANTHROPIC_API_KEY") else "cli"
        self.backend, self.log_path, self.retries = backend, log_path, retries
        self._lock = threading.Lock()

    def call(self, role, system, user):
        cfg = config.ROLES[role]
        send = self._api if self.backend == "api" else self._cli
        for attempt in range(1, self.retries + 1):
            start = time.time()
            try:
                text, meta = send(cfg, system, user)
                self._log(role, cfg, system, user, time.time() - start, attempt, meta)
                return text
            except (LLMError, OSError, ValueError, KeyError, subprocess.TimeoutExpired) as exc:
                self._log(role, cfg, system, user, time.time() - start, attempt, {"error": str(exc)[:500]})
                if attempt == self.retries:
                    raise LLMError(f"{role} call failed after {attempt} attempts: {exc}") from exc
                time.sleep(2 ** attempt + random.random())

    def call_json(self, role, system, user, key, tries=3):
        """Call until the reply holds a JSON object with `key`, salvaging a damaged list at the end."""
        text = ""
        for _ in range(tries):
            text = self.call(role, system, user)
            data = extract_json(text)
            if isinstance(data, dict) and key in data:
                return data
        if data := salvage(text, key):
            return data
        raise LLMError(f"{role} returned no JSON with '{key}'")

    def _cli(self, cfg, system, user):
        with tempfile.TemporaryDirectory() as prompts, tempfile.TemporaryDirectory() as empty:
            sysfile = Path(prompts) / "system.txt"
            sysfile.write_text(system, encoding="utf-8")
            cmd = ["claude", "-p", "--model", cfg["model"], "--effort", cfg["effort"],
                   "--output-format", "json", "--system-prompt-file", str(sysfile), "--tools", "",
                   "--setting-sources", "", "--strict-mcp-config", "--no-session-persistence",
                   "--disable-slash-commands"]
            proc = subprocess.run(cmd, input=user, capture_output=True, text=True, cwd=empty,
                                  timeout=cfg["timeout"], encoding="utf-8")
        out = json.loads(proc.stdout) if proc.stdout.strip().startswith("{") else None
        if proc.returncode or not out or out.get("is_error"):
            raise LLMError(f"claude CLI failed: {(proc.stderr or proc.stdout)[:400]}")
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
            raise LLMError(f"HTTP {exc.code}: {exc.read()[:300]!r}") from exc
        if out.get("stop_reason") != "end_turn":
            raise LLMError(f"stopped early: {out.get('stop_reason')}")
        usage = out.get("usage", {})
        tokens_in = sum(usage.get(k) or 0 for k in
                        ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens"))
        text = "".join(b["text"] for b in out["content"] if b["type"] == "text")
        return text, {"tokens_in": tokens_in, "tokens_out": usage.get("output_tokens"), "cost_usd": None}

    def _log(self, role, cfg, system, user, seconds, attempt, meta):
        if not self.log_path:
            return
        entry = {"role": role, "model": cfg["model"], "backend": self.backend, "attempt": attempt,
                 "prompt_sha": hashlib.sha256((system + "\0" + user).encode()).hexdigest()[:16],
                 "seconds": round(seconds, 2), **meta}
        with self._lock:
            Path(self.log_path).parent.mkdir(parents=True, exist_ok=True)
            with open(self.log_path, "a", encoding="utf-8") as f:
                f.write(json.dumps(entry) + "\n")
