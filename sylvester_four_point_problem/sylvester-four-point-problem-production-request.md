# Production request: Sylvester's Four-Point Problem

| Field | Value |
|---|---|
| Requested | 14 Dec 2026 (IST); wrong turns and third solution added 14 Dec; companion paper 15 Dec |
| Workflow | `manim-film-skill`: five gates (environment, source images, maths verification, stills before the film, opened sources only) |
| Status | Delivered: 1080p60 film, preview GIF, contact sheet, approved stills, source, verification, companion PDF |

## 1. Brief

Recreate, as a Manim film, the explanation of Putnam 2006 A6 from the requester's PDF (Kedlaya and Ng's solution set), in the manner of the 3Blue1Brown video at https://www.youtube.com/watch?v=OkmNXy7er84.

## 2. Source material

| Item | What it is | Use |
|---|---|---|
| f5ea4a8b-2006.pdf (7 pages) | Kedlaya and Ng, *Solutions to the 67th Putnam* | Problem, Kane's and Savitt's solutions (pp. 3–4). Not included in the repository. |
| YouTube link | 3Blue1Brown, *The hardest problem on the hardest test* | Style reference. It treats **Putnam 1992 A6** (sphere, tetrahedron, 1/8), not 2006 A6. |
| Images | None supplied | All visuals drawn in Manim (assumption stated to the requester) |

## 3. Decisions made with the requester

| Question | Decision |
|---|---|
| The video covers 1992 A6, the PDF covers 2006 A6. Which film? | The requester asked whether they are related. Answer: yes. Kane's semicircle step (probability 3/4) is the complement of the 2D form of 1992 A6 (1/4). The film is about 2006 A6 and names the link at that step. |
| Is the asset set complete? | Not answered; treated as complete (PDF + link) and stated. |
| Changes after the first stills | "Sketch popular initial wrong approaches before the solutions." Added scene S2b with four wrong turns and a scorecard. |
| "The above 3 approaches" | Confirmed: show three solutions. Kane and Savitt from the PDF. The PDF only *mentions* Crofton's formula, so the third solution is Elkies's farthest-point argument from Sharpe's thesis (§1.1.3), an opened source. It is not credited to Crofton. |
| Approval of the second set of stills | Not answered; treated as approved and stated. |
| Companion paper | "Sylvester's Four-Point Problem", in ASD-STE100, with both 2006 solutions stepwise and the statement and solution of 1992 A6 where Kane's solution reduces to it. |

## 4. Errata found in the source

Savitt's chord step prints dθ = dh/(r² − h²) and ½(L₁²L₂²)dθ. The derivation needs dh/√(r² − h²) and ½(L₁² + L₂²)dθ. The corrected forms give the page's own next result, f(h) = 16/(3π)(1 − h²)^{3/2} (checked with sympy). The film shows only f(h). The paper shows the corrected forms with a footnote.

## 5. Specification

1920 × 1080, 60 fps, H.264, no audio. Manim CE 0.22.1, cairo renderer. LaTeX for all text. 12 scenes, 5:48.6.

## 6. Scene plan

| # | Class | Content |
|---|---|---|
| 1 | `S1_Problem` | Problem statement; random convex and non-convex examples |
| 2 | `S2_Reduce` | Four exclusive failure cases; P = 1 − (4/π)E[PQR] |
| 3 | `S2b_Pitfalls` | Four wrong turns and a scorecard |
| 4 | `S3_Split` | Kane: [PQR] = ±[OPQ] ± [OQR] ± [ORP]; the sign cases |
| 5 | `S4_Semicircle` | P(semicircle) = 3/4; the 1992 A6 link |
| 6 | `S5_EOPQ` | E[OPQ] = 4/(9π) |
| 7 | `S6_Correction` | Centroid fact; correction 29/(36π) |
| 8 | `S6b_KaneResult` | E[PQR] = 35/(48π) |
| 9 | `S9_Savitt` | Seven regions; chord distribution; A = 35/(48π) |
| 10 | `S10_Elkies` | Farthest point; boundary polar integral 35/(36π); 35/(48π) |
| 11 | `S7_Answer` | 1 − 35/(12π²) ≈ 0.7045; simulation |
| 12 | `S8_Credits` | Credits |
