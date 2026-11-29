# #1119 step 3, bit check of horizon columns on win2 with the relaxed products on: ks_bits3.py --cols for build TAG; MUT is form S's
# control (53 scales z's recurrence, 56 drops the relaxed squares: both must change the hashes). One JSON per case in $run\out\bits3_<name>_<case>.json, a status line per case.
param([string]$tag, [int]$mut = 0, [int]$thr = 4)
. C:\Users\nathan\Source\i1119-run\common.ps1
$py = "$src\venv-i1058\Scripts\python.exe"
$hp = "$src\choptuik-i1119-mem\hp"
$out = "$run\out"
$env:HP_HORIZON_RELAXED = "1"
$name = $tag + "_rx" + $(if ($mut) { "_m$mut" } else { "" })
function Log($m) { "{0} {1}" -f (Utc), $m | Add-Content "$run\status_bits3.log" }
$env:PYTHONPATH = "$run\site_$tag;$run\site_md"
Set-Location $hp
# state, ks list, columns
$cases = @(
    @("S13", "300,600,1200,2400", "544,552,560,568,576"),
    @("S66", "400,1200", "544,560,576")
)
foreach ($c in $cases) {
    $f = "$out\bits3_$name`_$($c[0]).json"
    $a = @("$run\ks_bits3.py", "$run\$($c[0]).npz", $c[1], "--threads=$thr", "--parts=8", "--jac=0", "--mutate=$mut", "--cols=$($c[2])", "--out=$f")
    $t0 = Get-Date
    & $py -X utf8 @a 2>&1 | Out-File -Encoding ascii "$out\bits3_$name`_$($c[0]).txt"
    Log ("bits3 {0} {1} exit {2} {3:N0} s" -f $name, $c[0], $LASTEXITCODE, ((Get-Date) - $t0).TotalSeconds)
}
Log "bits3 $name done"
