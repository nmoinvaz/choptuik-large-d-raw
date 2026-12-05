# Where the old D 50000 row came from, and whether +6.2e-10 was inside what that run could resolve

The row replaced in `hp/data/delta_all.csv` (main 1e1d6e6c): Delta 1.6441012388479222…, M 32, kind direct, no err, err_kind
"held bias not estimated", source `I1088-mm5/L50000/direct_s.jsonl:1`. The new row differs from it by +6.2469e-10.

## The run (raw `I1088-mm5/L50000/`, issue #1088, README of that folder)

| item | value |
|---|---|
| machine, date | mac-mini.lan (mm5), 26 Nov 2026, solve 06:36 to 13:05 UTC, end checks to 13:15 UTC |
| system | held: harmonics 5–13 at the guess's values (record `system` "held", form S), horizon block at L = 20 |
| size | M 32, K 5, ks 27918, kc 250, kt 36, 6513 Taylor steps, nodes to 0.706965340034678, horizon mob a = 124.995 |
| guess | from three stored states (D 5656.85, 10000, 20000), max \|F\| 7.9e-12 |
| solve | dd steps 0 and 1 (fresh Jacobian), qd chord steps 0 and 1; code 1ccd32ab; stopped by hand after chord step 1 |
| end checks | octo-double max \|F\| 1.674e-27 (the qd value), `checked_by` checkstate, commit 9bcfe8ba, kernel fastmul4 (relaxed) |
| state | `lastnode_D50000.0000_step.npz` (step_it 1, qd) |

## What that run bounded and what it did not

| quantity | stated | source |
|---|---|---|
| Delta's first-order bound (gain 2.14e11 × max \|F\|) | 3.58e-16, against a bar of 1e-15 | `delta_bound_first_order`, README "End checks" |
| discretization tails (kc + 20, ks + 200, halved Taylor steps) | gain × \|dF\| 0, 7.1e-46, 8.4e-29 | same table |
| held-to-full change of Delta | none: `held_to_full_dDelta` is `None` | `direct_s.jsonl` |
| M 32 truncation | none: top harmonic 3.6e-19 relative is "a size at M 32, not a residual change" | README |
| Track C comparison | Delta − Track C = −8.179e-10 against 1.64410123966582504 ± 1.82e-9, "expected near −8e-10", "reported, not a bar" | README |

The "±" of Track C is Track C's own error estimate, not an enclosure. The row's err_kind says "held bias not estimated", so
no err was stored.

## Is +6.2e-10 inside what that run could resolve?

No. The run's own bound is 3.58e-16 and the move is 6.2469e-10, 1.7×10⁶ times larger. The run solved the held system
accurately. It did not measure or bound how far the held system's Delta sits from the full system's, and no bound for that
exists in #1088 or in its raw folder. The new record's Delta is also +1.9321e-10 off Track C's value in the opposite
direction from the old row's −8.179e-10; both are inside Track C's own ±1.82e-9, which says nothing about either.

The move has two parts that these records do not separate. The old row is the held system at M 32, the new record is the
full system at M 48. So +6.2469e-10 is the held-to-full change and the M 32 to M 48 change together.

## Observed offsets of held rows from full rows at the same D (not a bound)

`held_vs_full.py RAWDIR` (this folder) on the pinned tree; `held_vs_full.log` is its output. Delta of a row is the sum of its
`Delta_parts` at 60 digits.

| D | held − full | held method, valid | full row |
|---|---|---|---|
| 250 | +5.52e-12 | | M 32 ladder record |
| 263, 265.08, 267 | −5.94e-13, −6.23e-13, −6.38e-13 | | M 48 tail rows (I1087-mm5) |
| 300 | +9.75e-12 | | M 32 ladder record |
| 1000 | −2.02e-10 | fine, valid False | M 48 |
| 2000 | −3.78e-10 | | M 48 |
| 2828 | **+4.60e-8** | fine, valid False | M 48 |
| 4000 | −5.00e-10 | lastnode, valid True | M 48 |
| 8000 | −5.66e-10 | lastnode, valid True | M 48 |
| 20000 | −6.07e-10 | lastnode, valid True | M 48 |
| 50000 | −6.25e-10 | lastnode, valid True | M 48 (the new record) |

The four valid `lastnode` rows (the method of the old D 50000 row) form a smooth sequence: steps of −6.6e-11 (D 4000 to
8000), −4.2e-11 (to 20000) and −1.7e-11 (to 50000). The D 50000 offset continues it. That is a pattern across four points
of one method, not a bound.

Every pair above except D 250 and 300 is held at M 32 against full at M 48 (D 250 and 300: both M 32), so each offset
carries the M change as well as the held-to-full change.

Two things the pattern does not cover:
- **Unexplained, not worked on:** the held row at D 2828 (method fine, valid False) lies +4.6e-8 above its full row, 74 times
  the D 50000 offset and of the opposite sign. The cause is not known.
- At D 250 and 300, with both rows at M 32, the offsets are positive (+5.5e-12, +9.7e-12).

So the offset is not uniformly small or negative, and nothing here bounds it at D 50000.
