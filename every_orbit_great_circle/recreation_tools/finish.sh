#!/usr/bin/env bash
# Join the three render ranges, then make every showcase asset.
# Usage: tools/finish.sh <render-dir> <output-root>
set -euo pipefail
RENDER="$(cd "$1" && pwd)"
mkdir -p "$2"; OUT="$(cd "$2" && pwd)"
TOOLS="$(cd "$(dirname "$0")" && pwd)"
ASSETS="$OUT/docs/showcase/assets"
mkdir -p "$ASSETS"

# 1. Find the three range files (Manim writes one MP4 for each -n range).
A=$(find "$RENDER/mA" -name 'HiddenSphereJourney.mp4' -not -path '*partial*')
B=$(find "$RENDER/mB" -name 'HiddenSphereJourney.mp4' -not -path '*partial*')
C=$(find "$RENDER/mC" -name 'HiddenSphereJourney.mp4' -not -path '*partial*')

# 2. Join them without re-encoding (concat demuxer, stream copy) -> 60 fps master.
printf "file '%s'\nfile '%s'\nfile '%s'\n" "$A" "$B" "$C" > "$RENDER/concat.txt"
ffmpeg -v error -y -f concat -safe 0 -i "$RENDER/concat.txt" -c copy \
  "$RENDER/every_orbit_great_circle_1080p60.mp4"

# 3. Decode the whole master once to prove it has no errors.
ffmpeg -v error -i "$RENDER/every_orbit_great_circle_1080p60.mp4" -f null - \
  2> "$RENDER/decode_errors.txt"

# 4. Repository copy: 1080p at 30 fps, small enough for Git.
ffmpeg -v error -y -i "$RENDER/every_orbit_great_circle_1080p60.mp4" \
  -vf fps=30 -c:v libx264 -preset veryfast -crf 26 -pix_fmt yuv420p -movflags +faststart -an \
  "$ASSETS/every-orbit-great-circle.mp4"

# 5. Preview GIF: six highlight segments, 600 px wide, 10 fps, 2-pass palette.
#    Each segment is a separate seeked input, so FFmpeg does not buffer the whole film.
M="$RENDER/every_orbit_great_circle_1080p60.mp4"
ffmpeg -v error -y \
  -ss 2.0   -t 2.6 -i "$M"  -ss 22.0  -t 4.4 -i "$M"  -ss 98.6  -t 4.8 -i "$M" \
  -ss 124.4 -t 4.6 -i "$M"  -ss 141.0 -t 4.2 -i "$M"  -ss 160.6 -t 3.0 -i "$M" \
  -filter_complex "[0:v][1:v][2:v][3:v][4:v][5:v]concat=n=6:v=1:a=0,fps=30,scale=1280:-2[v]" \
  -map "[v]" -c:v libx264 -preset veryfast -crf 16 "$RENDER/highlights.mp4"
ffmpeg -v error -y -i "$RENDER/highlights.mp4" \
  -vf "fps=10,scale=600:-2:flags=lanczos,palettegen=stats_mode=diff" "$RENDER/palette.png"
ffmpeg -v error -y -i "$RENDER/highlights.mp4" -i "$RENDER/palette.png" \
  -lavfi "fps=10,scale=600:-2:flags=lanczos[x];\
[x][1:v]paletteuse=dither=bayer:bayer_scale=4:diff_mode=rectangle" \
  -loop 0 "$ASSETS/every-orbit-great-circle.gif"

# 6. Poster: the frame at 157.8 s, 1280 x 720.
ffmpeg -v error -y -ss 157.8 -i "$RENDER/every_orbit_great_circle_1080p60.mp4" -frames:v 1 \
  -vf scale=1280:720:flags=lanczos "$ASSETS/every-orbit-great-circle-poster.png"

# 7. Contact sheet: 12 frames of the actual movie, 4 x 3 grid.
python3 "$TOOLS/contact_sheet.py" "$ASSETS/every-orbit-great-circle.mp4" \
  "$ASSETS/every-orbit-great-circle-contact-sheet.png"

echo "done"
