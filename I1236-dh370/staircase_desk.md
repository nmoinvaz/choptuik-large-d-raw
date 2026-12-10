# Desk check, 2026-12-10 11:45 UTC: does multishoot's staircase path take DssC unchanged? (t5's question of 11:40)

Read: multishoot 5.4.0 `src/fast.rs` (`jacobian_staircase`, `newton_mixed`, `mixed_lu`), multidouble 6.10.0 `src/linalg.rs`
(`StaircaseLu`, `ColumnGroup`), hp `model_c.rs` (`DssC`'s `Equations` impl and its extra rows). No code run.

Answer: no. Two hard refusals, and one limit in multidouble underneath.

1. `jacobian_staircase` (fast.rs:407) returns an error unless `E::NG == 1` and `self.extra.len() == 1`. DssC has `NG = 2`
   (Re Delta, Im Delta) and two extra rows (the two phase rows, model_c.rs:802-803; both lie on the left data, so the
   "extra row on the left data, the global and node 0" condition at fast.rs:416 holds).
2. Underneath, multidouble's `StaircaseLu` is built for one parameter and one extra row: `ColumnGroup.param: bool` (one copy of
   the parameter per group), `iparam: usize`, `irow0: usize`, one link row p_{s-1} - p_s per step, one row0 at row r0 - 1 of
   step 0, and `solve`/`solve_t` in DD and DV read the parameter from the first copy (`gparam`, `iparam`). The doubled system
   needs two parameters (two copies per group, two link rows per step) and two extra rows at step 0.

What does not need to change: the rest of `jacobian_staircase` (groups, `row_block`, `block_target`, `pos`) is written per unknown
index and takes NF = 8, NL = NR = 4 unchanged; `f64_groups`/`f64_columns` loop over `E::NG` (jacobian.rs:75) and the dense mixed path
(`jacobian_f64`, `Storage::Dense`) only needs `is_square`, so it takes NG = 2 as written.

Needed, in order:
(a) multidouble: `StaircaseLu` for P parameters and P extra rows (`param: bool` -> a count, `iparam` -> the first index of P
    globals, `irow0` -> the first of P extra rows, P link rows per step, the augmented step grows by P - 1 rows and columns).
    P = 1 must stay bit for bit (the stored staircase hashes in hp/highm_check.py).
(b) multishoot: lift the `NG != 1 || extra.len() != 1` test to `NG == extra.len()`, `pos` for each global, row0's terms per
    extra row. P = 1 unchanged.
(c) hp: nothing in `model_c.rs`; `Storage::Staircase` is then available through `newton_mixed` on `DssC`.
Alternative without touching multidouble: bordering. Factor the staircase of the system without Im Delta and without the second
phase row (one global, one extra row, square) and solve the 2 x 2 border by two extra solves. That needs a reduced `Equations`
view that drops one global, and a `Factored` impl in hp or multisolver for the bordered factors; more code in total and the border
conditioning is unchecked. I recommend (a) + (b).

Not yet tested on DssC, and needed before P3 at M 256 whichever way: the f64-tangent lanes (`Fu`, `Fun<N>`, `Dtn<N>`) through
`series_c` and `csolve` (the `T::TAN_F64` branch exists, model_c.rs:639) have no check against the double-double Jacobian.
Proposal: a Rust test of `jacobian_f64::<Dtn<2>>` on DssC against `jacobian::<Double>` (relative entry error about 1e-15),
with `PeriodicCoupling` as its control, plus K1 (J1's a_h columns with `CX_MUT_FACTOR_KAPPA`). It needs a test build (10-35 min
incremental) after the S7 run, not during it.
Memory: the dense f64 route would need L^2 x 8 bytes (L about 30000 at M 256: 7.5 GB), so it is possible on a 32 GB machine
but not the cloud one, and OpenBLAS's Windows limit applies.
