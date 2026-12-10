# Expectation, written before any run (2026-12-10, t5's order 11:29 UTC)

Control: lift1231_D5.0000_M96.npz as it is reads "none"; with --ks=60 it reads "horizon". Both must hold before the list is read.

States read: 29 stalled states (including the ckpt of D 3.125 at M 384). My expectation of the reading, from the order's text alone (dh170's D 5.0 and
D 4.75 stalls were horizon tails at ks 200; "many earlier lifts failed the same way at higher M, including yours"), not from the files' meta:
- horizon: 19 of 29 (range 14 to 24). Most likely: the M 96 states D 7.5-8.2 (8), the M 128-160 states D 4.25-5.75 (7), the macm3 M 192 D 3.6-3.8 states (7 of 7?).
- centre: 3 (the low-D M 320-512 states, D 3.07-3.2, where sigma is small and the first node is near the centre, as at D 3.0155 on the #1153 track).
- other: 7 (stalls where the floor is not a series tail: Newton's own limit or a block in the middle).
Rule: if fewer than 12 of the 29 read horizon, the claim "many earlier lifts failed on the horizon tail" is not supported by these states.
Stop rule: a state over 15 min is skipped and reported.

Added before the checkpoint runs (t5, 11:31 UTC): the readings are of the checkpoints (<name>_ckpt.npz, the last accepted step, saved with its plan), not of the fail states, whose meta holds no plan. 26 of the 29 have a checkpoint (ckpt_list.txt); 3 have none and are not read (no_ckpt.txt). The expectation above stands, over the 26. A checkpoint can read none when the lift failed after its last accepted step; those are marked in the table.
