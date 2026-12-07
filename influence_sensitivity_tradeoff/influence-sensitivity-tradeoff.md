# Influence-Sensitivity Tradeoff – Video Description

**Written in:** ASD-STE100 Simplified Technical English (descriptive writing)
**Video file:** `influence-sensitivity-tradeoff.mp4`
**Duration:** 87 seconds
**Resolution:** 1920 × 1080, 60 frames per second
**Sound:** None

---

## 1. General

1.1 The video is a 2D and 3D animation.

1.2 The video is about monotone Boolean functions. It shows two measures of a function: sensitivity s(f) and total influence Inf(f). Then it shows a construction that gives the tradeoff Inf(f) ≥ s(f)^α with α = 2/3. This exponent is larger than the exponent α ≈ 0.6115 of O'Donnell and Servedio (2007).

1.3 The background is very dark blue.

1.4 An orange heading is at the top of the screen. The heading changes for each scene.

1.5 Equations come into view at the bottom of the screen or next to the diagrams.

1.6 The animation uses these colors:
- Blue shows a vertex where f(x) = 0.
- Red shows a vertex where f(x) = 1.
- Gray shows the edges of the cube and the axes of the graphs.
- Orange shows the headings and the important values.
- Purple and green show the curves and the results.

---

## 2. Step-by-Step Description

### Scene 1 – The Boolean cube (0 s to 11 s)

1.1 The heading "The Boolean Cube" comes into view at the top-left corner. The subtitle "{0,1}³ with monotone f" comes into view below it.

1.2 The gray edges of a 3D cube come into view.

1.3 A small sphere comes into view at each of the eight corners of the cube. Each corner has a 3-digit label, from 000 to 111.

1.4 The function is f = x₁ OR (x₂ AND x₃). A red sphere shows f(x) = 1. A blue sphere shows f(x) = 0.

1.5 A legend comes into view at the top-right corner: "f(x) = 0" (blue) and "f(x) = 1" (red).

1.6 The camera turns slowly around the cube.

1.7 Three purple arrows show a monotone chain: 000 → 100 → 110 → 111.

1.8 This equation comes into view at the bottom of the screen:

> x ≤ y ⇒ f(x) ≤ f(y)

1.9 The equation tells you this: when an input becomes larger, the value of a monotone function does not become smaller.

### Scene 2 – Sensitivity (11 s to 22 s)

2.1 The heading changes to "Sensitivity".

2.2 A large orange sphere marks the corner x = 100.

2.3 Three lines go from this corner to its three neighbors. One line is orange, because the value of f changes along it (from 100 to 000). The other two lines are gray.

2.4 A yellow flash moves along the orange line.

2.5 These two equations come into view at the bottom of the screen:

> sensitivity at x = 100 = 1
> s(f) = max over x of |{i : f(x) ≠ f(x ⊕ eᵢ)}|

2.6 The sensitivity of f is the largest number of neighbors of one input where the value of f changes.

### Scene 3 – Influence (22 s to 31 s)

3.1 The heading changes to "Influence".

3.2 The edges in each of the three directions come into view, one direction at a time. An edge is colored and thick when the value of f changes along it. Other edges stay thin and gray.

3.3 These two equations come into view at the bottom of the screen:

> Inf₁ + Inf₂ + Inf₃ = 0.75 + 0.25 + 0.25 = 1.25
> Inf(f) = Σᵢ Pr over x [f(x) ≠ f(x ⊕ eᵢ)]

3.4 The total influence is the sum of the influences of all the coordinates. For this function, the total influence is 1.25.

3.5 The cube and the equations go off the screen.

### Scene 4 – The tradeoff question (31 s to 40 s)

4.1 The heading "The Tradeoff Question" comes into view at the top of the screen.

4.2 This question comes into view below the heading:

> For monotone f, Inf(f) ≥ s(f)^α. What is the largest α?

4.3 A graph comes into view. The horizontal axis is log s(f). The vertical axis is log Inf(f).

4.4 Three lines come into view, one after the other:
- A gray line: "α = 1 (trivial)".
- A purple line: "α ≈ 0.6115 O'Donnell–Servedio (2007)".
- A green line: "α = 2/3 NEW".

4.5 The green line is steeper than the purple line. The new result gives a larger exponent.

### Scene 5 – Construction: polynomial-graph DNFs (40 s to 53 s)

5.1 The heading changes to "Construction: Polynomial-Graph DNFs".

5.2 A circle with seven orange dots comes into view on the left. The dots have the labels 0 to 6. The label "F = Z/7Z" is below the circle. This is the finite field with 7 elements.

5.3 A 7 × 7 grid comes into view on the right. The horizontal axis is t. The vertical axis is P(t).

5.4 Three sets of colored dots come into view on the grid, one set at a time (red, purple and green). Each set shows the graph of one polynomial P over the field.

5.5 These two equations come into view at the bottom of the screen:

> C_P = ⋀ over t ∈ F of x₍t, P(t)₎
> H = ⋁ over P ∈ 𝒫₍<d₎ of C_P

5.6 Each polynomial gives one clause C_P. The clause is the AND of the variables on the graph of P. The function H is the OR of all the clauses for the polynomials of degree less than d.

### Scene 6 – Two-gadget composition (53 s to 67 s)

6.1 The heading changes to "Two-Gadget Composition".

6.2 Five gray arrows come into view at the bottom of the screen. These are the inputs.

6.3 A purple box with the label "B* (dualized)" comes into view. The inputs go into this box.

6.4 A white arrow goes from the purple box to a red box with the label "T". A green arrow comes out of the top of the red box. This is the output.

6.5 These three equations come into view on the right side of the screen:

> Inf(H) ≥ c · Q²
> s(H) ≤ Q³
> log Inf(H) / log s(H) ≥ log Q² / log Q³ = 2/3

6.6 The influence of the composed function grows as Q². The sensitivity grows no faster than Q³. Thus, the ratio of the logarithms is at least 2/3.

### Scene 7 – The limit (67 s to 78 s)

7.1 The heading changes to "The Limit: Q_k → ∞".

7.2 A graph comes into view. The horizontal axis is log s(H_k). The vertical axis is log Inf(H_k).

7.3 A green line with the label "y = (2/3) x" comes into view.

7.4 Seven orange dots come into view, one after the other. The dots have the labels Q = 3, 5, 7, 11, 13, 17 and 23. The dots are above the green line, and they come nearer to it as Q becomes larger.

7.5 This equation comes into view at the bottom of the screen:

> liminf as k → ∞ of log Inf(H_k) / log s(H_k) ≥ 2/3

7.6 The orange text "Fully verified in Lean 4 - no sorry, no custom axioms" comes into view below the equation. The text becomes larger and smaller two times.

### Scene 8 – Title card (78 s to 87 s)

8.1 The screen is empty. Then these lines of text come into view in the center of the screen, one after the other:

> Influence-Sensitivity Tradeoff
> for Monotone Boolean Functions
> Achieving the 2/3 Exponent
> improving O'Donnell-Servedio (2007) . verified in Lean 4

8.2 The text goes off the screen.

8.3 The video stops.

---

## 3. Summary

| Scene | Time | Heading | What the video shows |
|-------|------|---------|----------------------|
| 1 | 0–11 s | The Boolean Cube | {0,1}³ with f = x₁ OR (x₂ AND x₃); monotone chain 000 → 111 |
| 2 | 11–22 s | Sensitivity | Sensitivity at x = 100 is 1; definition of s(f) |
| 3 | 22–31 s | Influence | Inf = 0.75 + 0.25 + 0.25 = 1.25; definition of Inf(f) |
| 4 | 31–40 s | The Tradeoff Question | Lines for α = 1, α ≈ 0.6115 and α = 2/3 |
| 5 | 40–53 s | Construction: Polynomial-Graph DNFs | Field Z/7Z, polynomial graphs, clauses C_P and DNF H |
| 6 | 53–67 s | Two-Gadget Composition | B* → T; Inf ≥ c·Q², s ≤ Q³, ratio ≥ 2/3 |
| 7 | 67–78 s | The Limit: Q_k → ∞ | Points for Q = 3 … 23 approach y = (2/3) x |
| 8 | 78–87 s | (title card) | Influence-Sensitivity Tradeoff, Achieving the 2/3 Exponent |

---

## 4. Result

For a monotone Boolean function, the video compares the total influence Inf(f) with the sensitivity s(f).
The construction composes two gadgets. It gives Inf(H) ≥ c · Q² and s(H) ≤ Q³.
When Q becomes very large, log Inf(H) / log s(H) is at least **2/3**.
This exponent is larger than the exponent α ≈ 0.6115 of O'Donnell and Servedio (2007).
