#!/usr/bin/env python3
"""The table of #413 from this folder's JSONs and logs: rho_6a before (acb_mat.inv, base_*.json) and after (inv_precond),
delta = ||I - R G_slow||_inf, the largest radius of each enclosure of G_slow^-1, and the mutations' rho_6a and exits.

    python3 summary.py > summary.txt
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROWS = [("I103_sub1e-18", "#103's B, sub-box 1e-18 (x^; final step at p^)"),
        ("I381", "#381's exact B at p^, sub-box 1e-18"),
        ("I104_sub1e-18", "#104's B (win2), sub-box 1e-18 (x^; final step at p^)"),
        ("I103_sub1e-20w", "#103's B, sub-box 1e-20w (x^; final step at p^)"),
        ("cert_M5", "I1159-mm5/step5-MC lemma6a_M5_cert_B (p^)"),
        ("cert_M3", "I1159-mm5/step5-MC lemma6a_M3_cert_B (M = 3)")]


def load(name):
    with open(os.path.join(HERE, name + ".json")) as fh:
        return json.load(fh)


def rho_of_log(name):
    path = os.path.join(HERE, name + ".log")
    if not os.path.exists(path):
        return None
    with open(path) as fh:
        text = fh.read()
    m = re.search(r"^rho_6a = (\S+) < 1: (\w+)", text, re.M)
    if m:
        return f"{m.group(1)} (< 1: {m.group(2)})"
    return "G_slow not square" if "not square" in text else "?"


def main():
    print("| B | rho_6a before (acb_mat.inv) | rho_6a after (preconditioned) | delta | largest radius of G_slow^-1, "
          "acb_mat.inv / preconditioned | overlap in every entry | max |G_slow^-1| before / after |")
    print("|---|---|---|---|---|---|---|")
    for name, what in ROWS:
        new, old = load(name), load("base_" + name)
        print(f"| {what} | {old['rho6a'][:22]}... | {new['rho6a'][:22]}... | {new['precond_delta']:.4e} | "
              f"{new['Gslow_inv_rad_acb_mat_inv']:.4e} / {new['Gslow_inv_rad']:.4e} | {new['Gslow_inv_overlap']} | "
              f"{old['Gslow_inv_max']:.4f} / {new['Gslow_inv_max']:.4f} |")
    print()
    print("| B | partial | coords | Bscale |")
    print("|---|---|---|---|")
    for name, what in ROWS:
        if name in ("I381", "cert_M5"):
            continue
        cells = [rho_of_log(f"{name}_{mu}") or "not run" for mu in ("partial", "coords", "Bscale")]
        print(f"| {what} | " + " | ".join(cells) + " |")
    old_coords = {n: rho_of_log(f"base_{n}_coords") for n in ("I103_sub1e-18", "cert_M3")}
    print()
    print("coords before (acb_mat.inv): " + ", ".join(f"{n} {v}" for n, v in old_coords.items()))


if __name__ == "__main__":
    main()
