#!/bin/bash
# usage: production/render_all.sh <quality l|m|h>   (run from the film folder)
# Renders the nine scenes two at a time, then joins them into one MP4.
q=${1:-h}
scenes="S1_Question S2_BlueOrange S3_Matching S4_FlippedNaturals S5_SetBijection S6_Checks S7_DenseSparse S8_Conclusion S9_Credits"
manim -q$q --disable_caching infinite_sets_same_cardinality.py S1_Question   # builds the LaTeX cache first
printf "%s\n" $scenes | tail -n +2 | xargs -P2 -I{} manim -q$q --disable_caching --progress_bar none infinite_sets_same_cardinality.py {}
dir=$(ls -d media/videos/infinite_sets_same_cardinality/*/ | head -1)
for s in $scenes; do echo "file '$PWD/${dir}$s.mp4'"; done > concat.txt
ffmpeg -y -f concat -safe 0 -i concat.txt -c copy infinite-sets-same-cardinality-render.mp4
