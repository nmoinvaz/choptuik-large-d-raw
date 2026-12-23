# Forecast (2026-12-23 18:3x UTC)
- Full chain b1_ustar_chain.sh at E4 (u*=0.01359556 xi=0.1166 r1=0.00888 L0=63.7 rp=0.139 dr=1,1000,10,20 pad=1e-9), 1 process:
  time 90-110 min; every non-control exit 0 except j1_as_written (1); controls 1 each; ift says n0 = e^63.65, C7 = e^42.344 (2.4535e18).
- Part 1 own code: lemma S contraction at r_p=0.139 < 1 (about 0.93 at 0.0120; near edge expect 0.98-0.999).
- Part 2: cheapest gain predicted in B7 split; see later.
- (M) at E4 (never run before): M_second G ~ 25 (stiff 22.0, G-stiff 2.7 +-0.8), ln n1 ~ 42 +-2, ln(bound/half ball) at e^63.7 ~ -22 +-3: closes. Review's G ~ 30, ln n1 ~ 45. Time 20-60 min each.
- B7 binding inequality is the degree test: ln n >= lnCE + ln kV + ln||l|| - ln minbd - ln(1-kV eps) = 63.63 (grid 63.65); Krawczyk alone ~63.1.
- Lever 1 (per-cell R_Phi, R_C in F', b1_ustar_E4_levers.py): cells R_Phi 38.7 (start) .. 218.2 (last cells). Forecast: sum x_Phi 101041 -> 40000 +- 20000 (gain ln 0.9 +- 0.6); B7 n0 63.65 -> 62.8 +- 0.6. --local=0 must reproduce 74240.6/26800.4 (control); --mutate=scale (R/1000) must exit 1; --mutate=cellswap should fail the review row check or change x. Time 5 min per flow (3 runs in parallel).
- Lever 1 RESULT (scored): sum x_Phi 101041 -> 65534 (ln gain 0.433; forecast 0.9 +- 0.6: low side, inside); B7 63.65 -> 63.20, C7 e^42.344 -> e^41.911 (forecast 62.8 +- 0.6: inside). Control --local=0 reproduces 74240.6098/26800.3696 bit for bit; --mutate=scale caught (min ratio 0.97); --mutate=cellswap NOT caught by the review check (x 19707, ratio 1.12) -> added --audit.
- Lever 2 (tight lemma S ball, 1.05 F/(1-lip)): measured R_Phi (global) 218.2 -> 78.6, contraction .93266 -> .93263. Forecast: x_Phi (global tight, no local) ~ 30000-40000 (ln gain 1.0-1.2); with local too ~ 20000-30000 (gain 1.4-1.7); B7 ~ 62.0-62.4.
- Split of x_Phi by constant (global scale /1000, one at a time): R_Phi share >= 95 %, R_C <= 4 %, T_F <= 1 %.
- Lever 1+2 RESULT (scored): sum x_Phi 29381 (tight + local; ln gain 1.235 from 101041; forecast 1.4-1.7: just below); B7 (E4 label/adjoint) 62.40, C7 e^41.109 (forecast 62.0-62.4: top of range). Tight ball alone (global R_Phi 78.57) not measured.
- E7 chain (L0 = 62.5, tight ball, per-cell R_Phi/R_C, pad 1e-8, H8 at 62.5: delta_Phi 749.6): forecast time 40-70 min; every non-control exit 0; B7 in 62.40..62.50; j1 split r_tot < 1 at 62.5; H2 need < 1e-8 (about 1e-9..4e-9); (M) closes at 62.5 (ln bound/ball < -20). If B7 > 62.5 the chain reports a threshold above its L0: then quote e^{B7}.
- tight alone (global R_Phi 78.57, no per-cell): forecast sum x_Phi 37000 (+-5000), ln gain 1.0
