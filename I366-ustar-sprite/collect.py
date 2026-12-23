import json, os, re, shutil, sys
HOME = os.path.expanduser("~")
DST = os.path.join(HOME, "w366x", "solver", "proof")
KINDS = ["b5_path", "b5_real", "b5_start_Kf", "b5_start_box", "b5x", "labelflow", "labelchain", "label", "flow_Kf", "flow_box", "flowchain_Kf",
         "flowchain_box", "jump_Kf", "jump_box", "ift", "j1_h2", "jscan", "b7_adjoint", "inner_M1", "rv_label", "rv_flow", "rv_T", "rv_record"]
H8 = {"A": "L73", "B": "L67", "C": "L65"}


def clean(txt, tag):
    txt = re.sub(r"/home/sprite/out366x/(?:final_[ACD]|repro_B)/([A-Za-z0-9_.]+)", lambda m: "b1_ustar_%s_%s" % (tag, m.group(1)), txt)
    txt = re.sub(r"/home/sprite/out366x/b8/h8k_(L\d+)_(zb[0-9.]+)\.clean\.json", lambda m: "b1_ustar_h8_%s_%s.json" % (m.group(1), m.group(2)), txt)
    assert "/home/sprite" not in txt, re.findall(r".{40}/home/sprite.{40}", txt)[:2]
    return txt


for tag in "ABCD":
    src = os.path.join(HOME, "out366x", {"A": "final_A", "B": "repro_B", "C": "final_C", "D": "final_D"}[tag])
    for k in KINDS:
        f = os.path.join(src, k + ".json")
        if not os.path.exists(f):
            print("missing", tag, k)
            continue
        out = os.path.join(DST, "b1_ustar_%s_%s.json" % (tag, k))
        open(out, "w").write(clean(open(f).read(), tag))
print("done")
