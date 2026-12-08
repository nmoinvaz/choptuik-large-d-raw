"""notes/LADDER_BAND.md: 22 -> 23 ladder records and the band numbers that moved (old -> new, each old string once)."""
import sys

p = sys.argv[1]
txt = open(p, encoding='utf8', newline='').read()

R = [
    # records
    ("on the 22 ladder records of `I1098-mac-a/ladder_records` (the full solves D 250 to 20000)",
     "on the 23 ladder records of `I1098-mac-a/ladder_records` (the full solves D 250 to 32000)"),
    ("none of them among the fit's records (D 250 to 20000)", "none of them among the fit's records (D 250 to 32000)"),
    ("None of the four held-bias D is one of the fit's 22 records", "None of the four held-bias D is one of the fit's 23 records"),
    ("and the 22 full solves from D 250", "and the 23 full solves from D 250"),
    # the E of the rows of D 253 to 260 and of the check at D 253.068
    ("the rows' E from 7.1×10⁻²⁰ at D 259.899 to 1.36×10⁻¹⁹ at D 253.210, and 1.38×10⁻¹⁹ at D 253.068",
     "the rows' E from 7.0×10⁻²⁰ at D 259.899 to 1.35×10⁻¹⁹ at D 253.210, and 1.37×10⁻¹⁹ at D 253.068"),
    # the table of the fourteen checks
    ("| 216.131 | −2.37×10⁻¹⁹ | 4.07×10⁻¹⁸ | 5.3×10⁻²⁰ |", "| 216.131 | −2.11×10⁻¹⁹ | 4.04×10⁻¹⁸ | 5.3×10⁻²⁰ |"),
    ("| 228.131 | −4.90×10⁻²⁰ | 1.38×10⁻¹⁸ | 5.6×10⁻²⁰ |", "| 228.131 | −4.37×10⁻²⁰ | 1.37×10⁻¹⁸ | 5.6×10⁻²⁰ |"),
    ("| 245.637 | −1.83×10⁻²¹ | 2.78×10⁻¹⁹ | 2.6×10⁻²⁰ |", "| 245.637 | −1.63×10⁻²¹ | 2.76×10⁻¹⁹ | 2.6×10⁻²⁰ |"),
    ("| 253.068 | −1.21×10⁻²² | 1.38×10⁻¹⁹ | 1.5×10⁻²¹ |", "| 253.068 | −1.21×10⁻²² | 1.37×10⁻¹⁹ | 1.5×10⁻²¹ |"),
    ("| 255.055 | −1.65×10⁻²² | 1.14×10⁻¹⁹ | 1.4×10⁻²⁰ |", "| 255.055 | −1.64×10⁻²² | 1.13×10⁻¹⁹ | 1.4×10⁻²⁰ |"),
    ("| 256.569 | −1.85×10⁻²² | 9.84×10⁻²⁰ | 3.6×10⁻²² |", "| 256.569 | −1.84×10⁻²² | 9.76×10⁻²⁰ | 3.6×10⁻²² |"),
    ("| 258.068 | −1.96×10⁻²² | 8.50×10⁻²⁰ | 8.7×10⁻²¹ |", "| 258.068 | −1.96×10⁻²² | 8.43×10⁻²⁰ | 8.7×10⁻²¹ |"),
    ("| 259.0 | −1.99×10⁻²² | 7.75×10⁻²⁰ | 2.9×10⁻²¹ |", "| 259.0 | −1.99×10⁻²² | 7.69×10⁻²⁰ | 2.9×10⁻²¹ |"),
    ("| 259.8994 | −2.01×10⁻²² | 7.09×10⁻²⁰ | 6.3×10⁻²¹ |", "| 259.8994 | −2.00×10⁻²² | 7.04×10⁻²⁰ | 6.3×10⁻²¹ |"),
    ("| 259.903 | −2.01×10⁻²² | 7.09×10⁻²⁰ | 6.3×10⁻²¹ |", "| 259.903 | −2.00×10⁻²² | 7.04×10⁻²⁰ | 6.3×10⁻²¹ |"),
    ("| 263 | −1.93×10⁻²² | 5.20×10⁻²⁰ | 1.2×10⁻²⁰ |", "| 263 | −1.93×10⁻²² | 5.16×10⁻²⁰ | 1.2×10⁻²⁰ |"),
    ("| 265.08 | −1.81×10⁻²² | 4.21×10⁻²⁰ | 9.2×10⁻²¹ |", "| 265.08 | −1.81×10⁻²² | 4.18×10⁻²⁰ | 9.2×10⁻²¹ |"),
    ("| 267 | −1.68×10⁻²² | 3.45×10⁻²⁰ | 2.4×10⁻²⁰ |", "| 267 | −1.67×10⁻²² | 3.42×10⁻²⁰ | 2.4×10⁻²⁰ |"),
    ("| 330 | −1.84×10⁻²³ | 2.18×10⁻²² | 1.9×10⁻²⁰ |", "| 330 | −1.64×10⁻²³ | 2.13×10⁻²² | 1.9×10⁻²⁰ |"),
    # the paragraph under it
    ("the three below the fit's lowest record are 1.8×10⁻²¹ (D 245.637, 0.7% of E), 4.9×10⁻²⁰ (D 228.131, 3.6%) and 2.4×10⁻¹⁹ (D 216.131, 5.8%;",
     "the three below the fit's lowest record are 1.6×10⁻²¹ (D 245.637, 0.6% of E), 4.4×10⁻²⁰ (D 228.131, 3.2%) and 2.1×10⁻¹⁹ (D 216.131, 5.2%;"),
    ("which came 1.85×10⁻²² from it, 0.19% of E", "which came 1.84×10⁻²² from it, 0.19% of E"),
    # D 245.637, 228.131, 216.131
    ("is 1.685676920135983106927146075649542633067 with E = 2.78×10⁻¹⁹", "is 1.685676920135983106926948124304622839045 with E = 2.76×10⁻¹⁹"),
    ("−1.83×10⁻²¹, 0.0066 of E and 0.0060 of E + err_sum", "−1.63×10⁻²¹, 0.0059 of E and 0.0054 of E + err_sum"),
    ("C is 1.688846839837873778659097171443312165941 with E = 1.38×10⁻¹⁸", "C is 1.688846839837873778653815906749909397687 with E = 1.37×10⁻¹⁸"),
    ("direct − C is −4.90×10⁻²⁰, 0.036 of E", "direct − C is −4.37×10⁻²⁰, 0.032 of E"),
    ("C is 1.691313033268326428096965855635903257275 with E = 4.07×10⁻¹⁸", "C is 1.691313033268326428071554788413618648812 with E = 4.04×10⁻¹⁸"),
    ("err_sum 5.3×10⁻²⁰: −2.37×10⁻¹⁹, 0.058 of E", "err_sum 5.3×10⁻²⁰: −2.11×10⁻¹⁹, 0.052 of E"),
    ("grows as D falls, 0.0066, 0.036 and 0.058 at", "grows as D falls, 0.0059, 0.032 and 0.052 at"),
    # D 330
    ("direct − fit −1.84×10⁻²³, 0.085 of E", "direct − fit −1.64×10⁻²³, 0.077 of E"),
    # held-bias rows and D 1414
    ("| 1414 (open) | −3.00×10⁻¹⁰ | 5.3×10⁻¹⁰ | 0.57 | 8.0×10⁻²⁶ |", "| 1414 (open) | −3.00×10⁻¹⁰ | 5.3×10⁻¹⁰ | 0.57 | 8.2×10⁻²⁶ |"),
    ("| 2828.43 | −4.50×10⁻¹⁰ | 5.1×10⁻¹⁰ | 0.88 | 8.4×10⁻²⁶ |", "| 2828.43 | −4.50×10⁻¹⁰ | 5.1×10⁻¹⁰ | 0.88 | 8.7×10⁻²⁶ |"),
    ("are covered 80%, 68% and 70% against the 90% bar", "are covered 80%, 79% and 70% against the 90% bar"),
    ("against E = 8.0×10⁻²⁶ (F_t 1.53)", "against E = 8.2×10⁻²⁶ (F_t 1.56)"),
    # where the logs of the runs are
    ("(`I1177-win2/step3/item4`, the logs of the runs, in the raw-data repository)",
     "(`I1220-win2/table_branch2/band23`, the logs of the runs on the 23 records, in the raw-data repository; those on 22 are in `I1177-win2/step3/item4`)"),
]
bad = [(o[:60], txt.count(o)) for o, n in R if txt.count(o) != 1]
if bad:
    sys.exit('not exactly once: %r' % bad)
for o, n in R:
    txt = txt.replace(o, n)
open(p, 'w', encoding='utf8', newline='').write(txt)
print(len(R), 'replacements')
