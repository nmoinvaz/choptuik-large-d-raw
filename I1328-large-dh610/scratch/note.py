p = "/home/nathan/Source/choptuik-1328d/notes/RT_LARGE_D.md"
s = open(p).read()


def r(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a)
    s = s.replace(a, b)


def cut(a, b, new):
    global s
    i, j = s.index(a), s.index(b)
    s = s[:i] + new + s[j:]


cut("- **Where it ends.**", "## The solve", """- **Where it ends.** @@END@@
- **Against Gundlach's form.** From the same rough start RT needs more digits and more time, and at D 100 it fails where
  Gundlach's form takes 24 s. Its weak low harmonics come from its last node at ξ 0.9 (below).

""")
cut("An independent program ([RT_RESIDUAL_HP.md]", "## The walk", """An independent program ([RT_RESIDUAL_HP.md](RT_RESIDUAL_HP.md): 192 bits, equations from the paper, no shared code)
checked the states of both builds at D 40.020065. The largest mismatch is 3.4e−47 with the new constants. With the old
ones it is 1.0e−33 at the light cone and 3.9e−34 at the center, where 1/(n + D − 2) and 1/(D − 3) enter, and nothing in
the blocks between. Old minus new Δ along the same walk is −2.0e−26 at D 15.5, −3.6e−20 at D 30.46 and 5.7e−16 at D
40.02 (15 points: solver/rt/data/rt_constants.csv). hp without its pinned harmonics has 1.88845166449061539504027635 at
D 40.020065 (folder `I610-mac`), 3e−23 from the new value; the 1.6e−15 to delta_all.csv is the bias of those pins.

""")
r("M 32, each start from the walk's last 14 states, 4 threads, 420 to 580 MB.", "M 32, each start from the walk's last 14 states, 3 or 4 threads, 420 to 590 MB.")
r("| 100 | 1.7450264844328230045595 | −1.1e−16 | 3e−23 | 26 | 4.3e−11 | 1.2e−16 | 278 |\n", """| 100 | 1.7450264844328230045595 | −1.1e−16 | 3e−23 | 26 | 4.3e−11 | 1.2e−16 | 278 |
@@WALK@@

@@M48@@
""")
cut("## The forecast of 2026-12-24, scored", "## Reproduce", """## Against Gundlach's form S (hp/form_s.py), M 32, the same 4 cores

*Pinned* solves for harmonics 1 and 3 of p₁, holds 5 to 13 at the neighbors' values and has zeros above. solver/rt/data/rt_vs_gundlach_seconds.csv.

D 100:

| solver | start: neighbors' D | its error in Δ | s to 1e−12 | s in all | final error | MB |
|---|---|---|---|---|---|---|
| RT | its walk's own 14 | −1.4e−16 | 101 | 202 | −1.1e−16 | 433 |
| RT | 82 86 90 95 105 | 3.0e−10 | never | 396 | −3.7e−6, a false root (constraint 1.1e−11) | 596 |
| Gundlach, pinned | 82 86 90 95 105 | −2.9e−11 | 10 | 24 | 6.9e−13 | 226 |
| Gundlach, pinned | 94 to 106 | 6.9e−13 | 14 | 28 | 6.9e−13 | 185 |
| Gundlach, solved to harmonic 11 | 94 to 106 | 6.9e−13 | 14 | 805 | −1.3e−15 | – |

D 1000:

| solver | start: neighbors' D | its error in Δ | s in all | final error | MB |
|---|---|---|---|---|---|
| Gundlach, pinned | 250 300 519 1414 4000 | −2.3e−10 | 101 | −3.0e−10 | 285 |
| Gundlach, solved to harmonic 7 | the same | −2.3e−10 | 1034 | 5.3e−11 | – |
| RT | none: the mapping from Gundlach's state overflows | – | – | – | – |

The runs are not equal. RT ran in quad-double, Gundlach in double-double. The first row of RT starts from its own walk,
thousands of times closer than the best start of Gundlach's. "Seconds in all" leaves out making the neighbors. At D 1000 the
neighbors were sparse, so 101 s to 3.0e−10 shows how rough a start the form takes, not its best. The runs past harmonic
7 there and 11 at D 100 were stopped at their time limits.

## Why Gundlach's form does not need the digits

@@WHY@@

## The digits RT needs with its last node at 0.9: an extrapolation

log₁₀ of the smallest singular value, fitted to @@N@@ solutions from D 60.9 to 100 (solver/rt/data/rt_digits_needed.csv). Quad-double
holds about 64 digits, octo-double about 125. The gap between the shapes is no error bar.

| harmonic of `d4(0)`, shape | D 100 | D 130 (measured) | D 150 (measured) | D 250 | D 1000 |
|---|---|---|---|---|---|
| 0.5, a + bD | −40.3 | −50.4 (−50.1) | −57.2 @@M05@@ | −91 | −345 |
| 0.5, a + bD + c ln D | −40.2 | −50.1 (−50.1) | −56.6 @@M05@@ | −88 | −322 |
| 1.5, a + bD | −43.6 | −53.9 (−53.5) | −60.8 @@M15@@ | −95 | −353 |
| 1.5, a + bD + c ln D | −43.5 | −53.5 (−53.5) | −60.0 @@M15@@ | −92 | −326 |

@@SEVEN@@

## What fails

- **The Moebius variable** for the light cone's series, D 100, tail at ξ 0.7: 4.4e−26 against 4.7e−21 at order 90,
  2.9e−42 against 7.7e−37 at order 150. It saves a quarter of the orders and no digits.
- **Rows on the growth of the series at the light cone.** A unit change along any weak direction changes the coefficient at
  the radius of convergence by 1e33 to 1e35 at order 60, 1e36 to 7e37 at order 72, all alike: the rows separate nothing.
- **Higher harmonics left out of the unknowns** (up to 10 of 16): the smallest value is 1e−21 at D 30, and the solve fails.
@@GLOBAL@@
- The forecast of 2026-12-24 named the focused wave rightly. It put the loss in the top harmonics only, and the smallest
  value at 1e−21 at D 40: it is 9e−40, and harmonics 0.5 to 5.5 are weak too.

""")
r("with `--mutate=ref` (reference moved by 2e−12) or `--mutate=dirs` (controls read as solves) it exits 1:", "with `--mutate=ref` (reference moved by 2e−12) or `--mutate=dirs` (controls read as solves) it exits 1. The second writes the\nthree tables against Gundlach's form, with `--mutate=ref` or `sigma` as controls, the third form S's singular values:")
import json, sys
fill = json.load(open(sys.argv[1])) if len(sys.argv) > 1 else {}
for k, v in sorted(fill.items(), key=lambda x: x[0] not in ('WHY',)):
    assert f"@@{k}@@" in s, k
    s = s.replace(f"@@{k}@@", v)
s = s.rstrip() + """
    python3 solver/rt/rt_vs_gundlach.py ../choptuik-large-d-raw/I1328-large-dh610 --write
    python3 solver/rt/gundlach_sigma.py ../choptuik-large-d-raw/I1328-large-dh610/bench/g100_A/jump_s_D100.0000.npz
"""
open(sys.argv[2] if len(sys.argv) > 2 else "/dev/stdout", "w").write(s)
