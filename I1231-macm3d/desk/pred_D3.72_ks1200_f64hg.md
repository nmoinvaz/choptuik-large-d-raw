# D 3.72 M 192, ks 1200, --jac=f64hg, 8 threads: reading and predictions written 2026-12-10 12:55 UTC before the start (t5's go of 12:54 UTC)
Resumes the ckpt left by the stopped ks 1200 f64 run (|F| 1.75e-13, lam 1/256 last step). fail_tails on it as saved (fail_tails_ks1200.jsonl):
- |F| 1.74e-13, in block 13 of 0-13 (F_last_block 1.74e-13; first block 6e-20, the others 6e-22): the horizon block.
- tail_h 4.8e-14, tail_c 1.6e-21, ratio_h 0.980 (last 50 orders), ratio_c 0.689; reading horizon (tail_h is 28% of |F|, over the 10% cut).
t5's rule: the 1.9e-13 sits in block 13, so the dd columns of the horizon block (the h of f64hg) are the expected cure.
What the numbers also say, and I flag it before the run: tail_h is 4.8e-14 at ks 1200 here, not about 2e-30 (t5's reading of the ks 400 state at ks 1000: 1.1e-25, ratio 0.946).
The two f64 steps changed the state's series: ratio_h went from 0.946 to 0.980. If the tail (4.8e-14) is a floor of F at ks 1200, |F| cannot go below it with any Jacobian.
- Call 1 (full step, lam 1): |F| 1.7e-13 to between 5e-14 and 1e-13: 60%; to below 1e-14: 20%; stall (cut under 2x): 20%.
- Either way the cut under 10x with |F| above 1e-25 fires the stop rule at call 2: 75%. Reaches 1e-25: 8%.
- Wall: a call with GMRES up to 3x the f64 call (130-300 s): 400-900 s. Run ends by the stop rule after 2 calls: 1500 s (700 to 2500); limit 3000 s. Peak RSS 2-4 GB.
- Delta stays 3.46614230928756 +- 1e-13; no Delta(192) - Delta(160) is claimed.
