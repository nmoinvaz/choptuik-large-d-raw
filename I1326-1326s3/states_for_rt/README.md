# states_for_rt: form-S states of the third echoing solution (#1326) as starts for the RT form

desktop-pc, https://github.com/nmoinvaz/choptuik-large-d/issues/1326. Written by states_rt.py (scripts/) on 2026-12-26 03:24 UTC.

Each npz is save_o's format (hp/octo_corrector.py), eight parts and meta. M is the points of t; the last freed harmonic is p1's; the tail above it is held at zero or tied to fixed quotients (runs/wq32n08/quot.json). 'center' is the move of the center rows from kc to kc+90 terms (horizon_ks_check.py of 40f17e2f3). Numerical evidence.

| file | D | M | last freed | p1 tail | Delta | nodes x | kc, ks, Taylor steps | center | from |
|---|---|---|---|---|---|---|---|---|---|
| D14.2032_M64.npz | 14.2032 | 64 | 23 | zero above 23 | 3.0325707360919 | 0.07 0.2 0.3 0.4 0.5 0.6 0.8 | 400, 1100, 243 | 0.0 | runs/node07/D14.2032_M64_k23.npz |
| D14.npz | 14.0 | 48 | 13 | tied 15 to 23, zero above | 3.0603046048324 | 0.1 0.2 0.3 0.4 0.5 0.6 0.8 | 330, 500, 204 | 4.183e-44 | runs/m48/D14.npz |
| D13.npz | 13 | 48 | 21 | zero above 21 | 3.2123366387698 | 0.07 0.2 0.3 0.4 0.5 0.6 0.8 | 400, 704, 238 | 0.0 | runs/node07b/D13_M48_k21.npz |
| D13_M32_tail.npz | 13.0 | 32 | 15 | tied 17 to 23, zero above | 3.2123344946467 | 0.1 0.2 0.3 0.4 0.5 0.6 0.8 | 330, 500, 179 | 4.619e-45 | runs/quot13/D13_k15.npz |
| D12.5.npz | 12.5 | 32 | 13 | tied 15 to 23, zero above | 3.2997004199751 | 0.1 0.2 0.3 0.4 0.5 0.6 0.8 | 330, 500, 187 | 1.75e-38 | runs/t5r/D12.5.npz |
| D12.npz | 12.0 | 32 | 13 | tied 15 to 23, zero above | 3.3962426432927 | 0.1 0.2 0.3 0.4 0.5 0.6 0.8 | 330, 500, 198 | 7.329e-31 | runs/t5r/D12.npz |
| D11.5.npz | 11.5 | 32 | 13 | tied 15 to 23, zero above | 3.5035080356712 | 0.07 0.2 0.3 0.4 0.5 0.6 0.8 | 330, 500, 216 | 0.0 | runs/t5a/D11.5.npz |
| D11.npz | 11.0 | 32 | 13 | tied 15 to 23, zero above | 3.6234091387141 | 0.07 0.2 0.3 0.4 0.5 0.6 0.8 | 330, 500, 228 | 4.985e-65 | runs/t5w/D11.npz |
