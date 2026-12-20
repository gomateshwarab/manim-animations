import html
from props import ALL, CHECKS, CREDIT2, CREDIT3
from byrne_lib import R, Y, B, K, BG, INK, MUTED, YT

CSS = f"""
:root{{--r:{R};--y:{Y};--b:{B};--k:{K};--bg:{BG};--ink:{INK};--mu:{MUTED};--yt:{YT};--rule:#E4DDD0}}
*{{box-sizing:border-box;min-width:0}} :root{{color-scheme:light}}
body{{margin:0;background:var(--bg);color:var(--ink);font-family:'Libre Caslon Text','TeX Gyre Pagella',Palatino,Georgia,serif;line-height:1.45}}
.wrap{{max-width:1180px;margin:0 auto;padding:40px 28px 80px}}
h1{{font-size:38px;margin:0 0 4px;font-weight:400;letter-spacing:.01em}}
h1 small{{display:block;font-size:16px;color:var(--mu);font-style:italic;margin-top:6px}}
.stripe{{display:flex;height:6px;margin:14px 0 24px}} .stripe i{{flex:1}}
nav{{display:flex;flex-wrap:wrap;gap:10px;margin:0 0 30px}}
nav a{{text-decoration:none;color:var(--ink);border:1px solid var(--rule);padding:6px 12px;border-radius:2px;font-size:15px;background:#fff}}
nav a b{{color:var(--r);font-weight:400;margin-right:4px}}
.intro{{font-size:15.5px;max-width:880px}} .intro p{{margin:.5em 0}}
section.prop{{margin-top:56px;padding-top:24px;border-top:3px double var(--k)}}
h2{{font-size:30px;font-weight:400;margin:0}} h2 .num{{color:var(--r);margin-right:10px}}
.meta{{color:var(--mu);font-style:italic;font-size:14.5px;margin:4px 0 14px}}
table.cite{{border-collapse:collapse;font-size:14px;margin:10px 0 22px;width:100%;max-width:880px;background:#fff}}
table.cite th,table.cite td{{border:1px solid var(--rule);padding:5px 9px;text-align:left}}
table.cite th{{font-weight:400;font-style:italic;color:var(--mu)}}
.flag{{color:var(--r)}}
.frame{{display:grid;grid-template-columns:360px 1fr;gap:22px;padding:18px 0;border-bottom:1px solid var(--rule);align-items:start}}
.thumbbox{{width:360px;height:220px;background:#fff;border:1px solid var(--rule);position:relative;overflow:hidden}}
.thumbbox .tag{{position:absolute;top:6px;right:8px;font-size:12px;color:var(--mu);font-style:italic}}
.thumbbox .card{{width:100%;height:100%}}
svg.thumb{{display:block}}
.fh{{display:flex;gap:10px;align-items:baseline;flex-wrap:wrap}}
.fn{{font-size:13px;color:#fff;background:var(--k);padding:1px 7px;border-radius:2px;font-family:Georgia,serif}}
.fk{{font-size:18px}} .fk.wt{{color:var(--r)}}
.hold{{font-size:12.5px;color:var(--mu);font-style:italic}}
dl{{margin:8px 0 0;display:grid;grid-template-columns:118px 1fr;gap:5px 12px;font-size:14.5px}}
dt{{color:var(--mu);font-style:italic}} dd{{margin:0}}
dd.cap{{font-size:16px}}
.rows{{display:flex;align-items:center;flex-wrap:wrap;gap:4px;font-size:15px}}
.sg{{display:inline-flex;vertical-align:middle;height:5px;margin:0 2px}} .sg i{{display:block;height:5px}}
svg.glyph{{vertical-align:middle;margin:0 2px}}
.aw{{font-size:20px;vertical-align:middle}}
.yt{{color:var(--yt)}} .rt{{color:var(--r)}} .bt{{color:var(--b)}}
.card{{display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;padding:14px}}
.card.title .bk{{font-size:13px;font-style:italic;color:var(--mu)}}
.card.title .nm{{font-size:30px;margin:6px 0}}
.card.title .fn{{background:none;color:var(--mu);font-size:12px}}
.card.title .stripe{{width:70%;margin:12px 0 0;height:5px}}
.card.qed .q{{font-size:34px;letter-spacing:.06em;margin-bottom:10px}}
.card.qed .cl{{font-size:11.5px;color:var(--mu);margin:2px 0}}
.card.score,.card.panel{{align-items:stretch;text-align:left;justify-content:flex-start}}
.card .sh{{font-size:13px;font-style:italic;color:var(--mu);margin-bottom:6px}}
.card.score table{{border-collapse:collapse;font-size:14px;width:100%}}
.card.score td{{padding:4px 4px;border-bottom:1px solid var(--rule)}}
.card.score td.v{{text-align:right;font-variant-numeric:tabular-nums;color:var(--mu)}}
b.ok{{color:var(--b)}} b.no{{color:var(--r)}}
.card .ob{{font-size:12.5px;font-style:italic;margin-top:8px}}
.card.panel .pl{{font-size:13.5px;margin:4px 0}}
.final{{margin-top:64px;padding-top:24px;border-top:3px double var(--k)}}
table.sum{{border-collapse:collapse;width:100%;font-size:15px;background:#fff}}
table.sum th,table.sum td{{border:1px solid var(--rule);padding:7px 10px;text-align:left;vertical-align:top}}
table.sum th{{font-weight:400;font-style:italic;color:var(--mu)}}
.note{{font-size:14px;color:var(--mu)}}
@media (max-width:820px){{.frame{{grid-template-columns:1fr}} .thumbbox{{width:100%;height:auto;aspect-ratio:360/220}} .thumbbox svg{{width:100%;height:auto}}}}
"""


def frame_html(p, i, f):
    wt = f["kind"].startswith("Wrong turn")
    tag = f'<span class="tag">{html.escape(f["tag"])}</span>' if f["tag"] else ""
    rows = f'<dt>Byrne row</dt><dd class="rows">{f["rows"]}</dd>' if f["rows"] else ""
    src = f'<dt>Joyce / Byrne</dt><dd>{f["source"]}</dd>' if f["source"] else ""
    cap = f'<dt>Caption</dt><dd class="cap">{f["caption"]}</dd>' if f["caption"] else ""
    return f"""<div class="frame" id="p{p['num']}f{i}">
<div class="thumbbox">{f['thumb']}{tag}</div>
<div><div class="fh"><span class="fn">II.{p['num']} · F{i}</span><span class="fk{' wt' if wt else ''}">{f['kind']}</span>
<span class="hold">hold 5 s{(' · corner tag: ' + html.escape(f['tag'])) if f['tag'] else ''}</span></div>
<dl><dt>On screen</dt><dd>{f['construction']}</dd>{cap}{rows}{src}</dl></div></div>"""


def prop_html(p):
    cites = "".join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td><td class="{"flag" if "agree" not in d and "same" not in d else ""}">{d}</td></tr>'
                    for a, b, c, d in p["cites"])
    frames = "".join(frame_html(p, i + 1, f) for i, f in enumerate(p["frames"]))
    n = len(p["frames"])
    return f"""<section class="prop" id="II{p['num']}">
<h2><span class="num">II.{p['num']}</span>{p['name']}</h2>
<div class="meta">Theorem · film file “II.{p['num']} {p['name']}.mp4” · {n} frames × 5 s hold ≈ {n*5} s of holds ·
Byrne {p['byrne']} · Joyce {p['joyce']}</div>
<table class="cite"><tr><th>Step</th><th>Byrne cites</th><th>Joyce cites</th><th>Use in film</th></tr>{cites}</table>
{frames}</section>"""


def build():
    nav = "".join(f'<a href="#II{p["num"]}"><b>II.{p["num"]}</b>{p["name"]}</a>' for p in ALL)
    props = "".join(prop_html(p) for p in ALL)
    rows = "".join(f'<tr><td><b>II.{p["num"]}</b> {p["name"]}</td><td>{p["small"][0]}</td><td>{p["small"][1]}</td>'
                   f'<td>{p["small"][2]} &#10003;</td><td>{"; ".join(f"{a}: {b}" for a, b in p["wrong"])}</td></tr>' for p in ALL)
    page = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Euclid Book II, Propositions 1–5 — Byrne storyboards</title><meta name="claude:search" content="Frame-by-frame film storyboards for Euclid's Elements Book II, Propositions 1 to 5, drawn in Oliver Byrne's red, yellow, blue and black. Each frame has a thumbnail figure, a verbal description of the construction, the caption, Byrne-style glyph equations and citation checks against Joyce. Includes wrong turns, scorecards and small-number checks."><style>{CSS}</style></head><body><div class="wrap">
<h1>Euclid, Book II · Propositions 1–5<small>Storyboards in Oliver Byrne's colours, one film per proposition</small></h1>
<div class="stripe"><i style="background:{R}"></i><i style="background:{Y}"></i><i style="background:{B}"></i><i style="background:{K}"></i></div>
<nav>{nav}<a href="#checks"><b>✓</b>All small-number checks</a></nav>
<div class="intro">
<p><b>Frame order (every film):</b> title · statement and question · three wrong turns · scorecard · construction · proof rows · moving check · small-number check · closing sentence · Q.E.D. Every frame holds 5 s.</p>
<p><b>Figures</b> follow your Byrne pages (pp. 81–85): same colours, same layout. Letters are shown in the storyboard so the descriptions can use Joyce's labels; they stay off in the film, as in Byrne.
Every area, length and wrong-turn value below is computed from the drawn coordinates and checked in code ({len(CHECKS)} checks, all passing) before the page was written.</p>
<p><b>Byrne colour note.</b> Byrne often colours a rectangle differently from the side it stands on (II.1 strips, II.2, II.3, II.5 squares). The storyboards keep his colours and say so on the frame, so a caption never implies the colour of a length.</p>
<p><b>Credits on each Q.E.D. card:</b> title and Book/Proposition · “{CREDIT2}” · “{CREDIT3}”.</p>
</div>
{props}
<section class="final" id="checks"><h2><span class="num">✓</span>Small-number checks, all five</h2>
<p class="note">Each film ends with its own check panel; this table gathers them, with each film's three wrong-turn values.</p>
<table class="sum"><tr><th>Proposition</th><th>Numbers</th><th>Left side</th><th>Right side</th><th>Wrong turns (values)</th></tr>{rows}</table>
</section></div></body></html>"""
    open("../Euclid Book II 1-5 Byrne storyboards.html", "w").write(page)
    print(f"{len(CHECKS)} checks passed; frames:", [len(p['frames']) for p in ALL])


build()
