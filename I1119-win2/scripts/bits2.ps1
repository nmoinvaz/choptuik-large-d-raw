# #1119 step 3, bit check on win2 with HP_HORIZON_RELAXED=1 (the relaxed products on; bits.ps1's runs had it unset): ks_bits.py for build TAG (ref, new or win) over the cases below; one JSON file per case in
# $run\out, a status line per case. param TAG, then optional MUT (form S's control, 53 = z's recurrence scaled), THREADS and
# ONLY (comma list of case ids to run, default all).
param([string]$tag, [int]$mut = 0, [int]$thr = 4, [string]$only = "")
$env:HP_HORIZON_RELAXED = "1"
. C:\Users\nathan\Source\i1119-run\common.ps1
$py = "$src\venv-i1058\Scripts\python.exe"
$hp = "$src\choptuik-i1119-mem\hp"
$out = "$run\out"
New-Item -ItemType Directory -Force -Path $out | Out-Null
$name = if ($mut) { "$tag`_rx_m$mut" } else { "$tag`_rx" }
function Log($m) { "{0} {1}" -f (Utc), $m | Add-Content "$run\status_bits_rx.log" }
$env:PYTHONPATH = "$run\site_$tag;$run\site_md"
Set-Location $hp
# state, ks list, Jacobian parts, tangents ("" = default)
$cases = @(
    @("S13", "300,600,2400", 0, ""),
    @("S13", "300,600", 2, ""),
    @("S13", "300,600", 4, ""),
    @("S13", "300", 8, "1"),
    @("S66", "400", 2, ""),
    @("S66", "400", 8, "1")
)
foreach ($c in $cases) {
    $id = "{0}_j{1}{2}" -f $c[0], $c[2], $(if ($c[3]) { "_t" + $c[3] } else { "" })
    if ($only -and (($only -split ",") -notcontains $id)) { continue }
    $f = "$out\bits_$name`_$id.json"
    $a = @("$run\ks_bits.py", "$run\$($c[0]).npz", $c[1], "--threads=$thr", "--parts=8", "--jac=$($c[2])", "--mutate=$mut", "--out=$f")
    if ($c[3]) { $a += "--tangents=$($c[3])" }
    $t0 = Get-Date
    & $py -X utf8 @a 2>&1 | Out-File -Encoding ascii "$out\bits_$name`_$id.txt"
    Log ("bits {0} {1} exit {2} {3:N0} s" -f $name, $id, $LASTEXITCODE, ((Get-Date) - $t0).TotalSeconds)
}
Log "bits $name done"
