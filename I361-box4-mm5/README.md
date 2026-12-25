# I361-box4-mm5: certified center of the third D range, and four samples of the fourth made again

Machine: mm5 (Mac mini, arm64). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/361

- `centers/box3.poly.json.xz`: the center polynomial (rho, w, Y, Eh) that nk_box.py certified on [13/10000, 21/6250].
  sha256 of the unpacked file: c40db69718cacf02. Its w equals data/nk_box3.json of the main repository. The first range's
  center is in I361-modebox-mm5/first; the second range's was overwritten by a later run and is not stored.
- `compare_centers.py`: distance between the certified center of box 3 and the one rebuilt on win2 (raw folder
  I361-box4-win2, box3): at most 3.0e-17 on the whole range. Its paths are those of the Mac it ran on.
- `j34cert.log`, `j34shift.log`: `review_box4.py join34` at D = 299.6 with the certified center (exit 0) and with
  --mutate=shift (exit 1).
- `b4mm5.sh`, `samples_logs/`: samples 0, 2, 27 and 54 of the box [21/6250, 1/198] with inverses made on this machine from
  the 12 stored centers of I361-box4-win2. Every printed number equals win2's, the ellipse bounds of node 27 among them.
