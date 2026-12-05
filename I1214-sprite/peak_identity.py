"""peak identity at the |p| and |m| peaks from terms.json (derivatives vanish at an extremum): python peak_identity.py"""
import json
r = json.load(open("terms.json"))
print("D      eps    n/2    g_p(data) g_p(identity) m/p   | g_m(data) g_m(identity) p/m")
for D, v in r.items():
    eps = v["eps"]; n2 = (eps + 1) / 2
    P = v["peaks"]["absp"]; M = v["peaks"]["absm"]
    gp = 1 - n2 * (1 + P["m"] / P["p"]); gm = 1 - n2 * (1 + M["p"] / M["m"])
    print("%-6s %.4f %.4f %.4f    %.4f        %+.3f | %.4f    %.4f        %+.3f" % (D, eps, n2, P["g"], gp, P["m"] / P["p"], M["g"], gm, M["p"] / M["m"]))
