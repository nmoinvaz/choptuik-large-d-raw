# My list of n0 / ln n0 / R_out places (made from b8m_bounds, b8_alg, b8m_lc, b8m_lcj, b8m_atoms before §3.6 was read)
1. GeoLC/Geo: n0 = exp(L0).
2. R_out full: sqrt(kappa1 n0/(cos kappa ln n0)); arc: n0^gamma0 (gamma0<1/2).
3. rho_max = up((1+R_out)^2/n0): the rho of box F -> term_sup F option 2, from_desc rho^(j-jmin), NF, gF.
4. Other boxes: rho = Xhi^2/n0 (N0, Na, L, Ac, Nb, Ra, Rb): from_desc rho^(j-jmin).
5. E.configure(boxes, n0): term_sup's n0^e (e<=0), Xlo^(a+2e) rho^-e on F.
6. known(): nf = n0/(n0-1), eps1 = nf/n; AK.lo = (1-rel) n with rel holding (1+Gam)/n; nm1 = n^1 (n-1 <= n).
7. kernel: sstar = sin kappa - max hp (nf in hp); HF; NF=(1-1/n0)/(rho_max qF); KF, gF; region N cells at n0 (ev of Neta, det-1, Gamma coefficient sums n0^-j; Np=(n0-1)r^2/Qa; Hp; Kr; g).
8. NL = (n0-1)(1-c1 d2)/2 - etaL, etaL from eta at n0; used in cand[S,L], candSp (h_Sp).
9. fac = nf/n0 (+ phid): radial b-mode integral 1/(n-1).
10. d0: sum cf n0^(K+1-j)/m over rho4 coef (needs j >= K+1), plus slow integrals.
11. Lemma J: ZB = Rout^2/n0 vs u*; u* n0 > xF^2; nf in Gamma_c, Gamma_b, V,S; hH with nf; kb; Linv, Phim, e_j on F (rho_max); Perron weights fixed (float, then arb-checked).
12. Record handling: J picks the LC record by |L0 - float(L0)| < 1e-9, mode, radius_problem; uses rec["hyp"], rA, rW, xa; does NOT read rec["lip"] (is the Lipschitz contraction part of what J relies on?).
13. radius_kappa1: A L0/B arithmetic; arb balls of decimals; Z_B stored in record.
14. Atoms: take no n; structural zeros jmin (rho4 j>=K+1, Gamma j>=1, Neta j>=0) imposed by struct_vec and checked only at the centre.
15. b8m_lc main writes L0=float(L0); numcheck uses n=1000 explicitly.
16. Z_B vs B5(1)'s domain Z cos kappa = 0.00812 (needed by Lemma D' consequence); code checks only u* <= Z_B.
