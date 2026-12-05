# I1208-mac: integer-relation search for a closed form of Delta_inf (PSLQ)

Machine: t5's Mac (macOS, arm64), python 3.14, mpmath 1.3.0.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1208

- `pslq.log`, `pslq.json`: `python3 hp/delta_inf_pslq.py --json pslq.json` at choptuik-large-d 89971fb35
  (branch wip/i1208-pslq), 2026-12-05, 58 s.
- Result: no relation for Delta_inf, 2 pi / Delta_inf, Delta_inf^2, exp Delta_inf or ln Delta_inf with 1 and one, two or
  three of the ten basis constants, up to heights 3261445, 36291 and 2441; none over the whole basis up to height 4.
- Controls: three planted constants found; 0 of 40 random targets gave a relation. A first run with the height limit
  10^(d/(m-1)-1) gave relations for 40 of 40 random targets (the real targets' "relations" of that run were all near
  the limit): the control fired, and the limit was set to 10^(d/m)/20.
