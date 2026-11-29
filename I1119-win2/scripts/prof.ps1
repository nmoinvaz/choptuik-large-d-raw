# #1119 step 3 on win2: a list of profile runs, one at a time. Each line of the list file: tag|name|gate GB|script args, with
# {RUN} = the run directory and {OUT} = out\prof_<name> in the args. A run starts when the commit headroom is at least its gate
# (checked every 30 s, at most 3 h; then the run is skipped). The run is never stopped from here: the peak working set and peak
# commit of the python process are logged when it ends, and a low headroom is for me to act on by hand.
param([string]$list)
. C:\Users\nathan\Source\i1119-run\common.ps1
$py = "$src\venv-i1058\Scripts\python.exe"
$hp = "$src\choptuik-i1119-mem\hp"
$out = "$run\out"
function Log($m) { "{0} {1}" -f (Utc), $m | Add-Content "$run\status_prof.log" }
Set-Location $hp
foreach ($line in Get-Content $list) {
    if (-not $line.Trim() -or $line.StartsWith("#")) { continue }
    $f = $line.Split("|")
    $tag = $f[0]; $name = $f[1]; $gate = [double]$f[2]
    $args1 = $f[3].Replace("{RUN}", $run).Replace("{OUT}", "$out\prof_$name").Split(" ", [StringSplitOptions]::RemoveEmptyEntries)
    $t0 = Get-Date; $ok = $false
    while (((Get-Date) - $t0).TotalHours -lt 3) {
        $c, $l, $h = Commit
        if ($h -ge $gate) { $ok = $true; break }
        Start-Sleep -Seconds 30
    }
    if (-not $ok) { Log "prof $name skipped: headroom under $gate GB for 3 h"; continue }
    $env:PYTHONPATH = "$run\site_$tag;$run\site_md"
    $a = @("-X", "utf8", "$run\$($args1[0])") + $args1[1..($args1.Length - 1)]
    $t1 = Get-Date
    $p = Start-Process -FilePath $py -ArgumentList $a -WorkingDirectory $hp -RedirectStandardOutput "$out\prof_$name.txt" -RedirectStandardError "$out\prof_$name.err.txt" -PassThru -NoNewWindow
    $null = $p.Handle
    $ws = 0; $pc = 0
    while (-not $p.HasExited) {
        Start-Sleep -Seconds 1
        try { $p.Refresh(); $ws = [math]::Max($ws, $p.PeakWorkingSet64); $pc = [math]::Max($pc, $p.PeakPagedMemorySize64) } catch {}
    }
    $p.WaitForExit()
    Log ("prof {0} exit {1} {2:N0} s, peak working set {3:N2} GB, peak commit {4:N2} GB, headroom at start {5} GB" -f $name, $p.ExitCode, ((Get-Date) - $t1).TotalSeconds, ($ws / 1GB), ($pc / 1GB), $h)
}
Log "prof list $(Split-Path $list -Leaf) done"
