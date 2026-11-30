## P1/P2: coverage at D = 1e6 (covered of 20 validation seeds), sys columns, E 90th percentile / |error| 90th
| ladder | F0 | Ft | T1 | T2 | T3 | T4 | T5 | sys | worst E90 | worst err90 |
|---|---|---|---|---|---|---|---|---|---|---|
| x20 | 2.715 | 2.721 | 18 | 19 | 19 | 19 | 19 | ok | 1.3e-22 | 2.9e-23 |
| x21 | 2.715 | 2.708 | 20 | 19 | 19 | 19 | 19 | ok | 1.1e-23 | 2.7e-24 |
| x22 | 2.259 | 2.275 | 19 | 19 | 18 | 19 | 18 | ok | 5.2e-24 | 2.1e-24 |
| x23 | 2.138 | 2.123 | 20 | 19 | 20 | 20 | 19 | ok | 5.3e-25 | 3.9e-25 |
| x24 | 2.859 | 2.824 | 20 | 20 | 20 | 20 | 20 | ok | 3.4e-25 | 1.9e-25 |
| x21w | 2.701 | 2.693 | 20 | 19 | 19 | 19 | 19 | ok | 1.1e-23 | 2.7e-24 |
| x23w | 2.549 | 2.539 | 20 | 19 | 19 | 19 | 19 | ok | 8.3e-25 | 4.5e-25 |
| x24w | 2.584 | 2.559 | 20 | 18 | 20 | 19 | 20 | ok | 4.0e-25 | 2.6e-25 |

P1 cells OK: 40 of 40; min coverage 18; tight (E/10) control falls in 40 of 40 cells
worst E90 over all cells 1.34e-22 (P2 bar 1e-20)

## P5 planted: validation seeds with an alarm (|z| > 10) of 20, max |z|, and cases not run
| ladder | mode | T1 | T2 | T3 | T4 | T5 |
|---|---|---|---|---|---|---|
| x20 | loo | 0 alarms, max 3.81, unrun 4 | 0 alarms, max 3.75, unrun 4 | 0 alarms, max 3.70, unrun 3 | 0 alarms, max 3.43, unrun 4 | 0 alarms, max 3.69, unrun 4 |
| x20 | fwd | 0 alarms, max 3.05, unrun 3 | 0 alarms, max 2.09, unrun 62 | 0 alarms, max 3.44, unrun 24 | 0 alarms, max 2.84, unrun 23 | 0 alarms, max 3.79, unrun 41 |
| x21 | loo | 0 alarms, max 3.74, unrun 1 | 0 alarms, max 3.83, unrun 5 | 0 alarms, max 3.78, unrun 5 | 0 alarms, max 3.87, unrun 5 | 0 alarms, max 3.79, unrun 5 |
| x21 | fwd | 0 alarms, max 3.05, unrun 4 | 0 alarms, max 2.92, unrun 63 | 0 alarms, max 3.44, unrun 25 | 0 alarms, max 2.84, unrun 24 | 0 alarms, max 3.79, unrun 42 |
| x23 | loo | 0 alarms, max 3.67, unrun 0 | 0 alarms, max 3.66, unrun 7 | 0 alarms, max 3.71, unrun 0 | 0 alarms, max 3.78, unrun 0 | 0 alarms, max 4.37, unrun 4 |
| x23 | fwd | 0 alarms, max 3.05, unrun 4 | 0 alarms, max 2.75, unrun 65 | 0 alarms, max 3.44, unrun 26 | 0 alarms, max 2.84, unrun 25 | 0 alarms, max 4.37, unrun 44 |
| x24 | loo | 0 alarms, max 3.61, unrun 0 | 0 alarms, max 3.67, unrun 3 | 0 alarms, max 3.70, unrun 0 | 0 alarms, max 3.80, unrun 0 | 0 alarms, max 3.82, unrun 0 |
| x24 | fwd | 0 alarms, max 3.05, unrun 4 | 0 alarms, max 2.75, unrun 66 | 0 alarms, max 3.44, unrun 26 | 0 alarms, max 2.84, unrun 25 | 0 alarms, max 4.37, unrun 44 |
| x21w | loo | 0 alarms, max 3.74, unrun 2 | 0 alarms, max 3.83, unrun 5 | 0 alarms, max 3.78, unrun 5 | 0 alarms, max 3.87, unrun 5 | 0 alarms, max 3.79, unrun 5 |
| x21w | fwd | 0 alarms, max 3.05, unrun 4 | 0 alarms, max 2.88, unrun 63 | 0 alarms, max 3.44, unrun 25 | 0 alarms, max 2.84, unrun 24 | 0 alarms, max 3.79, unrun 42 |
| x23w | loo | 0 alarms, max 3.72, unrun 0 | 0 alarms, max 3.67, unrun 7 | 0 alarms, max 3.73, unrun 0 | 0 alarms, max 3.77, unrun 0 | 0 alarms, max 4.69, unrun 3 |
| x23w | fwd | 0 alarms, max 3.05, unrun 4 | 0 alarms, max 2.84, unrun 65 | 0 alarms, max 3.44, unrun 26 | 0 alarms, max 3.00, unrun 25 | 0 alarms, max 4.69, unrun 44 |
| x24w | loo | 0 alarms, max 3.66, unrun 0 | 0 alarms, max 3.68, unrun 3 | 0 alarms, max 3.70, unrun 0 | 0 alarms, max 3.80, unrun 0 | 0 alarms, max 3.81, unrun 0 |
| x24w | fwd | 0 alarms, max 3.05, unrun 4 | 0 alarms, max 2.84, unrun 66 | 0 alarms, max 3.44, unrun 26 | 0 alarms, max 3.00, unrun 25 | 0 alarms, max 4.69, unrun 44 |
| x22 | loo | 0 alarms, max 3.73, unrun 0 | 0 alarms, max 3.63, unrun 6 | 0 alarms, max 3.71, unrun 3 | 0 alarms, max 3.77, unrun 3 | 0 alarms, max 3.74, unrun 6 |
| x22 | fwd | 0 alarms, max 3.05, unrun 4 | 0 alarms, max 2.75, unrun 64 | 0 alarms, max 3.44, unrun 26 | 0 alarms, max 2.84, unrun 25 | 0 alarms, max 3.79, unrun 43 |

## P6: Dt = 1e5 judged against the truth at 1e6, x20: covered [0, 0, 0, 0, 0]; |error| 90th ['9.3e-05', '9.3e-05', '9.3e-05', '9.3e-05', '9.3e-05']

## Real data
| run | Delta_inf | E0 | Delta(1e6) | Et | Ft | check 1 | LOO max | fwd max |
|---|---|---|---|---|---|---|---|---|
| real_x20 | 1.6438937451253575137228693 | 5.92e-24 | 1.6439041203825680454542705 | 5.82e-24 | 2.721 | 0.23 | 0.24 | 0.25 |
| real_x21 | 1.6438937451253575137228690 | 7.81e-25 | 1.6439041203825680454542703 | 7.53e-25 | 2.708 | 0.22 | 0.35 | 0.25 |
| real_x21w | 1.6438937451253575137228690 | 9.40e-25 | 1.6439041203825680454542703 | 9.10e-25 | 2.693 | 0.22 | 0.35 | 0.25 |

Delta(1e6) - Delta_inf (x20): 1.0375257e-5
x21 - x20 at 1e6: -2.0e-25 (x20 bar 5.82e-24, x21 bar 7.53e-25)
x20 P3: {'diff': '3.0e-25', 'E0': 5.923159267145494e-24, 'E_ref': 5.923159267145494e-24, 'ok': True}

forward D 20000 (from the 20 below): {'pred': '1.644412438391850587614', 'obs': '1.644412438391850587614', 'diff': -1.006690811398627e-25, 'sd': 7.395894497568007e-25, 'z': -0.13611481501387795, 'sigma_i': 2e-26}

## P7 real_x20: shift +-10 sigma: fires 26 of 40; not fired: 250+1 (0.00 E), 250-1 (-0.00 E), 300+1 (-0.00 E), 300-1 (0.00 E), 360+1 (0.00 E), 360-1 (-0.00 E), 432+1 (-0.00 E), 432-1 (0.02 E), 519+1 (0.08 E), 519-1 (0.03 E), 622+1 (0.28 E), 622-1 (0.49 E), 747+1 (0.61 E), 747-1 (0.59 E)
  fired by: {'moved': 10, 'no quote': 16}
  with a quote, max leave-one-out |z| over cases 6.69; max check 1 2.63

## P7 real_x21: shift +-10 sigma: fires 26 of 42; not fired: 250+1 (0.00 E), 250-1 (-0.00 E), 300+1 (-0.00 E), 300-1 (0.00 E), 360+1 (0.00 E), 360-1 (-0.00 E), 432+1 (-0.02 E), 432-1 (0.03 E), 519+1 (0.11 E), 519-1 (-0.00 E), 622+1 (0.33 E), 622-1 (0.64 E), 747+1 (0.16 E), 747-1 (0.70 E), 20000+1 (0.82 E), 20000-1 (-0.76 E)
  fired by: {'moved': 12, 'loo': 2, 'no quote': 14}
  with a quote, max leave-one-out |z| over cases 7.67; max check 1 2.27

## P7 real_x21w: shift +-10 sigma: fires 28 of 42; not fired: 250+1 (0.00 E), 250-1 (-0.00 E), 300+1 (-0.00 E), 300-1 (0.00 E), 360+1 (0.00 E), 360-1 (-0.00 E), 432+1 (-0.02 E), 432-1 (0.03 E), 519+1 (0.10 E), 519-1 (-0.00 E), 622+1 (0.28 E), 622-1 (0.56 E), 747+1 (0.14 E), 747-1 (0.59 E)
  fired by: {'moved': 14, 'loo': 2, 'no quote': 14}
  with a quote, max leave-one-out |z| over cases 7.67; max check 1 2.27

## P7 real_x20_s100: shift +-100 sigma: fires 29 of 40; not fired: 250+1 (0.00 E), 250-1 (-0.00 E), 300+1 (-0.00 E), 300-1 (0.00 E), 360+1 (0.02 E), 360-1 (-0.00 E), 432+1 (0.02 E), 432-1 (0.16 E), 519+1 (0.65 E), 519-1 (0.23 E), 622+1 (0.72 E)
  fired by: {'moved': 9, 'loo': 10, 'no quote': 20}
  with a quote, max leave-one-out |z| over cases 66.72; max check 1 1.21

## P7 real_x21_s100: shift +-100 sigma: fires 32 of 42; not fired: 250+1 (0.00 E), 250-1 (-0.00 E), 300+1 (-0.00 E), 300-1 (0.00 E), 360+1 (0.04 E), 360-1 (-0.03 E), 432+1 (0.03 E), 432-1 (0.24 E), 519+1 (0.03 E), 519-1 (0.28 E)
  fired by: {'loo': 16, 'moved': 11, 'no quote': 18}
  with a quote, max leave-one-out |z| over cases 75.40; max check 1 1.32
