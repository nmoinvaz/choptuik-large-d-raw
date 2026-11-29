# put the worktree at aaf596f5 with the local path patch of multidouble (release/5.1 at 0d9c688) and nothing else changed
$ErrorActionPreference = "Stop"
$wt = "C:\Users\nathan\Source\choptuik-i1119-mem"
Set-Location $wt
git checkout -- hp/Cargo.toml hp/Cargo.lock
git fetch -q origin wip/i1119-mem
git checkout -q --detach aaf596f5
$f = "$wt\hp\Cargo.toml"
$t = Get-Content $f -Raw
$n = $t -replace 'multidouble = \{ git = "https://github.com/nmoinvaz/multidouble", rev = "0d9c688f380caf66b8b6e9e11ed861e4c8d4b303" \}', 'multidouble = { path = "C:/Users/nathan/Source/multidouble-i1119-r51" }'
if ($n -eq $t) { throw "patch line not found" }
[IO.File]::WriteAllText($f, $n)
git log --oneline -1
git status --short
git diff --stat | Select-Object -Last 2
git -C C:\Users\nathan\Source\multidouble-i1119-r51 log --oneline -1
git -C C:\Users\nathan\Source\multidouble-i1119-r51 status --short | Select-Object -First 3
git cat-file -t e94cc905
