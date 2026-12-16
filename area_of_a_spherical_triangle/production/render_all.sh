#!/usr/bin/env bash
# Render every scene in film order and join them into one MP4.
# Usage: production/render_all.sh [h|m|l]   (h = 1080p60, m = 720p30, l = 480p15; default h)
# Set JOBS=2 to render two scenes at a time.
set -e
Q=${1:-h}
JOBS=${JOBS:-1}
cd "$(dirname "$0")/.."
SCENES="S1GreatCircle S2Triangle S3InclusionExclusion S4Numbers S5Lune S6AreasObeyIE S7ThreeSets S8Algebra S8bRightTriangle S9Check S11Polygon S10Credits"
case $Q in l) D=480p15;; m) D=720p30;; h) D=1080p60;; k) D=2160p60;; *) echo "use h, m, l or k"; exit 1;; esac
echo $SCENES | tr ' ' '\n' | xargs -P "$JOBS" -I{} manim -q$Q --disable_caching area_of_a_spherical_triangle.py {}
LIST=$(mktemp)
for s in $SCENES; do echo "file '$PWD/media/videos/area_of_a_spherical_triangle/$D/$s.mp4'" >> "$LIST"; done
ffmpeg -v error -y -f concat -safe 0 -i "$LIST" -c copy area-of-a-spherical-triangle-$D.mp4
echo "wrote area-of-a-spherical-triangle-$D.mp4"
