# D 4.25 (ks 300), 5.5 (ks 400), 5.75 (ks 400) at M 128, --jac=dd, 4 threads: predictions, written 2026-12-10 11:49 UTC before the starts
Pilot D 5.25 (8 threads): converged in 561 s (predicted 1100 s), 4 calls of 120-140 s, final |F| 7.0e-31, peak RSS 1.7 GB.
Here two lanes share the 8 cores (4 threads each), so an exact call is predicted at 1.5x the pilot's: 200 s.
- D 4.25: resumes the pass-2 checkpoint (it 25, floor 8.1e-26 at ks 200). Pass 1 is skipped (p1 state exists). Wall 500 s (300-900), limit 1000 s.
  Converges to |F| <= 1e-28: 85%. Calls: 2 at the first pass-2 plan, then a re-plan and 2 more.
  |F| after the first call: 1e-28 to 1e-30. |Delta(128) - Delta(96)|: 3e-17 to 1e-16 (the ks 200 floor state read -8.62e-17 + 3.39827e0 against M 96 -1.23e-16, i.e. 3.6e-17).
  Table err 5.2e-9 (M 64 neighbour estimate).
- D 5.5: resumes the p1 checkpoint (|F| 7.4e-13 at ks 200). Wall 800 s (500-1300), limit 1600 s. Converges: 75%. |Delta(128) - Delta(96)| 1e-21 to 1e-18 vs table err 1.7e-12.
- D 5.75: resumes the pass-2 checkpoint (p1 converged, pass 2 stalled; tail_h 5.6e-16). Wall 600 s (400-1000), limit 1200 s. Converges: 85%.
  |Delta(128) - Delta(96)| 1e-21 to 1e-18 vs table err 3.0e-13.
- Peak RSS under 2 GB each. tail_h at the end below 1e-50.
Order: 4.25, 5.5, 5.75 in one chain; a stopped point does not stop the chain.
