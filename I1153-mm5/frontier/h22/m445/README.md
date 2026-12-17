# m445: built starts for the walk's later points, with m441's gates

Machine mm5, issue #1274 (and #1153). t5's order m445 (2026-12-17): lane B runs W61 and lane A runs W62 (after W60) from built starts,
with the gates of m441: state 0 max|F| <= 1e-3, B2's consistency clause (model vs kernel margin, bar 0.1 eps0), KEEP. The margins of B1 and B2
are reported in the lane log, not gated. A failed gate means the point starts from its copy and the lane log says why. A failed walk check stops
that lane and is reported. W60 runs on from its copy start, unchanged.

| file | sha256 (16) | what |
|---|---|---|
| `march_rn.py` (worktree choptuik-1153q, d069412f) | 22312e679d716fd8 | the walk's original |
| `march_rn_b1rep.py` | 17f38de40a992b98 | m439: B1 reported, not gated (W59's build) |
| `march_rn_m445.py` | b06a72e6b2484580 | b1rep plus: B2's margin clause reported, not gated; B2 gates the consistency clause |
| `march_rn_m445.diff` | cb26f9c0035f4e8e | b1rep against m445 (one block, B2) |
| `build_gate_m445.py` | edb7b16f2611f025 | gate: needs one B1 report, one B2 consistency pass, one B2 margin report line, no FAIL line, KEEP pass, state 0 \|F\| <= 1e-3 |
| `build_start_m445.sh` | 1e30fe1bfc480e94 | build_start_b1rep.sh with march_rn_m445.py and build_gate_m445.py; sign, zero and keep controls first |
| `build_gate_test_m445.sh` | 0674334628809176 | 25 mutation cases of the gate and the controls; all judged as expected |
| `build_start_pre_m445.sh` | 3b0e0a1262ee4d48 | the old `build_start.sh`, kept; `build_start.sh` is now a one-line shim (sha256 25eefde83503367f) that runs `build_start_m445.sh` |

Why a shim: `lane_a6.sh` is running W60 and calls `build_start.sh` by path at its next point; the shim changes what it builds with, with no restart.
`lane_a6.sh` (cc9dbf0b2524c50b) and `lane_b6.sh` (c637499347c88486) are unchanged.

A KEEP build tests Z1's own chart, so B1's margin and B2's margin clause are the same number, and B2's consistency difference is 0 by construction.
Only the controls (sign, zero: the kernel is not finite) can fail B2. The state 0 |F| gate and KEEP carry the build's checks.
