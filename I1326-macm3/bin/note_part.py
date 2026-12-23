"""replace the x2 part of notes/HARMONY.md.  usage: note_part.py notes/HARMONY.md part.md"""
import sys

path, part = sys.argv[1:]
s = open(path).read()
a = s.index("**The low-frequency zero x2 at seven harmonics (#1326).**")
b = s.index("## What we can give them")
open(path, "w").write(s[:a] + open(part).read() + "\n" + s[b:])
