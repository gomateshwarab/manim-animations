# Euclid_Lean — Book I

Lean 4 files for Euclid's Elements, Book I, Propositions 1–48, from **LeanEuclid**
(github.com/loganrjmurphy/LeanEuclid; Murphy, Yang et al., ICML 2024; MIT licence), written in System E
(Avigad, Dean & Mumma 2009), Lean 4.19.0, Mathlib v4.19.0. Proofs unchanged.

- `Book/PropNN.lean` — one file per proposition; `Book.lean` imports them all.
- `SystemE/`, `UniGeo/Relations.lean` — the axiom library and the one UniGeo file it imports.

## Build

    lake exe cache get
    lake build Book      # needs z3, cvc5 and smt-portfolio==1.0.0 (euclid_finish calls them)

Or open `compile_euclid.ipynb` in Colab. The repo's `.github/workflows/euclid-lean.yml` builds it on every push.
I.45's last step is left to the SMT solvers and has failed once by running out of time; re-run if it does.
