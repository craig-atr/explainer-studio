#!/usr/bin/env bash
#
# Fit narration + background music into a single mixed audio track that matches a
# target length EXACTLY, with the music ducked under the voiceover and a clean
# fade-out. This is how "background music that matches the video length" is done.
#
#   bash tools/fit_audio.sh <project> <seconds>
#
# Inputs (any combination) under work/<project>/05-audio/:
#   voiceover.mp3   narration (generated TTS or a human recording) — optional
#   music.mp3       background bed (generated or licensed) — optional
# Output:
#   work/<project>/05-audio/mix.m4a   AAC, exactly <seconds> long
#
# Behaviour:
#   VO + music -> music looped/trimmed to length at a low bed level under full VO
#   music only -> music looped/trimmed to length at a listenable level
#   VO only    -> VO padded with silence to the full length
# assemble_video.sh calls this with the assembled video's exact duration.
set -e

PROJECT="${1:?usage: fit_audio.sh <project> <seconds>}"
SEC="${2:?usage: fit_audio.sh <project> <seconds>}"
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
AUD="$ROOT/work/$PROJECT/05-audio"
VO="$AUD/voiceover.mp3"
MUS="$AUD/music.mp3"
OUT="$AUD/mix.m4a"
FFMPEG="$(command -v ffmpeg || echo "/c/Users/$USER/scoop/shims/ffmpeg.exe")"

BED_VOL=0.16      # music level under narration
SOLO_VOL=0.55     # music level when there is no narration
FADE=1.5          # music fade-out seconds
FOUT=$(awk "BEGIN{printf \"%.3f\", $SEC-$FADE}")

has_vo=0; [ -f "$VO" ] && has_vo=1
has_mus=0; [ -f "$MUS" ] && has_mus=1

if [ "$has_vo" = 0 ] && [ "$has_mus" = 0 ]; then
  echo "No audio in $AUD (no voiceover.mp3 or music.mp3). Skipping mix."
  exit 0
fi

if [ "$has_vo" = 1 ] && [ "$has_mus" = 1 ]; then
  "$FFMPEG" -y -loglevel error -i "$VO" -stream_loop -1 -i "$MUS" \
    -filter_complex "\
[1:a]atrim=0:${SEC},afade=t=out:st=${FOUT}:d=${FADE},volume=${BED_VOL}[m];\
[0:a]volume=1.0,apad[v];\
[v][m]amix=inputs=2:duration=longest:dropout_transition=0,atrim=0:${SEC}[a]" \
    -map "[a]" -t "$SEC" -c:a aac -b:a 192k "$OUT"
elif [ "$has_mus" = 1 ]; then
  "$FFMPEG" -y -loglevel error -stream_loop -1 -i "$MUS" \
    -af "atrim=0:${SEC},afade=t=out:st=${FOUT}:d=${FADE},volume=${SOLO_VOL}" \
    -t "$SEC" -c:a aac -b:a 192k "$OUT"
else
  "$FFMPEG" -y -loglevel error -i "$VO" \
    -af "apad" -t "$SEC" -c:a aac -b:a 192k "$OUT"
fi

echo "DONE -> work/$PROJECT/05-audio/mix.m4a (${SEC}s)"
