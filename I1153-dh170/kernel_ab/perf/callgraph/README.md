# I1153-dh170/kernel_ab/perf/callgraph: who calls memmove, memset and extend_with in W and F

Machine dh170 (i7-7700), #1153, t5's 23:42 UTC order. Job 2 of #1274 ran beside both recordings.
W = 37da22587 and F = 783d46c8f (worktrees choptuik-kab-w, choptuik-kab-f; low-memory recipe, LTO off).

- Record (`kab_cg.sh` in ~/Source/i1274-scratch): `perf record -e cycles:u --user-callchains --call-graph=lbr -F 999
  -- <build python> step_timing_check.py --driver=installed --threads=4 --reps=3`. LBR works; the first try without
  `--user-callchains` was refused for every call-graph mode (fp, dwarf, lbr: "Failure to open event 'cycles:u'", with
  perf_event_paranoid 2 and SELinux enforcing), so the option was added. No samples lost (`Total Lost Samples: 0`).
  The LBR stack holds 32 entries, so deep chains end in rayon frames. `*_record.err` are the record messages.
- Report: `perf report --no-children --call-graph=callee,0.5 --max-stack=6 -S <symbol> --stdio` (memset with threshold
  0.02; extend_with with `--symbol-filter=extend_with`, because its full name has commas). Files `<B>_memmove_callers.txt`,
  `<B>_memset_callers.txt`, `<B>_extend_with_callers.txt`; `callers_summary.txt` is `top_callers.py` over them (the
  depth-1 callers with their self-time shares of all samples). `../callgraph_caller_order/` holds the first reports,
  made in caller order (root first, mostly rayon frames), kept for the record.
- perf annotate of `taylor_coeffs::<Fun<Avx2,4>>` of both builds, `<B>_annotate.txt` (no source: the builds have
  `debug = false`, so `--sort srcline` shows nothing), and `<B>_annotate_mix.txt` from `annotate_mix.py`: the
  instruction mix and hottest instructions weighted by sample share. The data files (.data) stay on dh170.
