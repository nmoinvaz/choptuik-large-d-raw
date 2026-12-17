#!/usr/bin/env python3
"""Copy a stored lemma 6a B that records no Lohner order, adding "lohner_order" and a "note", and nothing else.

lemma6_jump_M.py --load-B refuses a B without "lohner_order" (d4992d0f, #1155). #103's runs (I103-macm3/*.cmd) set no
LOHNER_ORDER, and lemma6_jump_M.py at 700da3ae, the code of those runs, took int(os.environ.get("LOHNER_ORDER", "24")),
so their B was made at order 24. The copy is checked: every key of the original is present with an equal value.

    python3 label_order.py SRC DST [ORDER]
"""
import json
import sys


def main():
    src, dst = sys.argv[1], sys.argv[2]
    order = int(sys.argv[3]) if len(sys.argv) > 3 else 24
    with open(src) as fh:
        d = json.load(fh)
    if "lohner_order" in d:
        print(f"{src} records lohner_order = {d['lohner_order']} already: nothing to do")
        return 1
    out = dict(d, lohner_order=order,
               note=f"{src} with lohner_order = {order} added by I413-mac/label_order.py; every other key unchanged")
    with open(dst, "w") as fh:
        json.dump(out, fh)
    with open(dst) as fh:
        back = json.load(fh)
    same = all(back[k] == d[k] for k in d) and set(back) == set(d) | {"lohner_order", "note"}
    print(f"{dst}: lohner_order {order}; every key of {src} unchanged: {same}")
    return 0 if same else 1


if __name__ == "__main__":
    sys.exit(main())
