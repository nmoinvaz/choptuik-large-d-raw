# #1329 Lean: the certificate for every D >= 200 and the echo-free theorems

The two newest results have no Lean yet. Three parts, each with its own rows in proof/FORMAL.md:

| part | what | rows |
|---|---|---|
| 1 | the fixed-point lemma of proof/A_all.md in a Banach space, uniform over a box of D, with the stored numbers of every box checked by the kernel | 52 to 54 |
| 2 | Theorem 1 of notes/NEW_MATH.md (3 < D < 6): the signs of R_k, the way to the light cone, the zero between two integers | 55 to 57 |
| 3 | S(n) ≠ 0 at whole n, and the elementary steps of the large-D theorem | 58 to 60 |

What stays a hypothesis is named in each file: the enclosures of the certificate, and the normal form at the node.

**Acceptance:** `lake build DSS` with warnings as errors, no `sorry`, only the axioms propext, Classical.choice and Quot.sound, a must-fail file and a Python check with mutations for each part, and `ci_review.py` in CI.
