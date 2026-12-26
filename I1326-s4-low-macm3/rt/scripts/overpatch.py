"""overpatch.py rt_shoot_map.py: sample each line on --over times the state's angles."""
import sys
p = sys.argv[1]
t = open(p).read()


def sub(old, new, n=1):
    global t
    assert t.count(old) == n, (old, t.count(old))
    t = t.replace(old, new)


sub('''    def state(self, M, nodes, cut=None):
        """The unknowns of rt_shoot.py's state on M points of t, and the checks' numbers."""''',
    '''    def state(self, M, nodes, cut=None, over=8):
        """The unknowns of rt_shoot.py's state on M points of t, and the checks' numbers. Each line is sampled on over
        times the grid's points: omega_3 carries the theta truncation of w^+- far above the harmonics kept, which fewer
        points fold onto them."""''')
sub("tj = 2 * A.pi * A.arr(np.arange(M)) / M\n        line", "N = over * M\n        tj = 2 * A.pi * A.arr(np.arange(N)) / N\n        line")
sub("delta = 4 * A.pi * self.mu + 2 * A.pi * out[1].sum() / M", "delta = 4 * A.pi * self.mu + 2 * A.pi * out[1].sum() / N")
sub("self.floor = float(np.median(sp[M // 4:]))", "sp = sp[:M // 2 + 1]\n        self.floor = float(np.median(sp[M // 4:]))")
sub("if self.cut < M // 2 or Mout != M:", "if self.cut < M // 2 or Mout != N:")
sub('unknown = set(kw) - {"M", "nodes", "bits", "kt", "cut", "mutate", "dd"}', 'unknown = set(kw) - {"M", "nodes", "bits", "kt", "cut", "mutate", "dd", "over"}')
sub('int(kw["cut"]) if "cut" in kw else None)', 'int(kw["cut"]) if "cut" in kw else None,\n                              int(kw.get("over", 8)))')
open(p, "w").write(t)
