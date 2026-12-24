# Euclid_Lean (Book IV)

Lean 4 companion files for the Byrne-style Euclid films of Book IV.

**Status: statements only.** Each of the 16 files states its proposition and lists the film's proof steps as a plan;
the proof itself is `sorry`. Nothing here is proved yet.

- `Book4/Prop01.lean` to `Prop16.lean`: one file for each proposition. `INDEX.csv` lists them.
- `Book4/Defs.lean`: shared definitions (`touches`, `isSquare`, `isRegular`).
- `CheckStatements.lean`: all the statements over small stand-in definitions. It type-checks in plain Lean 4.19.0
  (`lean CheckStatements.lean`), which shows that the statements are well formed and nothing more.
- `SystemE/`, `UniGeo/`: from **LeanEuclid** (github.com/loganrjmurphy/LeanEuclid; Murphy, Yang et al., ICML 2024;
  MIT licence), Lean 4.19.0, Mathlib v4.19.0. Same copy as `Euclid_Book3/Euclid_Lean`.

## Before proving

- **Not compiled yet** against the real `SystemE` library and Mathlib.
- **A centre.** System E has no axiom that every circle has a centre (see Book III's README). IV.2, IV.6, IV.7, IV.11,
  IV.12 and IV.16 start from a given circle without naming a centre, so they will probably need `hasCentre`
  as a hypothesis, as Book III does.
- Later books build on earlier ones. Books I to III are separate Lean projects, so the results used have to be
  brought in as named hypotheses, as `Euclid_Book3/Euclid_Lean/Book3/FromBookI.lean` does.

## CI

The workflow `euclid-lean.yml` builds Books I to III. Book IV is not in it: the workflow fails on any `sorry`.
Add `{ dir: Euclid_Book4/Euclid_Lean, lib: Book4 }` to its matrix when the proofs are done.

## Build

```
lake exe cache get
lake build Book4
```

or run `compile_euclid.ipynb` in Colab. Expect a `sorry` warning for each proposition.
