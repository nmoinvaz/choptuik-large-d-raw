import json, re, sys
P = "/home/sprite/w366x/proof/B1_ustar.md"
T = json.load(open("/home/sprite/w366x/solver/proof/b1_ustar_table.json"))["chains"]["D"]
fk = lambda x: f"{x:,.0f}".replace(",", " ")
row = (f"| D | {T['u']} | 0.139, {T['c']:.4f} | 78.5 | {fk(T['sum_Kf'])}; {fk(T['sum_box'])} | .{str(round(T['eps_flow'],4))[2:]} | {T['lnCE']:.3f} | "
       f"**e^{T['ln_n0']:.2f}**{'' } | **e^{T['lnC7']:.3f}** | written, closes from ln n {T['jscan']['as_written']['ln_n']} |")
s = open(P).read()
i = s.index("| A | 0.01050625")
s = s[:i] + row + "\n" + s[i:]
s = re.sub(r"B is the largest u\\\* of step 1 \(0\.0120\), A the best u\\\* for G5 as written, C is past the list\.",
           "D is the largest u\\\\* that B8's full mode covers (no Lemma C, no (M)), B the largest of step 1 (0.0120), A the best for G5 as written, C past the list.", s)
s = s.replace("**conditional on** Claim 1, Lemma C and (B, C) the split of G5 (by hand,\nnew, unreviewed), on **(M)**,", "**conditional on** Claim 1 (all) and, for A, B, C, Lemma C, for B, C the split of G5 (by hand,\nnew, unreviewed), on **(M)** (A, B, C),")
open(P, "w").write(s)
print(row)
