# m439: the walk resumes on the old chart (W59 lane B from W57, W60 lane A from W58, lanes stop after W66)

Machine mm5, issue #1274 (block RII) and #1153 (h22 walk). Copies made for m439, each under its own name, nothing existing edited:

| file | what it is | sha256 (16) |
|---|---|---|
| `lane_a6.sh` | lane_a5.sh + `NMAX` (stops before point n > NMAX starts) | cc9dbf0b2524c50b |
| `lane_b6.sh` | lane_b5.sh + `NMAX` + `FIRST_BUILT=1` (first point from a built state, no --D/--Delta0) | c637499347c88486 |
| `build_start_b1rep.sh` | build_start.sh with march_rn_b1rep.py, controls need any FAIL line, build_gate_b1rep.py | 5feac2303588f005 |
| `build_gate_b1rep.py` | build_gate.py with B1 reported, not required | 8a5e72cf5d5f5a70 |
| `march_rn_b1rep.py` | march_rn.py (worktree choptuik-1153q, d069412f, `i1153/`) with B1 reported, not gated; npz saved whatever B2 and KEEP said; exit 1 when B2 or KEEP failed | 17f38de40a992b98 |

`march_rn_b1rep.diff` is the diff against march_rn.py (sha256 of march_rn.py 22312e679d716fd8). The B1 gate sits in march_rn.py
(`return 1` before the kernel's |F| is computed), so reading the build's gates needs this copy, not only a lane script.
