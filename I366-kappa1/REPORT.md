# #366 report: (H-J) with a fixed outer radius (branch wip/i366-kappa1)

Started 2026-12-22 02:16 UTC, finished 03:08 UTC.

## Verdict

(H-J) is **certified, not reviewed** (computer-assisted; trusted code `b8m_lc.py`, `b8m_lcj.py`, `b8_alg.py` and the Lemma D′
of HJ_scope.md §3.6) at ln n₀ = 73.89, 50, 45, 40, 30 and 20, for every n ≥ n₀, with the outer radius held at Z_B =
0.6/(cos 0.3 · 73.89) = 0.00849981 (`--kappa1=0.6/73.89`). Lemma LC closes (ratios ≤ 0.9901) with Lipschitz θ = 0.7355 (73.89
to 30) and 0.7365 (20); Lemma J's θ = 0.17593 (73.89 to 30) and 0.17617 (20). The run at 73.89 reproduces the stored record,
`b8m_lc_lip.json` and `b8m_lcj.json` bit for bit apart from time and the new radius fields; the run without the option
does too. Reading every use of n₀, nf, ln n and R_out found no constant that is not monotone in n. Z_B = 0.0101 at 45 fails
as it must. Below 20 (14, 16) it remains numerical evidence; the review of the option and §3.6 is open.

## Commits (git log origin/main..HEAD; patches in ~/out366k/patches/)

```
95d4a551 b8m_lc: add --kappa1 and --zb for the full mode's outer radius
25572b34 b8m_lcj: refuse a record with x* below x_F; hj_probe: use the radius option
1a5d40d9 proof: write Lemma D′ for Lemma LC and Lemma J in HJ_scope.md
48a0fb3b proof: note that theta0 and h_Sp are per-record in HJ_scope.md
```
(The numcheck edit and the refusal in lcj are in the first commit.) Raw output: `~/out366k/` (logs `L*.log`, `*_lip.json`,
`*_lcj.json`, `ctl_*.out`, `controls.txt`, `mono_check.out`, `forecast.md` with scoring). t5 moves it to the raw-data repository.

## Design of the option (step 1, 2)

- `--kappa1=A/B`: κ₁ = A·L₀/B, so R_out² = n₀A/(B cos κ): the same Z_B at every L₀. At L₀ = B it is `arb("A")` itself, which is why the
  73.89 run is bit-identical. `--kappa1=A` is a fixed κ₁; `--zb=Z` gives κ₁ = Z cos κ L₀. Refused with `--outer=arc`.
- Safety: every decimal is an arb ball containing it; ρ_max takes the upper end of the ball of R_out (never below the exact radius);
  Lemma J's check `u* <= Z_B` is true only if u* is below the ball's lower end.
- Records carry `kappa1_spec`, `kappa1`, `Z_B` only when the option is given (the default record stays bit for bit; a record
  without the fields is the default radius). `b8m_lc.radius_problem` compares radius values (rel 1e-12) and the stored Z_B with its
  spec; `b8m_lcj.py` and `b8m_lc_numcheck.py` refuse (exit 1) a mismatch; control `--mutate=radius` (× 1.001).
- Extra check in `b8m_lcj.py` (not asked; a gap found in step 3): x*(n₀) must lie in F: `u* n₀ > x_F²`; control `--mutate=xF`.
- `hj_probe.py`: patch dropped, `route2` passes the option; new `monotone` subcommand (coefficient signs) with `--mutate=jneg`.

## Commands, exit codes, decisive lines (all from solver/proof, python ~/venv/bin/python, nice -n 10)

| command | exit | decisive line |
|---|---|---|
| `b8m_lc.py 4 73.89 --rA=2e-6 --rW=2e-6 --lip ...` (no option) then `b8m_lcj.py` | 0, 0 | record = stored but for `time`; lip.json, lcj.json equal stored; `=> (H-J): PROVED` |
| same with `--kappa1=0.6/73.89` | 0, 0 | same, plus `kappa1_spec`, `kappa1` 0.6, `Z_B` 0.00849981 |
| same at 50, 45, 40, 30, 20 | 0, 0 | table in HJ_scope.md §3.7 (θ_lip 0.73547 ... 0.73648; θ_J 0.1759297 ... 0.1761729) |
| `b8m_lc.py 4 45 ... --zb=0.0101` | 1 | `ValueError: c lower bound on F` |
| `b8m_lcj.py` on the 45 record without option / `--zb=0.0090` / `--mutate=radius` | 1, 1, 1 | `record refused: the LC record has the outer radius ...` |
| `b8m_lcj.py` crossed at 73.89 (default record read with the option, and the reverse) | 0, 0 | accepted (same radius) |
| `b8m_lcj.py --mutate=xF` / `--mutate=ustar` / `--mutate=kernel` / `--mutate=Om` (45) | 1, 1, 0, 0 | band check; u* > Z_B; caught; caught |
| `b8m_lc_numcheck.py 1000 --L0=45 --kappa1=0.6/73.89` | 0 | `ALL CHECKS OK` (max ratio 0.425, b on L) |
| numcheck at 45 `--mutate=radius` / without option | 1, 1 | record refused |
| numcheck at 45 `--mutate=d0` / `--mutate=weight` | 0, 0 | caught |
| `hj_probe.py monotone` / `--mutate=jneg` | 0 / 1 | all 306 + 26 terms ok / FAIL |
| `mono_check.py` (45 record at 50, 73.89, 100, 200; control 40, 30) | 0 | no P entry above base; control fires (21 and 9 entries above) |
| `hj_probe.py route2 45`, `route2 73.89`, `route2 45 --nolip --noj --zb=0.0101` | 0, 0, 1 | documented commands run as written |
| `proof_status_lint.py`, `wrap_prose.py --since origin/main`, `check_links.py`, `make_doc_index.py check`, `check_la_sites.py` | 0 ×5 | |

## Not done

- ln n₀ below 20 with the option (14 and 16 stay evidence); Lipschitz at ln n₀ > 73.89 (monotone by §3.6, not run).
- Independent review of §3.6 and the radius check. No second implementation.
- B5(1) below 54, B5(2) and B7 (89.75): untouched. B_chain.md §13 and §14 still state their lemmas for n₀ = e^73.89 (not edited).
- `hj_probe.py report`, `check` and `b5` were not rerun.

## Wrong or odd in the notes (reported, not fixed except HJ_scope.md itself)

1. HJ_scope.md and B_chain.md §1 write Z_B = 0.0085; the certified run's value is 0.00849981 (0.0085 rounded up). Fixed in HJ_scope.md.
2. `b8m_lc_numcheck_n1e3.log` has "jump ... 1.40e-20"; `origin/main`'s code prints 1.20e-20 here. Checks pass either way.
3. HJ_scope.md said Lemma J takes 60 s; it takes 5 s. Its §1 line numbers into `b8m_lcj.py` were shifted by the new lines and are updated.
4. `b8m_lcj.py` had no check that x* ∈ F (now added).
5. θ₀ is not monotone in ln n₀ (4.46e-4 at 20, 2.33e-3 at 30, 5.84e-5 at 40); h_Sp grows from 6e-7 (73.89) to 3e5 (20). Each is its own certificate.

## Proposed findings row (≤ 400 chars)

(H-J) at ln n₀ = 73.89, 50, 45, 40, 30, 20 for every n ≥ n₀ with the outer radius fixed at Z_B = 0.00849981 (`--kappa1=0.6/73.89`): *certified*, not reviewed. Lemma LC closes (θ_lip ≤ 0.7365), Lemma J θ ≤ 0.1762; Lemma D′ for both written in proof/HJ_scope.md §3.6; 73.89 reproduces the stored record. Not for u* ≥ 0.0101 (closure fails) or ln n₀ < 20.

## Proposed issue comment

#366: Route 2 done. `b8m_lc.py`, `b8m_lcj.py` and `b8m_lc_numcheck.py` take `--kappa1=A/B` (κ₁ = A ln n₀/B) or `--zb=Z`; records carry κ₁ and Z_B and `b8m_lcj.py` / numcheck refuse another radius (controls: `--mutate=radius`, default vs pinned record, all exit 1). The default is bit-identical (record, `b8m_lc_lip.json`, `b8m_lcj.json` at 73.89). With `--kappa1=0.6/73.89` Lemma LC closes with `--lip` and Lemma J holds at ln n₀ = 73.89, 50, 45, 40, 30, 20 (θ_lip 0.7355 to 0.7365; θ_J 0.17593 to 0.17617); Z_B = 0.0101 at 45 fails on "c lower bound on F". Lemma D′ for LC and J is HJ_scope.md §3.6 (every use of n₀, nf, ln n, R_out read; none non-monotone; sign checks `hj_probe.py monotone`). Status: certified, not reviewed. Open: review; ln n₀ < 20; the other links (B5(1) below 54, B5(2), B7 at 89.75). Branch wip/i366-kappa1, raw files in ~/out366k.
