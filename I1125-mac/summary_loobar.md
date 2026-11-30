## Calibration: M = largest leave-one-out |z| per seed, 2000 Gaussian seeds per truth, no shift

### all points D >= D0 (bar of record)
| ladder | truth | counted | no quote | unrun | median | q99.9 | q99.9 halves | max | seeds > 10 | seeds > B |
|---|---|---|---|---|---|---|---|---|---|---|
| x20 | T1 | 1974 | 7 | 19 | 1.80 | 14.76 | 14.76, 15.96 | 15.96 | 21 | 0 |
| x20 | T2 | 1959 | 14 | 27 | 1.90 | 19.01 | 19.61, 19.01 | 19.61 | 15 | 0 |
| x20 | T3 | 1965 | 11 | 24 | 1.86 | 8.58 | 10.43, 8.09 | 10.43 | 1 | 0 |
| x20 | T4 | 1966 | 11 | 23 | 11.72 | 151.17 | 150.69, 152.66 | 152.66 | 1108 | 1 |
| x20 | T5 | 1965 | 14 | 21 | 4.23 | 37.71 | 37.56, 39.11 | 39.11 | 314 | 0 |
| x20 | bar B | | | | | **151.2** | | | | 1 of 9829 |
| x21 | T1 | 1983 | 6 | 11 | 1.87 | 16.29 | 23.74, 16.29 | 23.74 | 3 | 0 |
| x21 | T2 | 1966 | 15 | 19 | 2.05 | 26.94 | 29.33, 26.94 | 29.33 | 21 | 0 |
| x21 | T3 | 1979 | 10 | 11 | 1.92 | 11.91 | 11.99, 11.91 | 11.99 | 10 | 0 |
| x21 | T4 | 1975 | 11 | 14 | 13.92 | 204.61 | 204.61, 206.98 | 206.98 | 1221 | 1 |
| x21 | T5 | 1970 | 13 | 17 | 5.12 | 34.27 | 34.42, 33.74 | 34.42 | 321 | 0 |
| x21 | bar B | | | | | **204.7** | | | | 1 of 9873 |

### points D >= max(D0, 896) (added after the pilot)
| ladder | truth | counted | no quote | unrun | median | q99.9 | q99.9 halves | max | seeds > 10 | seeds > B |
|---|---|---|---|---|---|---|---|---|---|---|
| x20 | T1 | 1974 | 7 | 19 | 1.73 | 3.85 | 3.73, 4.15 | 4.15 | 0 | 0 |
| x20 | T2 | 1959 | 14 | 27 | 1.63 | 6.68 | 6.68, 6.80 | 6.80 | 0 | 1 |
| x20 | T3 | 1965 | 11 | 24 | 1.67 | 4.43 | 4.63, 4.39 | 4.63 | 0 | 0 |
| x20 | T4 | 1966 | 11 | 23 | 1.60 | 5.88 | 5.29, 6.50 | 6.50 | 0 | 0 |
| x20 | T5 | 1965 | 14 | 21 | 1.64 | 5.94 | 6.09, 5.92 | 6.09 | 0 | 0 |
| x20 | bar B | | | | | **6.7** | | | | 1 of 9829 |
| x21 | T1 | 1983 | 6 | 11 | 1.78 | 4.12 | 3.89, 4.64 | 4.64 | 0 | 0 |
| x21 | T2 | 1966 | 15 | 19 | 1.72 | 5.45 | 6.95, 5.45 | 6.95 | 0 | 0 |
| x21 | T3 | 1979 | 10 | 11 | 1.72 | 3.61 | 3.59, 4.71 | 4.71 | 0 | 0 |
| x21 | T4 | 1975 | 11 | 14 | 1.77 | 7.98 | 8.01, 7.98 | 8.01 | 0 | 1 |
| x21 | T5 | 1970 | 13 | 17 | 1.72 | 7.60 | 6.68, 8.35 | 8.35 | 0 | 1 |
| x21 | bar B | | | | | **8.0** | | | | 2 of 9873 |

### Where the large M arises (all points D >= D0): share of seeds whose largest |z| is at each D, per truth
  x20 T1: D 3214: 212, D 4628: 204, D 2828: 156, D 2000: 141
  x20 T2: D 4628: 219, D 3214: 198, D 2828: 142, D 896: 130
  x20 T3: D 3214: 212, D 4628: 197, D 2231: 150, D 5555: 138
  x20 T4: D 300: 1017, D 250: 500, D 360: 263, D 519: 42
  x20 T5: D 519: 619, D 432: 363, D 622: 357, D 360: 152
  x21 T1: D 3214: 191, D 4628: 178, D 6666: 168, D 4000: 144
  x21 T2: D 3214: 187, D 4628: 170, D 622: 147, D 2231: 141
  x21 T3: D 4628: 183, D 3214: 176, D 6666: 149, D 2828: 127
  x21 T4: D 300: 1217, D 250: 409, D 360: 166, D 519: 29
  x21 T5: D 519: 784, D 432: 329, D 360: 168, D 622: 124

## P7 rerun: each point of the real ladder moved by +-10 sigma

### x20, all points D >= D0 (bar of record), bar 151.2
classes of 40 cases: no quote 16, dropped 0, check 1 0, check 2 0, moved only 10, not fired 14
cases at D >= 896: 26; by a check 16; moved only 10; not fired 0
verdict at D >= 896: WATCH
| D | sign | class | move (E) | check 1 | loo max | fwd max | D0 |
|---|---|---|---|---|---|---|---|
| 250 | +1 | not fired | +0.00 | 0.23 | 0.24 | 0.25 | 250 |
| 250 | -1 | not fired | -0.00 | 0.23 | 0.24 | 0.25 | 250 |
| 300 | +1 | not fired | -0.00 | 0.23 | 0.24 | 0.25 | 250 |
| 300 | -1 | not fired | +0.00 | 0.23 | 0.24 | 0.25 | 250 |
| 360 | +1 | not fired | +0.00 | 0.23 | 0.24 | 0.25 | 250 |
| 360 | -1 | not fired | -0.00 | 0.23 | 0.24 | 0.25 | 250 |
| 432 | +1 | not fired | -0.00 | 0.23 | 0.24 | 0.25 | 250 |
| 432 | -1 | not fired | +0.02 | 0.23 | 0.24 | 0.24 | 250 |
| 519 | +1 | not fired | +0.08 | 0.24 | 0.35 | 0.36 | 250 |
| 519 | -1 | not fired | +0.03 | 0.23 | 0.24 | 0.36 | 250 |
| 622 | +1 | not fired | +0.28 | 0.23 | 1.65 | 0.38 | 250 |
| 622 | -1 | not fired | +0.49 | 1.33 | 1.70 | 0.78 | 250 |
| 747 | +1 | not fired | +0.61 | 1.93 | 2.59 | 0.79 | 250 |
| 747 | -1 | not fired | +0.59 | 0.58 | 1.91 | 0.57 | 250 |
| 896 | +1 | moved only | +1.51 | 0.17 | 4.64 | 0.77 | 250 |
| 896 | -1 | moved only | +2.03 | 0.82 | 4.68 | 0.59 | 250 |
| 1000 | +1 | moved only | +2.09 | 0.93 | 5.10 | 0.67 | 250 |
| 1000 | -1 | moved only | +1.85 | 0.17 | 5.06 | 2.04 | 250 |
| 1291 | +1 | moved only | +5.94 | 0.74 | 6.69 | 0.55 | 250 |
| 1291 | -1 | moved only | +5.12 | 0.25 | 6.65 | 0.57 | 250 |
| 1549 | +1 | moved only | +9.68 | 0.56 | 5.62 | 1.00 | 250 |
| 1549 | -1 | moved only | +7.93 | 1.39 | 5.67 | 0.92 | 250 |
| 2000 | +1 | no quote | | | | | |
| 2000 | -1 | no quote | | | | | |
| 2231 | +1 | no quote | | | | | |
| 2231 | -1 | no quote | | | | | |
| 2828 | +1 | no quote | | | | | |
| 2828 | -1 | no quote | | | | | |
| 3214 | +1 | no quote | | | | | |
| 3214 | -1 | no quote | | | | | |
| 4000 | +1 | no quote | | | | | |
| 4000 | -1 | no quote | | | | | |
| 4628 | +1 | no quote | | | | | |
| 4628 | -1 | no quote | | | | | |
| 5555 | +1 | no quote | | | | | |
| 5555 | -1 | no quote | | | | | |
| 6666 | +1 | no quote | | | | | |
| 6666 | -1 | no quote | | | | | |
| 8000 | +1 | moved only | +2.23 | 2.63 | 3.82 | 3.82 | 250 |
| 8000 | -1 | moved only | -2.92 | 2.22 | 3.71 | 3.71 | 250 |
real records' own check 2: max |z| 0.24 (bar 151.2): PASS

### x20, points D >= max(D0, 896) (added after the pilot), bar 6.7
classes of 40 cases: no quote 16, dropped 0, check 1 0, check 2 0, moved only 10, not fired 14
cases at D >= 896: 26; by a check 16; moved only 10; not fired 0
verdict at D >= 896: WATCH
| D | sign | class | move (E) | check 1 | loo max | fwd max | D0 |
|---|---|---|---|---|---|---|---|
| 250 | +1 | not fired | +0.00 | 0.23 | 0.24 | 0.25 | 250 |
| 250 | -1 | not fired | -0.00 | 0.23 | 0.24 | 0.25 | 250 |
| 300 | +1 | not fired | -0.00 | 0.23 | 0.24 | 0.25 | 250 |
| 300 | -1 | not fired | +0.00 | 0.23 | 0.24 | 0.25 | 250 |
| 360 | +1 | not fired | +0.00 | 0.23 | 0.24 | 0.25 | 250 |
| 360 | -1 | not fired | -0.00 | 0.23 | 0.24 | 0.25 | 250 |
| 432 | +1 | not fired | -0.00 | 0.23 | 0.24 | 0.25 | 250 |
| 432 | -1 | not fired | +0.02 | 0.23 | 0.24 | 0.24 | 250 |
| 519 | +1 | not fired | +0.08 | 0.24 | 0.26 | 0.36 | 250 |
| 519 | -1 | not fired | +0.03 | 0.23 | 0.24 | 0.36 | 250 |
| 622 | +1 | not fired | +0.28 | 0.23 | 0.41 | 0.38 | 250 |
| 622 | -1 | not fired | +0.49 | 1.33 | 1.36 | 0.78 | 250 |
| 747 | +1 | not fired | +0.61 | 1.93 | 2.59 | 0.79 | 250 |
| 747 | -1 | not fired | +0.59 | 0.58 | 1.02 | 0.57 | 250 |
| 896 | +1 | moved only | +1.51 | 0.17 | 4.64 | 0.77 | 250 |
| 896 | -1 | moved only | +2.03 | 0.82 | 4.68 | 0.59 | 250 |
| 1000 | +1 | moved only | +2.09 | 0.93 | 5.10 | 0.67 | 250 |
| 1000 | -1 | moved only | +1.85 | 0.17 | 5.06 | 2.04 | 250 |
| 1291 | +1 | moved only | +5.94 | 0.74 | 6.69 | 0.55 | 250 |
| 1291 | -1 | moved only | +5.12 | 0.25 | 6.65 | 0.57 | 250 |
| 1549 | +1 | moved only | +9.68 | 0.56 | 5.62 | 1.00 | 250 |
| 1549 | -1 | moved only | +7.93 | 1.39 | 5.67 | 0.92 | 250 |
| 2000 | +1 | no quote | | | | | |
| 2000 | -1 | no quote | | | | | |
| 2231 | +1 | no quote | | | | | |
| 2231 | -1 | no quote | | | | | |
| 2828 | +1 | no quote | | | | | |
| 2828 | -1 | no quote | | | | | |
| 3214 | +1 | no quote | | | | | |
| 3214 | -1 | no quote | | | | | |
| 4000 | +1 | no quote | | | | | |
| 4000 | -1 | no quote | | | | | |
| 4628 | +1 | no quote | | | | | |
| 4628 | -1 | no quote | | | | | |
| 5555 | +1 | no quote | | | | | |
| 5555 | -1 | no quote | | | | | |
| 6666 | +1 | no quote | | | | | |
| 6666 | -1 | no quote | | | | | |
| 8000 | +1 | moved only | +2.23 | 2.63 | 3.82 | 3.82 | 250 |
| 8000 | -1 | moved only | -2.92 | 2.22 | 3.71 | 3.71 | 250 |
real records' own check 2: max |z| 0.24 (bar 6.7): PASS

### x21, all points D >= D0 (bar of record), bar 204.7
classes of 42 cases: no quote 14, dropped 0, check 1 0, check 2 2, moved only 10, not fired 16
cases at D >= 896: 28; by a check 16; moved only 10; not fired 2
verdict at D >= 896: BAD
| D | sign | class | move (E) | check 1 | loo max | fwd max | D0 |
|---|---|---|---|---|---|---|---|
| 250 | +1 | not fired | +0.00 | 0.22 | 0.35 | 0.25 | 250 |
| 250 | -1 | not fired | -0.00 | 0.22 | 0.35 | 0.25 | 250 |
| 300 | +1 | not fired | -0.00 | 0.22 | 0.35 | 0.25 | 250 |
| 300 | -1 | not fired | +0.00 | 0.22 | 0.35 | 0.25 | 250 |
| 360 | +1 | not fired | +0.00 | 0.22 | 0.35 | 0.25 | 250 |
| 360 | -1 | not fired | -0.00 | 0.22 | 0.35 | 0.25 | 250 |
| 432 | +1 | not fired | -0.02 | 0.22 | 0.32 | 0.25 | 250 |
| 432 | -1 | not fired | +0.03 | 0.21 | 0.37 | 0.24 | 250 |
| 519 | +1 | not fired | +0.11 | 0.22 | 0.53 | 0.36 | 250 |
| 519 | -1 | not fired | -0.00 | 0.22 | 0.23 | 0.36 | 250 |
| 622 | +1 | not fired | +0.33 | 0.32 | 2.07 | 0.44 | 250 |
| 622 | -1 | not fired | +0.64 | 1.42 | 2.32 | 1.86 | 250 |
| 747 | +1 | not fired | +0.16 | 0.22 | 3.31 | 0.79 | 360 |
| 747 | -1 | not fired | +0.70 | 0.72 | 3.14 | 0.58 | 250 |
| 896 | +1 | moved only | +1.62 | 0.28 | 7.49 | 0.77 | 250 |
| 896 | -1 | moved only | +2.22 | 1.22 | 7.58 | 0.66 | 250 |
| 1000 | +1 | moved only | +2.13 | 1.34 | 5.10 | 0.67 | 250 |
| 1000 | -1 | moved only | +2.00 | 0.31 | 5.05 | 2.04 | 250 |
| 1291 | +1 | moved only | +6.59 | 1.27 | 7.16 | 0.69 | 250 |
| 1291 | -1 | moved only | +4.07 | 0.41 | 7.04 | 0.57 | 250 |
| 1549 | +1 | moved only | +6.47 | 0.88 | 6.82 | 1.00 | 300 |
| 1549 | -1 | moved only | +7.16 | 0.29 | 6.92 | 0.92 | 300 |
| 2000 | +1 | check 2 | +41.90 | 1.07 | 7.60 | 0.00 | 360 |
| 2000 | -1 | check 2 | +29.91 | 0.28 | 7.67 | 0.00 | 360 |
| 2231 | +1 | no quote | | | | | |
| 2231 | -1 | no quote | | | | | |
| 2828 | +1 | no quote | | | | | |
| 2828 | -1 | no quote | | | | | |
| 3214 | +1 | no quote | | | | | |
| 3214 | -1 | no quote | | | | | |
| 4000 | +1 | no quote | | | | | |
| 4000 | -1 | no quote | | | | | |
| 4628 | +1 | no quote | | | | | |
| 4628 | -1 | no quote | | | | | |
| 5555 | +1 | no quote | | | | | |
| 5555 | -1 | no quote | | | | | |
| 6666 | +1 | no quote | | | | | |
| 6666 | -1 | no quote | | | | | |
| 8000 | +1 | moved only | -29.35 | 2.27 | 7.45 | 3.90 | 300 |
| 8000 | -1 | moved only | +53.64 | 1.52 | 7.15 | 3.71 | 300 |
| 20000 | +1 | not fired | +0.82 | 0.24 | 1.37 | 0.25 | 250 |
| 20000 | -1 | not fired | -0.76 | 0.27 | 0.41 | 0.41 | 250 |
real records' own check 2: max |z| 0.35 (bar 204.7): PASS

### x21, points D >= max(D0, 896) (added after the pilot), bar 8.0
classes of 42 cases: no quote 14, dropped 0, check 1 0, check 2 2, moved only 10, not fired 16
cases at D >= 896: 28; by a check 16; moved only 10; not fired 2
verdict at D >= 896: BAD
| D | sign | class | move (E) | check 1 | loo max | fwd max | D0 |
|---|---|---|---|---|---|---|---|
| 250 | +1 | not fired | +0.00 | 0.22 | 0.23 | 0.25 | 250 |
| 250 | -1 | not fired | -0.00 | 0.22 | 0.23 | 0.25 | 250 |
| 300 | +1 | not fired | -0.00 | 0.22 | 0.23 | 0.25 | 250 |
| 300 | -1 | not fired | +0.00 | 0.22 | 0.23 | 0.25 | 250 |
| 360 | +1 | not fired | +0.00 | 0.22 | 0.22 | 0.25 | 250 |
| 360 | -1 | not fired | -0.00 | 0.22 | 0.23 | 0.25 | 250 |
| 432 | +1 | not fired | -0.02 | 0.22 | 0.23 | 0.25 | 250 |
| 432 | -1 | not fired | +0.03 | 0.21 | 0.22 | 0.24 | 250 |
| 519 | +1 | not fired | +0.11 | 0.22 | 0.30 | 0.36 | 250 |
| 519 | -1 | not fired | -0.00 | 0.22 | 0.23 | 0.36 | 250 |
| 622 | +1 | not fired | +0.33 | 0.32 | 0.59 | 0.44 | 250 |
| 622 | -1 | not fired | +0.64 | 1.42 | 1.86 | 1.86 | 250 |
| 747 | +1 | not fired | +0.16 | 0.22 | 2.03 | 0.79 | 360 |
| 747 | -1 | not fired | +0.70 | 0.72 | 1.28 | 0.58 | 250 |
| 896 | +1 | moved only | +1.62 | 0.28 | 7.49 | 0.77 | 250 |
| 896 | -1 | moved only | +2.22 | 1.22 | 7.58 | 0.66 | 250 |
| 1000 | +1 | moved only | +2.13 | 1.34 | 5.10 | 0.67 | 250 |
| 1000 | -1 | moved only | +2.00 | 0.31 | 5.05 | 2.04 | 250 |
| 1291 | +1 | moved only | +6.59 | 1.27 | 7.16 | 0.69 | 250 |
| 1291 | -1 | moved only | +4.07 | 0.41 | 7.04 | 0.57 | 250 |
| 1549 | +1 | moved only | +6.47 | 0.88 | 6.82 | 1.00 | 300 |
| 1549 | -1 | moved only | +7.16 | 0.29 | 6.92 | 0.92 | 300 |
| 2000 | +1 | check 2 | +41.90 | 1.07 | 7.60 | 0.00 | 360 |
| 2000 | -1 | check 2 | +29.91 | 0.28 | 7.67 | 0.00 | 360 |
| 2231 | +1 | no quote | | | | | |
| 2231 | -1 | no quote | | | | | |
| 2828 | +1 | no quote | | | | | |
| 2828 | -1 | no quote | | | | | |
| 3214 | +1 | no quote | | | | | |
| 3214 | -1 | no quote | | | | | |
| 4000 | +1 | no quote | | | | | |
| 4000 | -1 | no quote | | | | | |
| 4628 | +1 | no quote | | | | | |
| 4628 | -1 | no quote | | | | | |
| 5555 | +1 | no quote | | | | | |
| 5555 | -1 | no quote | | | | | |
| 6666 | +1 | no quote | | | | | |
| 6666 | -1 | no quote | | | | | |
| 8000 | +1 | moved only | -29.35 | 2.27 | 7.45 | 3.90 | 300 |
| 8000 | -1 | moved only | +53.64 | 1.52 | 7.15 | 3.71 | 300 |
| 20000 | +1 | not fired | +0.82 | 0.24 | 0.25 | 0.25 | 250 |
| 20000 | -1 | not fired | -0.76 | 0.27 | 0.41 | 0.41 | 250 |
real records' own check 2: max |z| 0.23 (bar 8.0): PASS

## Regression and the cost of catching the moved-only cases
x20: the first P7 run (bar 10) and this run agree in move, check 1, leave-one-out max and forward max in 40 of 40 cases
x21: the first P7 run (bar 10) and this run agree in move, check 1, leave-one-out max and forward max in 42 of 42 cases
x20: the 10 moved-only cases have leave-one-out max (D >= 896) from 3.71 to 6.69; a bar of 3.71 would catch all of them and false-alarm on seeds above it: T1 3 of 1974, T2 58 of 1959, T3 4 of 1965, T4 37 of 1966, T5 96 of 1965
x21: the 10 moved-only cases have leave-one-out max (D >= 896) from 5.05 to 7.58; a bar of 5.05 would catch all of them and false-alarm on seeds above it: T1 0 of 1983, T2 2 of 1966, T3 0 of 1979, T4 13 of 1975, T5 9 of 1970
