# I1098-mac-a/fit20: the 20-point ladder fit of record, D 250-8000, with its planted calibration on that ladder

Machine: Nathan's Mac (coordinator t5). Issue https://github.com/nmoinvaz/choptuik-large-d/issues/1098. Run 2026-11-28 19:23 UTC by the clock.

- Code: main 6a59ae28, `hp/ladder_fit.py` and `hp/ladder_pade.py` (check 2 runs for every point), with main's `hp/export_delta_all.py` reading the records' err_sum.
- Input: `I1098-mac-a/ladder_records/D*/direct_s.jsonl` at raw 264270edd (20 records; sigma = each record's err_sum).
- The commands are fit17's (`I1098-mac-a/fit17/run.sh`) on the 20 records: `ladder_fit.py planted --ladders=X $(cat ladder_args.txt) --sigmas=1e-25 --seeds=20` gave F 2.7154; then `ladder_fit.py real <the 20 folders> --F=2.7154` and `ladder_pade.py real <the 20 folders> --Ms=1,2,3`. All exited 0.
