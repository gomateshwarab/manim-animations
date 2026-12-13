"""Contact sheet sampled from the actual movie: N frames, timestamped, on the Mythos ink stage.

    python contact_sheet.py movie.mp4 out.png [--cols 4] [--rows 4] [--width 2400]
"""
import argparse, subprocess, json
import numpy as np, cv2

ap = argparse.ArgumentParser()
ap.add_argument("mp4"); ap.add_argument("out")
ap.add_argument("--cols", type=int, default=4); ap.add_argument("--rows", type=int, default=4)
ap.add_argument("--width", type=int, default=2400)
ap.add_argument("--title", default="The Print Gallery  ·  contact sheet")
a = ap.parse_args()

dur = float(json.loads(subprocess.check_output(
    ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "json", a.mp4]))["format"]["duration"])
n = a.cols * a.rows
times = [dur * (i + 0.5) / n for i in range(n)]
gap = 16
cw = (a.width - gap * (a.cols + 1)) // a.cols
cap = cv2.VideoCapture(a.mp4)
cells = []
for t in times:
    cap.set(cv2.CAP_PROP_POS_MSEC, t * 1000)
    ok, fr = cap.read()
    if not ok:
        fr = np.zeros((1080, 1920, 3), np.uint8)
    ch = int(fr.shape[0] * cw / fr.shape[1])
    fr = cv2.resize(fr, (cw, ch), interpolation=cv2.INTER_AREA)
    lab = f"{int(t // 60)}:{t % 60:05.2f}"
    cv2.rectangle(fr, (0, ch - 34), (118, ch), (11, 12, 12), -1)
    cv2.putText(fr, lab, (8, ch - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (127, 162, 212), 2, cv2.LINE_AA)
    cells.append(fr)
ch = cells[0].shape[0]
H = 90 + a.rows * (ch + gap) + gap
sheet = np.full((H, a.width, 3), (11, 12, 12), np.uint8)       # #0c0c0b
cv2.putText(sheet, a.title, (gap, 58), cv2.FONT_HERSHEY_DUPLEX, 1.4, (245, 249, 250), 2, cv2.LINE_AA)
for i, c in enumerate(cells):
    r, k = divmod(i, a.cols)
    y = 90 + gap + r * (ch + gap); x = gap + k * (cw + gap)
    sheet[y:y + ch, x:x + cw] = c
cv2.imwrite(a.out, sheet)
print(a.out, sheet.shape, f"{dur:.2f}s")
