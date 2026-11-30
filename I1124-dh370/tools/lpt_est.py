"""#1124: offline estimate of ordering the 13 end-of-order Relaxed::step tasks, from an HP_TRACE file (trace8.jsonl).

    python3 lpt_est.py trace8.jsonl

Each hz_scope's 13 step_* durations are replayed on a rayon scope: the owner pops the back of its deque, the other
workers (8, less the Taylor blocks' 4 threads before they end) steal the front. Prints the simulated scope time in the
spawn order of form_s.rs, longest first, shortest first, the best fixed order by swap search and the best permutation
per scope.
"""
import bisect, collections, heapq, sys

SPAWN = ["pvv", "puv", "puu", "pcuv", "pqx", "pcx", "pgx", "phu", "phv", "pgu", "pgv", "pcu", "pcv"]
spans = collections.defaultdict(list)
for line in open(sys.argv[1]):
    p = line.rstrip("\n").split("\t")
    if p[0] == "S":
        spans[p[1]].append((int(p[2]), int(p[3]), float(p[4]), float(p[5])))
scopes = sorted(spans["hz_scope"], key=lambda s: s[2])
starts = [s[2] for s in scopes]
tasks = [[] for _ in scopes]
for name in SPAWN:
    for th, k, a, b in spans["step_" + name]:
        i = bisect.bisect_right(starts, a + 1e-9) - 1
        tasks[i].append((name, b - a, th, a))
tc = sorted((a, b) for th, _, a, b in spans["tc"])
tc_end = max(b for _, b in tc)
tc_threads = len({th for th, _, _, _ in spans["tc"]})
def workers(t):
    return 8 - (tc_threads if t < tc_end else 0)

def simulate(durs, w):
    """rayon scope: owner pops the back of the deque, w - 1 thieves take the front; makespan"""
    dq = list(durs)
    free = [(0.0, 0)] + [(0.0, 1)] * (w - 1)   # (time, 0 = owner)
    heapq.heapify(free)
    end = 0.0
    while dq:
        t, kind = heapq.heappop(free)
        d = dq.pop() if kind == 0 else dq.pop(0)
        heapq.heappush(free, (t + d, kind))
        end = max(end, t + d)
    return end

tot = collections.Counter()
for sc, tk in zip(scopes, tasks):
    assert len(tk) == 13, (sc, len(tk))
    obs = sc[3] - sc[2]
    w = workers(sc[2])
    cur = [d for _, d, _, _ in sorted(tk, key=lambda x: SPAWN.index(x[0]))]
    lpt = sorted(cur, reverse=True)
    spt = sorted(cur)
    tot["obs"] += obs
    tot["cur"] += simulate(cur, w)
    tot["lpt"] += simulate(lpt, w)
    tot["lpt_owner_small"] += simulate(lpt, w)
    tot["spt"] += simulate(spt, w)
    tot["bound"] += max(sum(cur) / w, max(cur))
    if sc[2] > tc_end: 
        tot["obs_late"] += obs; tot["cur_late"] += simulate(cur, w); tot["lpt_late"] += simulate(lpt, w)
n = len(scopes)
print(f"{n} scopes, tc ends {tc_end:.0f} s, tc threads {tc_threads}")
for k in ("obs", "cur", "lpt", "spt", "bound", "obs_late", "cur_late", "lpt_late"):
    print(f"{k:10s} {tot[k]:9.1f} s")
print(f"saving lpt vs obs {tot['obs']-tot['lpt']:.1f} s; vs simulated current {tot['cur']-tot['lpt']:.1f} s; bound {tot['obs']-tot['bound']:.1f} s")
# the largest scopes
big = sorted(zip(scopes, tasks), key=lambda x: -(x[0][3] - x[0][2]))[:6]
for sc, tk in big:
    w = workers(sc[2]); cur = [d for _, d, _, _ in sorted(tk, key=lambda x: SPAWN.index(x[0]))]
    print(f"k {sc[1]:6d} obs {sc[3]-sc[2]:7.1f} sim_cur {simulate(cur, w):7.1f} sim_lpt {simulate(sorted(cur, reverse=True), w):7.1f} sum/8 {sum(cur)/w:7.1f} max {max(cur):6.1f}")

print("\ntask seconds by name at the largest scopes (spawn order)")
print("k      " + " ".join(f"{n:>6s}" for n in SPAWN))
for sc, tk in big:
    m = {n: d for n, d, _, _ in tk}
    print(f"{sc[1]:6d} " + " ".join(f"{m[n]:6.1f}" for n in SPAWN))
# rank stability: mean rank of each name over scopes with tz >= 8 (the ones that cost)
rank = collections.defaultdict(list)
for sc, tk in zip(scopes, tasks):
    if sc[3] - sc[2] > 2.0:
        order = sorted(tk, key=lambda x: -x[1])
        for r, (n, *_ ) in enumerate(order): rank[n].append(r)
print("\nmean rank (0 = longest) over scopes > 2 s:", {n: round(sum(v) / len(v), 1) for n, v in sorted(rank.items(), key=lambda x: sum(x[1]) / len(x[1]))})

import itertools, random
data = []
for sc, tk in zip(scopes, tasks):
    data.append((workers(sc[2]), {n: d for n, d, _, _ in tk}, sc[3] - sc[2]))
def total(order):
    return sum(simulate([m[n] for n in order], w) for w, m, _ in data)
cur_t = total(SPAWN)
best, best_t = list(SPAWN), cur_t
random.seed(1)
for rnd in range(6):
    o = SPAWN[:] if rnd == 0 else random.sample(SPAWN, 13)
    t = total(o)
    improved = True
    while improved:
        improved = False
        for i, j in itertools.combinations(range(13), 2):
            p = o[:]; p[i], p[j] = p[j], p[i]
            tp = total(p)
            if tp < t - 1e-9: o, t, improved = p, tp, True
    if t < best_t: best, best_t = o, t
print(f"\nbest static order by swap search (in sample): {best_t:.1f} s vs current {cur_t:.1f} s: {cur_t - best_t:.1f} s")
print(" ".join(best))
# the by-name sort of mean duration at the biggest scope, as a fixed order, and its mirror
mean = collections.defaultdict(float)
for w, m, _ in data:
    for n, d in m.items(): mean[n] += d
desc = sorted(SPAWN, key=lambda n: -mean[n]); 
print("fixed desc by total time:", " ".join(desc), f"{total(desc):.1f}")
print("fixed asc  by total time:", " ".join(desc[::-1]), f"{total(desc[::-1]):.1f}")
# the exact-ish optimum per scope (LPT on 8 machines is a lower bound proxy: best over random permutations)
def best_perm(m, w, tries=300):
    names = list(m); b = 1e18
    for _ in range(tries):
        random.shuffle(names); b = min(b, simulate([m[n] for n in names], w))
    return b
sub = [(w, m) for (w, m, o) in data if o > 5.0]
print(f"scopes > 5 s: {len(sub)}; current sim {sum(simulate([m[n] for n in SPAWN], w) for w, m in sub):.1f}, best permutation per scope (300 draws) {sum(best_perm(m, w) for w, m in sub):.1f}")
