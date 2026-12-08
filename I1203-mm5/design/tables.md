draws 100, tau 0.02, mutate '-'. Calls: Z ZERO, P POSITIVE, N NEGATIVE, O OPEN, with the number of draws.

### Calls at N1 (scored)

| set | added D | T0 c=0 | T0 c=-0.1 | T0 c=-0.25 | T1 (0.03, 0.05, 0.10) | T2 (-0.03, -0.05) | P1 | P2 | PASS |
|---|---|---|---|---|---|---|---|---|---|
| N9 | none | Z100 | N100 | O100 | P100 | N100 | FAIL T0_c-0.1 100 | FAIL: not quotable ZERO | fail |
| A1 | 3.04 | Z100 | N100 | O100 | P100 | N100 | FAIL T0_c-0.1 100 | FAIL: not quotable ZERO | fail |
| A2 | 3.04, 3.035 | Z100 | N100 | O100 | P100 | N100 | FAIL T0_c-0.1 100 | FAIL: not quotable ZERO | fail |
| A3 | 3.04, 3.035, 3.03 | Z100 | O100 | O100 | P100 | N100 | pass | FAIL: not quotable ZERO | fail |
| A4 | 3.04, 3.035, 3.03, 3.025 | Z100 | O100 | O100 | P100 | N100 | pass | FAIL: not quotable ZERO | fail |
| A5 | 3.04, 3.035, 3.03, 3.025, 3.02 | Z100 | O100 | N100 | P100 | N100 | FAIL T0_c-0.25 100 | FAIL: not quotable ZERO | fail |
| B1 | 3.02 | Z100 | O100 | O100 | P100 | N100 | pass | FAIL: not quotable ZERO | fail |
| B2 | 3.02, 3.025 | Z100 | O100 | O100 | P100 | N100 | pass | FAIL: not quotable ZERO | fail |
| B3 | 3.02, 3.025, 3.03 | Z100 | O100 | N100 | P100 | N100 | FAIL T0_c-0.25 100 | FAIL: not quotable ZERO | fail |
| B4 | 3.02, 3.025, 3.03, 3.035 | Z100 | O100 | N100 | P100 | N100 | FAIL T0_c-0.25 100 | FAIL: not quotable ZERO | fail |

### Calls at N2 (reported)

| set | added D | T0 c=0 | T0 c=-0.1 | T0 c=-0.25 | T1 (0.03, 0.05, 0.10) | T2 (-0.03, -0.05) | P1 | P2 | PASS |
|---|---|---|---|---|---|---|---|---|---|
| N9 | none | Z100 | N100 | O100 | P100 | N100 | FAIL T0_c-0.1 100 | FAIL: not quotable ZERO | fail |
| A1 | 3.04 | Z100 | N100 | O100 | P100 | N100 | FAIL T0_c-0.1 100 | FAIL: not quotable ZERO | fail |
| A2 | 3.04, 3.035 | Z100 | N50 O50 | O100 | P100 | N100 | FAIL T0_c-0.1 50 | FAIL: not quotable ZERO | fail |
| A3 | 3.04, 3.035, 3.03 | Z100 | O100 | O100 | P100 | N100 | pass | FAIL: not quotable ZERO | fail |
| A4 | 3.04, 3.035, 3.03, 3.025 | Z100 | O100 | O100 | P100 | N100 | pass | FAIL: not quotable ZERO | fail |
| A5 | 3.04, 3.035, 3.03, 3.025, 3.02 | Z100 | O100 | N100 | P100 | N100 | FAIL T0_c-0.25 100 | FAIL: not quotable ZERO | fail |
| B1 | 3.02 | Z100 | O100 | O100 | P100 | N100 | pass | FAIL: not quotable ZERO | fail |
| B2 | 3.02, 3.025 | Z100 | O100 | O100 | P100 | N100 | pass | FAIL: not quotable ZERO | fail |
| B3 | 3.02, 3.025, 3.03 | Z100 | O100 | N100 | P100 | N100 | FAIL T0_c-0.25 100 | FAIL: not quotable ZERO | fail |
| B4 | 3.02, 3.025, 3.03, 3.035 | Z100 | O100 | N100 | P100 | N100 | FAIL T0_c-0.25 100 | FAIL: not quotable ZERO | fail |

### Calls at N1s (reported)

| set | added D | T0 c=0 | T0 c=-0.1 | T0 c=-0.25 | T1 (0.03, 0.05, 0.10) | T2 (-0.03, -0.05) | P1 | P2 | PASS |
|---|---|---|---|---|---|---|---|---|---|
| N9 | none | Z100 | N100 | O100 | P100 | N100 | FAIL T0_c-0.1 100 | FAIL: not quotable ZERO | fail |
| A1 | 3.04 | Z100 | N100 | O100 | P100 | N100 | FAIL T0_c-0.1 100 | FAIL: not quotable ZERO | fail |
| A2 | 3.04, 3.035 | Z100 | N100 | O100 | P100 | N100 | FAIL T0_c-0.1 100 | FAIL: not quotable ZERO | fail |
| A3 | 3.04, 3.035, 3.03 | Z100 | O100 | O100 | P100 | N100 | pass | FAIL: not quotable ZERO | fail |
| A4 | 3.04, 3.035, 3.03, 3.025 | Z100 | O100 | O100 | P100 | N100 | pass | FAIL: not quotable ZERO | fail |
| A5 | 3.04, 3.035, 3.03, 3.025, 3.02 | Z100 | O100 | N100 | P100 | N100 | FAIL T0_c-0.25 100 | FAIL: not quotable ZERO | fail |
| B1 | 3.02 | Z100 | O100 | O100 | P100 | N100 | pass | FAIL: not quotable ZERO | fail |
| B2 | 3.02, 3.025 | Z100 | O100 | O100 | P100 | N100 | pass | FAIL: not quotable ZERO | fail |
| B3 | 3.02, 3.025, 3.03 | Z100 | O100 | N100 | P100 | N100 | FAIL T0_c-0.25 100 | FAIL: not quotable ZERO | fail |
| B4 | 3.02, 3.025, 3.03, 3.035 | Z100 | O100 | N100 | P100 | N100 | FAIL T0_c-0.25 100 | FAIL: not quotable ZERO | fail |

### SEC (reported, not step 4's rule): the verdict from the 8 variants with eps_max 0.3 and 0.2 only, N1

| set | T0 c=0 | T0 c=-0.1 | T0 c=-0.25 | P1 | P2 | PASS |
|---|---|---|---|---|---|---|
| N9 | Z100 | N100 | N100 | FAIL T0_c-0.1 100, T0_c-0.25 100 | FAIL: not quotable ZERO | fail |
| A1 | Z100 | N100 | N100 | FAIL T0_c-0.1 100, T0_c-0.25 100 | FAIL: not quotable ZERO | fail |
| A2 | Z100 | N100 | N100 | FAIL T0_c-0.1 100, T0_c-0.25 100 | FAIL: not quotable ZERO | fail |
| A3 | Z100 | O100 | N100 | FAIL T0_c-0.25 100 | FAIL: not quotable ZERO | fail |
| A4 | Z100 | O100 | N100 | FAIL T0_c-0.25 100 | FAIL: not quotable ZERO | fail |
| A5 | Z100 | O100 | N100 | FAIL T0_c-0.25 100 | FAIL: not quotable ZERO | fail |
| B1 | Z100 | O100 | N100 | FAIL T0_c-0.25 100 | FAIL: not quotable ZERO | fail |
| B2 | Z100 | O100 | N100 | FAIL T0_c-0.25 100 | FAIL: not quotable ZERO | fail |
| B3 | Z100 | O100 | N100 | FAIL T0_c-0.25 100 | FAIL: not quotable ZERO | fail |
| B4 | Z100 | O100 | N100 | FAIL T0_c-0.25 100 | FAIL: not quotable ZERO | fail |

### T0 c = -0.1 at N1: median OFF gamma0 over the draws, by window (least negative to most negative)

tau is 0.02: a ZERO call needs every window's range inside [-0.02, +0.02]. 'emax >= 0.5' are the 8 wide windows, 'emax <= 0.3' the 8 narrow ones (SEC).

| set | all 16 | emax >= 0.5 | emax <= 0.3 |
|---|---|---|---|
| N9 | [-0.1802, -0.0232] | [-0.1802, -0.0541] | [-0.0388, -0.0232] |
| A1 | [-0.1593, -0.0218] | [-0.1593, -0.0490] | [-0.0350, -0.0218] |
| A2 | [-0.1442, -0.0201] | [-0.1442, -0.0439] | [-0.0324, -0.0201] |
| A3 | [-0.1303, -0.0181] | [-0.1303, -0.0387] | [-0.0297, -0.0181] |
| A4 | [-0.1165, -0.0161] | [-0.1165, -0.0336] | [-0.0270, -0.0161] |
| A5 | [-0.1025, -0.0139] | [-0.1025, -0.0285] | [-0.0241, -0.0139] |
| B1 | [-0.1593, -0.0141] | [-0.1593, -0.0287] | [-0.0350, -0.0141] |
| B2 | [-0.1094, -0.0143] | [-0.1094, -0.0287] | [-0.0242, -0.0143] |
| B3 | [-0.1031, -0.0143] | [-0.1031, -0.0289] | [-0.0240, -0.0143] |
| B4 | [-0.1022, -0.0141] | [-0.1022, -0.0288] | [-0.0241, -0.0141] |

### Run 1 (not scored: failed its baseline control) against run 2, N1: calls that differ

None: every N1 cell has the same counts in both runs.

| set | run 1 PASS | run 2 PASS |
|---|---|---|
| N9 | False | False |
| A1 | False | False |
| A2 | False | False |
| A3 | False | False |
| A4 | False | False |
| A5 | False | False |
| B1 | False | False |
| B2 | False | False |
| B3 | False | False |
| B4 | False | False |

