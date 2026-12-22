# Forecast, #1128 band sweep (written before any solve of the sweep; pilot = band size at the stored states' low harmonics)

Start 2026-12-22 06:35 UTC. Pilot (`pilot_band.json`, M 3, x_l 0.7, a = 0, ks = 3.4 N, no solve): the band's Delta-column (hp-scaled)
and the order-N term's, and E(x_l) = ((1 - z_l)/z_l)^(n/2), ln E = 0.0200 n.

| D | ln E(x_l) | band dDelta column | order-N term's dDelta column |
|---|---|---|---|
| 250 | 4.961 | 2.69e-4 | 5.2e-44 |
| 300 | 5.961 | 5.95e-4 | 8.5e-52 |
| 519 | 10.341 | 3.96e-2 | 2.7e-84 |

So the band's whole derivative grows like E(x_l): ln(band/E) is -13.18, -13.39, -13.57 at D 250, 300, 519, a slow fall (about
n^-0.53), while ln E rises 0.02 n. The order-N term falls as t_l^N, 0.364 per unit D (ln(8.5e-52/5.2e-44)/50). They are different quantities: the first term is not the band's size, since the band sum is dominated by
orders far above N.

Anchor: sigma_min(D 300, M 3, hp scaling) = 1.615e-5 (FACTORED_FORM_S 11.6).

Readings, sigma_min(D) at M 3, x_l 0.7, hp scaling (capped by the 2M + 1 largest-block floor 2e-2):

| D | exponential: 1.6e-5 exp(-0.364 (D - 300)), capped | power: 1.6e-5 (300/D)^2 | band-tracking: 1.6e-5 (E(D)/E(300)) (n/298)^-0.53 |
|---|---|---|---|
| 30 | 2.0e-02 (cap) | 1.6e-03 | 2.5e-07 |
| 50 | 2.0e-02 (cap) | 5.8e-04 | 2.8e-07 |
| 80 | 2.0e-02 (cap) | 2.2e-04 | 4.0e-07 |
| 120 | 2.0e-02 (cap) | 1.0e-04 | 7.1e-07 |
| 200 | 2.0e-02 (cap) | 3.6e-05 | 2.7e-06 |
| 300 | 1.6e-05 | 1.6e-05 | 1.6e-05 |
| 500 | 3.9e-37 | 5.8e-06 | 6.7e-04 |

My own forecast (what I expect): the band tracks E(x_l) times a slowly varying amplitude, so at fixed x_l = 0.7 sigma_min does
not fall: it *rises* with D like the band's Delta column, the third column of the table (4e-7 at D 80, 7e-4 at D 500; I give a
factor 5 either way, and a fall at D < 80 below the table's row means the band reading is wrong). The exponential reading's rate would then be visible only at a fixed E(x_l), not at fixed x_l.
Newton returns from both perturbed starts at every D 80..500 (met if so); the left vector of sigma_min is 0.99 or more in the p + m rows;
the count of small singular values (< 0.1 sigma_max) is M + 1 = 4 at M 3 at D 300 (the 6 large + 4 small seen at D 300: 2.2e-2, 1.9e-3,
4.8e-5, 1.6e-5), at every D.
x_l scan at D 200: lnE(x_l) = 99 ln((1-z)/z): x_l 0.5 e^{108.9}, 0.7 e^{3.96}, 0.85 e^{-94.7}; I expect sigma_min to follow
E(x_l) over its range until the floor (rows' rounding): rising at 0.5, falling at 0.85 to far below 1e-30 (no leveling).
Time: a point at D 300, M 3: about 5 min (9 s a Newton step, 9 steps, 2 perturbed Newtons); D 500 about 3x.
