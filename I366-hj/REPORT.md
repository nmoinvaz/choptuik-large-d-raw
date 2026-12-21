# REPORT: scope (H-J) below ln n0 = 73.89 (#366), branch wip/i366-hj

Start 2026-12-21 22:17 UTC (`start.txt`); written 22:45 UTC. Nothing was pushed (no credentials); t5 copies the branch.

## Verdict

(H-J) below 73.89 is not the hard part. **Route 2 works with the certificate code unchanged**: Lemma LC in full mode with
the outer radius held at Z_B = 0.0085 (Lemma D' of B_chain.md section 1; kappa1 = 0.6 ln n0 / 73.89 instead of 0.6) closes and
Lemma J's contraction passes at ln n0 = 14, 16, 20, 30, 40, 45 and 50: theta_J = 0.17593 at 45 and 50, equal to the value at
73.89 to 8 digits (0.17592968265 at 73.89, 0.17592968356 at 45). Lemma LC's Lipschitz theta = 0.7355 and d0 = 3.586e6 at
45 and 50. Status: *numerical evidence*. The parameter reaches `GeoLC` through a patch in `hj_probe.py` (`b8m_lc.py` and
`b8m_lcj.py` have no option for it), and Lemma D' is not written for `b8m_lc.py` / `b8m_lcj.py`. The patched runner at 73.89
reproduces `b8m_lc_K4.log`'s record and `b8m_lcj.json` bit for bit apart from `time`.

Decision: try Route 2 first (3 lines of plumbing, a Lemma D' paragraph, a review). Route 1 (B5(1)'s bounds, a new flat
estimate on the real segment, an interface at |x| = n^0.3) is weeks, and is needed only for u* above about 0.01, because
Lemma LC's closure at Z_B fails between 0.0095 (closes) and 0.0101 (fails), at ln n0 = 45. The P7 levers (u* = 0.04) need it.

Two side results, both outside the task's files and not in the notes:
- `b5_bounds.py` (the command) certifies B5(1)'s super-solution only for `--n0exp` >= 54 (Lambda 1.0017 at 54, not
  certified at 53, crashes at 45). The cause is its a priori radius rhoW = 1e12, padded by max(eps0, tau0). With
  rhoW = 1e6 (in-process call) it is certified at 50 and 45 with Lambda = 0.96636 and 0.96637.
- B7's margin (B_chain.md 8.3) sets 89.75 with the present constants. I did not rerun it.

## Commits (branch wip/i366-hj on origin/main ea3ca738; patches in `~/out366j/patches/`, 5 files)

```
c52eb7d4 hj_probe.py: segment table and the Route 2 runner
b6df0129 hj_probe.py: series data, remainder proxy, B5 slack and checks
41225ba3 hj_probe.py: Route 2 options for the radius and Lemma J controls
c65ea514 proof: scope (H-J) below ln n0 = 73.89 with a probe and a decision
fd51871f proof: state the real segment of B5(1)'s domain in x in HJ_scope.md
```

Files: `proof/HJ_scope.md` (new), `solver/proof/hj_probe.py` (new). `wrap_prose.py proof/HJ_scope.md`: 0 over-long lines;
`check_links.py`: 0 broken. (An earlier version of the five commits had two titles over 72 characters; the tree is the same.)

## Commands (from solver/proof; `~/venv/bin/python`; every run under `nice -n 10`)

| command | exit | decisive line |
|---|---|---|
| `hj_probe.py segment` | 0 | x*/n^0.3 = 7.293e+02 (45), 1.982e+03 (50), 2.356e+05 (73.89) |
| `hj_probe.py route2 45` (closure, --lip, Lemma J) | 0 | `theta = 1.7593e-01` ... `=> (H-J): PROVED for these data`; LC `certified theta = 0.7355`, 185 s |
| `hj_probe.py route2 50` | 0 | the same, theta 0.17593, 184 s |
| `hj_probe.py route2 40`, `30`, `20` `--nolip --noj` | 0 | `b8m_lc closure exit 0`, closes at ratio 0.990, 85 s each |
| `hj_probe.py route2 16`, `14` `--nolip --noj` | 0 | closure exit 0; d0 3.600e6, 3.727e6 |
| `hj_probe.py route2 L --jonly`, L = 40, 30, 20, 16, 14 | 0 | theta 0.17593, 0.17593, 0.17617, 0.17774, 0.18093 |
| `hj_probe.py route2 73.89 --dir=inv` | 0 | record equals `b8m_lc_K4.log`'s apart from `time`; theta_J equal (0.17592968265407846) |
| `route2 45 --jonly --jmut=kernel` / `Om` / `ustar` | 0 / 0 / 1 | theta 3.5e+17 caught; theta 283 caught; "u* = 0.009 is not below Z_B = 0.00849981" |
| `route2 45 --nolip --noj --zb=0.0090`, `0.0095` | 0, 0 | closes (the limit lies in (0.0095, 0.0101)) |
| `route2 45 --nolip --noj --zb=0.0101`, `0.0105`, `0.011`, `0.012` | uncaught ValueError (python exit 1) | `c lower bound on F` |
| `route2 45 --nolip --noj --zb=0.04` | 1 | `ray decay margin s_* not positive` |
| `hj_probe.py check` | 0 | C0 to C4b ok; leading W: Phi 76.5602, C 3.2313, th 6.4625 against 76.560, 3.2313, 6.4625 |
| `check --mutate=ustar` / `scale` / `coef` / `member` | 1 / 1 / 1 / 1 | C0; C1, C1b; C2, C3 (Phi 76.618); C4, C4b (max ratio 4.04e+04) |
| `hj_probe.py report` | 0 | `~/out366j/report.out` |
| `b5_bounds.py --kappa=0.3 --Z=0.0085 --n0exp=E`, E = 55, 54, 53, 50, 45 | 0, 0, 1, 1, 1 | Lambda 0.9855, 1.0017, 1.0322, 1.4838; E = 45: `ZeroDivisionError: singular matrix in solve()` |
| `b5_rhoW_test.py` (`b5_bounds.run(..., rhoW=arb("1e6"))`), E = 50, 45 | 0 | `ok True Lambda 0.96636`, `0.96637` |

Forecast and its scoring: `~/out366j/forecast.md`. Hits: closure at 45 and 50, h within x1.3 (identical), d0, both thetas, B5
at rhoW 1e6, pinned 0.0090. Misses: Linv 7.96e-3 against 8e-3 to 9.3e-3 (0.5%); remainder ratios 1.5e-3 to 4.0e-2 against
1e-9 to 1e-3; the Phi slack 2.1e-3 against "about 8e-4" (wrong x_Phi used in the forecast); 0.0095 closes (forecast: fails);
0.0101 fails (forecast: closes).

## Not done

- No plumbed option in `b8m_lc.py`, `b8m_lcj.py`, `b8m_lc_numcheck.py` (not my files). The runs above are by the same code
  with `GeoLC.kappa1` patched.
- Lemma D' for Lemma LC and Lemma J is not written. Reading: R_out enters `b8m_lc.py` at lines 91, 95, 99 (through rho_max, used at 121, 202, 205)
  and `b8m_lcj.py` only at line 222 (u* <= Z_B).
- Lemma LC's Lipschitz theta was run at 45 and 50 only; Lemma J below 45 uses closure records with no Lipschitz matrix.
- `b8m_lc_numcheck.py` at the new parameter; no second implementation or review of the pinned run.
- B5(1) at 45 with rhoW = 1e6: the other conditions of B5_inner.md 5.3, and (H8)(ii) at 45 in the new gauge, not rechecked.
- B7 / B5(2) below 89.75 not examined. The remainder proxy (Z^8 - Z^4) is not the true remainder (no fast content).
- Routes 1 and 3 are not run; Route 1's "real axis gains about 3x" is a hand estimate (*conjecture*).
- Raw output is in `~/out366j/` (not the raw-data repository: no write access); t5 moves it to `I366-hj/`.

## Anything wrong in the notes (reported, not fixed)

1. B8_constants.md 7.1/7.3 ("threshold between 58 and 62") and P7_scope.md 4.2 ("B8's gamma_F binds once B5(1)'s falls
   below e^62") hold for kappa1 = 0.6. At the fixed radius of Lemma D' Lemma LC closes at ln n0 = 14.
2. B8_arc_review.md 10 and P7_scope.md 7 item 6 name only B5(1)'s bounds as a way to (H-J); Route 2 is shorter.
3. B5_inner.md 5.3 condition 2 ("monotone in n") is true of the constants but `b5_bounds.py` loses its super-solution below
   `--n0exp` 54 (rhoW = 1e12) and ends in an exception at 45.
4. B_chain.md 14 is stated for n >= e^73.89 and 15 for n >= e^89.75 (not an error).

## Proposed findings row (status word: numerical evidence; 396 characters)

#366: Lemma LC (full mode) with the outer radius fixed at Z_B = 0.0085 and Lemma J close at ln n0 = 45 and 50 with the unchanged code (theta_J 0.17593 as at 73.89; Lipschitz 0.7355), and closure and Lemma J down to 14. So (H-J) below 73.89 needs only a kappa1 option and Lemma D' for LC and J. LC fails at Z_B >= 0.0101, not at n0. numerical evidence; a patched parameter, one machine, no review.

## Proposed issue comment

```
scope (H-J) below ln n0 = 73.89: proof/HJ_scope.md and solver/proof/hj_probe.py (branch wip/i366-hj, 5 commits).

- Lemma J reads Lemma LC's class on every band of (1, x*], including the far band F up to rho = 0.0081. An arc record
  stops at n^0.3 (rho 1.5e-8 at ln n0 = 45), so it cannot serve; that is why b8m_lcj.py refuses it.
- Route 2: full-mode Lemma LC with the outer radius fixed at Z_B = 0.0085 (Lemma D' of B_chain.md 1; kappa1 = 0.6 ln n0/73.89)
  and the unchanged b8m_lcj.py. It closes at ln n0 = 14, 16, 20, 30, 40, 45, 50; Lemma J theta = 0.17593 at 45 and 50 (as at
  73.89), Lemma LC Lipschitz theta 0.7355, d0 3.586e6. The patched runner at 73.89 reproduces b8m_lc_K4.log and b8m_lcj.json.
  This is numerical evidence: kappa1 reaches GeoLC through a patch, Lemma D' is not written for LC and J, no review.
- The route is limited by u*, not n0: Lemma LC fails on "c lower bound" at Z_B >= 0.0101 (closes at 0.0095, ln n0 = 45). The
  u* = 0.04 levers of P7_scope.md 4.4 need Route 1 (B5(1)'s bounds, a new flat estimate, an interface at n^0.3).
- Side result: b5_bounds.py certifies B5(1) only for --n0exp >= 54 because rhoW = 1e12 is padded by tau0; with rhoW = 1e6 it
  is certified at 50 and 45 (Lambda 0.9664).
- Decision: Route 2 first. Next: a --kappa1 option in b8m_lc.py/b8m_lcj.py/b8m_lc_numcheck.py, a Lemma D' paragraph for them,
  Lemma LC's Lipschitz run at each ln n0 the chain uses, a review.
```
