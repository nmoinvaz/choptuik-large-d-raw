# I361-joins-mm5: one branch across the four boxes of D, rerun with the corrected join test

Machine: macmini-m5-pro (macOS, arm64). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/361

nk_box_join.py used to take (1 - Z)/C as the radius in which a box's zero is the only one, but C is certified on the ball of radius r alone. It now asks that one certified ball lies in the other: distance of the centers + smaller r <= larger r.

- join_12, join_23, join_34 (.log): D = 2002, 10026/13, 6292/21, all exit 0; the same with --mutate=shift: exit 1.
- cover*.log: mode_box_review.py cover on the left line of I361-modebox-mm5 with the same test: exit 0; --mutate=far and drop: exit 1.
- poly_box2.json.xz: the center of nk_box2.json, rebuilt by nk_box.py poly (edaf48808) from its nine stored nodes; its w equals the record's to 40 digits. poly_box2p.json.xz: the sharper center of the same box. poly_box3.json.xz: box 3. Box 1 is in I361-modebox-mm5/first, box 4 in I361-box4-mm5/centers.
