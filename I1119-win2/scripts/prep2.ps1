# the stopped build's logs set aside, multidouble's worktree moved to variant A (test/inline-relax at 1613695a: release/5.1's
# 0d9c688 plus every #[inline(always)] relaxed to #[inline]); hp's tree is left as it is (aaf596f5 with the path patch)
$ErrorActionPreference = "Stop"
$run = "C:\Users\nathan\Source\i1119-run"
foreach ($s in "out", "err") { if (Test-Path "$run\build_ref.$s.log") { Move-Item "$run\build_ref.$s.log" "$run\build_ref0_stopped.$s.log" } }
$md = "C:\Users\nathan\Source\multidouble-i1119-r51"
git -C $md fetch -q origin test/inline-relax
git -C $md checkout -q --detach 1613695a
git -C $md log --oneline -2
git -C $md status --short | Select-Object -First 3
git -C C:\Users\nathan\Source\choptuik-i1119-mem status --short
git -C C:\Users\nathan\Source\choptuik-i1119-mem log --oneline -1
