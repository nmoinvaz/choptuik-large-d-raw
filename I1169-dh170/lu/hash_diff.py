"""Which outputs of two `highm_check.py lu --save` files have equal hashes.

    python3 -I hash_diff.py NEW.json OLD.json

Exit 0 whenever it ran; it reports, it does not judge. Outputs are keyed M/name; input and plan are the stored input and
plan hashes of each M."""
import json
import sys


def flat(d, p=""):
    o = {}
    for k, v in d.items():
        if isinstance(v, dict):
            o.update(flat(v, p + k + "/"))
        else:
            o[p + k] = v
    return o


def main():
    a, b = (flat(json.load(open(f))) for f in sys.argv[1:3])
    if set(a) != set(b):
        print("key sets differ:", sorted(set(a) ^ set(b)))
    keys = [k for k in a if k in b]
    eq = [k for k in keys if a[k] == b[k]]
    ne = [k for k in keys if a[k] != b[k]]
    print(f"{len(keys)} hashes: {len(eq)} equal, {len(ne)} differ")
    print("equal:  " + ", ".join(eq))
    print("differ: " + ", ".join(ne))


if __name__ == "__main__":
    main()
