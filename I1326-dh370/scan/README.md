# I1326-dh370/scan: the second echoing solution walked down from D 50 with the double-double solver (form A)

Machine: dh370 (dh370-fedora), session t2h's form S states converted by hp/second_form_a.py, walked with hp/scan_hp.py.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326
Code: branch wip/i1326-scan. t2h's own form S output is in I1326-dh370/low/ and is not touched here.

Contents (2026-12-23). The form A part (first list) is a negative result; the form S part is below.
- conv44, conv44h7, conv50, conv50b, conv55, conv65, conv80: form S to form A conversions (convert.jsonl, states). conv55 holds the flip3 control (not converged, as required).
- relay/: the states relayouted to 7 nodes (0.3..0.9) and the 6-node, ks 300 variant at D 44; try44_* are layout and ks trials at D 44.
- probe/probe.jsonl: foothold probes (5-node states fail, 7-node pass).
- ctrl_a/: control (a), known solution walked three steps down from up3_D23.0433 (history up4_D25.0797, up4_D24.0797; kfreeze 13).
- pintest/, wtest/, walk1/walk3/trial44 attempts: failed walks (no foothold at 5 nodes; at 7 nodes the weak p1 harmonics stop Newton). Kept as the evidence of the failure, not as results.
- logs/: every run's log.

Form S full solves (2026-12-23, 11:00 to 13:30 UTC), hp/second_full.py and form_s.py jump on branches wip/i1326-own-step and wip/i1326-guess. Each D's output is a folder with jump.log, the state `jump_s_D<D>.0000.npz` and one row in walk.jsonl.
- Results kept (M 32, kfreeze 13 unless named): g36 (D 36), w34, w32, w28 (D 28, 26; D 24 failed on the 0.3 grid and is a trial), x24 (D 24 on the 0.2 grid, dd/qd), x20 (D 22, 20, 18), x16 (D 16 fails at kc+20 on 0.2), y16 (D 16, 14 fails on the A rule), y15 (D 15 to 12 pass, D 11 fails at kc+20), k21 and k29 (kfreeze 21 and 29 solved from the kfreeze 13 state of the same D, deg 0; D 24's k21 state is t5's, in t5in).
- Regridded inputs: rg_in (t5's nine states with the 0.2 node, copied from out-1326s/rg), rg48 (the same at M 48), rg15 (0.15 node), rg15k21; t5in holds the two states of t5's I used (m48_D24 and k21_D24).
- Failed trials, kept as evidence and not results: g36free, g36k21 (kfreeze none and 21 from kfreeze 13 states, before the eight-part fit), none26, w24 (killed), m48 and m48b (M 48 fits from far states: horizon block 1.9e13; D 26 near 3 not converged), m48c (M 48 from the M 32 state: step leaves the linear range, float64 start of jump, fixed by t5 in ab3f0071), none48 (kfreeze none at M 48, D 24: Delta settles to 2.17685595618835733 but |F| stays at 1e-12, killed), z18 and z19 (kfreeze 21 fitted from 6 states: Newton step too large, killed), qd/ (quad-double form A attempts).
- logs/ also holds the logs of these runs.
