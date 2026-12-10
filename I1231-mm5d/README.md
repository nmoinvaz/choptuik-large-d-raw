# I1231-mm5d: round 4, diagnosis of D 3.04315 and 3.04335 at M 512 (no lift run)

Machine: macmini-m5-pro (Apple M5 Pro, 18 cores, arm64), host nathans-mini.lan. Issue:
https://github.com/nmoinvaz/choptuik-large-d/issues/1231 (order from t5, 2026-12-10 17:39 UTC).

Build: `~/Source/choptuik-main-lift2` main b99932915 venv kernel; tools from main 8e42ee38 (`fail_tails.py`) and
I1231-macm3f (`block_content.py`).

- `inputs/`: the two M 384 states (copied from I1231-mm5/inputs)
- `states/`: the regenerated M 512 start states of round 1's first Newton call
- `tools/`: `make_start.py`, `fail_tails.py`, `block_content.py`
- `desk/`: `diagnosis_and_pick.md` (reading, pick, prediction), the tool outputs, the controls
