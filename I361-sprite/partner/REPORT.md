# #361 report: the 1/j identity of the tuned increments

Start 2026-12-22 05:06 UTC, report 05:25 UTC (`~/out361d/start.txt`). Branch `wip/i361-partner`, three commits on
`origin/merge/i361c` (base 386eedf8). Patches: `~/out361d/patches/`.

## Verdict

**Part (a) holds for every odd nu >= 3, as an identity of power series, under two stated hypotheses. It is not proved
unconditionally: hypothesis (B) is a gap.**

- The coefficient of rho_j/j in the increment of a tuned target is `i w (1 - kappa) q_nu` for inputs of late family
  kappa, with q_nu = -sum E_{nu-m} q_m. It is 0 for kappa = 1.
- The explicit part alone is `-(nu-3)/8 * q_{nu-2}` exactly (§10.8's measured value, now closed), the outside is
  `+(nu-3)/8 * q_{nu-2}`.
- Structural reason: with P(e) = sum P_k e^k, E = exp(-P) (tuning's de-mixing), the tuned amplitudes obey Q E = q_1 e,
  so Q = q_1 e exp(P). The near-end coefficient is -i w k P_k, i.e. the partner of Q * e P' = q_1 e^2 (exp P)', a total
  derivative. Its e^nu coefficient is (nu-1) q_nu, and the de-mixing carries -(nu-1) q_nu (the 1 in 1 - kappa is the shift
  e^2 against e).
- Item 4: the late family 1 of every tuned input follows by induction on nu from the same lemma
  (R_j -> 0 removes the own family; what is left is minus the de-mixing of lower, family-1 inputs). Assumptions: (A) at
  the base (exact), (B) at every nu' <= nu, R^(nu')_j -> 0 exactly (the fit error 5e-29 f leaves an own-family rest of
  that size), real omega.
- Status words: *proved* by hand (the identity, the near-end and de-mixing asymptotics, the induction), *conditional* on
  (A) and (B); *checked symbolically* nu = 3 to 11; *numerical evidence* against the dumps.

**Gaps.** (B): the i >= 2 near end, far end and interior of the channels k >= 4, nested lapses and non-class pairs are
O(j^-2) only by assumption (B3-B5 prove it for the one-step class). The regularity half of (A), u_m(l+1) - u_m(l) =
O(l^-2), is not tested separately; it is tested through the closed forms. Part (b), a nu-uniform j^-2 constant, is
untouched.

## Commits (`git log $(cat ~/out361d/base)..HEAD`)

1. `route3_partner: add the 1/j closed forms and a symbolic check (#361)` (new script)
2. `P6_route3: add 10.9, the 1/j identity of the tuned increments (#361)` (notes)
3. `P6_route3: wrap 10.9, fix a lint site, refresh SOFTWARE.md count` (wrap, `**` int, SOFTWARE.md 150 -> 151 files)

SOFTWARE.md is outside the task's file list. `make_doc_index.py check` fails without its one-line count change, which
is what `make_doc_index.py write` makes.

## Commands (from solver/proof unless noted; all `nice -n 10`, venv python)

| command | exit | decisive line |
|---|---|---|
| `route3_partner.py --symbolic 11` | 0 | `nu = 11: C_1 total = 0; explicit - i w (nu-3) P_2 q_X = 0; ...  ok`, PASS (11 s) |
| `--symbolic 11 --mutate=near` | 1 | `nu = 3: C_1 total = -f1**3 ... FAILS` |
| `--symbolic 11 --mutate=demix` | 1 | `nu = 3: C_1 total = f1**3 ... FAILS` |
| `--symbolic 11 --mutate=chan` | 1 | fails from nu = 7 (`-2*I*f1**4*f3/w`) |
| `--symbolic 11 --mutate=kappa` | 1 | `nu = 3: C_1 total = -2*f1**3 ... FAILS` |
| `--dump dump_K7_J800.json` | 0 | worst group error 1.09e-4 S_nu, worst q_m 2.75e-6; 21 rows |
| `--dump dump_K9_J800.json` | 0 | 2.76e-4, 4.72e-6; 28 rows |
| `--dump dump_K11_J800.json` | 0 | 4.4e-4, 5.72e-6; 20 rows |
| `--dump dump_K11_J1600.json` | 0 | 5.53e-5, 6.32e-7; 20 rows |
| `--dump dump_K11_J1600.json --mutate=near/demix/chan/kappa` | 1 each | 13, 14, 6, 14 rows FAIL |
| `--dump dump_K7_J800.json --mutate=near/demix/chan/kappa` | 1 each | |
| (root) `wrap_prose.py --since 386eedf8` | 0 | 0 of 155 files gained lines |
| (root) `proof_status_lint.py` | 0 | |
| (root) `check_links.py` | 0 | 1652 links, 0 broken (after fixing `[e^nu](...)` read as a link) |
| (root) `make_doc_index.py check` | 0 | pass (after `write`) |
| `check_la_sites.py` | 0 | 0 left (after `e ** k` -> `sp.Pow(e, int(k))`) |

The first run of the dump check used rules written before reading the dumps (docstring): pass at 0.01 S_nu per group
and 1e-3 on q_m. No rule changed. Logs: `~/out361d/sym_*.log`, `dump_*.log`. No forecast file: nothing ran past 11 s.

## Numbers that matter (R_inf from an exact 3-point solve in 1/j; not an error bar)

nu = 7: channel k = 4 predicted 0.12189 - 0.18369i, R_inf 0.12192 - 0.1837i; non-class lapse -0.02174 - 0.019047i vs
-0.021746 - 0.019049i; de-mixing 0.39985 + 0.20274i vs 0.39982 + 0.20279i. nu = 5: explicit -0.25 vs -0.25 - 1.4e-5i,
outside 0.25 vs 0.25 + 6e-6i. Total R_inf <= 1.4e-4 (J = 800), 1.8e-5 (K = 11, J = 1600). §10.8's 0.2503 etc. are R(j)
at the last j, 1/j correction included.

## Not done

- A proof of (B) for the lapses of order >= 4 (needs B5's grouping for products of >= 3 factors).
- Part (b): the j^-2 coefficient and its nu-uniform bound. The 1/l corrections q'_m are fixed by the same tuning
  relation order by order, but not written.
- Later orders (psi terms, log j powers), nu > 11 numerics, the head j < 2 nu, other omega.
- No independent second implementation of the closed forms: `route3_partner.py` shares the table-reading
  conventions with `route3_split.py` (E_m, class split); the dumps themselves come from `amp_flint_par`, which shares
  no code with the closed forms (they use only f_m = x_0/2).

## Anything wrong in the notes

- §10.8, "What a proof of (H2') would have to bound": "Part (a) needs the late families of the tuned inputs, which is
  the open (H1) side." No longer open, given (B) (§10.9.4). Not edited.
- §5 item 1, "My reading, not checked": now checked (§10.9.5). Not edited.
- No numerical error found in §10.8; its R values agree with the closed forms up to the 1/j correction.

## Proposed findings row (at most 400 characters)

Route 3, #361: for every odd nu >= 3 the 1/j coefficient of a tuned increment is i(1-kappa) w q_nu, 0 for late family kappa = 1 (explicit -(nu-3)/8 q, outside +(nu-3)/8); kappa = 1 follows by induction. Proved by hand, conditional on the late form (A) and an O(j^-2) rest (B); checked symbolically nu = 3..11; numerical evidence vs dumps. Open: (B) beyond the one-step class, j^-2 constant.

## Proposed issue comment

Part (a) of §10.8 is proved for every odd nu >= 3, conditional on two hypotheses (notes/P6_route3.md §10.9).

For inputs of late family kappa, the coefficient of rho_j/j in the increment is i w (1 - kappa) q_nu. It is 0 for
kappa = 1. The explicit part alone is -(nu-3)/8 times the late amplitude of x_{nu-2}, exactly, and the outside is the
opposite. The reason: the tuning makes Q E = q_1 e with E = exp(-P), so the near-end sum is a total derivative,
e^2 (exp P)', whose coefficient is cancelled by the de-mixing.

The late family 1 of every tuned input follows by induction from the same lemma. Hypotheses: (A) inputs have the form
T^1_l (q + O(1/l)) with a regular difference; (B) everything but the i = 1 near end and the de-mixing is O(j^-2).
(B) is proved for the one-step class and assumed for the lapses of order >= 4: that is the gap.

Checks: sympy for nu = 3 to 11 with four mutations (exit 1 each); closed forms against the K = 7, 9, 11 dumps to
4.4e-4 of S_nu, the late amplitudes q_m to 6e-6. What remains of (H2'): (B) in general, and part (b), the j^-2
remainder with a nu-uniform constant.
