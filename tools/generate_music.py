#!/usr/bin/env python3
"""Stage 005 background-music generation via fal.ai — model-agnostic.

Generates an instrumental bed near the final runtime, then fit_audio.sh trims it
to the exact length with a fade. Sends `prompt` plus only the OPTIONAL params you
pass (notably `--duration`), so any fal music/audio model works via `--model`.

Video/audio gen is slow, so this uses fal's QUEUE API (submit -> poll -> fetch).

Auth: FAL_KEY env var, else a .fal_key file at the repo root.

  uv run tools/generate_music.py \
    --prompt "calm minimal corporate underscore, soft synth pads, no drum build" \
    --duration 60 \
    --output work/how-dns-works/05-audio/music.mp3

Model menu (verify endpoints before first use — see reference/fal-generation.md):
  cassetteai/music-generator | fal-ai/stable-audio | fal-ai/minimax-music
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

DEFAULT_MODEL = "cassetteai/music-generator"
QUEUE_BASE = "https://queue.fal.run"
KEY_FILE_NAME = ".fal_key"


def repo_root() -> Path:
    return Path(__file__).resolve().parent.parent


def load_api_key() -> str:
    key = os.environ.get("FAL_KEY", "").strip()
    if key:
        return key
    key_path = repo_root() / KEY_FILE_NAME
    if key_path.is_file():
        key = key_path.read_text(encoding="utf-8-sig").strip()
        if key:
            return key
    raise SystemExit(f"No fal.ai API key found. Set FAL_KEY or write the key to {key_path}.")


def auth_headers(api_key: str) -> dict:
    return {"Authorization": f"Key {api_key}", "Content-Type": "application/json",
            "Accept": "application/json"}


def http_json(url: str, api_key: str, data: bytes | None = None, timeout: int = 120) -> dict:
    request = urllib.request.Request(
        url, data=data, method="POST" if data is not None else "GET", headers=auth_headers(api_key))
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            return json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", "replace")
        raise SystemExit(f"fal.ai request failed ({exc.code}) at {url}: {detail[:1500]}")
    except urllib.error.URLError as exc:
        raise SystemExit(f"Could not reach fal.ai: {exc.reason}")


def status_and_result_urls(model: str, submit_response: dict) -> tuple[str, str]:
    status_url = submit_response.get("status_url")
    response_url = submit_response.get("response_url")
    if status_url and response_url:
        return status_url, response_url
    request_id = submit_response.get("request_id")
    if not request_id:
        raise SystemExit("fal queue submit returned no request_id:\n" + json.dumps(submit_response, indent=2)[:2000])
    base = f"{QUEUE_BASE}/{model.strip('/')}/requests/{request_id}"
    return f"{base}/status", base


def poll_until_done(status_url: str, api_key: str, poll_secs: int, max_wait: int) -> None:
    waited = 0
    while True:
        state = http_json(status_url, api_key).get("status")
        if state == "COMPLETED":
            return
        if state in ("FAILED", "ERROR", "CANCELLED"):
            raise SystemExit(f"fal music job failed (status {state}).")
        if waited >= max_wait:
            raise SystemExit(f"Timed out after {max_wait}s (status {state}).")
        print(f"  ...{state or 'IN_QUEUE'} ({waited}s)", file=sys.stderr)
        time.sleep(poll_secs)
        waited += poll_secs


def extract_audio_url(result: dict) -> str:
    """fal audio responses vary: audio/audio_url/audio_file, dict-with-url or str."""
    for key in ("audio", "audio_url", "audio_file", "output"):
        val = result.get(key)
        if isinstance(val, dict) and val.get("url"):
            return val["url"]
        if isinstance(val, str) and val.startswith("http"):
            return val
    for key in ("audios", "outputs"):
        val = result.get(key)
        if isinstance(val, list) and val and isinstance(val[0], dict) and val[0].get("url"):
            return val[0]["url"]
    raise SystemExit("No audio URL in fal response:\n" + json.dumps(result, indent=2)[:2000])


def download(url: str, dest: Path, timeout: int) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    with urllib.request.urlopen(url, timeout=timeout) as response:
        dest.write_bytes(response.read())


def main() -> None:
    p = argparse.ArgumentParser(description="Generate a background-music bed via fal.ai (model-agnostic).")
    p.add_argument("--prompt", help="Text description of the music.")
    p.add_argument("--prompt-file")
    p.add_argument("--output", required=True)
    p.add_argument("--model", default=DEFAULT_MODEL, help=f"fal model id (default {DEFAULT_MODEL}).")
    p.add_argument("--duration", type=float, help="Target seconds (sent if provided).")
    p.add_argument("--seed", type=int)
    p.add_argument("--param", action="append", default=[], help="Extra field key=value (JSON when possible). Repeatable.")
    p.add_argument("--poll-secs", type=int, default=8)
    p.add_argument("--max-wait", type=int, default=600)
    p.add_argument("--timeout", type=int, default=300)
    args = p.parse_args()

    if args.prompt_file:
        prompt = Path(args.prompt_file).read_text(encoding="utf-8").strip()
    elif args.prompt:
        prompt = args.prompt
    else:
        raise SystemExit("Provide --prompt or --prompt-file.")

    payload: dict = {"prompt": prompt}
    if args.duration is not None:
        # Different models name this differently; send the common ones.
        payload["duration"] = args.duration
        payload["seconds_total"] = args.duration
    if args.seed is not None:
        payload["seed"] = args.seed
    for raw in args.param:
        if "=" not in raw:
            raise SystemExit(f"--param must be key=value: {raw}")
        key, value = raw.split("=", 1)
        try:
            payload[key.strip()] = json.loads(value)
        except json.JSONDecodeError:
            payload[key.strip()] = value

    api_key = load_api_key()
    print(f"Submitting to {args.model} ...", file=sys.stderr)
    submit = http_json(f"{QUEUE_BASE}/{args.model.strip('/')}", api_key,
                       data=json.dumps(payload).encode("utf-8"))
    status_url, response_url = status_and_result_urls(args.model, submit)
    print("Queued. Polling...", file=sys.stderr)
    poll_until_done(status_url, api_key, args.poll_secs, args.max_wait)
    url = extract_audio_url(http_json(response_url, api_key))
    download(url, Path(args.output), args.timeout)
    print(f"Saved {args.output}", file=sys.stderr)
    print(args.output)


if __name__ == "__main__":
    main()
