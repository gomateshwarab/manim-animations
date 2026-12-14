#!/bin/bash
# usage: render_all.sh <quality l|h>
q=$1
run(){ manim -q$q --disable_caching beyond_the_descartes_circle_theorem.py $1 > log_${q}_$1.txt 2>&1; echo "$1 $?" >> done_$q.txt; }
rm -f done_$q.txt
(run Act3Packing; run Act1Kissing; run Act5Matrix; run Act7Sequences) &
(run Act6Geometries; run Act2Descartes; run Act4Complex) &
wait
echo ALLDONE >> done_$q.txt
