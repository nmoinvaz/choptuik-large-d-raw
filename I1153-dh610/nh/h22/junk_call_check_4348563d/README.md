# junk_call_check of main 4348563d (pilot.py blob 6dca4730, sha256 982c62f1...)

`junk_call_check.py` and the pilot of main 4348563d, run on dh610 with venv-1153 and the worktree driver overlay, from a scratch directory that holds
main's pilot.py, nleq.py (blob c1e300ad) and the check. Plain: PASS (exit 0). `--mutate=keep`, `nocopy` and `edge`: each FAIL (exit 1). Outputs check_<mutate>.out
(none = plain). The pilot beside the worktree's: i1153/pilot_4348563d.py, the same file.
