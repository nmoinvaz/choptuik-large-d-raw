# I1117-dh610: form S releases by Newton-Krylov with a reused Jacobian, tests on dh610

Machine: dh610 (Fedora 45, i7-12700), 2 threads beside the D 50000 far point, nice 10, CPUQuota 200%.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1117

Kernel: dh610's fastmul7 build (`~/Source/choptuik-large-d-1088a/site_z`, Rust at c21ba40d), Python from
`wip/i1117-nk` copied over hp_z's (form_s.py blob 6f237d97, the far points'), with HP_EXACT_RECIP=1, HP_EXACT_DMAT=1,
HP_HORIZON_RELAXED=1. Each run's log names its command; `nkjob.sh` is the wrapper.

- `inputs/`: start states from I1098-mm5/ladder/D1291 (raw 0905af6ec): the jump state (h5's start), the h5 and h11
  release states.
