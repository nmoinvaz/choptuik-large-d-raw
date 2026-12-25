"""pts_csv.py: nk_low_points.csv from the logs and exit files of the point certificates at D = 175 and 150 (logs/pt175.*, logs/pt150.*). near is the column next to
the block, wide the columns |mu| > M2, omega the column of omega; dN is nk_point.py's default, which these runs did not set."""
import csv, re
L = "D:/choptuik-361box4-out/logs"
num = r"([-+.\de]+)"
out = [["D", "J", "M", "M2", "d1", "dN", "block", "near", "high", "wide", "omega", "Z", "C", "r", "Delta", "seconds", "GB"]]
for job in ("pt175", "pt150"):
    s = open(f"{L}/{job}.log").read()
    head = re.search(r"\.json (\d+) (\d+) (\d+) --M2=(\d+) --d1=(\d+) ", s)
    col = re.search(rf"columns: block {num} at .*?next to it {num} at .*?j > \d+: {num}; \|mu\| > \d+: {num}; w: {num}\s+Z = {num}", s)
    end = re.search(rf"\|X' F''\| <= {num} .*?; r {num}:", s)
    delta = re.search(rf"^CLOSES: .*Delta = \[{num} \+/- {num}\]", s, re.M)
    rc = open(f"{L}/{job}.rc").read().split()
    D, J, M, M2, d1 = head.groups()
    out.append([D, J, M, M2, d1, "30", *col.groups(), end.group(1), end.group(2), f"{delta.group(1)} +- {delta.group(2)}", rc[3], rc[7]])
with open("D:/choptuik-361box4-out/nk_low_points.csv", "w", newline="") as f:
    csv.writer(f, lineterminator="\n").writerows(out)
print(open("D:/choptuik-361box4-out/nk_low_points.csv").read(), end="")
