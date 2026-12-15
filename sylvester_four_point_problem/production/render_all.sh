#!/bin/bash
# usage: production/render_all.sh <quality l|m|h>   (run from the film folder)
# Renders the twelve scenes two at a time in film order, then joins them into one MP4.
q=${1:-h}
scenes="S1_Problem S2_Reduce S2b_Pitfalls S3_Split S4_Semicircle S5_EOPQ S6_Correction S6b_KaneResult S9_Savitt S10_Elkies S7_Answer S8_Credits"
manim -q$q --disable_caching sylvester_four_point_problem.py S1_Problem   # builds the LaTeX cache first
printf "%s\n" $scenes | tail -n +2 | xargs -P2 -I{} manim -q$q --disable_caching --progress_bar none sylvester_four_point_problem.py {}
dir=$(ls -d media/videos/sylvester_four_point_problem/*/ | head -1)
for s in $scenes; do echo "file '$PWD/${dir}$s.mp4'"; done > concat.txt
ffmpeg -y -f concat -safe 0 -i concat.txt -c copy sylvester-four-point-problem-render.mp4
