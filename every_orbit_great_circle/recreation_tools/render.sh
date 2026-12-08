#!/usr/bin/env bash
# Render the film at 1080p60 in three animation ranges, as the original run did.
# Usage: run it in ~/recreate/render, next to every_orbit_great_circle.py
set -u
M=~/m2m-venv/bin/manim
SCENE="every_orbit_great_circle.py HiddenSphereJourney"
rm -f status.txt end.txt            # remove the records of an earlier run
date +%s > start.txt
# Ranges A and B in parallel, one on each core. Each range has its own media folder.
( $M -qh --media_dir mA -n 0,79   $SCENE > logA.txt 2>&1
  echo "A done $?" >> status.txt ) &
( $M -qh --media_dir mB -n 80,99  $SCENE > logB.txt 2>&1
  echo "B done $?" >> status.txt ) &
wait
# Range C: all animations after 99.
$M -qh --media_dir mC -n 100,999 $SCENE > logC.txt 2>&1
echo "C done $?" >> status.txt
date +%s > end.txt
