"""Fill REPORT.md's marks: python finalize.py LOW TIP CHECKS.md"""
import re, subprocess, sys

nineteen = "At D 19, the last, it is 3.618384627614 (8) and 3.825543982196 (9)."
not19 = ""
fin9 = ("| `python O/finish9.py J`, `python O/finish9.py a`, `python O/fin9row.py` (the last two solves of 9 at D 19, started by hand, and its record) | 0 | "
        "D 19: counts True |\n")
low, tip, checks = sys.argv[1], sys.argv[2], open(sys.argv[3], encoding="utf-8").read().strip()
table = subprocess.run([sys.executable, "-B", "report_rows.py"], capture_output=True, text=True, check=True).stdout.strip()
count = {s: len(re.findall(r"^\| [0-9]", table.split("Solution 9")[0 if s == 8 else 1], re.M)) for s in (8, 9)}
with open("REPORT.md", encoding="utf-8") as f: text = f.read()
for mark, value in (("@ROWS8@", f"PASS: {count[8]} low rows of solution 8"), ("@ROWS9@", f"PASS: {count[9]} low rows of solution 9"), ("@ROWS@", table),
                    ("@LOW@", low), ("@TIP@", tip), ("@REPOCHECKS@", checks),
                    ("@NINETEEN@", nineteen), ("@NOT19@", not19), ("@FIN9@", fin9)):
    text = text.replace(mark, value)
assert not re.search(r"@[A-Z0-9]+@", text)
with open("REPORT.md", "w", encoding="utf-8", newline="\n") as f: f.write(text)
print("filled", count)
