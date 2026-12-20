from lib import *

def T(*s): return "".join(s)
EQ = " = "
def gnum(a, b): return f'<b>{a}</b>'

# =====================================================================  II.6
def p6():
    def fig(d=1, stage=4, fills=(), nums=False, letters=True, extra=()):
        s = 2 + d
        A, C, B, D = (0, 0), (2, 0), (4, 0), (4 + d, 0)
        E, Fp, H = (2, -s), (4 + d, -s), (4, -d)
        pieces = dict(AL=(0, -d, 2, 0, "k"), CH=(2, -d, 4, 0, "y"), BM=(4, -d, 4 + d, 0, "b"),
                      LG=(2, -s, 4, -d, "r"), HF=(4, -s, 4 + d, -d, "y"))
        el = []
        for k in fills:
            x0, y0, x1, y1, col = pieces[k]
            el.append(rect(x0, y0, x1, y1, col, 0.95))
            if nums:
                nx = -0.25*(x1-x0) if abs(x1-x0) == abs(y1-y0) else 0
                el.append(num(((x0+x1)/2 + nx, (y0+y1)/2 - nx), f"{abs((x1-x0)*(y1-y0)):g}",
                              col="w" if col in "kbr" else "i"))
        if stage >= 1: el.append(rect(2, -s, 4 + d, 0, "n", 1, "k", 2))
        if stage >= 2: el.append(seg(D, E, "k", 2))
        if stage >= 3: el.append(seg(B, (4, -s), "k", 2, "dot"))
        if stage >= 4: el += [seg((0, -d), (4 + d, -d), "k", 2, "dd"), seg(A, (0, -d), "k", 2, "dot")]
        el += path([("y", 2), ("b", 2), ("r", d)], (0, 0), w=5)
        if letters:
            el += [lab(A, "A", 0, -11), lab(C, "C", 0, -11), lab(B, "B", 0, -11), lab(D, "D", 0, -11)]
            if stage >= 1: el += [lab(E, "E", -9, 8), lab(Fp, "F", 9, 8)]
            if stage >= 3: el += [lab((4, -s), "G", 0, 10), lab(H, "H", 9, 7)]
            if stage >= 4: el += [lab((0, -d), "K", -10, 0), lab((2, -d), "L", -8, 8), lab((4 + d, -d), "M", 10, 0)]
        el += list(extra)
        return Fig((-0.7, 4.9 + d, -s - 0.6, 0.9), el)

    sAD = (("y", 2), ("b", 2), ("r", 1))
    AD, BD, CB, CD = L(*sAD), L(("r", 1)), L(("b", 2)), L(("b", 2), ("r", 1))
    stmt_eq = T(AD, " · ", BD, " + ", SQ(("b", 2)), EQ, SQ(("b", 2), ("r", 1)))
    iK, iY, iYv, iB, iR = (I([(0, 0, 2, 1, "k")]), I([(0, 0, 2, 1, "y")]), I([(0, 0, 1, 2, "y")]),
                           I([(0, 0, 1, 1, "b")]), I([(0, 0, 2, 2, "r")]))
    gnomon = I([(0, 1, 2, 2, "y"), (2, 1, 3, 2, "b"), (2, -1, 3, 1, "y")])
    row = I([(0, 0, 2, 1, "k"), (2, 0, 4, 1, "y"), (4, 0, 5, 1, "b")])
    whole = I([(0, 0, 2, 2, "r"), (2, 0, 3, 2, "y"), (0, 2, 2, 3, "y"), (2, 2, 3, 3, "b")])

    # checks from the drawn figure
    for d in (1, 2):
        s = 2 + d
        claim(f"II.6 fig d={d}: row AD*DB", (4 + d) * d == 2*d + 2*d + d*d)
        claim(f"II.6 fig d={d}: square CD", s*s == 4 + 2*d + 2*d + d*d)
        claim(f"II.6 fig d={d}: H on diagonal", -d == 4 - (4 + d))   # DE: y = x - (4+d)

    fr = []
    fr.append(F("Title", title_card("VI", "Bisected and Extended"),
                "Page-white card: “Book II · Proposition VI”, the title, and a red–yellow–blue rule. No figure.",
                "A line is cut in half, then made longer."))
    fr.append(F("Statement and question", fig(stage=0),
                "The line AB is drawn: yellow AC then blue CB, equal halves. It keeps going past B: red BD. "
                "Byrne's equation fades in beside it.",
                "Rectangle AD by DB, plus the square on the half: is it the square on CD?", "",
                "Enunciation matches Joyce II.6: the rectangle AD by DB plus the square on CB equals the square on CD.",
                stmt_eq))
    # wrong turns
    f0 = fig(stage=4, fills=("AL", "CH", "BM", "LG", "HF"))
    fr.append(F("Wrong turn 1 of 3 — Copy II.5", overlay(f0, [
        rect(0, -1, 5, 0, "n", 1, "k", 2), rect(2, -3, 5, 0, "n", 1, "k", 2),
        num((2.5, 0.55), "5 + 9 = 14", 15, "r"), num((2.5, -3.35), "square on half = 4", 13, "b"),
        cross((5.6, 0.55))]),
        "Figure dims to 0.12. II.5's sentence is reused: rectangle + square on CD should equal the square on the "
        "half. With AB = 4, BD = 1: 5 + 9 = 14, but the half's square is 4. Red cross.",
        "Copying II.5 gives 14 against 4. With D outside, the squares swap roles.", "",
        "II.5 has D between C and B; II.6 has D beyond B. Joyce's guide calls them companion results.",
        kind="wt"))
    fr.append(F("Wrong turn 2 of 3 — Rectangle on AB, not AD", overlay(f0, [
        rect(0, -1, 4, 0, "k", 0.85), rect(2, -3, 4, -1, "r", 0.95),
        rect(4, -1, 5, 0, "n", 1, "r", 2, "dash"), num((4.5, -0.5), "?", 16, "r"),
        num((1.4, -0.5), "4", 15, "w"), num((3, -2), "4", 15, "w"),
        num((2.5, 0.55), "4 + 4 = 8, not 9", 15, "r"), cross((6.0, -0.5))]),
        "The rectangle is taken on AB by BD (4) instead of AD by DB (5). With the square on CB: 8. "
        "The blue corner square is left empty with a red question mark; cross at its right.",
        "Using AB instead of AD gives 8, not 9. The small corner square goes missing.", "",
        "Joyce: the whole AM is the rectangle AD by DB, because DM equals DB.", kind="wt"))
    fr.append(F("Wrong turn 3 of 3 — Square each part", overlay(f0, [
        rect(2, -3, 4, -1, "r", 0.95), rect(4, -1, 5, 0, "b", 0.95),
        rect(2, -1, 4, 0, "n", 1, "r", 2, "dash"), rect(4, -3, 5, -1, "n", 1, "r", 2, "dash"),
        num((3, -0.5), "?", 15, "r"), num((4.5, -2), "?", 15, "r"),
        num((2.5, 0.55), "4 + 1 = 5, not 9", 15, "r"), cross((5.6, -2))]),
        "Squares on CB (4) and BD (1) are filled; the two yellow rectangles are outlined red with question marks. "
        "5 against 9. Cross to the right.",
        "The square on CD is not just two squares: two rectangles of 2 by 1 are missing.", "",
        "This is the II.4 split of the square on CD that Euclid's figure uses.", kind="wt"))
    fr.append(F("Scorecard", scorecard([
        (False, "Copy II.5", "14 vs 4"), (False, "Rectangle on AB", "8 vs 9"),
        (False, "Square each part", "5 vs 9"), (True, "Euclid's square on CD", "9 = 9")]),
        "Four rows: three red crosses with their wrong values, Euclid's route ticked in blue.",
        "Three wrong turns. Now Euclid's way: build the square on CD and cut it up.", kind="ck"))
    # construction
    fr.append(F("Construction 1 — Square on CD", fig(stage=1),
                "The square CEFD is drawn below the line on CD (side 3), outline only.",
                "Describe the square on CD.", "I.46",
                "Joyce: “Describe the square CEFD on CD.” (I.46)"))
    fr.append(F("Construction 2 — Diagonal", fig(stage=2),
                "The diagonal DE is drawn in black from D down to E.",
                "Join the diagonal DE.", "Post. 1",
                "Joyce: “join DE”. Byrne: “draw” the black line."))
    fr.append(F("Construction 3 — Through B", fig(stage=3),
                "A dotted line through B, parallel to CE, runs down to G on EF. It crosses DE at H.",
                "Through B draw a line parallel to CE. It cuts the diagonal at H.", "I.31",
                "Joyce: BG parallel to either EC or DF (I.31)."))
    fr.append(F("Construction 4 — Through H and A", fig(stage=4),
                "Through H a dash-dot line KM runs parallel to AB; through A a dotted line AK runs parallel to CL. "
                "The figure is complete: five pieces.",
                "Through H draw KM parallel to AB, and through A draw AK.", "I.31",
                "Joyce: KM through H parallel to AB or EF; AK through A parallel to CL or DM (I.31)."))
    # proof
    fr.append(F("Proof 1 — Equal bases", fig(fills=("AL", "CH")),
                "Black AL and yellow CH light up. They stand on equal bases AC and CB between the same parallels.",
                "AC equals CB, so black AL equals yellow CH.", "I.36",
                "Joyce: “since AC equals CB, AL equals CH” (I.36). Byrne cites pr. 1.36 too.",
                T(iK, EQ, iY)))
    fr.append(F("Proof 2 — Complements", fig(fills=("AL", "CH", "HF")),
                "Yellow HF lights up: CH and HF are the complements about the diagonal DE.",
                "Complements about the diagonal are equal: yellow CH equals yellow HF.", "I.43",
                "Joyce: “CH equals HF” (I.43), hence AL equals HF.", T(iY, EQ, iYv, EQ, iK)))
    fr.append(F("Proof 3 — Add the corner", fig(fills=("AL", "CH", "BM", "HF")),
                "Blue BM (the square on BD) is added to both: the row AM on one side, the yellow–blue–yellow "
                "L (the gnomon) on the other.",
                "Add the blue corner to each. The whole row equals the L-shaped gnomon.", "C.N. 2",
                "Joyce: “Add CM to each”: the whole AM equals the gnomon NOP. No citation on his page; it is Common Notion 2.",
                T(gnomon, EQ, row)))
    fr.append(F("Proof 4 — The row is AD by DB", fig(fills=("AL", "CH", "BM"),
                extra=[seg((0, -1.25), (5, -1.25), "k", 2), lab((2.5, -1.55), "AD", size=12),
                       seg((5.3, 0), (5.3, -1), "r", 4), lab((5.6, -0.5), "DB", size=12)]),
                "The row AM is measured: its length is AD and its height DM equals DB.",
                "The row is the rectangle AD by DB, since DM equals DB.", "",
                "Joyce: “AM is the rectangle AD by DB, for DM equals DB.” No citation (the square's sides).",
                T(row, EQ, AD, " · ", BD)))
    fr.append(F("Proof 5 — Square on the half", fig(fills=("LG",)),
                "Red LG lights up. It is the square on LH, which equals CB. Note: Byrne's red square stands on "
                "the blue line.",
                "The red square LG is the square on the half CB.", "",
                "Joyce states “LG equals the square on BC” with no citation; Byrne cites pr. 2.4. "
                "Joyce's II.4 page has no corollary, so the storyboard keeps Byrne's tag in the notes only.",
                T(iR, EQ, SQ(("b", 2)))))
    fr.append(F("Proof 6 — Add the red square", fig(fills=("AL", "CH", "BM", "LG", "HF")),
                "Red LG joins both sides. Rectangle + red square = gnomon + red square = the whole square on CD.",
                "Add the red square to both. Rectangle plus half's square fills the square on CD.", "C.N. 2",
                "Joyce: the gnomon plus LG is the whole square CEFD, the square on CD. Byrne: “const., ax. II”.",
                T(AD, " · ", BD, " + ", SQ(("b", 2)), EQ, whole, EQ, SQ(("b", 2), ("r", 1)))))
    # checks
    fr.append(F("Moving check — Slide D", fig(d=2, fills=("AL", "CH", "BM", "LG", "HF"), nums=True),
                "D slides out from BD = ½ to 3; shown at BD = 2. The pieces stretch but always refill the square: "
                "6·2 + 4 = 16 = 4². Table on the right: ½ → 6.25, 1 → 9, 2 → 16, 3 → 25, both sides each time.",
                "Wherever D goes, rectangle plus half's square equals the square on CD.", "",
                "Checked: (4 + d)·d + 4 = (2 + d)² for d = ½, 1, 2, 3.",
                "BD = ½: 4.5·0.5 + 4 = 6.25 = 2.5²<br>BD = 1: 5 + 4 = 9 = 3²<br>BD = 2: 12 + 4 = 16 = 4²<br>"
                "BD = 3: 21 + 4 = 25 = 5²", kind="ck"))
    fr.append(F("Small-number check", fig(fills=("AL", "CH", "BM", "LG", "HF"), nums=True),
                "AB = 4 (AC = CB = 2), BD = 1. Each piece shows its area: black 2, yellow 2, blue 1, red 4, yellow 2.",
                "Rectangle 5 × 1 = 5. Half's square 4. Total 9, and CD is 3: 3² = 9.", "",
                "", "AD · DB + CB² = 5 · 1 + 4 = <b>9</b> = 3² = CD²", kind="ck"))
    fr.append(F("Closing sentence", fig(fills=("AL", "CH", "BM", "LG", "HF")),
                "Full figure in colour, Byrne's equation under it.",
                "Bisect a line and extend it: the rectangle plus the half's square is one square.", "",
                "", stmt_eq))
    fr.append(F("Q.E.D.", qed_card("Bisected and Extended", "VI"),
                "Q.E.D. card with exactly three credit lines.", "Q.E.D."))
    cites = [("Square on CD", "pr. 1.46", "I.46"), ("Parallels", "pr. 1.31", "I.31"),
             ("AL = CH", "pr. 1.36", "I.36"), ("CH = HF", "pr. 1.43", "I.43"),
             ("Add CM / add LG", "ax. II", "none (C.N. 2)"),
             ("LG = square on CB", "pr. 2.4", "none")]
    return dict(n=6, roman="VI", name="Bisected and Extended", frames=fr, cites=cites,
                stmt="If a straight line is bisected and a straight line is added to it in a straight line, the "
                     "rectangle contained by the whole with the added line and the added line, together with the "
                     "square on the half, equals the square on the line made up of the half and the added line.",
                eq=stmt_eq, small="AB = 4, BD = 1", smallv="5·1 + 4 = 9 = 3²",
                notes=["Byrne colours the square on the blue half red, and the square on the red added piece blue. "
                       "Frames say so where it matters.",
                       "Byrne draws the rectangle AD by DB as a column on the right; Joyce's figure has it as the "
                       "row AM. The storyboard uses Joyce's row so the letters match his proof."])

# =====================================================================  II.7
def p7():
    def fig(z=2, stage=4, fills=(), nums=False, extra=()):
        y = 5 - z
        A, C, B, D, E = (0, 0), (y, 0), (5, 0), (0, 5), (5, 5)
        G, Fp = (y, z), (5, z)
        pcs = dict(AG=(0, 0, y, z, "y"), CF=(y, 0, 5, z, "b"), GE=(y, z, 5, 5, "k"), DG=(0, z, y, 5, "r"))
        el = []
        for k in fills:
            x0, y0, x1, y1, col = pcs[k]
            el.append(rect(x0, y0, x1, y1, col, 0.95))
            q = 0.25*(x1-x0) if (x1-x0) == (y1-y0) else 0
            if nums: el.append(num(((x0+x1)/2 + q, (y0+y1)/2 + q), f"{(x1-x0)*(y1-y0):g}", col="i" if col == "y" else "w"))
        if stage >= 1: el.append(rect(0, 0, 5, 5, "n", 1, "k", 2))
        if stage >= 2: el.append(seg(B, D, "k", 2))
        if stage >= 3: el.append(seg(C, (y, 5), "k", 2, "dot"))
        if stage >= 4: el.append(seg((0, z), (5, z), "k", 2, "dd"))
        el += path([("b", y), ("r", z)], (0, 0), w=5)
        el += [lab(A, "A", -8, 11), lab(C, "C", 0, 12), lab(B, "B", 8, 11)]
        if stage >= 1: el += [lab(D, "D", -9, -6), lab(E, "E", 9, -6)]
        if stage >= 3: el += [lab(G, "G", -11, 10)]
        if stage >= 4: el += [lab(Fp, "F", 10, 0)]
        el += list(extra)
        return Fig((-0.7, 6.0, -0.8, 5.7), el)

    AB, AC, CB = L(("b", 3), ("r", 2)), L(("b", 3)), L(("r", 2))
    stmt_eq = T(SQ(("b", 3), ("r", 2)), " + ", SQ(("r", 2)), EQ, "2 ", AB, " · ", CB, " + ", SQ(("b", 3)))
    iY, iK, iB, iR = I([(0, 0, 3, 2, "y")]), I([(0, 0, 2, 3, "k")]), I([(0, 0, 2, 2, "b")]), I([(0, 0, 3, 3, "r")])
    rowYB = I([(0, 0, 3, 2, "y"), (3, 0, 5, 2, "b")]); colKB = I([(0, 0, 2, 2, "b"), (0, 2, 2, 5, "k")])
    sq = I([(0, 0, 3, 2, "y"), (3, 0, 5, 2, "b"), (3, 2, 5, 5, "k"), (0, 2, 3, 5, "r")])
    for z in (1, 2, 3):
        y = 5 - z
        claim(f"II.7 fig z={z}: G on BD", y + z == 5)
        claim(f"II.7 fig z={z}: pieces fill 25", y*z + z*z + z*y + y*y == 25)
        claim(f"II.7 fig z={z}: AF + CE = 2 AB*CB", (y*z + z*z) + (z*z + z*y) == 2*5*z)
    full = ("AG", "CF", "GE", "DG")
    fr = []
    fr.append(F("Title", title_card("VII", "Whole and One Part"),
                "Title card with the red–yellow–blue rule.", "Square the whole, square one part."))
    fr.append(F("Statement and question", fig(stage=0),
                "Line AB drawn in two pieces: blue AC (3) and red CB (2). Byrne's equation fades in.",
                "Whole squared plus part squared: twice the rectangle, plus the other part squared?", "",
                "Matches Joyce II.7: squares on AB and BC equal twice AB by BC plus the square on CA.", stmt_eq))
    f0 = fig(fills=full)
    fr.append(F("Wrong turn 1 of 3 — Square term by term", overlay(f0, [
        rect(0, 2, 3, 5, "r", 0.95), rect(3, 0, 5, 2, "b", 0.95),
        rect(0, 0, 3, 2, "n", 1, "r", 2, "dash"), rect(3, 2, 5, 5, "n", 1, "r", 2, "dash"),
        num((1.5, 1), "?", 16, "r"), num((4, 3.5), "?", 16, "r"),
        num((2.5, -0.55), "9 + 4 + 4 = 17, not 29", 14, "r"), cross((5.6, 1))]),
        "Taking AB² as AC² + CB² gives 9 + 4, plus the extra 4: 17. The two rectangles are outlined red "
        "with question marks. True total: 29.",
        "Squaring part by part gives 17. The two 3-by-2 rectangles are missing.", "",
        "II.4 (square of a sum) already shows these two rectangles.", kind="wt"))
    fr.append(F("Wrong turn 2 of 3 — The other part", overlay(f0, [
        rect(0, 0, 5, 3, "n", 1, "r", 2, "dash"), num((2.5, 1.5), "5 × 3", 15, "r"),
        num((2.5, -0.55), "2·15 + 4 = 34, not 29", 14, "r"), cross((5.6, 1.5))]),
        "The rectangle is taken on AB by AC (5 × 3) instead of AB by CB. 30 + 4 = 34 ≠ 29.",
        "The rectangle must use the same part that is squared: 34 is wrong.", "",
        "Joyce: “twice the rectangle contained by the whole and the said segment”.", kind="wt"))
    fr.append(F("Wrong turn 3 of 3 — Rectangles fill the gnomon", overlay(f0, [
        rect(0, 0, 5, 2, "n", 1, "y", 3), rect(3, 0, 5, 5, "n", 1, "k", 3),
        rect(3, 0, 5, 2, "b", 0.95), num((4, 1), "×2", 14, "w"),
        num((2.5, 5.55), "10 + 10 = 20, gnomon 16", 14, "r"), cross((5.6, 3.5))]),
        "Strip AF (10) and column CE (10) are outlined. They overlap in the blue square CF, so together they "
        "are 20, while the gnomon is 25 − 9 = 16.",
        "The two rectangles overlap in the blue square: 20, not 16.", "",
        "Joyce: AF + CE equal the gnomon KLM plus the square CF; the overlap is counted twice.", kind="wt"))
    fr.append(F("Scorecard", scorecard([
        (False, "Square term by term", "17 vs 29"), (False, "Rectangle on other part", "34 vs 29"),
        (False, "Overlap ignored", "20 vs 16"), (True, "Euclid's square on AB", "29 = 29")]),
        "Scorecard: three crosses, Euclid's route ticked.", "Now Euclid's way: one square on AB, cut in four.", kind="ck"))
    fr.append(F("Construction 1 — Square on AB", fig(stage=1), "Square ADEB drawn on AB, above the line.",
                "Describe the square ADEB on AB.", "I.46", "Joyce: “Describe the square ADEB on AB” (I.46)."))
    fr.append(F("Construction 2 — Diagonal", fig(stage=2), "Diagonal BD drawn in black.",
                "Draw the diagonal from B to D.", "Post. 1", "Byrne: “draw (post. I)”. Joyce: “let the figure be drawn”."))
    fr.append(F("Construction 3 — Through C", fig(stage=3),
                "Through C a dotted line parallel to AD runs up; it cuts the diagonal at G.",
                "Through C draw a parallel to AD; it meets the diagonal at G.", "I.31", "Joyce cites I.31 for the figure."))
    fr.append(F("Construction 4 — Through G", fig(stage=4),
                "Through G a dash-dot line runs parallel to AB, meeting BE at F. Four pieces: yellow, blue, black, red.",
                "Through G draw a parallel to AB. The square is in four pieces.", "I.31", ""))
    fr.append(F("Proof 1 — Complements", fig(fills=("AG", "GE")),
                "Yellow AG and black GE light up: complements about the diagonal.",
                "The complements are equal: yellow equals black.", "I.43",
                "Joyce: “AG equals GE” (I.43). Byrne: pr. 1.43.", T(iY, EQ, iK)))
    fr.append(F("Proof 2 — Add the blue square", fig(fills=("AG", "CF", "GE")),
                "Blue CF is added to each: strip AF (yellow + blue) and column CE (blue + black).",
                "Add the blue square to both: the strip equals the column.", "C.N. 2",
                "Joyce: “add CF to each; the whole AF equals the whole CE.”", T(rowYB, EQ, colKB)))
    fr.append(F("Proof 3 — Each is AB by BC", fig(fills=("AG", "CF"),
                extra=[seg((5.35, 0), (5.35, 2), "r", 4), lab((5.7, 1), "BF", size=12)]),
                "The strip AF is measured: length AB, height BF = BC.",
                "The strip is AB by BC, because BF equals BC. So both are AB by BC.", "",
                "Joyce gives the inline reason “for BF equals BC”, no citation. Byrne cites pr. 2.4 for the blue square.",
                T(rowYB, EQ, colKB, EQ, AB, " · ", CB)))
    fr.append(F("Proof 4 — Red is the square on AC", fig(fills=("DG",)),
                "Red DG lights up: the square on AC. Byrne colours it red though AC is blue.",
                "The red square is the square on AC.", "",
                "Joyce: “DG, which is the square on AC”, no citation; Byrne cites pr. 2.4.", T(iR, EQ, SQ(("b", 3)))))
    fr.append(F("Proof 5 — Put it together", fig(fills=full),
                "Strip + column + red = the whole square plus the blue square counted again.",
                "Twice AB by BC, plus AC's square, fills the square on AB plus the blue square.", "C.N. 2",
                "Joyce: gnomon KLM + squares BG and GD = ADEB + CF = squares on AB and BC.",
                T(rowYB, " + ", colKB, " + ", iR, EQ, sq, " + ", iB)))
    fr.append(F("Result", fig(fills=full),
                "Byrne's final line under the full figure.",
                "So AB² + BC² = 2·AB·BC + AC².", "", "", stmt_eq))
    fr.append(F("Moving check — Slide C", fig(z=3, fills=full, nums=True),
                "C slides along AB; shown at CB = 3 (AC = 2): pieces 6, 9, 6, 4. Table of four positions.",
                "Wherever C is, both sides agree.", "", "Checked: 25 + c² = 10c + (5 − c)² for c = 1, 2, 3, 4.",
                "CB = 1: 26 = 10 + 16<br>CB = 2: 29 = 20 + 9<br>CB = 3: 34 = 30 + 4<br>CB = 4: 41 = 40 + 1", kind="ck"))
    fr.append(F("Small-number check", fig(fills=full, nums=True),
                "AB = 5, AC = 3, CB = 2. Areas shown: yellow 6, blue 4, black 6, red 9.",
                "25 + 4 = 29, and 2·5·2 + 9 = 29.", "", "", "AB² + CB² = 25 + 4 = <b>29</b> = 2·10 + 9", kind="ck"))
    fr.append(F("Closing sentence", fig(fills=full), "Full figure.",
                "Whole squared plus one part squared: twice their rectangle plus the other part squared."))
    fr.append(F("Q.E.D.", qed_card("Whole and One Part", "VII"), "Q.E.D. card, three credit lines.", "Q.E.D."))
    cites = [("Square on AB", "pr. 1.46", "I.46"), ("Diagonal", "post. I", "—"), ("Parallels", "—", "I.31"),
             ("AG = GE", "pr. 1.43", "I.43"), ("Blue = square on CB", "pr. 2.4", "none (BF = BC)"),
             ("Red = square on AC", "pr. 2.4", "none")]
    return dict(n=7, roman="VII", name="Whole and One Part", frames=fr, cites=cites,
                stmt="If a straight line is cut at random, then the sum of the square on the whole and that on one of "
                     "the segments equals twice the rectangle contained by the whole and the said segment plus the "
                     "square on the remaining segment.",
                eq=stmt_eq, small="AB = 5, AC = 3, CB = 2", smallv="25 + 4 = 20 + 9 = 29",
                notes=["Byrne's figure has the diagonal from bottom-left to top-right; the storyboard uses Joyce's "
                       "letters ADEB with the diagonal BD, the same four pieces mirrored.",
                       "Byrne colours the square on blue AC red, and the square on red CB blue."])

# =====================================================================  II.8
def p8():
    def fig(z=2, stage=4, fills=None, nums=False, extra=(), mode=None):
        x = 5; y = x - z; s = x + z
        A, C, B, D = (0, 0), (y, 0), (x, 0), (s, 0)
        el = []
        if fills:
            for (x0, y0, x1, y1, col) in fills:
                el.append(rect(x0, y0, x1, y1, col, 0.92))
                q = 0.25*(x1-x0) if (x1-x0) == (y1-y0) else 0
                if nums: el.append(num(((x0+x1)/2 + q, (y0+y1)/2 + q), f"{(x1-x0)*(y1-y0):g}", col="i" if col in "ypw" else "w"))
        if stage >= 1: el.append(rect(0, 0, s, s, "n", 1, "k", 2))
        if stage >= 2: el.append(seg(D, (0, s), "k", 2))
        if stage >= 3: el += [seg(C, (y, s), "k", 1.6, "dot"), seg(B, (x, s), "k", 1.6, "dot")]
        if stage >= 4: el += [seg((0, z), (s, z), "k", 1.6, "dd"), seg((0, s - y), (s, s - y), "k", 1.6, "dd")]
        el += path([("b", y), ("r", z), ("y", z)], (0, 0), w=5)
        el += [lab(A, "A", -8, 11), lab(C, "C", 0, 12), lab(B, "B", 0, 12), lab(D, "D", 8, 11)]
        if stage >= 1: el += [lab((0, s), "E", -9, -6), lab((s, s), "F", 9, -6)]
        el += list(extra)
        return Fig((-0.8, s + 1.0, -0.9, s + 0.7), el)

    AB, CB, AC = L(("b", 3), ("r", 2)), L(("r", 2)), L(("b", 3))
    AD = (("b", 3), ("r", 2), ("y", 2))
    stmt_eq = T(SQ(*AD), " = 4 · ", AB, " · ", CB, " + ", SQ(("b", 3)))
    # pieces (z=2): columns [0,3],[3,5],[5,7]; rows [0,2],[2,4],[4,7]
    ii4 = [(0, 2, 5, 7, "p"), (5, 0, 7, 2, "y"), (0, 0, 5, 2, "k"), (5, 2, 7, 7, "k")]
    ii7 = [(0, 4, 3, 7, "b"), (3, 2, 5, 4, "r"), (0, 2, 3, 4, "k"), (3, 4, 5, 7, "k"), (5, 0, 7, 2, "r"),
           (0, 0, 5, 2, "k"), (5, 2, 7, 7, "k")]
    # Euclid's gnomon: 3x2 cells black, 2x2 cells red, square on AC white
    def gnomon(z):
        x = 5; y = x - z; s = x + z
        out = [(0, 2*z, y, s, "w")]
        for i, (x0, x1) in enumerate([(0, y), (y, x), (x, s)]):
            for j, (y0, y1) in enumerate([(0, z), (z, 2*z), (2*z, s)]):
                if (i, j) == (0, 2): continue
                out.append((x0, y0, x1, y1, "r" if (x1-x0) == (y1-y0) == z else "k"))
        return out
    for zz in (1, 2, 3, 4):
        g_ = gnomon(zz)[1:]
        claim(f"II.8 gnomon z={zz} = 4*5*z", sum((c[2]-c[0])*(c[3]-c[1]) for c in g_) == 20*zz)
        claim(f"II.8 corner square z={zz} = AC^2", (5-zz)**2 + 20*zz == (5+zz)**2)
    gn = gnomon(2)[1:]
    claim("II.8 fig: diagonal DE through (3,4) and (5,2)", 7 - 3 == 4 and 7 - 5 == 2)
    claim("II.8 fig: II.4 pieces 25+4+10+10 = 49", 25 + 4 + 10 + 10 == 49)
    claim("II.8 fig: gnomon cells sum 40", sum((c[2]-c[0])*(c[3]-c[1]) for c in gn) == 40)
    claim("II.8 fig: 4 black(6) + 4 red(4)", sorted((c[2]-c[0])*(c[3]-c[1]) for c in gn) == [4]*4 + [6]*4)
    full = [(0, 4, 3, 7, "w")] + gn
    fr = []
    fr.append(F("Title", title_card("VIII", "Four Rectangles and Square"), "Title card.",
                "Add a part to the whole and square it."))
    fr.append(F("Statement and question", fig(stage=0),
                "AB drawn as blue AC (3) and red CB (2); then it is produced by yellow BD equal to CB.",
                "Square on AB plus BC: four rectangles AB by BC, and the square on AC?", "",
                "Matches Joyce II.8: four times AB by BC plus the square on AC equals the square on AB and BC as one line.",
                stmt_eq))
    f0 = fig(fills=full)
    fr.append(F("Wrong turn 1 of 3 — Just four rectangles", overlay(f0, [
        rect(0, 4, 3, 7, "n", 1, "r", 2.5, "dash"), num((1.5, 5.5), "?", 18, "r"),
        num((3.5, -0.6), "4·10 = 40, not 49", 14, "r"), cross((7.6, 5.5))]),
        "Only the four rectangles are counted: 40. The corner square on AC is outlined red with a question mark.",
        "Four rectangles give 40; the square is 49. The corner square on AC is missing.", "", "", kind="wt"))
    fr.append(F("Wrong turn 2 of 3 — Wrong extra square", overlay(f0, [
        rect(0, 5, 2, 7, "r", 0.9), rect(0, 4, 3, 7, "n", 1, "r", 2.5, "dash"),
        num((3.5, -0.6), "40 + 4 = 44, not 49", 14, "r"), cross((7.6, 5.5))]),
        "The square on CB (4) is put in the corner instead of the square on AC (9). 44 ≠ 49.",
        "The extra square is on AC, the other part, not on CB.", "", "", kind="wt"))
    fr.append(F("Wrong turn 3 of 3 — All eight pieces equal", overlay(f0, [
        num((3.5, -0.6), "8 × 6 + 9 = 57, not 49", 14, "r"), cross((7.6, 3))]),
        "Euclid's gnomon has eight pieces; assuming they are all 6 gives 57. Four are 6 (black), four are 4 (red).",
        "The eight pieces are equal four by four, not all alike: 57 is wrong.", "",
        "Joyce: DK, CK, GR, RN are equal, and AG, MQ, QL, RF are equal: two groups of four.", kind="wt"))
    fr.append(F("Scorecard", scorecard([
        (False, "Four rectangles only", "40 vs 49"), (False, "Square on CB", "44 vs 49"),
        (False, "Eight equal pieces", "57 vs 49"), (True, "Byrne's II.4 + II.7", "49 = 49")]),
        "Scorecard.", "Now Byrne's route, which leans on II.4 and II.7.", kind="ck"))
    fr.append(F("Construction 1 — Produce AB", fig(stage=0),
                "Yellow BD is laid off beyond B, equal to red CB.", "Produce AB to D, making BD equal to CB.", "I.3",
                "Joyce cites I.3 here. Byrne: “produce … and make yellow = red”."))
    fr.append(F("Construction 2 — Square on AD", fig(stage=1), "Square AEFD on AD (side 7), outline only.",
                "Construct the square on AD.", "I.46", "Joyce: square AEFD on AD (I.46)."))
    fr.append(F("Construction 3 — Diagonal", fig(stage=2), "Diagonal DE drawn.", "Draw the diagonal DE.", "Post. 1",
                "Joyce: join DE. Byrne's diagonal runs the other way; the pieces are the same, mirrored."))
    fr.append(F("Construction 4 — Parallels", fig(stage=4),
                "Dotted verticals through C and B; dash-dot horizontals where they cross the diagonal. A 3-by-3 grid.",
                "Draw parallels through C and B, and through the crossings on the diagonal.", "I.31",
                "Joyce cites I.31 for the parallels; his figure names the pieces DK, CK, GR, RN, AG, MQ, QL, RF."))
    fr.append(F("Proof 1 — Use II.4", fig(fills=ii4),
                "Square on AB (pale, top-left 5 × 5), square on BD (yellow, corner), two rectangles AB by BD (black).",
                "By II.4, AD² is AB², BD², and two rectangles AB by BD.", "II.4",
                "Byrne's own step. Joyce's proof does not use II.4 here.",
                T(SQ(*AD), EQ, SQ(("y", 2)), " + ", SQ(("b", 3), ("r", 2)), " + 2 · ", AB, " · ", L(("y", 2)))))
    fr.append(F("Proof 2 — Use II.7", fig(fills=ii7),
                "Inside the square on AB: blue square on AC (corner E), a red square on CB, and two black 3-by-2 "
                "pieces AC by CB. The yellow corner square at D turns red, since BD = CB.",
                "By II.7, CB² + AB² is twice AB by CB, plus AC².", "II.7",
                "Byrne's step (pr. 2.7). Not in Joyce's proof.",
                T(SQ(("r", 2)), " + ", SQ(("b", 3), ("r", 2)), EQ, "2 · ", AB, " · ", CB, " + ", SQ(("b", 3)))))
    fr.append(F("Proof 3 — Count the rectangles", fig(fills=ii7),
                "The two long black strips (II.4) are AB by BC. Each 3-by-2 black piece plus a red square is another "
                "AB by BC (II.7). Four in all; the blue square stays.",
                "BD equals CB, so AD² is four rectangles AB by BC plus the square on AC.", "",
                "Same conclusion as Joyce.", stmt_eq))
    fr.append(F("Euclid's own route (Joyce)", fig(fills=full, nums=True),
                "The square on AC (9) is cut from the corner. The gnomon left has eight pieces: four black (6) and four "
                "red (4). Each black + red pair is 10 = AB by BD.",
                "Euclid's way: the gnomon is eight pieces, which make four rectangles AB by BC.", "I.36, I.43",
                "Joyce's proof: DK = CK = GR = RN and AG = MQ = QL = RF (I.36, I.43, I.34); the gnomon STU is four "
                "times AK; add the square on AC.", "4 × (6 + 4) + 9 = 40 + 9 = 49", kind="ck"))
    fr.append(F("Moving check — Slide C", fig(z=1, fills=gnomon(1), nums=True), "C slides; shown at CB = 1 (AD = 6): corner square 16, gnomon 20. Table of four.",
                "Wherever C is, the identity holds.", "", "Checked: (5 + c)² = 20c + (5 − c)² for c = 1…4.",
                "CB = 1: 36 = 20 + 16<br>CB = 2: 49 = 40 + 9<br>CB = 3: 64 = 60 + 4<br>CB = 4: 81 = 80 + 1", kind="ck"))
    fr.append(F("Small-number check", fig(fills=full, nums=True),
                "AB = 5, AC = 3, CB = BD = 2, AD = 7. Areas in each piece.", "7² = 49 = 4·5·2 + 3².", "", "",
                "AD² = <b>49</b> = 4 · 10 + 9", kind="ck"))
    fr.append(F("Closing sentence", fig(fills=full), "Full figure.",
                "Whole plus part, squared: four rectangles of whole by part, and the other part squared."))
    fr.append(F("Q.E.D.", qed_card("Four Rectangles and Square", "VIII"), "Q.E.D. card.", "Q.E.D."))
    cites = [("BD = CB", "—", "I.3"), ("Square on AD", "pr. 1.46", "I.46"), ("Parallels", "pr. 1.31", "I.31"),
             ("Main step", "pr. 2.4 and pr. 2.7", "I.34, I.36, I.43 (eight-piece gnomon)")]
    return dict(n=8, roman="VIII", name="Four Rectangles and Square", frames=fr, cites=cites,
                stmt="If a straight line is cut at random, then four times the rectangle contained by the whole and one "
                     "of the segments plus the square on the remaining segment equals the square described on the whole "
                     "and the aforesaid segment as on one straight line.",
                eq=stmt_eq, small="AB = 5, CB = 2", smallv="49 = 40 + 9",
                notes=["<b>Byrne's proof is not Euclid's.</b> Byrne uses II.4 and II.7; Joyce's text builds an "
                       "eight-piece gnomon. The storyboard follows Byrne, then shows Euclid's route as an extra frame.",
                       "Joyce's guide notes II.8 is not used anywhere else in the Elements."])

# =====================================================================  II.9
def p9():
    A, C, D, B, E, Fp, G = (0, 0), (4, 0), (5, 0), (8, 0), (4, 4), (5, 3), (4, 3)
    def fig(stage=3, angles=(), extra=(), cd=1):
        Dx = 4 + cd; Dd = (Dx, 0); Ff = (Dx, 8 - Dx); Gg = (4, 8 - Dx)
        el = []
        if stage >= 1: el.append(seg(C, E, "b", 3, "dd"))
        if stage >= 2: el += [seg(A, E, "k", 2.5, "dot"), seg(E, Ff, "k", 2.5), seg(Ff, B, "y", 3, "dash")]
        if stage >= 3: el += [seg(Dd, Ff, "r", 3, "dd"), seg(Gg, Ff, "k", 2.5), seg(A, Ff, "k", 2.5)]
        for a in angles: el.append(a)
        el += path([("b", 4), ("y", cd), ("r", 4 - cd)], (0, 0), w=5)
        el += [lab(A, "A", -6, 11), lab(C, "C", 0, 12), lab(Dd, "D", 0, 12), lab(B, "B", 6, 11)]
        if stage >= 1: el.append(lab(E, "E", 0, -11))
        if stage >= 3: el += [lab(Ff, "F", 10, -5), lab(Gg, "G", -10, 0)]
        el += list(extra)
        return Fig((-0.7, 8.7, -0.9, 4.7), el)
    wA, wEl = wedge3(A, B, E, "y", 0.9), wedge3(E, A, C, "y", 0.6)
    wEr, wB = wedge3(E, C, B, "r", 0.6), wedge3(B, E, A, "b", 0.9)
    wF1, wF2 = wedge3(Fp, G, E, "r", 0.45), wedge3(Fp, B, D, "k", 0.45)
    AD, DB = L(("b", 4), ("y", 1)), L(("r", 3))
    stmt_eq = T(SQ(("b", 4), ("y", 1)), " + ", SQ(("r", 3)), EQ, "2 · ", SQ(("b", 4)), " + 2 · ", SQ(("y", 1)))
    fr = []
    fr.append(F("Title", title_card("IX", "Unequal Parts Doubled"), "Title card.", "Cut a line equally, then unequally."))
    fr.append(F("Statement and question", fig(stage=0),
                "AB (8) drawn: blue AC (4) is the half; yellow CD (1) and red DB (3) make the other half.",
                "Squares on the unequal parts: double the half's square plus CD's square?", "",
                "Matches Joyce II.9: AD² + DB² is double AC² + CD².", stmt_eq))
    f0 = fig(stage=3)
    fr.append(F("Wrong turn 1 of 3 — Forget the double", overlay(f0, [
        num((4, -0.6), "25 + 9 = 34, but 16 + 1 = 17", 14, "r"), cross((8.3, 2))]),
        "AD² + DB² = 25 + 9 = 34 is set against AC² + CD² = 17 with no doubling.",
        "Without doubling, 17 is only half of 34.", "", "", kind="wt"))
    fr.append(F("Wrong turn 2 of 3 — Drop CD", overlay(f0, [
        num((4, -0.6), "34 against 2·16 = 32", 14, "r"), cross((8.3, 2))]),
        "Only the half is doubled: 2 × 16 = 32 ≠ 34. CD's square (1, doubled to 2) is missing.",
        "Doubling only the half gives 32. The piece between the cuts counts too.", "", "", kind="wt"))
    E3 = (4, 3); F3 = (5, 2.25)
    wt3 = Fig((-0.7, 8.7, -0.9, 4.7), [seg(C, E3, "b", 3, "dd"), seg(A, E3, "k", 2.5, "dot"), seg(E3, B, "k", 2.5),
             seg(D, F3, "r", 3, "dd"), seg(A, F3, "k", 2.5)] + path([("b", 4), ("y", 1), ("r", 3)], (0, 0), w=5) +
            [num((4, -0.6), "AE² + EF² = 26.56, AF² = 30.06", 13, "r"), lab(E3, "E", 0, -11), cross((7.6, 3.3))])
    fr.append(F("Wrong turn 3 of 3 — Any height for E", wt3,
                "CE is drawn 3 instead of 4 (not equal to AC). Angle AEB is no longer right, so Pythagoras at E fails: "
                "26.56 ≠ 30.06.",
                "If CE is not equal to AC, the angle at E is not right and the proof breaks.", "",
                "Joyce: CE is made equal to AC (I.3), which makes each base angle half a right angle.", kind="wt"))
    fr.append(F("Scorecard", scorecard([
        (False, "No doubling", "17 vs 34"), (False, "Drop CD", "32 vs 34"), (False, "CE any height", "26.6 vs 30.1"),
        (True, "Euclid's right triangles", "34 = 34")]), "Scorecard.",
        "Now Euclid's way: right triangles and Pythagoras.", kind="ck"))
    fr.append(F("Construction 1 — CE at right angles", fig(stage=1, extra=[right_mark(C, (1, 0), (0, 1))]),
                "Blue dash-dot CE rises at C at right angles, equal to AC (4).",
                "At C raise CE at right angles, equal to AC.", "I.11, I.3", "Joyce: I.11 and I.3."))
    fr.append(F("Construction 2 — Join EA, EB", fig(stage=2), "Dotted EA and EB (black above F, yellow dashed below).",
                "Join EA and EB.", "Post. 1", ""))
    fr.append(F("Construction 3 — DF, FG, AF", fig(stage=3),
                "Through D, red dash-dot DF parallel to CE meets EB at F. Through F, FG parallel to AB meets CE at G. "
                "Join AF.", "Draw DF parallel to CE, FG parallel to AB, and join AF.", "I.31",
                "Joyce: DF through D parallel to EC, FG through F parallel to AB; join AF (I.31)."))
    fr.append(F("Proof 1 — Half right angles at A and E", fig(angles=[wA, wEl]),
                "Yellow angles at A and at E (left) light up. Triangle ACE is isosceles and right-angled at C.",
                "AC equals CE, so the yellow angles are equal: each half a right angle.", "I.5, I.32",
                "Joyce: I.5 then I.32. Byrne: pr. 1.5, pr. 1.32.", T(W_("y"), EQ, W_("y"), " = ½ right angle")))
    fr.append(F("Proof 2 — Right angle at E", fig(angles=[wA, wEl, wEr, wB]),
                "Blue at B and red at E (right) light up. Yellow + red at E make a right angle.",
                "Likewise at B. So angle AEB is right.", "I.5, I.32",
                "Joyce: same for CEB and EBC; whole AEB is right.", T(W_("y"), " + ", W_("r"), " = right angle")))
    fr.append(F("Proof 3 — Two isosceles triangles", fig(angles=[wEr, wB, wF1, wF2],
                extra=[seg(G, E, "b", 4), seg(G, Fp, "k", 4)]),
                "Red at F (angle EFG) and black at F (angle BFD) are each half a right angle. EG and GF highlight; "
                "then DF and DB.", "So EG equals GF, and DF equals DB.", "I.29, I.32, I.6",
                "Joyce: angle EFG is half right, so EG = GF; angle BFD half right, so FD = DB (I.29, I.32, I.6).",
                T(L(("b", 1)), EQ, L(("k", 1)), EQ, L(("y", 1)), ",  ", L(("r", 3, "dd")), EQ, L(("r", 3)))))
    fr.append(F("Proof 4 — AE² is twice AC²", fig(extra=[seg(A, E, "k", 5, "dot")]),
                "AE glows. Triangle ACE: AE² = AC² + CE² = 2·AC².", "AE squared is twice AC squared.", "I.47",
                "Joyce: AE² = 2AC² (I.47).", T(SQ(("k", 4, "dot")), " = 2 · ", SQ(("b", 4)))))
    fr.append(F("Proof 5 — EF² is twice CD²", fig(extra=[seg(E, Fp, "k", 5)]),
                "EF glows. Triangle EGF: EF² = 2·GF², and GF = CD.", "EF squared is twice GF squared, and GF equals CD.",
                "I.47, I.34", "Joyce: EF² = 2GF² (I.47); GF = CD (I.34).", T(SQ(("k", 1.4)), " = 2 · ", SQ(("y", 1)))))
    fr.append(F("Proof 6 — AF² two ways", fig(angles=[wEl, wEr], extra=[seg(A, Fp, "k", 5)]),
                "AF glows. Angle AEF is right: AF² = AE² + EF². Angle ADF is right: AF² = AD² + DF².",
                "AF squared is AE² + EF², and also AD² + DF².", "I.47",
                "Joyce: AF² = AE² + EF² = 2(AC² + CD²); AF² = AD² + DF² (I.47).",
                T(SQ(("k", 5.1)), EQ, SQ(("k", 4, "dot")), " + ", SQ(("k", 1.4)), EQ, SQ(("b", 4), ("y", 1)), " + ",
                  SQ(("r", 3, "dd")))))
    fr.append(F("Proof 7 — Swap DF for DB", fig(), "DF is replaced by DB (equal). Byrne's last line appears.",
                "DF equals DB, so AD² + DB² is double AC² + CD².", "", "Joyce's conclusion, Q.E.D.", stmt_eq))
    fr.append(F("Moving check — Slide D", fig(cd=2), "D slides from C toward B; shown at CD = 2. Table.",
                "Wherever D is, both sides agree.", "", "Checked: (4 + d)² + (4 − d)² = 2(16 + d²) for d = 0…3.",
                "CD = 0: 32 = 2·16<br>CD = 1: 34 = 2·17<br>CD = 2: 40 = 2·20<br>CD = 3: 50 = 2·25", kind="ck"))
    fr.append(F("Small-number check", fig(angles=[wEl, wEr]),
                "AB = 8: AC = 4, CD = 1, DB = 3, AD = 5. AE² = 32, EF² = 2, AF² = 34.",
                "25 + 9 = 34, and 2·16 + 2·1 = 34.", "", "", "AD² + DB² = 25 + 9 = <b>34</b> = 2(16 + 1)", kind="ck"))
    fr.append(F("Closing sentence", fig(angles=[wA, wEl, wEr, wB]), "Full figure.",
                "Unequal parts squared make double the half's square and the middle piece's square."))
    fr.append(F("Q.E.D.", qed_card("Unequal Parts Doubled", "IX"), "Q.E.D. card.", "Q.E.D."))
    cites = [("CE ⊥ AB, CE = AC", "—", "I.11, I.3"), ("Parallels", "—", "I.31"), ("Half right angles", "pr. 1.5, 1.32", "I.5, I.32"),
             ("EG = GF, FD = DB", "pr. 1.6, 1.34 (and 1.29)", "I.29, I.32, I.6"), ("GF = CD", "pr. 1.34", "I.34"),
             ("Squares", "pr. 1.47", "I.47")]
    return dict(n=9, roman="IX", name="Unequal Parts Doubled", frames=fr, cites=cites,
                stmt="If a straight line is cut into equal and unequal segments, then the sum of the squares on the "
                     "unequal segments of the whole is double the sum of the square on the half and the square on the "
                     "straight line between the points of section.",
                eq=stmt_eq, small="AC = 4, CD = 1, DB = 3", smallv="25 + 9 = 2(16 + 1) = 34",
                notes=["Byrne's page gives no construction citations; Joyce cites I.11, I.3 and I.31.",
                       "Joyce's guide also shows a cut-and-paste proof; the storyboard follows Euclid's right-triangle proof, as Byrne does."])

# =====================================================================  II.10
def p10():
    A, C, B, D, E, Fp, G = (0, 0), (2, 0), (4, 0), (5, 0), (2, 2), (5, 2), (5, -1)
    def fig(stage=4, angles=(), extra=(), bd=1):
        Dx = 4 + bd; Dd = (Dx, 0); Ff = (Dx, 2); Gg = (Dx, 4 - Dx)
        el = []
        if stage >= 1: el.append(seg(C, E, "r", 3))
        if stage >= 2: el += [seg(A, E, "b", 2.5, "dot"), seg(E, B, "k", 2.5)]
        if stage >= 3: el += [seg(E, Ff, "y", 3, "dd"), seg(Ff, Dd, "r", 3)]
        if stage >= 4: el += [seg(B, Gg, "k", 2.5, "dash"), seg(Dd, Gg, "r", 3, "dot"), seg(A, Gg, "k", 2.5)]
        for a in angles: el.append(a)
        el += path([("r", 2), ("y", 2), ("b", bd)], (0, 0), w=5)
        el += [lab(A, "A", -9, 0), lab(C, "C", 0, 12), lab(B, "B", -3, 12), lab(Dd, "D", 11, 0)]
        if stage >= 1: el.append(lab(E, "E", 0, -11))
        if stage >= 3: el.append(lab(Ff, "F", 9, -8))
        if stage >= 4: el.append(lab(Gg, "G", 9, 8))
        el += list(extra)
        return Fig((-0.7, 4.8 + bd, -0.6 - bd, 2.7), el)
    wA, wEl = wedge3(A, B, E, "k", 0.7), wedge3(E, A, C, "y", 0.5)
    wEr, wB = wedge3(E, C, B, "y", 0.5), wedge3(B, E, A, "r", 0.6)
    wBg, wG = wedge3(B, D, G, "y", 0.45), wedge3(G, B, D, "b", 0.45)
    wGf = wedge3(G, E, Fp, "b", 0.6)
    stmt_eq = T(SQ(("r", 2), ("y", 2), ("b", 1)), " + ", SQ(("b", 1)), EQ, "2 · ", SQ(("y", 2)), " + 2 · ",
                SQ(("y", 2), ("b", 1)))
    fr = []
    fr.append(F("Title", title_card("X", "Extended Parts Doubled"), "Title card.", "Bisect a line, then extend it."))
    fr.append(F("Statement and question", fig(stage=0),
                "AB (4) drawn as red AC and yellow CB (2 each), extended by blue BD (1).",
                "Squares on AD and BD: double the half's square plus CD's square?", "",
                "Matches Joyce II.10: AD² + DB² is double AC² + CD².", stmt_eq))
    f0 = fig()
    fr.append(F("Wrong turn 1 of 3 — Forget the double", overlay(f0, [
        num((2.5, 2.45), "25 + 1 = 26, but 4 + 9 = 13", 14, "r"), cross((5.6, 1))]),
        "26 against 13: the doubling is left out.", "Without doubling, 13 is half of 26.", "", "", kind="wt"))
    fr.append(F("Wrong turn 2 of 3 — Drop the added square", overlay(f0, [
        num((2.5, 2.45), "AD² = 25, but 2(4 + 9) = 26", 14, "r"), cross((5.6, 1))]),
        "Only AD² is used: 25 against 26. BD² = 1 is missing.",
        "The square on the added line BD counts too: 25 is one short.", "", "", kind="wt"))
    up = Fig((-0.7, 5.8, -1.6, 4.4), [seg(C, E, "r", 3), seg(A, E, "b", 2.5, "dot"), seg(B, (0, 4), "k", 2.5),
             seg(E, Fp, "y", 3, "dd"), seg(D, (5, 4.2), "r", 3), seg((5, 2), (5, 4.2), "r", 3, "dot"),
             seg(B, (0.2, 3.8), "k", 2.5, "dash")] + path([("r", 2), ("y", 2), ("b", 1)], (0, 0), w=5) +
             [num((2.5, -0.9), "Above AD they spread apart", 13, "r"), cross((3.6, 3.7)),
              lab(A, "A", -9, 0), lab(C, "C", 0, 12), lab(B, "B", 0, 12), lab(D, "D", 0, 12),
              lab(E, "E", -10, 0), lab(Fp, "F", 9, 6)])
    fr.append(F("Wrong turn 3 of 3 — Look for G above", up,
                "FD is extended upward and EB beyond E: the lines spread apart. They meet only below AD, past B and D.",
                "Above the line, EB and FD never meet. They meet below, where the angles are small.", "Post. 5",
                "Joyce: angles FEB + EFD are less than two right angles, so EB, FD meet beyond B, D (Post. 5). "
                "Byrne gives no reason here.", kind="wt"))
    fr.append(F("Scorecard", scorecard([
        (False, "No doubling", "13 vs 26"), (False, "Drop BD²", "25 vs 26"), (False, "G above AD", "no meeting"),
        (True, "Euclid's right triangles", "26 = 26")]), "Scorecard.",
        "Now Euclid's way: right triangles below the line.", kind="ck"))
    fr.append(F("Construction 1 — CE at right angles", fig(stage=1, extra=[right_mark(C, (1, 0), (0, 1))]),
                "Red CE rises at C at right angles, equal to AC (2).", "At C raise CE at right angles, equal to AC.",
                "I.11, I.3", "Joyce: I.11, I.3."))
    fr.append(F("Construction 2 — Join EA, EB", fig(stage=2), "Blue dotted EA and black EB.", "Join EA and EB.", "Post. 1", ""))
    fr.append(F("Construction 3 — EF and FD", fig(stage=3),
                "Through E, yellow dash-dot EF parallel to AD; through D, red FD parallel to CE. They meet at F.",
                "Draw EF parallel to AD and DF parallel to CE.", "I.31", "Joyce: I.31."))
    fr.append(F("Construction 4 — Meet at G", fig(stage=4),
                "EB (black dashed past B) and FD (red dotted past D) are extended to meet at G below the line. Join AG.",
                "Extend EB and FD to meet at G, and join AG.", "Post. 5", "Joyce: I.29 then Post. 5."))
    fr.append(F("Proof 1 — Right angle at E", fig(angles=[wA, wEl, wEr, wB]),
                "Black at A and yellow at E (left): half right. Red at B and yellow at E (right): half right.",
                "Both triangles at C are isosceles: angle AEB is a right angle.", "I.5, I.32",
                "Joyce: I.5, I.32. Byrne: “∴ yellow = a right angle”.", T(W_("y", 90), " = right angle")))
    fr.append(F("Proof 2 — BD equals DG", fig(angles=[wBg, wG], extra=[seg(D, G, "r", 5)]),
                "Angle DBG (yellow, vertical to EBC) and angle DGB (blue) light up; BDG is right. DG glows.",
                "Triangle BDG has two half right angles, so DG equals BD.", "I.15, I.29, I.32, I.6",
                "Joyce: I.15, I.29, I.32, I.6. Byrne: pr. 1.5, 1.32, 1.29, 1.34 then 1.6.", T(L(("b", 1)), EQ, L(("r", 1, "dot")))))
    fr.append(F("Proof 3 — EF equals FG", fig(angles=[wGf], extra=[seg(E, Fp, "y", 5), seg(Fp, G, "r", 5)]),
                "Angle EGF (blue) is half right, F is right: EF and FG glow. EF also equals CD.",
                "EF equals FG, and EF equals CD.", "I.34, I.32, I.6", "Joyce: I.34, I.32, I.6.",
                T(L(("y", 2), ("b", 1)), EQ, L(("y", 3, "dd")), EQ, L(("r", 3)))))
    fr.append(F("Proof 4 — AE² is twice AC²", fig(extra=[seg(A, E, "b", 5, "dot")]), "AE glows.",
                "AE squared is twice AC squared.", "I.47", "Joyce: I.47.", T(SQ(("b", 3, "dot")), " = 2 · ", SQ(("r", 2)))))
    fr.append(F("Proof 5 — EG² is twice CD²", fig(extra=[seg(E, G, "k", 5)]), "EG glows.",
                "EG squared is twice EF squared, and EF equals CD.", "I.47", "Joyce: I.47, I.34.",
                T(SQ(("k", 4.2)), " = 2 · ", SQ(("y", 2), ("b", 1)))))
    fr.append(F("Proof 6 — AG² two ways", fig(angles=[wEl, wEr], extra=[seg(A, G, "k", 5)]),
                "AG glows. Right angle at E: AG² = AE² + EG². Right angle at D: AG² = AD² + DG².",
                "AG squared is AE² + EG², and also AD² + DG².", "I.47", "Joyce: I.47.",
                T(SQ(("k", 5.1)), EQ, SQ(("r", 2), ("y", 2), ("b", 1)), " + ", SQ(("r", 1, "dot")))))
    fr.append(F("Proof 7 — Swap DG for DB", fig(), "DG replaced by DB. Byrne's last line.",
                "DG equals DB, so AD² + DB² is double AC² + CD².", "", "Joyce's conclusion.", stmt_eq))
    fr.append(F("Moving check — Slide D", fig(bd=2), "D moves out; shown at BD = 2 (G at depth 2). Table.",
                "Wherever D is, both sides agree.", "", "Checked: (4 + d)² + d² = 2(4 + (2 + d)²) for d = ½, 1, 2, 3.",
                "BD = ½: 20.5 = 2·10.25<br>BD = 1: 26 = 2·13<br>BD = 2: 40 = 2·20<br>BD = 3: 58 = 2·29", kind="ck"))
    fr.append(F("Small-number check", fig(),
                "AB = 4 (AC = CB = 2), BD = 1, AD = 5, CD = 3. AE² = 8, EG² = 18, AG² = 26.",
                "25 + 1 = 26, and 2·4 + 2·9 = 26.", "", "", "AD² + DB² = 25 + 1 = <b>26</b> = 2(4 + 9)", kind="ck"))
    fr.append(F("Closing sentence", fig(angles=[wEl, wEr]), "Full figure.",
                "Extended line and added piece, squared: double the half's square and CD's square."))
    fr.append(F("Q.E.D.", qed_card("Extended Parts Doubled", "X"), "Q.E.D. card.", "Q.E.D."))
    cites = [("CE ⊥ AB, CE = AC", "—", "I.11, I.3"), ("Parallels", "pr. 1.31", "I.31"), ("EB, FD meet at G", "none", "I.29, Post. 5"),
             ("Half right angles", "pr. 1.5, 1.32", "I.5, I.32"), ("BD = DG", "pr. 1.29, 1.34, 1.6", "I.15, I.29, I.32, I.6"),
             ("EF = FG, EF = CD", "pr. 1.6, 1.34", "I.34, I.32, I.6"), ("Squares", "pr. 1.47", "I.47")]
    return dict(n=10, roman="X", name="Extended Parts Doubled", frames=fr, cites=cites,
                stmt="If a straight line is bisected, and a straight line is added to it in a straight line, then the "
                     "square on the whole with the added straight line and the square on the added straight line both "
                     "together are double the sum of the square on the half and the square described on the straight "
                     "line made up of the half and the added straight line as on one straight line.",
                eq=stmt_eq, small="AC = 2, BD = 1", smallv="25 + 1 = 2(4 + 9) = 26",
                notes=["Joyce's proof needs Postulate 5 for G to exist; Byrne skips it. That became wrong turn 3.",
                       "Joyce's guide adds side-and-diagonal numbers for √2; not used here."])

PROPS = [p6(), p7(), p8(), p9(), p10()]
