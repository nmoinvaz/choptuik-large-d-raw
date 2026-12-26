# forecast (written 2026-12-26 ~03:55 UTC)
- sides (both lines, run code, then main code): ~1-5 min each; expect numbers equal to sides2a logs (|K|<=0.9751 b 94.4; 0.2648/0.4174 and 0.2503/0.3819) and PASS.
- main-code sides: expect same or slightly larger (5 terms; q^6) values, PASS.
- cover on both lines: few min; exit 0; mutations drop, far: exit 1.
- norms --J=30: ~10 min per 6 pieces; agreement within ~1%.

# scored (2026-12-26 ~04:15 UTC)
- sides: took < 1 min each, numbers equal the logs, PASS (right on numbers, time too long an estimate).
- main-code sides: same four digits (right).
- cover: seconds, exit 0, drop exit 1 (right); far inert with one field file (not forecast).
- norms --J=30: single BLAS thread, 9 pieces in ~2 min, worst 0.174% (time forecast wrong by 5x; with 8 BLAS threads each it ran 28 CPU-min without finishing, so I restarted with OPENBLAS_NUM_THREADS=1).
