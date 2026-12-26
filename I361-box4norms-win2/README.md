# I361-box4norms-win2: box 4's stored norms made again on x86

- Machine: the Windows desktop (x86-64, 20 cores), python-flint 0.9.0
- Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/361
- Test: the norms of ten nodes of box 4 (e in [21/6250, 1/198]) computed again by the branch's script and compared bit by bit with the stored record (`a.log`, `b.log`): 100 of 100 norms equal
- Control: `ctl.log`, one stored norm changed by one unit in the last place, exits 1
- Meaning: on arm64 (macOS) some of these float64 norms differ in the last bits; on x86 they are the stored ones, so the difference is the platform's
