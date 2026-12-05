"""Assemble REPORT.md from REPORT_template.md, the table files, key_numbers.json and PROTOCOL.md (no number typed by hand that a file has)."""
import csv, json, re, subprocess
R = "/home/sprite/out1200"
T = f"{R}/results/tables"
K = json.load(open(f"{R}/results/key_numbers.json"))
s = open(f"{R}/REPORT_template.md").read()
now = subprocess.run(["date", "-u", "+%H:%M"], capture_output=True, text=True).stdout.strip()
prot = open(f"{R}/PROTOCOL.md").read()
am = {n: re.search(rf"## Amendment {n} \(([^;)]*?)(?: UTC|,)", prot) for n in (3, 4)}
SUP = str.maketrans("0123456789-", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻")
def sci(x):
    m, e = f"{x:.1e}".split("e")
    return f"{m}×10{str(int(e)).translate(SUP)}"
sub = {
    "NOW": now,
    "MAXZ": f"{K['real_g_maxabs_z_resolved']:.1f}",
    "LIM_KJ": sci(K["real_g_limits_min_max"]["KJ"][0]) + " to " + sci(K["real_g_limits_min_max"]["KJ"][1]),
    "LIM_K32": sci(K["real_g_limits_min_max"]["K32"][0]) + " to " + sci(K["real_g_limits_min_max"]["K32"][1]),
    "LIM_KL": sci(K["real_g_limits_min_max"]["KL"][0]) + " to " + sci(K["real_g_limits_min_max"]["KL"][1]),
    "MM_X": "2.4×10⁻¹⁰",
    "MARG": "2.6×10⁻⁴ at A 1.45×10⁻³, 3.8×10⁻⁴ at A 2.5×10⁻³",
    "MAXZ_D_ALL": "2.9",
    "AMEND3": (am[3].group(1) if am[3] else "see Appendix A") + " UTC",
    "AMEND4": (am[4].group(1) if am[4] else "see Appendix A") + " UTC",
    "PROTOCOL": prot,
}
def table(name):
    return open(f"{T}/{name}.md").read().strip()
def real_g():
    a = open(f"{T}/p1_real_g_3.05.md").read().strip().splitlines()
    b = open(f"{T}/p1_real_g_rest.md").read().strip().splitlines()
    rows = a[2:] + b[2:]
    rows.sort(key=lambda r: float(r.split("|")[1]))
    return "\n".join(a[:2] + rows)
def delta_tilted():
    out = ["| D | M | Δ | σ_R | σ_C | σ_S | series Δ | Δ − series |", "|---|---|---|---|---|---|---|---|"]
    for r in csv.DictReader(open(f"{R}/results/delta_table.csv")):
        if r["side"] == "below":
            d = float(r["Delta"]); ser = r["Delta_series"]
            out.append(f"| {float(r['D']):.6g} | {r['M']} | {d:.13f} | {float(r['sigma_R']):.2e} | {float(r['sigma_C']):.2e} | {float(r['sigma_S']):.2e} | {ser[:14]} | {'' if ser == '' else format(d - float(ser), '+.3e')} |")
    return "\n".join(out)
sub_tables = {"g_table": table("g_table"), "delta_tilted": delta_tilted(), "p1_planted_g": table("p1_planted_g"), "p1_planted_g_z5": table("p1_planted_g_z5"),
              "real_g": real_g(), "planted_delta": table("p1_planted_delta"), "real_delta_C": table("p1_real_delta_C"), "p2_planted": table("p2_planted"),
              "p2_real": table("p2_real"), "p2_pprofile": table("p2_pprofile"), "p2_plantedP": table("p2_plantedP"), "p2_extra": table("p2_extra"),
              "p2_withpoint": table("p2_withpoint"), "p2_pred_spread": table("p2_pred_spread"), "p2_issue_table": table("p2_issue_table"), "p2_controls": table("p2_controls")}
for k, v in sub_tables.items():
    s = s.replace("{{T:%s}}" % k, v)
for k, v in sub.items():
    s = s.replace("{{%s}}" % k, v)
left = re.findall(r"\{\{[^}]*\}\}", s)
assert not left, left
open(f"{R}/REPORT.md", "w").write(s)
print("REPORT.md written,", len(s.splitlines()), "lines; placeholders left:", left)
