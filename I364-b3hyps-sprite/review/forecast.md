# Forecast (written 2026-12-26 15:15 UTC, after reading B3_hyps.md, B3_chain.md, B1_ustar_M*.md, before computing)

Two places where an error is most likely:

1. **(N) and the descent at stages 2, 3 (B3_hyps 3).** Reason: the descent in n (B1_ustar_M step 4) is
   openness (needs (N)) plus closedness (needs the boundary bounds to hold at every n in [e^100, n1] and the
   limit ray to stay in the open analytic set). The note says the whole continuity in n of the gauge value
   d(n,p) rests on "limit in K_h, closed class, uniqueness": that is an argument whose space and closedness
   are not given. I expect a gap in the argument (not a wrong step), and I expect the claim "(M) for every
   n >= e^100" at stages 2 and 3 to need the boundary bounds F' and H2 at the stage's own target at every n
   >= e^100, which the records hold only at ln n = 100 and scale by 1/n.
2. **H8's integral lemma (B3_hyps 5):** int_0^z e^{-1/2t} t^q dt <= 2 z^{q+2} e^{-1/2z} is true for q >= 0 but
   for q < 0 it needs 1 - 2|q| z >= 1/2-ish, i.e. it is 2 z^{q+2}/(1-2|q|z); I expect a few % factor for
   negative Re(lambda_j)+1 on (0, u*]. Small effect on ln n0 (< 0.02), a wrong step in a stated lemma.
   Less likely: H10's slow-start term and the lower bound over t (200 intervals).

Forecast of numbers: B7 and RV3 as stored reproduce 102.5 and 101.55-101.6 (high confidence).
With ell-tilde 4.49e-6 the degree step gives about 101.2; Krawczyk ~100.6; ln C7 ~ 77.4. B7 solve of chi: ~6 min,
RV3 minutes. Time to full: about 1 h compute.

## Scored (2026-12-26 15:30 UTC)

| forecast | result |
|---|---|
| errors most likely in (N)/descent and H8's integral lemma | (N): three gaps (arc data, equicontinuity, uniqueness certified at ln n = 15, 20 only); lemma holds (q + 2 >= 0, q = 1.22): half right, no wrong step |
| B7 and RV3 as stored reproduce 102.5 and 101.55 to 101.6 | exact: 102.5, 100.7, 77.5504; 101.55, 100.59, 77.656 |
| new l~: degree about 101.2 | 101.18 (scan), 101.165 (formula): right |
| Krawczyk about 100.6 | 100.18: wrong, it falls with L too (100.59 -> 100.18) |
| ln C7 about 77.4 | 77.278: close |
| about 1 h of compute | 25 min wall for everything |
