#!/usr/bin/env python3
"""Host-Mac cached runner for DigitVA CLI translation packs (codex, claude, agy).

Reads a pack exported by:
  docker compose exec -T minerva_app_service uv run --no-sync \
    flask instrument-translations cli-proposals-export WHO_2022_VA <locale>

Two cache layers minimize subscription quota consumption and re-run cost:
  1. Local checkpoint JSONL (<pack>.results.jsonl): completed chunks matching
     (chunk_id, chunk_hash, cli, model) are skipped immediately and newly
     finished chunks are flushed + fsynced one by one for safe resume.
  2. Provider prompt/prefix caching: every chunk shares a byte-identical static
     system/prefix block (>=1,024 tokens) and runs from a fixed empty scratch
     directory with stateless flags so chunk 2..N reuse cached prompt tokens.

Usage:
  python3 scripts/run-cli-proposals.py output/cli_proposals/WHO_2022_VA_ta_codex_gpt_pack.json
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import time
from datetime import UTC, datetime
from pathlib import Path

SCHEMA_OBJ: dict = {
    "type": "object",
    "properties": {
        "translations": {
            "type": "array",
            "items": {"type": "string"},
        }
    },
    "required": ["translations"],
    "additionalProperties": False,
}
SCHEMA_JSON = json.dumps(SCHEMA_OBJ, separators=(",", ":"))

DEFAULT_SCRATCH_CWD = Path.home() / ".cache" / "digitva" / "cli_proposals"
_CODEX_DISABLED_FEATURES = (
    "apps",
    "browser_use",
    "computer_use",
    "shell_tool",
    "sleep_tool",
)
_FENCE_RE = re.compile(r"^```(?:json)?\s*|\s*```$", re.IGNORECASE)
_RATE_LIMIT_RE = re.compile(
    r"(rate.?limit|quota|usage.?limit|too many requests|429|overloaded|try again later|exhausted)",
    re.IGNORECASE,
)


class CliRunError(RuntimeError):
    def __init__(self, message: str, *, rate_limited: bool = False):
        super().__init__(message)
        self.rate_limited = rate_limited


def default_results_path(pack_path: Path) -> Path:
    name = pack_path.name
    stem = name[: -len("_pack.json")] if name.endswith("_pack.json") else pack_path.stem
    return pack_path.with_name(f"{stem}.results.jsonl")


def build_chunk_user_prompt(locale_code: str, items: list[dict]) -> str:
    """Per-chunk user payload placed strictly AFTER the static cached prefix."""
    payload = json.dumps(items, ensure_ascii=False, indent=1)
    return (
        f"Target locale: {locale_code}\n"
        f"Translate the following {len(items)} items in the exact same order.\n"
        f'Return JSON matching {{"translations": [...]}} with exactly {len(items)} strings.\n\n'
        f"Items:\n{payload}"
    )


def _strip_json_payload(raw: str) -> dict | list | None:
    text = (raw or "").strip()
    if not text:
        return None
    if text.startswith("```"):
        text = _FENCE_RE.sub("", text).strip()
    try:
        return json.loads(text)
    except ValueError:
        return None


def _extract_translations(obj: object) -> list[str] | None:
    if isinstance(obj, str):
        obj = _strip_json_payload(obj)
    if isinstance(obj, dict) and isinstance(obj.get("translations"), list):
        items = obj["translations"]
        if all(isinstance(x, str) for x in items):
            return items
    if isinstance(obj, list) and all(isinstance(x, str) for x in obj):
        return obj
    return None


def parse_codex_output(stdout_jsonl: str, last_message_text: str) -> tuple[list[str], dict, str | None]:
    """Extract translations, cumulative thread usage, and ``thread_id`` from ``codex exec --json``."""
    usage = {
        "input_tokens": 0,
        "cached_tokens": 0,
        "cache_write_tokens": 0,
        "output_tokens": 0,
        "reasoning_tokens": 0,
    }
    fallback_text = ""
    thread_id: str | None = None

    for line in (stdout_jsonl or "").splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            ev = json.loads(line)
        except ValueError:
            continue
        if not isinstance(ev, dict):
            continue

        ev_type = ev.get("type")
        if ev_type == "thread.started" and isinstance(ev.get("thread_id"), str):
            thread_id = ev["thread_id"]

        if ev_type == "error" or (ev_type == "turn.failed"):
            err = ev.get("error") or {}
            msg = err.get("message") if isinstance(err, dict) else str(err or ev.get("message") or "")
            if msg:
                raise CliRunError(msg, rate_limited=bool(_RATE_LIMIT_RE.search(msg)))

        if ev_type == "item.completed":
            item = ev.get("item") or {}
            if isinstance(item, dict) and item.get("type") == "agent_message" and isinstance(item.get("text"), str):
                fallback_text = item["text"]

        u = ev.get("usage")
        if isinstance(u, dict):
            in_tok = int(u.get("input_tokens") or 0)
            cached = int(
                u.get("cached_input_tokens")
                or u.get("cached_tokens")
                or (u.get("input_tokens_details") or {}).get("cached_tokens")
                or 0
            )
            out_tok = int(u.get("output_tokens") or 0)
            rsn_tok = int(u.get("reasoning_output_tokens") or u.get("reasoning_tokens") or 0)
            # In codex exec JSONL, turn.completed carries the latest cumulative usage for the thread.
            usage = {
                "input_tokens": in_tok,
                "cached_tokens": cached,
                "cache_write_tokens": 0,
                "output_tokens": out_tok,
                "reasoning_tokens": rsn_tok,
            }

    translations = _extract_translations(last_message_text) or _extract_translations(fallback_text)
    if translations is None:
        raise CliRunError("Codex response did not contain valid JSON {'translations': [...]}.")
    return translations, usage, thread_id


def compute_usage_delta(cum_usage: dict, prev_cum_usage: dict | None) -> dict:
    """Convert cumulative Codex thread usage into per-turn delta counts."""
    if not prev_cum_usage:
        return dict(cum_usage)
    delta: dict[str, int] = {}
    for k, val in cum_usage.items():
        cur = int(val or 0)
        prev = int(prev_cum_usage.get(k) or 0)
        delta[k] = cur - prev if cur >= prev else cur
    return delta


def default_session_path(results_path: Path) -> Path:
    name = results_path.name
    stem = name[: -len(".results.jsonl")] if name.endswith(".results.jsonl") else results_path.stem
    return results_path.with_name(f"{stem}.session.json")


def parse_claude_output(stdout_json: str) -> tuple[list[str], dict]:
    """Extract translations and prompt-cache usage from ``claude -p --output-format json``."""
    data = _strip_json_payload(stdout_json)
    if not isinstance(data, dict):
        raise CliRunError("Claude CLI did not return a JSON envelope.")
    if data.get("is_error"):
        msg = str(data.get("result") or "Claude CLI reported an error.")
        raise CliRunError(msg, rate_limited=bool(_RATE_LIMIT_RE.search(msg)))

    raw_usage = data.get("usage") or {}
    uncached_in = int(raw_usage.get("input_tokens") or 0)
    cache_read = int(raw_usage.get("cache_read_input_tokens") or 0)
    cache_write = int(raw_usage.get("cache_creation_input_tokens") or 0)
    out_tok = int(raw_usage.get("output_tokens") or 0)
    usage = {
        # Normalize input_tokens to total prompt tokens so cache hit% compares cleanly across CLIs.
        "input_tokens": uncached_in + cache_read + cache_write,
        "cached_tokens": cache_read,
        "cache_write_tokens": cache_write,
        "output_tokens": out_tok,
        "reasoning_tokens": 0,
    }

    translations = _extract_translations(data.get("structured_output")) or _extract_translations(
        data.get("result")
    )
    if translations is None:
        raise CliRunError("Claude response did not contain valid JSON {'translations': [...]}.")
    return translations, usage


def parse_agy_output(stdout_json: str) -> tuple[list[str], dict]:
    """Extract translations and token/cache usage from ``agy -p --output-format json``."""
    data = _strip_json_payload(stdout_json)
    if not isinstance(data, dict):
        raise CliRunError("Agy CLI did not return a JSON envelope.")
    status = str(data.get("status") or "").upper()
    if status and status != "SUCCESS":
        msg = str(data.get("error") or data.get("response") or f"Agy status={status}")
        raise CliRunError(msg, rate_limited=bool(_RATE_LIMIT_RE.search(msg)))

    raw_usage = data.get("usage") or {}
    usage = {
        "input_tokens": int(raw_usage.get("input_tokens") or 0),
        "cached_tokens": int(raw_usage.get("cache_read_tokens") or 0),
        "cache_write_tokens": 0,
        "output_tokens": int(raw_usage.get("output_tokens") or 0),
        "reasoning_tokens": int(raw_usage.get("thinking_tokens") or 0),
    }
    translations = _extract_translations(data.get("structured_output")) or _extract_translations(
        data.get("response")
    )
    if translations is None:
        raise CliRunError("Agy response did not contain valid JSON {'translations': [...]}.")
    return translations, usage


def load_completed_results(
    results_path: Path,
    *,
    cli: str,
    model: str,
) -> dict[str, dict]:
    """Read local JSONL checkpoint entries matching the current (chunk_id, chunk_hash, cli, model)."""
    completed: dict[str, dict] = {}
    if not results_path.is_file():
        return completed
    for raw in results_path.read_text(encoding="utf-8").splitlines():
        if not raw.strip():
            continue
        try:
            rec = json.loads(raw)
        except ValueError:
            continue
        if not isinstance(rec, dict):
            continue
        if rec.get("cli") != cli or rec.get("model") != model:
            continue
        cid = rec.get("chunk_id")
        chash = rec.get("chunk_hash")
        translations = rec.get("translations")
        if cid and chash and isinstance(translations, list):
            completed[f"{cid}::{chash}"] = rec
    return completed


def _ensure_scratch_env(scratch_dir: Path) -> Path:
    scratch_dir.mkdir(parents=True, exist_ok=True, mode=0o700)
    try:
        os.chmod(scratch_dir, 0o700)
    except OSError:
        pass
    schema_path = scratch_dir / "translation_schema.json"
    if not schema_path.is_file() or schema_path.read_text(encoding="utf-8") != SCHEMA_JSON:
        schema_path.write_text(SCHEMA_JSON, encoding="utf-8")
    return schema_path


def _run_subprocess(
    cmd: list[str],
    *,
    cwd: Path,
    stdin_text: str | None,
    timeout: int,
) -> subprocess.CompletedProcess[str]:
    try:
        return subprocess.run(
            cmd,
            cwd=str(cwd),
            input=stdin_text,
            capture_output=True,
            text=True,
            timeout=timeout,
        )
    except subprocess.TimeoutExpired as exc:
        raise CliRunError(f"CLI call timed out after {timeout}s.") from exc
    except FileNotFoundError as exc:
        raise CliRunError(f"CLI binary not found: {cmd[0]}") from exc


def _load_session_state(
    session_path: Path,
    *,
    cli: str,
    model: str,
    prefix_sha: str,
    resume_window: int,
) -> dict:
    empty = {"session_id": None, "turns": 0, "cum_usage": None}
    if cli != "codex" or not session_path.is_file():
        return empty
    try:
        data = json.loads(session_path.read_text(encoding="utf-8"))
    except ValueError:
        return empty
    if not isinstance(data, dict):
        return empty
    if data.get("cli") != cli or data.get("model") != model or data.get("prefix_sha") != prefix_sha:
        return empty
    sid = data.get("session_id")
    turns = int(data.get("turns") or 0)
    if not sid or (resume_window > 0 and turns >= resume_window):
        return empty
    return {"session_id": sid, "turns": turns, "cum_usage": data.get("cum_usage")}


def _save_session_state(
    session_path: Path,
    *,
    cli: str,
    model: str,
    prefix_sha: str,
    state: dict,
) -> None:
    if cli != "codex":
        return
    if not state.get("session_id"):
        session_path.unlink(missing_ok=True)
        return
    payload = {
        "cli": cli,
        "model": model,
        "prefix_sha": prefix_sha,
        "session_id": state["session_id"],
        "turns": state["turns"],
        "cum_usage": state["cum_usage"],
        "updated_at": datetime.now(UTC).isoformat(),
    }
    session_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")


def invoke_cli_chunk(
    *,
    cli: str,
    model: str,
    static_system_prompt: str,
    locale_code: str,
    chunk: dict,
    scratch_dir: Path,
    schema_path: Path,
    timeout: int,
    reasoning_effort: str,
    session_state: dict | None = None,
    disable_codex_tools: bool = True,
) -> tuple[list[str], dict]:
    """Execute one chunk on ``codex`` (via session ``resume``), ``claude``, or ``agy``."""
    user_prompt = build_chunk_user_prompt(locale_code, chunk["items"])
    expected_len = len(chunk["items"])

    if cli == "codex":
        with tempfile.NamedTemporaryFile(
            prefix="codex_out_", suffix=".json", dir=str(scratch_dir), delete=False
        ) as tf:
            out_path = Path(tf.name)
        try:
            active_sid = (session_state or {}).get("session_id")
            disable_flags = (
                [arg for feat in _CODEX_DISABLED_FEATURES for arg in ("--disable", feat)]
                if disable_codex_tools
                else []
            )
            if active_sid:
                stdin_text = user_prompt
                cmd = [
                    "codex",
                    "exec",
                    "resume",
                    str(active_sid),
                    "-",
                    "-m",
                    model,
                    *disable_flags,
                    "--output-schema",
                    str(schema_path),
                    "-o",
                    str(out_path),
                    "--json",
                    "--skip-git-repo-check",
                    "--ignore-user-config",
                    "--ignore-rules",
                    "-c",
                    f'model_reasoning_effort="{reasoning_effort}"',
                ]
            else:
                stdin_text = f"{static_system_prompt}\n\n---\n\n{user_prompt}"
                cmd = [
                    "codex",
                    "exec",
                    "-",
                    "-m",
                    model,
                    *disable_flags,
                    "--output-schema",
                    str(schema_path),
                    "-o",
                    str(out_path),
                    "--json",
                    "--sandbox",
                    "read-only",
                    "--skip-git-repo-check",
                    "--ignore-user-config",
                    "--ignore-rules",
                    "-C",
                    str(scratch_dir),
                    "-c",
                    f'model_reasoning_effort="{reasoning_effort}"',
                ]
            proc = _run_subprocess(cmd, cwd=scratch_dir, stdin_text=stdin_text, timeout=timeout)
            last_msg = out_path.read_text(encoding="utf-8") if out_path.is_file() else ""
            if proc.returncode != 0 and not last_msg.strip():
                combined = f"{proc.stderr}\n{proc.stdout}".strip()
                raise CliRunError(
                    combined[-500:] or f"codex exited with code {proc.returncode}",
                    rate_limited=bool(_RATE_LIMIT_RE.search(combined)),
                )
            translations, cum_usage, new_tid = parse_codex_output(proc.stdout, last_msg)
            prev_cum = (session_state or {}).get("cum_usage") if active_sid else None
            usage = compute_usage_delta(cum_usage, prev_cum)
            if session_state is not None:
                session_state["session_id"] = new_tid or active_sid
                session_state["turns"] = (session_state.get("turns") or 0) + 1 if active_sid else 1
                session_state["cum_usage"] = cum_usage
                if session_state.get("session_id"):
                    usage["session_id"] = session_state["session_id"]
                    usage["session_turn"] = session_state["turns"]
        finally:
            out_path.unlink(missing_ok=True)

    elif cli == "claude":
        cmd = [
            "claude",
            "-p",
            "--model",
            model,
            "--output-format",
            "json",
            "--json-schema",
            SCHEMA_JSON,
            "--tools",
            "",
            "--no-session-persistence",
            "--exclude-dynamic-system-prompt-sections",
            "--system-prompt",
            static_system_prompt,
        ]
        if reasoning_effort in ("low", "medium", "high", "xhigh", "max"):
            cmd.extend(["--effort", reasoning_effort])
        proc = _run_subprocess(cmd, cwd=scratch_dir, stdin_text=user_prompt, timeout=timeout)
        if proc.returncode != 0 and not proc.stdout.strip():
            combined = f"{proc.stderr}\n{proc.stdout}".strip()
            raise CliRunError(
                combined[-500:] or f"claude exited with code {proc.returncode}",
                rate_limited=bool(_RATE_LIMIT_RE.search(combined)),
            )
        translations, usage = parse_claude_output(proc.stdout)

    elif cli == "agy":
        full_prompt = f"{static_system_prompt}\n\n---\n\n{user_prompt}"
        cmd = [
            "agy",
            "-p",
            full_prompt,
            "--model",
            model,
            "--output-format",
            "json",
            "--json-schema",
            str(schema_path),
            "--disable-slash-commands",
            "--effort",
            reasoning_effort,
        ]
        proc = _run_subprocess(cmd, cwd=scratch_dir, stdin_text=None, timeout=timeout)
        if proc.returncode != 0 and not proc.stdout.strip():
            combined = f"{proc.stderr}\n{proc.stdout}".strip()
            raise CliRunError(
                combined[-500:] or f"agy exited with code {proc.returncode}",
                rate_limited=bool(_RATE_LIMIT_RE.search(combined)),
            )
        translations, usage = parse_agy_output(proc.stdout)

    else:
        raise CliRunError(f"Unsupported CLI: {cli}")

    if len(translations) != expected_len:
        raise CliRunError(
            f"Count mismatch for {chunk['chunk_id']}: expected {expected_len}, got {len(translations)}."
        )
    return translations, usage


def _format_hit_pct(usage: dict) -> str:
    inp = int(usage.get("input_tokens") or 0)
    cached = int(usage.get("cached_tokens") or 0)
    if inp <= 0:
        return "n/a"
    return f"{(cached / inp) * 100:.1f}%"


def _build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        description="Run a DigitVA CLI proposal pack on host Mac with prompt caching + JSONL resume."
    )
    p.add_argument("pack_path", type=Path, help="Path to *_pack.json exported by Flask CLI.")
    p.add_argument("--cli", choices=("codex", "claude", "agy"), default=None, help="Override CLI from pack.")
    p.add_argument("--model", default=None, help="Override model from pack.")
    p.add_argument("--results", type=Path, default=None, help="Override output JSONL path.")
    p.add_argument("--limit", type=int, default=None, help="Process at most N pending chunks then stop.")
    p.add_argument("--chunk-ids", default="", help="Comma-separated chunk_id filter.")
    p.add_argument("--timeout", type=int, default=180, help="Per-chunk CLI timeout in seconds (default 180).")
    p.add_argument("--max-retries", type=int, default=2, help="Retries for non-quota chunk failures (default 2).")
    p.add_argument(
        "--pause-seconds",
        type=float,
        default=0.2,
        help="Short pause between chunks (default 0.2s; keeps prompt cache warm).",
    )
    p.add_argument(
        "--reasoning-effort",
        default="low",
        help="Reasoning effort passed to codex/claude/agy (default low).",
    )
    p.add_argument(
        "--resume-window",
        type=int,
        default=0,
        help="Optional Codex session rollover after N chunks (default 0: single session per locale).",
    )
    p.add_argument(
        "--keep-codex-tools",
        action="store_true",
        help="Keep built-in Codex tool features enabled instead of disabling unused tools.",
    )
    p.add_argument("--scratch-cwd", type=Path, default=DEFAULT_SCRATCH_CWD, help="Fixed empty cwd for cache stability.")
    p.add_argument("--reset-cache", action="store_true", help="Delete existing results JSONL and session state.")
    p.add_argument("--dry-run", action="store_true", help="Print plan & local cache hit counts without running CLI.")
    return p


def main(argv: list[str] | None = None) -> int:
    args = _build_parser().parse_args(argv)
    pack_path: Path = args.pack_path
    if not pack_path.is_file():
        print(f"ERROR: Pack file not found: {pack_path}", file=sys.stderr)
        return 1

    pack = json.loads(pack_path.read_text(encoding="utf-8"))
    if int(pack.get("format_version") or 0) != 1:
        print("ERROR: Unsupported pack format_version.", file=sys.stderr)
        return 1

    cli = (args.cli or pack["cli"]).strip().lower()
    model = (args.model or pack["model"]).strip()
    locale_code = pack["locale_code"]
    static_prompt = pack["static_system_prompt"]
    results_path = args.results or default_results_path(pack_path)
    session_path = default_session_path(results_path)

    if args.reset_cache:
        results_path.unlink(missing_ok=True)
        session_path.unlink(missing_ok=True)

    all_chunks: list[dict] = pack.get("chunks") or []
    wanted_ids = {s.strip() for s in args.chunk_ids.split(",") if s.strip()}
    selected_chunks = [c for c in all_chunks if (not wanted_ids or c["chunk_id"] in wanted_ids)]

    completed = load_completed_results(results_path, cli=cli, model=model)
    cached_local_count = sum(
        1 for c in selected_chunks if f"{c['chunk_id']}::{c['chunk_hash']}" in completed
    )
    pending = [
        c for c in selected_chunks if f"{c['chunk_id']}::{c['chunk_hash']}" not in completed
    ]
    if args.limit is not None:
        pending = pending[: max(0, args.limit)]

    static_hash = hashlib.sha256(static_prompt.encode("utf-8")).hexdigest()[:12]
    print(
        f"[{pack['instrument_code']}/{locale_code}] cli={cli} model={model} "
        f"total_chunks={len(selected_chunks)} cached_local={cached_local_count} "
        f"to_run={len(pending)} prefix_sha={static_hash} -> {results_path}"
    )
    if args.dry_run or not pending:
        return 0

    results_path.parent.mkdir(parents=True, exist_ok=True)
    schema_path = _ensure_scratch_env(args.scratch_cwd)
    session_state = _load_session_state(
        session_path,
        cli=cli,
        model=model,
        prefix_sha=static_hash,
        resume_window=args.resume_window,
    )

    totals = {"input": 0, "cached": 0, "cache_write": 0, "output": 0, "reasoning": 0}
    ran_ok = 0

    with results_path.open("a", encoding="utf-8") as fh:
        for idx, chunk in enumerate(pending, start=1):
            cid = chunk["chunk_id"]
            last_err: CliRunError | None = None
            t0 = time.monotonic()

            if cli == "codex" and args.resume_window > 0 and (session_state.get("turns") or 0) >= args.resume_window:
                session_state = {"session_id": None, "turns": 0, "cum_usage": None}
                _save_session_state(
                    session_path, cli=cli, model=model, prefix_sha=static_hash, state=session_state
                )

            for attempt in range(1, args.max_retries + 2):
                try:
                    translations, usage = invoke_cli_chunk(
                        cli=cli,
                        model=model,
                        static_system_prompt=static_prompt,
                        locale_code=locale_code,
                        chunk=chunk,
                        scratch_dir=args.scratch_cwd,
                        schema_path=schema_path,
                        timeout=args.timeout,
                        reasoning_effort=args.reasoning_effort,
                        session_state=session_state if cli == "codex" else None,
                        disable_codex_tools=not args.keep_codex_tools,
                    )
                    last_err = None
                    break
                except CliRunError as exc:
                    last_err = exc
                    if exc.rate_limited:
                        break
                    # If resuming a stale/expired Codex session failed, roll back cleanly to a fresh session.
                    if cli == "codex" and session_state.get("session_id"):
                        session_state = {"session_id": None, "turns": 0, "cum_usage": None}
                    if attempt <= args.max_retries:
                        time.sleep(1.5 * attempt)

            if last_err is not None:
                if last_err.rate_limited:
                    _save_session_state(
                        session_path, cli=cli, model=model, prefix_sha=static_hash, state=session_state
                    )
                    print(
                        f"\nSTOPPED (rate/quota limit) on {cid}: {last_err}\n"
                        f"Progress saved in {results_path}. Resume with:\n"
                        f"  python3 scripts/run-cli-proposals.py {pack_path} --cli {cli} --model {model}",
                        file=sys.stderr,
                    )
                    return 2
                print(f"FAIL [{idx}/{len(pending)}] {cid}: {last_err}", file=sys.stderr)
                continue

            _save_session_state(
                session_path, cli=cli, model=model, prefix_sha=static_hash, state=session_state
            )
            elapsed = time.monotonic() - t0
            record = {
                "chunk_id": cid,
                "chunk_hash": chunk["chunk_hash"],
                "cli": cli,
                "provider": pack.get("provider"),
                "model": model,
                "locale_code": locale_code,
                "translations": translations,
                "usage": usage,
                "duration_seconds": round(elapsed, 2),
                "completed_at": datetime.now(UTC).isoformat(),
            }
            fh.write(json.dumps(record, ensure_ascii=False) + "\n")
            fh.flush()
            os.fsync(fh.fileno())
            ran_ok += 1

            totals["input"] += int(usage.get("input_tokens") or 0)
            totals["cached"] += int(usage.get("cached_tokens") or 0)
            totals["cache_write"] += int(usage.get("cache_write_tokens") or 0)
            totals["output"] += int(usage.get("output_tokens") or 0)
            totals["reasoning"] += int(usage.get("reasoning_tokens") or 0)

            hit_str = _format_hit_pct(usage)
            sid_tag = (
                f" | sid={str(usage['session_id'])[:8]} t{usage['session_turn']}/{args.resume_window or 'inf'}"
                if usage.get("session_id")
                else ""
            )
            print(
                f"OK [{idx}/{len(pending)}] {cid} ({len(translations)} items, {elapsed:.1f}s) | "
                f"in={usage['input_tokens']} cached={usage['cached_tokens']} ({hit_str}) "
                f"write={usage.get('cache_write_tokens', 0)} out={usage['output_tokens']} "
                f"rsn={usage.get('reasoning_tokens', 0)}{sid_tag}"
            )
            if idx >= 2 and usage.get("input_tokens", 0) > 0 and usage.get("cached_tokens", 0) == 0:
                print(
                    f"WARNING: chunk {idx} ({cid}) reported cached_tokens=0 despite static prefix.",
                    file=sys.stderr,
                )

            if args.pause_seconds > 0 and idx < len(pending):
                time.sleep(args.pause_seconds)

    overall_hit = f"{(totals['cached'] / totals['input']) * 100:.1f}%" if totals["input"] else "n/a"
    print(
        f"\nSUMMARY: ran_ok={ran_ok}/{len(pending)} "
        f"tokens_in={totals['input']} cached={totals['cached']} ({overall_hit}) "
        f"cache_write={totals['cache_write']} tokens_out={totals['output']} rsn={totals['reasoning']}"
    )
    return 0 if ran_ok == len(pending) else 1


if __name__ == "__main__":
    raise SystemExit(main())
