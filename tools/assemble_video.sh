#!/usr/bin/env bash
#
# Stage 006 final assembler. Stitches a project's approved scene clips (CODE_ANIM
# + AI) into one 1920x1080 / 30fps video, fits narration + music to the exact
# runtime (via fit_audio.sh), optionally burns captions, and writes the finished
# MP4 plus the re-editable assets into output/<project>/.
#
#   bash tools/assemble_video.sh how-dns-works
#   CAPTIONS=0 bash tools/assemble_video.sh how-dns-works   # skip caption burn
#
# Scene order: work/<project>/06-assemble/timeline.txt (one bare scene filename
# per line, e.g. "scene-01.mp4"; blank lines and #comments ignored). If that file
# is absent, all work/<project>/04-visuals/scene-*.mp4 are used in sorted order.
#
# Requires ffmpeg/ffprobe (scoop: `scoop install ffmpeg`). Windows/msys path
# gotchas (colons in font/subtitle paths, concat list) are handled by working
# from a temp dir with bare filenames — same approach as build_roughcut.sh.
set -e

PROJECT="${1:?usage: assemble_video.sh <project>}"
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
WORK="$ROOT/work/$PROJECT"
VIS="$WORK/04-visuals"
ASM="$WORK/06-assemble"
OUT="$ROOT/output/$PROJECT"
SEG="$ASM/.segments"
FFMPEG="$(command -v ffmpeg || echo "/c/Users/$USER/scoop/shims/ffmpeg.exe")"
FFPROBE="$(command -v ffprobe || echo "/c/Users/$USER/scoop/shims/ffprobe.exe")"
CAPTIONS="${CAPTIONS:-1}"

[ -d "$VIS" ] || { echo "No visuals folder: $VIS"; exit 1; }

# --- Resolve scene order --------------------------------------------------------
TIMELINE="$ASM/timeline.txt"
SCENES=()
if [ -f "$TIMELINE" ]; then
  while IFS= read -r line; do
    case "$line" in ''|'#'*) continue ;; esac
    SCENES+=("$VIS/$line")
  done < "$TIMELINE"
else
  while IFS= read -r f; do SCENES+=("$f"); done < <(ls "$VIS"/scene-*.mp4 2>/dev/null | sort)
fi
[ "${#SCENES[@]}" -gt 0 ] || { echo "No scene clips found in $VIS"; exit 1; }

# --- Normalize + concat to a silent master -------------------------------------
mkdir -p "$SEG"; cd "$SEG"
NORM="scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,setsar=1,fps=30,format=yuv420p"
i=0; : > list.txt
for src in "${SCENES[@]}"; do
  [ -f "$src" ] || { echo "  MISSING scene: $src"; exit 1; }
  out="$(printf '%03d' "$i").mp4"
  "$FFMPEG" -y -loglevel error -i "$src" -vf "$NORM" -an -c:v libx264 -pix_fmt yuv420p "$out"
  echo "file '$out'" >> list.txt
  echo "  + $(basename "$src")"
  i=$((i+1))
done
"$FFMPEG" -y -loglevel error -f concat -safe 0 -i list.txt -c copy silent.mp4
DUR=$("$FFPROBE" -v error -show_entries format=duration -of csv=p=0 silent.mp4)
DUR=$(awk "BEGIN{printf \"%.3f\", $DUR}")
echo "  video length: ${DUR}s"

# --- Fit audio (narration + music) to the exact length -------------------------
bash "$ROOT/tools/fit_audio.sh" "$PROJECT" "$DUR" || true
MIX="$WORK/05-audio/mix.m4a"

# --- Optional caption burn (bare srt name to dodge the Windows colon issue) ----
VF=""
SRT="$ASM/captions.srt"
if [ "$CAPTIONS" != "0" ] && [ -f "$SRT" ]; then
  cp "$SRT" caps.srt
  VF="subtitles=caps.srt:force_style='FontName=Arial,Fontsize=22,Outline=2,Shadow=0,MarginV=60'"
  echo "  burning captions"
fi

mkdir -p "$OUT/scenes" "$OUT/audio"
FINAL="$OUT/$PROJECT.mp4"

# --- Mux video + audio (+ captions) --------------------------------------------
if [ -f "$MIX" ] && [ -n "$VF" ]; then
  "$FFMPEG" -y -loglevel error -i silent.mp4 -i "$MIX" -vf "$VF" \
    -map 0:v -map 1:a -c:v libx264 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest "$FINAL"
elif [ -f "$MIX" ]; then
  "$FFMPEG" -y -loglevel error -i silent.mp4 -i "$MIX" \
    -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest "$FINAL"
elif [ -n "$VF" ]; then
  "$FFMPEG" -y -loglevel error -i silent.mp4 -vf "$VF" \
    -c:v libx264 -pix_fmt yuv420p -an "$FINAL"
else
  cp silent.mp4 "$FINAL"
fi

# --- Stage re-editable deliverables --------------------------------------------
for src in "${SCENES[@]}"; do cp "$src" "$OUT/scenes/$(basename "$src")"; done
[ -f "$WORK/05-audio/voiceover.mp3" ] && cp "$WORK/05-audio/voiceover.mp3" "$OUT/audio/voiceover.mp3" || true
[ -f "$WORK/05-audio/music.mp3" ] && cp "$WORK/05-audio/music.mp3" "$OUT/audio/music.mp3" || true
[ -f "$SRT" ] && cp "$SRT" "$OUT/captions.srt" || true

cd "$OUT"; rm -rf "$SEG"
echo "DONE -> output/$PROJECT/$PROJECT.mp4  (${DUR}s)"
echo "Next: author output/$PROJECT/shot-list.md and copy script.md from the templates."
