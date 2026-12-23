# I1326-dh370/scan: the second echoing solution walked down from D 50 with the double-double solver (form A)

Machine: dh370 (dh370-fedora), session t2h's form S states converted by hp/second_form_a.py, walked with hp/scan_hp.py.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326
Code: branch wip/i1326-scan. t2h's own form S output is in I1326-dh370/low/ and is not touched here.

Contents (2026-12-23, up to 10:10 UTC). Nothing here is a finished walk.
- conv44, conv44h7, conv50, conv50b, conv55, conv65, conv80: form S to form A conversions (convert.jsonl, states). conv55 holds the flip3 control (not converged, as required).
- relay/: the states relayouted to 7 nodes (0.3..0.9) and the 6-node, ks 300 variant at D 44; try44_* are layout and ks trials at D 44.
- probe/probe.jsonl: foothold probes (5-node states fail, 7-node pass).
- ctrl_a/: control (a), known solution walked three steps down from up3_D23.0433 (history up4_D25.0797, up4_D24.0797; kfreeze 13).
- pintest/, wtest/, walk1/walk3/trial44 attempts: failed walks (no foothold at 5 nodes; at 7 nodes the weak p1 harmonics stop Newton). Kept as the evidence of the failure, not as results.
- logs/: every run's log.
