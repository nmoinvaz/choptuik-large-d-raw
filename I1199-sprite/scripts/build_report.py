"""Assemble ~/out1199/REPORT.md from the text below and the table files in ~/out1199/tables (numbers come from the JSONs through the tab_*.py scripts)."""
import re
import sys

T = "/home/sprite/out1199/tables/"


def inc(name, start=None, end=None):
    s = open(T + name).read().rstrip("\n")
    if start:
        a = s.index(start)
        b = s.index(end, a + 1) if end else len(s)
        s = s[a:b].rstrip("\n")
    return s


TXT = open("/home/sprite/out1199/scripts/report_template.md").read()
TXT = re.sub(r"\{\{inc:([^|}]+)(?:\|([^|}]*)\|([^}]*))?\}\}", lambda m: inc(m.group(1), m.group(2) or None, m.group(3) or None), TXT)
open("/home/sprite/out1199/REPORT.md", "w").write(TXT)
print("REPORT.md written,", len(TXT.splitlines()), "lines")
