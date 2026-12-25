# I361-modebox-mm5: the two lines of the mode count for every D >= 2002 (records, logs, centers)

Machine: macmini-m5-pro (macOS, arm64). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/361

Program: solver/inner_conv/mode_box.py (sha256 ac5c21eabd5c for first/, 6fe8b216c208 for second/), result in proof/A_all_modes_box.md.

- first/: records of Re lam = 1.5 (b1_p15.jsonl, 17 pieces) and of Re lam = -0.1 up to Im lam 2.76 (b1_m01.jsonl, 13), logs, the box's center poly_box1.json.xz.
- second/: records of Re lam = -0.1 from there to 3.83 (b1_m01_top.jsonl 9, _top2 10, _top3 11), made with the second center poly_box1p.json.xz; launchers and logs. top2.log ends at a stop by hand: top3 covers the rest.
- join/: output of mode_path.py and of mode_box_review.py cover with their controls, the norms check at J = 30, the tables mode_box_left.csv and mode_box_right.csv, and the join of the second box's certificate (join_box1p.log).
- fields.sha256: the two field files (35 and 45 MB, not kept); mode_box.py fields makes them again from the centers (commands in the launchers and logs).
