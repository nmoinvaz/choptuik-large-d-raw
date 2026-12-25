"""queue5.py probe: queue the centers, inverses, polynomial and ellipse probe of the box [1/198, 1/173].
queue5.py run N: fix N, then queue the samples (the middle one, the end at D = 200, the rest, the four controls) and step5.sh behind them."""
import json
import os
import subprocess
import sys

OUT = os.path.dirname(os.path.abspath(__file__)).replace(os.sep, "/")
PY = r"C:/Users/nathan/Source/venv-forms-rate/Scripts/python.exe"
a, b, K, J, M = "1/198", "1/173", 10, "76", "31"
d = f"{OUT}/box5"
opts = ["--Jc=130", "--Mc=71", "--M2=141", "--dN=170", "--d1=28", "--rho=41/1024"]
box = [a, b, str(K), d, J, M]
path = f"{OUT}/queue/jobs.jsonl"


def job(i, args, needs=(), gb=4):
    return json.dumps(dict(id=f"b5-{i}", gb=gb, args=args, needs=[f"b5-{n}" for n in needs]))


if sys.argv[1] == "probe":
    assert not os.path.exists(path), "already queued"
    nodes = subprocess.run([PY, "nk_box.py", "nodes", a, b, str(K)], cwd=f"{OUT}/code", capture_output=True, text=True, check=True).stdout.split("\n")
    new = []
    for line in nodes:
        if not line.strip(): continue
        k, D = line.split()
        num, den = D.split("/") if "/" in D else (D, "1")
        start = f"{OUT}/d{175 if int(num) / int(den) < 187.5 else 200}.json"
        new.append(job(f"c{k}", ["nk_point.py", start, D, "72", "31", "--Jc=130", "--Mc=71", "--rho=41/1024", "--goal=1e-27", "--its=100", "--centre=1", f"--save={d}/c{k}.json"], gb=1))
        new.append(job(f"X{k}", ["nk_box.py", "inverse", *box, k, "--Jc=130", "--Mc=71", "--M2=33", "--d1=28", "--rho=41/1024"], [f"c{k}"], gb=3))
    new.sort(key=lambda v: (json.loads(v)["id"][3] != "c"))
    new.append(job("poly", ["nk_box.py", "poly", *box, *opts], [f"X{k}" for k in range(K)], gb=3))
    new.append(job("bprobe", [f"{OUT}/bprobe.py", *box, "--near=0.908", *opts], ["poly"], gb=2))
    json.dump(dict(a=a, b=b, K=K, J=int(J), M=int(M), N=0, opts=opts), open(f"{d}/box.json", "w"), indent=1)
    open(path, "w").write("\n".join(new) + "\n")
    print(len(new), "jobs")
elif sys.argv[1] == "run":
    N = int(sys.argv[2]); assert N % 2 == 1
    lines = open(path).read().splitlines()
    assert not any('"b5-s' in v for v in lines), "already queued"
    mid = (N - 1) // 2

    def sample(i, mutate=None):
        return job(f"s{N}-{i}{'-' + mutate if mutate else ''}", ["nk_box.py", "sample", *box, str(N), str(i), *opts, *([f"--mutate={mutate}"] if mutate else [])], ["poly"], gb=4.5)

    new = [sample(mid), sample(0)] + [sample(i) for i in range(1, N) if i != mid]
    new += [sample(i, m) for m in ("center", "inverse0") for i in (0, N - 1)]
    ids = [json.loads(v)["id"][3:] for v in new]
    new.append(job("step5", [f"{OUT}/step5.sh", str(N)], ids, gb=2))
    c = json.load(open(f"{d}/box.json")); c["N"] = N
    json.dump(c, open(f"{d}/box.json", "w"), indent=1)
    open(path + ".tmp", "w").write("\n".join(lines + new) + "\n")
    os.replace(path + ".tmp", path)
    print(len(new), "jobs, N", N)
