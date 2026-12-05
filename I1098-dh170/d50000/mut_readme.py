import shutil, subprocess, sys
PY = "/home/nathan/Source/choptuik-1169-bump-venv/bin/python"
MUT = [("README.md", "(error sum 2.2×10⁻²⁵), is in neither fit", "(error sum 2.3×10⁻²⁵), is in neither fit"),
       ("README.md", "26 full solves, D = 250–5×10⁴", "25 full solves, D = 250–5×10⁴"),
       ("README.md", "Δ = 1.644101239472611795919200 (error sum", "Δ = 1.644101239472611795919201 (error sum"),
       ("README.md", "and 2.2×10⁻²⁵ at\n  D = 5×10⁴.", "and 2.3×10⁻²⁵ at\n  D = 5×10⁴."),
       ("paper/physics/main.tex", "reach from $D = 250$ to $5\\times10^4$", "reach from $D = 250$ to $2\\times10^4$"),
       ("paper/math/main.tex", "and by full solves to $D = 5\\times10^4$", "and by full solves to $D = 2\\times10^4$")]
CODE = "import check_numbers as c; bad = c.evaluate(c.full_solves()); print(len(bad), [b[0] for b in bad][:2], [b[4][:1] for b in bad][:1])"
def run():
    return subprocess.run([PY, "-c", CODE], capture_output=True, text=True).stdout.strip()
print("control, unmutated:", run())
for f, old, new in MUT:
    s = open(f).read()
    assert s.count(old) == 1, (f, old)
    open(f, "w").write(s.replace(old, new))
    try:
        print(f"{f}: {old[:40]!r} -> {new[:40]!r}:", run())
    finally:
        open(f, "w").write(s)
