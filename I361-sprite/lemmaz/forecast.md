# forecast (written 2026-12-22 23:59 UTC)
- `--template 99 5101 1/50 2 1.02` (baseline, running since 23:53): 20-60 min (build_lapse is O(nu) per order, 2500 orders). Result: closes, worst 0.4707 at 101, ~2.1e-6 at 5101.
- `--linshare 99 501`: done in <6 min: no-tail 1.6e-71, one 2.2e-4, two+ 4.0e-19 (matches 10.15.2). SCORED: matched.
- `--lemmaz` (new): arb dual-number evaluation of the beta recursion at scale eps2 = rho2*q^(-1/2), nu0 = 5101. Guess: one-tail bound/margin between 1e-3 and 1; if the unconstrained exact sum is huge (h^50/ (2^24 24!)) it fails by >1 and I report which l.
