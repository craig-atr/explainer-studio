#!/usr/bin/env python3
"""Validate a project's produced visuals against the target aspect/size.

Checks every rendered/generated asset in work/<project>/04-visuals/ — scene MP4s
(via ffprobe) and stills (PNG header, standard library) — against the target
16:9 / 1920x1080 and reports caveats to fold into the shot list. Run before
assembly.

  uv run tools/validate_visuals.py --project how-dns-works
  uv run tools/validate_visuals.py --project how-dns-works --aspect 16:9

Deterministic; needs ffprobe on PATH (or the scoop shim) for the MP4 checks.
"""

from __future__ import annotations

import argparse
import shutil
import struct
import subprocess
from pathlib import Path


def repo_root() -> Path:
    return Path(__file__).resolve().parent.parent


def find_ffprobe() -> str | None:
    exe = shutil.which("ffprobe")
    if exe:
        return exe
    fallback = Path.home() / "scoop" / "shims" / "ffprobe.exe"
    return str(fallback) if fallback.is_file() else None


def png_size(path: Path):
    try:
        with path.open("rb") as fh:
            if fh.read(8) != b"\x89PNG\r\n\x1a\n":
                return None
            fh.read(4)
            if fh.read(4) != b"IHDR":
                return None
            return struct.unpack(">II", fh.read(8))
    except OSError:
        return None


def mp4_size(path: Path, ffprobe: str | None):
    if not ffprobe:
        return None
    try:
        out = subprocess.run(
            [ffprobe, "-v", "error", "-select_streams", "v:0",
             "-show_entries", "stream=width,height", "-of", "csv=p=0", str(path)],
            capture_output=True, text=True)
        if out.returncode != 0 or "," not in out.stdout:
            return None
        w, h = out.stdout.strip().split(",")[:2]
        return int(w), int(h)
    except (OSError, ValueError):
        return None


def aspect_ok(w: int, h: int, target: tuple[int, int], tol: float = 0.02) -> bool:
    want, have = target[0] / target[1], w / h
    return abs(have - want) / want <= tol


def main() -> None:
    p = argparse.ArgumentParser(description="Validate produced visuals against the target aspect/size.")
    p.add_argument("--project", required=True)
    p.add_argument("--aspect", default="16:9")
    args = p.parse_args()

    root = repo_root()
    vis = root / "work" / args.project / "04-visuals"
    if not vis.is_dir():
        raise SystemExit(f"No visuals folder: {vis}")

    tw, th = (int(x) for x in args.aspect.split(":"))
    target = (tw, th)
    ideal = (1920, 1080) if args.aspect == "16:9" else None
    ffprobe = find_ffprobe()
    if not ffprobe:
        print("Note: ffprobe not found — MP4 dimension checks skipped.\n")

    clips = sorted(vis.glob("scene-*.mp4"))
    stills = sorted(vis.glob("*.png"))
    print(f"Project: {args.project}   target {args.aspect}")
    print(f"Visuals: {vis}")
    print(f"Scenes: {len(clips)} clip(s), {len(stills)} still(s)\n")

    caveats: list[str] = []

    def check(name, size):
        if size is None:
            print(f"  {name}: unreadable")
            caveats.append(f"{name}: unreadable")
            return
        w, h = size
        ok = aspect_ok(w, h, target)
        exact = ideal and (w, h) == ideal
        flag = "OK" if ok else "WRONG ASPECT"
        note = " (exact 1920x1080)" if exact else ""
        print(f"  {name}: {w}x{h} -> {flag}{note}")
        if not ok:
            caveats.append(f"{name}: {w}x{h} is not {args.aspect} — re-render/regenerate")
        elif ideal and not exact:
            caveats.append(f"{name}: {w}x{h} (right aspect, not exactly 1920x1080 — assembler will scale)")

    for c in clips:
        check(c.name, mp4_size(c, ffprobe))
    for s in stills:
        check(s.name, png_size(s))

    print()
    if caveats:
        print("Caveats to note in shot-list.md:")
        for c in caveats:
            print(f"  - {c}")
    else:
        print("No size caveats. All visuals match the target aspect.")


if __name__ == "__main__":
    main()
