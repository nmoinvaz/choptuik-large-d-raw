# D 3.175, M 256 -> 320 with a node 0.95 added (renode at M 256, h 0.001), ks 600, kc 100, f64, 8 threads alone, cap 2.5 h. Written 2026-12-10 15:01 UTC before the start.
Order: t5 14:58 UTC (go; predict block 4's fall with the node, both cases; if call 1 cuts under 10x, give block 4's content beside the last block's).
Baseline: the stalled ks 600 state after call 1 (|F| 2.1e-8, tools/block_content.py, desk/block_content_D3.175_M320_stalled_ks600.txt):
  blocks 0-5 (centre to x 0.05) hold 4e-9 to 2.1e-8, blocks 6-16 below 4e-12, the horizon block 7.4e-9.
  Block 4 (node 3 -> node 4, x 0.005..0.01): p 2.1e-8, a 3.3e-9, m 5.6e-10, c 1.2e-10; every field's residual sits at its harmonics 254-257, 100% of the squared
  amplitude above k = M/4 = 80. 254-257 is the M 256 start's own top (it has no harmonic above 255): the residual is the M 256 truncation, not a series tail.
  Last block (node 16 -> horizon): a 7.4e-9 (peak harmonic 112, 99% above M/4), m 1.3e-9.
So block 4 is not a horizon quantity by content. Why a node at 0.95 could still matter: the Newton step is a global solve (the Jacobian is a staircase LU through the horizon end,
ratio_h 0.974 puts its horizon-series columns near singular, call 2 pivot max 2.4e3), so a bad horizon end damps the step (lam 0.125, 0.002) whichever block carries the residual;
precedent: D 3.6 M 192's residual was in block 1, the centre, and node 0.9 cured it (call 1 cut 7.6e3). Against: here the largest block's content is a truncation tail.
- The start is unchanged by the node: |F| 2.4e-8, block 4 the same 2.4e-8 (the node states 0..0.9 are the M 256 state's; the renode adds only node 0.95 and changes only the last block).
  So "block 4 falls with the node" can only mean after call 1's step.
- Case A (the node cures it, 55%): call 1 takes lam 0.5-1 and cuts |F| 1e3-1e7 (D 3.125 M 256 -> 320 with 0.95: lam 1, 2.8e-7 -> 3.95e-14 over 2 calls); block 4 falls by the same factor 1e3-1e7 and the max moves to another block.
  ratio_h at 0.95 about 0.4 (0.35-0.55; 0.755 x (0.05/0.1) = 0.38).
  Then: pass 1 in 3 calls of 700-850 s (steps +1%), pass 2 2-4 calls of 400 s, the record's extra Jacobian 450 s; wall 4500 s (3000-8000); limit 2x = 9000 s = 2.5 h (PRED 4500).
  Peak RSS 2.7 GB (2.4-3.5). Delta(320) - Delta(256) about 1e-17 (1e-19 to 1e-15).
- Case B (it does not, 45%): call 1 cuts under 10x (lam under 0.5), block 4 stays at 1e-8 with the same content (harmonics 250-260 of p, share above M/4 near 1), the run stops after call 2's first line
  (about 1500 s), and I give block 4's content beside the last block's as ordered.
