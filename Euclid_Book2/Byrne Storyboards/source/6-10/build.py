import runpy, html
runpy.run_path("verify.py")
import lib
from props import PROPS
from lib import *

h = [f"<!DOCTYPE html><html lang='en'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'>"
     f"<title>Euclid Book II, Propositions 6–10: Byrne storyboards</title><meta name='claude:search' content='Film storyboards for Euclid Elements Book II, Propositions 6 to 10, drawn in Oliver Byrne red, yellow, blue and black on page white. Each proposition has numbered frames with a figure, an on-screen description, a caption and a check against Joyce, including three wrong turns and small-number checks. Like a shot list or animatic for a maths film.'><style>{CSS}</style></head><body><div class='wrap'>"]
h.append("<h1>Euclid, Book II · Propositions 6–10</h1><div class='rule3'><i style='background:var(--r)'></i>"
         "<i style='background:var(--y)'></i><i style='background:var(--b)'></i></div>"
         "<p class='sub'>Film storyboards in Oliver Byrne's colours. Each frame holds 5 s. Letters follow Joyce and appear "
         "in the storyboard only; the films keep letters off, as Byrne does.</p>")
h.append("<nav>" + "".join(f"<a href='#p{p['n']}'>II.{p['n']} {p['name']}</a>" for p in PROPS) + "<a href='#sum'>Small-number table</a></nav>")
h.append("<h3>How this was checked</h3><p>Each step was compared with D. E. Joyce's text of II.6–II.10 "
         "(<a href='http://aleph0.clarku.edu/~djoyce/java/elements/bookII/bookII.html'>Joyce, Book II</a>). "
         "Each identity was checked in symbols with sympy, and every number on screen (wrong turns, figure areas, "
         "moving checks, small-number checks) was computed from the drawn points before the page was built: "
         f"<b>{len(lib.CLAIMS)} figure and caption checks</b> plus 68 algebra checks, all passing.</p>")
for p in PROPS:
    h.append(f"<h2 id='p{p['n']}'>II.{p['n']} · {p['name']}</h2>")
    h.append(f"<div class='stmt'><b>Proposition (Joyce).</b> {html.escape(p['stmt'])}</div>")
    h.append(f"<div class='eq'>Byrne: {p['eq']}</div>")
    h.append("<table class='t'><tr><th>Step</th><th>Byrne cites</th><th>Joyce cites</th></tr>" +
             "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a, b, c in p['cites']) + "</table>")
    h.append("<ul>" + "".join(f"<li>{n}</li>" for n in p['notes']) + "</ul>")
    h.append(f"<p class='sub'>{len(p['frames'])} frames · about {len(p['frames'])*5} s of holds</p>")
    for i, fr in enumerate(p['frames'], 1):
        h.append(frame_html(i, fr))
h.append("<h2 id='sum'>Small-number checks, all five</h2><table class='t'><tr><th>Prop.</th><th>Name</th><th>Numbers</th><th>Check</th></tr>" +
         "".join(f"<tr><td>II.{p['n']}</td><td>{p['name']}</td><td>{p['small']}</td><td>{p['smallv']}</td></tr>" for p in PROPS) + "</table>")
h.append("</div></body></html>")
bad = [n for n, ok in lib.CLAIMS if not ok]
print(len(lib.CLAIMS), "build checks;", len(bad), "fail", bad)
assert not bad
open("../../Euclid Book II 6-10 Byrne storyboards.html", "w").write("".join(h))
print("frames:", [len(p['frames']) for p in PROPS])
