#!/usr/bin/env bash
# Build one listenable file from the rendered lines: raw, and with the suit
# treated. A listening aid, not part of the game's pipeline.
#
#   sandbox/s3-look-and-voice/tools/scene.sh
set -euo pipefail

root="$(cd "$(dirname "$0")/.." && pwd)"
cd "$root"

work="$root/audio/_scene"
rm -rf "$work" && mkdir -p "$work"

rate=22050

# The suit sits inside a machine in a metal shed. Band-limiting it and giving it
# a short slap is the cheapest honest version of that; it is meant to be argued
# with, not accepted.
suit_filter="highpass=f=230,lowpass=f=3600,acompressor=threshold=-20dB:ratio=4:attack=5:release=80,aecho=0.8:0.5:16:0.22,volume=1.1"

ffmpeg -loglevel error -f lavfi -i anullsrc=r=$rate:cl=mono -t 0.32 "$work/gap.wav"

for raw in audio/shed-*.wav; do
  id="$(basename "$raw" .wav)"

  # A line is the suit's if the render came back wider than Amanda's voice.
  speaker="$(python3 -c "
import json,sys
m={x['id']:x['speaker'] for x in json.load(open('manifest.json'))}
print(m.get('$id','AMANDA'))")"

  ffmpeg -loglevel error -y -i "$raw" -ar $rate -ac 1 "$work/$id.plain.wav"

  if [ "$speaker" = "SETH" ]; then
    ffmpeg -loglevel error -y -i "$raw" -ar $rate -ac 1 -af "$suit_filter" "audio/$id.suit.wav"
  fi
done

build() {
  local flavour="$1" out="$2" list="$work/list-$1.txt"
  : > "$list"
  for id in $(python3 -c "import json;print('\n'.join(x['id'] for x in json.load(open('manifest.json'))))"); do
    local line="$work/$id.plain.wav"
    if [ "$flavour" = "suit" ] && [ -f "audio/$id.suit.wav" ]; then
      line="$root/audio/$id.suit.wav"
    fi
    echo "file '$line'" >> "$list"
    echo "file '$work/gap.wav'" >> "$list"
  done
  ffmpeg -loglevel error -y -f concat -safe 0 -i "$list" -c:a pcm_s16le "audio/$out"
}

build plain scene-shed-raw.wav
build suit scene-shed-suit.wav

ls -1sh audio/scene-shed-raw.wav audio/scene-shed-suit.wav
