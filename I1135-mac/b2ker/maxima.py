"""The largest residuals of check_b2ker.log over its 12 cases, for the README's table. Run from this folder."""
import re
L = open("check_b2ker.log", encoding="utf-8").read().split("\n")
def mx(pat):
    return max(float(m.group(1)) for l in L for m in [re.search(pat, l)] if m)
def mn(pat):
    return min(float(m.group(1)) for l in L for m in [re.search(pat, l)] if m)
print("cases", sum(1 for l in L if "[1] M=" in l))
print("null dims (J, J^2)", sorted({re.search(r"null (\d+), (\d+)", l).groups() for l in L if "[1] M=" in l}, key=lambda t: int(t[0])))
print("|du|", mx(r"\|du\| ([\d.e+-]+)"), "|db|", mx(r"\|db\| ([\d.e+-]+)"))
print("|C - C^T|", mx(r"\|C - C\^T\| ([\d.e+-]+)"), "|d - gamma|", mx(r"\|d - gamma\| ([\d.e+-]+)"))
print("eigen-equations", mx(r"eigen-equations ([\d.e+-]+)"), "ell", mx(r"ell ([\d.e+-]+);"),
      "eig Lambda_u - lam(gamma)", mx(r"lam\(gamma\) ([\d.e+-]+)"))
print("cond", mn(r"cond ([\d.e+-]+)"), "to", mx(r"cond ([\d.e+-]+)"), "off-diagonal", mx(r"off-diagonal ([\d.e+-]+)"),
      "eig(J) - list", mx(r"list ([\d.e+-]+) \(scale"))
