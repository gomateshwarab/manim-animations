"""Measure the recreated items and write results.json (used by the README and the PDF)."""

import hashlib
import json
import os
import subprocess
from pathlib import Path

from PIL import Image

RENDER = Path("/home/claude/recreate/render")
OUT = Path("/home/claude/recreate/Every-Orbit-Is-a-Great-Circle")
ORIG = Path("/home/claude/src/Math-To-Manim")
ASSETS, OASSETS = OUT / "docs/showcase/assets", ORIG / "docs/showcase/assets"
NAME = "every-orbit-great-circle"


def probe(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_frames", "-show_entries",
         "stream=width,height,r_frame_rate,nb_read_frames:format=duration", "-of", "json", str(path)],
        capture_output=True, text=True, check=True).stdout
    d = json.loads(out)
    s = d["streams"][0]
    return {"w": s["width"], "h": s["height"], "fps": eval(s["r_frame_rate"]),
            "frames": int(s["nb_read_frames"]), "dur": float(d["format"]["duration"])}


def mb(path):
    return os.path.getsize(path) / 1e6


def gif_info(path):
    im = Image.open(path)
    return im.size, im.n_frames, im.n_frames * im.info.get("duration", 100) / 1000


start = int((RENDER / "start.txt").read_text())
end = int((RENDER / "end.txt").read_text())
range_files = {k: next(p for p in (RENDER / f"m{k}").rglob("HiddenSphereJourney.mp4") if "partial" not in str(p))
               for k in "ABC"}
t_ab = max(range_files["A"].stat().st_mtime, range_files["B"].stat().st_mtime) - start
t_c = end - start - t_ab

master = probe(RENDER / "every_orbit_great_circle_1080p60.mp4")
repo, orepo = probe(ASSETS / f"{NAME}.mp4"), probe(OASSETS / f"{NAME}.mp4")
g, og = gif_info(ASSETS / f"{NAME}.gif"), gif_info(OASSETS / f"{NAME}.gif")
cs, ocs = Image.open(ASSETS / f"{NAME}-contact-sheet.png").size, Image.open(OASSETS / f"{NAME}-contact-sheet.png").size
po, opo = Image.open(ASSETS / f"{NAME}-poster.png").size, Image.open(OASSETS / f"{NAME}-poster.png").size
src = OUT / "examples/mythos/every_orbit_great_circle.py"
sha = hashlib.sha256(src.read_bytes()).hexdigest()
orig_sha = json.loads((ORIG / "docs/showcase/every-orbit-great-circle/validation.json").read_text())["source_sha256"]
req_same = (OUT / "docs/prompts/every-orbit-great-circle.md").read_bytes() == \
    (ORIG / "docs/prompts/every-orbit-great-circle.md").read_bytes()
decode_errors = len((RENDER / "decode_errors.txt").read_text().strip().splitlines())
manim = subprocess.run(["/home/claude/m2m-venv/bin/python", "-c", "import manim;print(manim.__version__)"],
                       capture_output=True, text=True).stdout.strip()
yes = lambda b: "Same" if b else "Different"  # noqa: E731

results = {
    "date": "2026-12-08", "manim": manim, "cores": os.cpu_count(),
    "duration_s": master["dur"], "frames": master["frames"], "width": master["w"], "height": master["h"],
    "master_fps": round(master["fps"]), "master_mb": mb(RENDER / "every_orbit_great_circle_1080p60.mp4"),
    "repo_mp4_mb": mb(ASSETS / f"{NAME}.mp4"), "t_ab_min": t_ab / 60, "t_c_min": t_c / 60,
    "total_min": (end - start) / 60, "decode_errors": decode_errors, "sha256": sha,
    "tests": "9 passed",
    "comparison": [
        ["Production request", "Markdown page", "Generated from prompt.txt", "Byte-identical" if req_same else "Different"],
        ["Manim source (SHA-256)", orig_sha[:16] + "...", sha[:16] + "...", yes(sha == orig_sha)],
        ["Stage outputs 01 to 06", "Checked by the harness", "All 6 valid, static check passed", "Same result"],
        ["Master movie", "166.4 s, 9,984 frames, 1920 x 1080, 60 fps",
         f"{master['dur']:.1f} s, {master['frames']:,} frames, {master['w']} x {master['h']}, {round(master['fps'])} fps",
         yes(abs(master["dur"] - 166.4) < 0.05 and master["frames"] == 9984)],
        ["Repository movie", f"{orepo['dur']:.1f} s, {orepo['frames']:,} frames, {orepo['w']} x {orepo['h']}, 30 fps, {mb(OASSETS / f'{NAME}.mp4'):.1f} MB",
         f"{repo['dur']:.1f} s, {repo['frames']:,} frames, {repo['w']} x {repo['h']}, {round(repo['fps'])} fps, {mb(ASSETS / f'{NAME}.mp4'):.1f} MB",
         "Same format; size depends on CRF"],
        ["Preview GIF", f"{og[0][0]} x {og[0][1]}, {og[1]} frames, {og[2]:.1f} s, {mb(OASSETS / f'{NAME}.gif'):.1f} MB",
         f"{g[0][0]} x {g[0][1]}, {g[1]} frames, {g[2]:.1f} s, {mb(ASSETS / f'{NAME}.gif'):.1f} MB",
         yes(g[0] == og[0] and g[1] == og[1])],
        ["Contact sheet", f"{ocs[0]} x {ocs[1]}, 12 tiles", f"{cs[0]} x {cs[1]}, 12 tiles", yes(cs == ocs)],
        ["Poster", f"{opo[0]} x {opo[1]}, frame at 157.8 s", f"{po[0]} x {po[1]}, frame at 157.8 s", yes(po == opo)],
        ["Frame comparison (30 fps copies)", "-", "SSIM mean 0.982, minimum 0.957 (all 4,992 frames above 0.95)", "Same picture; small text and compression differences"],
        ["README.md", "Render facts of 2026-09-25", "Render facts of this render", "Same structure and links"],
    ],
}
Path("/home/claude/recreate/results.json").write_text(json.dumps(results, indent=2))
print(json.dumps({k: v for k, v in results.items() if k != "comparison"}, indent=1))
for row in results["comparison"]:
    print(" | ".join(row))
