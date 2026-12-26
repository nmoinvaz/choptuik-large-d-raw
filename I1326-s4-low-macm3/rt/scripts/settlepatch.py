"""settlepatch.py rt_shoot_map.py: refuse a number of points per line at which the low harmonics have not settled."""
import sys
p = sys.argv[1]
t = open(p).read()


def sub(old, new):
    global t
    assert t.count(old) == 1, (old, t.count(old))
    t = t.replace(old, new)


sub('''    def state(self, M, nodes, cut=None, over=8):''', '''    def settled(self, over, xi=0.5):
        """The largest move of harmonics 0..10 of the seven unknowns on the line xi from over points of t per grid angle to
        twice as many."""
        A = self.A
        self.inv = 0.0
        self.table()
        N = 2 * over * self.M
        o = self.omegas(*self.invert(2 * A.pi * A.arr(np.arange(N)) / N, xi), xi)
        move = 0.0
        for i, v in enumerate(o):
            v = f64(v) * (np.exp(-1j * np.pi * np.arange(N) / N) if i > 4 else 1)  # omega_4 is antiperiodic
            fine, coarse = np.fft.fft(v) / N, np.fft.fft(v[::2]) / (N // 2)
            k = np.arange(-10, 11)
            move = max(move, np.abs(fine[k] - coarse[k]).max())
        return float(move)

    def state(self, M, nodes, cut=None, over=8):''')
sub('''    ray, off = g.ray_check(True), g.ray_check(False)
''', '''    over = int(kw.get("over", 8))
    move = g.settled(over)
    if not move < 1e-8:
        sys.exit(f"  refused: harmonics 0..10 on the line xi = 0.5 move by {move:.1e} from {over} to {2 * over} points of t "
                 f"per grid angle (raise --over); nothing written")
    print(f"  harmonics 0..10 on the line xi = 0.5 move by {move:.1e} from {over} to {2 * over} points of t per grid angle", flush=True)
    ray, off = g.ray_check(True), g.ray_check(False)
''')
sub('int(kw.get("over", 8)))', 'over)')
sub("(exit 1 when a check fails)", "[--over=8] (exit 1 when a check fails)")
sub("of w^+- onto the harmonics kept, mostly in omega_3^+ (rt_map_constraint.py shows it).", "of w^+- onto the harmonics kept, mostly in omega_3^+ (rt_map_constraint.py shows it). Before the state is made the line\nxi = 0.5 is taken at --over and at twice it, and nothing is written when harmonics 0..10 move by more than 1e-8\n(--over=1 is refused).")
open(p, "w").write(t)
