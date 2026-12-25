s = open("REPORT.md", encoding="utf-8").read()
def swap(a, b):
    global s
    assert s.count(a) == 1, a[:60]
    s = s.replace(a, b)

a = s[s.index("1. **Solution 6 is marched"):s.index("2. **M 32 is too coarse")]
swap(a, a.split(" Tied to its own")[0].replace("1. **Solution 6 is marched on M 48 from D 59 to D 74**, with no harmonic held in the march.",
     "1. **Solution 6 is marched on M 48 from D 59 to D 74**, with no harmonic held.") + " Tied to its own tail ratios it is solved\n"
     "   up to D 71.84, where Δ = 1.650198056153. D 74 itself was not reached with its own ties: extrapolated,\n"
     "   Δ(74) = 1.635922292 ± 7.0e-8 (the spread over the fit's degree).\n")
swap("3. **7 stands as \"M 32, not confirmed at M 48\"**, its uncertainty 2.6e-4, taken from 6 at D 59.\n",
     "3. **7 is not solved on M 48**, by two walks and two direct starts. It stands as \"M 32, not confirmed at M 48\", its\n"
     "   uncertainty 2.6e-4, taken from 6 at D 59.\n")
swap("- Under the largest step of 0.27 no start failed. Above it, three did (D 62.74, 63.9 and, before the D 59 seed was\n  dropped, 59.0015).\n",
     "- Under the largest step of 0.27 no start failed. Above it, three did (D 62.74, 63.9 and, before the D 59 seed was\n  dropped, 59.0015).\n"
     "- These points are for the first march. The own-tied march above D 63 used degrees 3 to 7 and D steps up to 0.34. Its\n"
     "  points short of D 74 end at |F| 1e-26 in the last runs. A first step of 3.9e-9 or 5.8e-9 did not converge there.\n")
swap("- Each solved D whose ties are over 1e-11 from the rule's is tied to them and solved again, so only own states enter the\n  predictor.\n",
     "- A solved D whose ties are too far from the rule's is tied to them and solved again before the predictor uses it. The\n"
     "  threshold was 1e-11, then 1e-8 and 3e-7 in the last runs. The stored states are within 3.6e-11 of the rule up to\n"
     "  D 70.6 and within 8.5e-9 above (`diag_ties_off.py`, `logs/ties_off.log`).\n")
swap("Degree 3 to 5 is used", "Degrees 3 to 7 are used")
swap("- 6 and 7 at D 74 on M 48; 7 on M 48 at any D.\n",
     "- 6 at D 74 on M 48 with its own ties: extrapolated only. 7 on M 48 at any D.\n")
a = s[s.index("## Proposed findings row"):s.index("## Proposed issue comment")]
row = ("Numerical evidence: on M 32 the sixth echoing solution's Δ is off by -8.8e-4 at D 50 and +2.6e-4 at D 59 (M 64 agrees "
       "with M 48 to 2.0e-8). On M 48 it is solved with its own tail ratios from D 63 to 71.8; near double roots near the horizon "
       "limit Newton's radius to 3e-9. The seventh is not solved on M 48; the eighth was not found.")
print("findings row", len(row))
assert len(row) <= 400
import textwrap
swap(a, "## Proposed findings row\n\n" + "\n".join(textwrap.wrap(row, 118)) + "\n\n")
open("REPORT.md", "w", encoding="utf-8", newline="").write(s)
