#!/usr/bin/env python3
"""Code-animation renderer (stage 004, CODE_ANIM scenes) — FREE, no fal.ai.

Renders an explainer scene from a small JSON spec to a 1920x1080 / 30 fps silent
MP4 using ffmpeg only. This is the default producer for text, titles, bullet
builds, lower-thirds, animated backgrounds, and Ken-Burns motion over a still —
i.e. most explainer scenes — at zero generation cost. Audio (VO + music) is added
later in stage 006 assembly, so scenes render silent.

  uv run tools/render_scene.py \
    --spec work/how-dns-works/04-visuals/specs/scene-01.json \
    --output work/how-dns-works/04-visuals/scene-01.mp4

Optionally merge a code-native style's defaults (palette, fonts) under the spec:

  ... --style styles/clean-motion-graphics.style.json

Spec kinds (see reference/code-animation.md for the full schema):
  background | title | bullets | kinetic | lower_third | image

Only ffmpeg + the standard library are required. Windows/msys colon-in-path
issues with drawtext are handled by rendering from a temp dir with a bare font
filename and textfiles.
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

W_DEFAULT, H_DEFAULT, FPS_DEFAULT = 1920, 1080, 30

# Reasonable defaults; a --style JSON or the spec can override any of these.
STYLE_DEFAULTS = {
    "bg": "#0E1116",
    "fg": "#FFFFFF",
    "muted": "#9AA4B2",
    "accent": "#3DDC97",
    "font": None,          # resolved by find_font() if not set
    "title_size": 96,
    "subtitle_size": 48,
    "body_size": 54,
    "heading_size": 64,
    "lower_title_size": 60,
    "lower_sub_size": 40,
    "margin": 0.06,        # title-safe margin fraction
    "fade": 0.4,           # default fade-in seconds
}

FONT_CANDIDATES = [
    os.environ.get("EXPLAINER_FONT", ""),
    "/c/Windows/Fonts/arialbd.ttf",
    "C:/Windows/Fonts/arialbd.ttf",
    "C:\\Windows\\Fonts\\arialbd.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/Library/Fonts/Arial Bold.ttf",
    "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
]


def find_ffmpeg() -> str:
    exe = shutil.which("ffmpeg")
    if exe:
        return exe
    fallback = Path.home() / "scoop" / "shims" / "ffmpeg.exe"
    if fallback.is_file():
        return str(fallback)
    raise SystemExit("ffmpeg not found. Install it (scoop install ffmpeg) and retry.")


def find_font(explicit: str | None) -> Path:
    for cand in ([explicit] if explicit else []) + FONT_CANDIDATES:
        if cand and Path(cand).is_file():
            return Path(cand)
    raise SystemExit(
        "No usable .ttf font found. Pass --font PATH or set EXPLAINER_FONT / a "
        "'font' field in the style or spec."
    )


def load_json(path: str) -> dict:
    return json.loads(Path(path).read_text(encoding="utf-8-sig"))


def merge(*layers: dict) -> dict:
    out: dict = {}
    for layer in layers:
        if layer:
            out.update({k: v for k, v in layer.items() if v is not None})
    return out


def esc_color(c: str) -> str:
    """#RRGGBB -> 0xRRGGBB for ffmpeg color sources/filters."""
    c = str(c).strip()
    if c.startswith("#"):
        return "0x" + c[1:]
    return c


def fade_alpha(start: float, dur: float, fin: float, fout: float | None) -> str:
    """drawtext alpha expression: fade in over `fin`, optional fade out `fout`
    ending at start+dur. Persists fully lit in between."""
    inpart = f"min(1,max(0,(t-{start:.3f})/{max(fin,0.001):.3f}))"
    if fout and fout > 0:
        end = start + dur
        outpart = f"min(1,max(0,({end:.3f}-t)/{fout:.3f}))"
        return f"{inpart}*{outpart}"
    return inpart


class Builder:
    """Accumulates drawtext/overlay filters and the textfiles they reference."""

    def __init__(self, workdir: Path, font_name: str):
        self.workdir = workdir
        self.font = font_name
        self.filters: list[str] = []
        self._n = 0

    def _textfile(self, text: str) -> str:
        name = f"t{self._n}.txt"
        self._n += 1
        # spec uses "|" for line breaks; drawtext renders newlines in a textfile.
        (self.workdir / name).write_text(text.replace("|", "\n"), encoding="utf-8")
        return name

    def text(self, text, *, size, color, x, y, start, dur, fin, fout=None,
             line_spacing=None, borderw=0, bordercolor="black"):
        tf = self._textfile(str(text))
        alpha = fade_alpha(start, dur, fin, fout)
        parts = [
            f"drawtext=fontfile={self.font}",
            f"textfile={tf}",
            f"fontcolor={esc_color(color)}",
            f"fontsize={int(size)}",
            f"x='{x}'",
            f"y='{y}'",
            f"alpha='{alpha}'",
        ]
        if line_spacing is not None:
            parts.append(f"line_spacing={int(line_spacing)}")
        if borderw:
            parts.append(f"borderw={int(borderw)}:bordercolor={esc_color(bordercolor)}")
        self.filters.append(":".join(parts))

    def box(self, x, y, w, h, color, start, dur, fin, fout=None):
        # drawbox has no alpha ramp; approximate by enabling between times.
        end = start + dur
        self.filters.append(
            f"drawbox=x={x}:y={y}:w={w}:h={h}:color={esc_color(color)}@0.9:t=fill:"
            f"enable='between(t,{start:.3f},{end:.3f})'"
        )

    def graph(self) -> str:
        return ",".join(self.filters) if self.filters else "null"


def build_background_source(spec: dict, W: int, H: int, fps: int, dur: float) -> tuple[list[str], str]:
    """Return (ffmpeg input args, label) for the base layer."""
    bg = spec.get("bg", "#0E1116")
    if isinstance(bg, dict) and "gradient" in bg:
        c0, c1 = bg["gradient"][0], bg["gradient"][1]
        speed = float(bg.get("speed", 0.05))
        src = (
            f"gradients=s={W}x{H}:c0={esc_color(c0)}:c1={esc_color(c1)}:"
            f"x0=0:y0=0:x1={W}:y1={H}:speed={speed}:d={dur:.3f}:r={fps}"
        )
        return ["-f", "lavfi", "-i", src], "0:v"
    color = esc_color(bg if isinstance(bg, str) else "#0E1116")
    src = f"color=c={color}:s={W}x{H}:d={dur:.3f}:r={fps}"
    return ["-f", "lavfi", "-i", src], "0:v"


def render(spec: dict, style: dict, out: Path, W: int, H: int, fps: int,
           font_path: Path, dry_run: bool) -> None:
    s = merge(STYLE_DEFAULTS, style, spec)
    kind = s.get("kind")
    dur = float(s.get("duration", 4.0))
    fade = float(s.get("fade", 0.4))
    margin = float(s.get("margin", 0.06))
    fg, muted, accent = s.get("fg"), s.get("muted"), s.get("accent")
    ml = int(W * margin)

    ffmpeg = find_ffmpeg()
    workdir = Path(tempfile.mkdtemp(prefix="rscene_"))
    shutil.copy2(font_path, workdir / "font.ttf")
    b = Builder(workdir, "font.ttf")

    inputs, base = build_background_source(s, W, H, fps, dur)
    extra_maps = ""  # for image overlay label

    if kind == "background":
        pass

    elif kind == "title":
        title = s.get("title", "")
        subtitle = s.get("subtitle")
        # center the block a little above middle if a subtitle exists
        y_title = f"(h-text_h)/2{'-60' if subtitle else ''}"
        rise = 28
        y_expr = f"{y_title}+{rise}*(1-min(1,max(0,(t-0)/{fade:.3f})))"
        b.text(title, size=s["title_size"], color=fg, x="(w-text_w)/2",
               y=y_expr, start=0.0, dur=dur, fin=fade, line_spacing=16)
        if subtitle:
            b.text(subtitle, size=s["subtitle_size"], color=muted, x="(w-text_w)/2",
                   y="(h/2)+60", start=fade * 0.6, dur=dur, fin=fade, line_spacing=12)
        # accent underline bar under the title area
        bar_w = int(W * 0.14)
        b.box((W - bar_w) // 2, int(H * 0.5) + (150 if subtitle else 120),
              bar_w, 8, accent, start=fade * 0.9, dur=dur, fin=fade)

    elif kind == "kinetic":
        lines = s.get("lines") or ([s["text"]] if s.get("text") else [])
        n = max(len(lines), 1)
        # stagger each line; keep them stacked and centered as a block grows
        gap = min(0.7, (dur * 0.6) / n)
        size = s.get("body_size", 72)
        lh = int(size * 1.25)
        total_h = lh * n
        y0 = (H - total_h) // 2
        for i, line in enumerate(lines):
            color = accent if str(line).startswith("*") else fg
            text = str(line).lstrip("*").strip()
            b.text(text, size=size, color=color, x="(w-text_w)/2",
                   y=y0 + i * lh, start=i * gap, dur=dur, fin=fade)

    elif kind == "bullets":
        heading = s.get("heading")
        items = s.get("items", [])
        size = s.get("body_size", 54)
        hsize = s.get("heading_size", 64)
        lh = int(size * 1.7)
        top = int(H * 0.22)
        y = top
        if heading:
            b.text(heading, size=hsize, color=fg, x=ml, y=top,
                   start=0.0, dur=dur, fin=fade)
            b.box(ml, top + int(hsize * 1.25), int(W * 0.10), 6, accent,
                  start=fade * 0.6, dur=dur, fin=fade)
            y = top + int(hsize * 1.9)
        # spread reveals across the first ~70% of the scene
        span = dur * 0.7
        step = span / max(len(items), 1)
        for i, item in enumerate(items):
            start = 0.2 + i * step
            yi = y + i * lh
            # accent bullet marker + item text
            b.text("\u2022", size=size, color=accent, x=ml, y=yi,
                   start=start, dur=dur, fin=fade * 0.7)
            b.text(str(item), size=size, color=fg, x=ml + int(size * 1.1), y=yi,
                   start=start, dur=dur, fin=fade * 0.7)

    elif kind == "lower_third":
        title = s.get("title", "")
        subtitle = s.get("subtitle")
        band_y = int(H * 0.74)
        band_h = int(H * 0.16)
        b.box(0, band_y, W, band_h, s.get("bg", "#0E1116"), start=0.0, dur=dur, fin=fade)
        b.box(ml, band_y + int(band_h * 0.18), 10, int(band_h * 0.64), accent,
              start=0.0, dur=dur, fin=fade)
        b.text(title, size=s["lower_title_size"], color=fg, x=ml + 34,
               y=band_y + int(band_h * 0.20), start=0.1, dur=dur, fin=fade)
        if subtitle:
            b.text(subtitle, size=s["lower_sub_size"], color=muted, x=ml + 34,
                   y=band_y + int(band_h * 0.58), start=0.2, dur=dur, fin=fade)

    elif kind == "image":
        src = s.get("src")
        if not src or not Path(src).is_file():
            shutil.rmtree(workdir, ignore_errors=True)
            raise SystemExit(f"image scene needs an existing 'src': {src}")
        # Ken Burns via zoompan; motion: in|out|left|right
        motion = s.get("motion", "in")
        frames = int(dur * fps)
        z = "min(zoom+0.0009,1.20)" if motion != "out" else "if(eq(on,1),1.20,max(1.001,zoom-0.0009))"
        if motion == "left":
            x_expr, y_expr, z = "iw-iw/zoom-on*2", "ih/2-(ih/zoom/2)", "1.12"
        elif motion == "right":
            x_expr, y_expr, z = "on*2", "ih/2-(ih/zoom/2)", "1.12"
        else:
            x_expr, y_expr = "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)"
        inputs = ["-loop", "1", "-t", f"{dur:.3f}", "-i", src]
        # scale up first so zoompan has resolution to pan into, then zoompan.
        pre = (
            f"[0:v]scale={W*2}:{H*2}:force_original_aspect_ratio=increase,"
            f"crop={W*2}:{H*2},"
            f"zoompan=z='{z}':x='{x_expr}':y='{y_expr}':d={frames}:s={W}x{H}:fps={fps}[bg]"
        )
        caption = s.get("caption")
        if caption:
            b.box(0, int(H * 0.80), W, int(H * 0.20), s.get("bg", "#0E1116"),
                  start=0.0, dur=dur, fin=fade)
            b.text(caption, size=s.get("subtitle_size", 48), color=fg,
                   x="(w-text_w)/2", y=int(H * 0.855), start=0.3, dur=dur, fin=fade)
        graph = f"{pre};[bg]{b.graph()}[v]" if b.filters else f"{pre};[bg]copy[v]"
        run_ffmpeg(ffmpeg, inputs, graph, "[v]", out, fps, workdir, dur, dry_run)
        return

    else:
        shutil.rmtree(workdir, ignore_errors=True)
        raise SystemExit(f"unknown scene kind: {kind!r}")

    graph = f"[{base}]format=rgba,{b.graph()},format=yuv420p[v]"
    run_ffmpeg(ffmpeg, inputs, graph, "[v]", out, fps, workdir, dur, dry_run)


def run_ffmpeg(ffmpeg, inputs, filtergraph, out_label, out, fps, workdir, dur, dry_run):
    out = Path(out).resolve()
    out.parent.mkdir(parents=True, exist_ok=True)
    cmd = [ffmpeg, "-y", "-loglevel", "error", *inputs,
           "-filter_complex", filtergraph, "-map", out_label,
           "-t", f"{dur:.3f}", "-r", str(fps),
           "-c:v", "libx264", "-pix_fmt", "yuv420p", "-an", str(out)]
    if dry_run:
        print("cwd:", workdir)
        print(" ".join(f'"{c}"' if " " in c else c for c in cmd))
        shutil.rmtree(workdir, ignore_errors=True)
        return
    try:
        proc = subprocess.run(cmd, cwd=str(workdir), capture_output=True, text=True)
    finally:
        pass
    if proc.returncode != 0:
        sys.stderr.write(proc.stderr)
        shutil.rmtree(workdir, ignore_errors=True)
        raise SystemExit(f"ffmpeg failed ({proc.returncode}) rendering {out.name}")
    shutil.rmtree(workdir, ignore_errors=True)
    print(str(out))


def main() -> None:
    p = argparse.ArgumentParser(description="Render a CODE_ANIM explainer scene (free, ffmpeg).")
    p.add_argument("--spec", required=True, help="Scene spec JSON.")
    p.add_argument("--output", required=True, help="Output MP4 path.")
    p.add_argument("--style", help="Optional code-native style defaults JSON.")
    p.add_argument("--width", type=int, default=W_DEFAULT)
    p.add_argument("--height", type=int, default=H_DEFAULT)
    p.add_argument("--fps", type=int, default=FPS_DEFAULT)
    p.add_argument("--font", help="Path to a .ttf (else auto-discovered).")
    p.add_argument("--dry-run", action="store_true", help="Print the ffmpeg command, don't run.")
    args = p.parse_args()

    spec = load_json(args.spec)
    style = load_json(args.style) if args.style else {}
    font_path = find_font(args.font or spec.get("font") or style.get("font"))
    render(spec, style, Path(args.output), args.width, args.height, args.fps,
           font_path, args.dry_run)


if __name__ == "__main__":
    main()
