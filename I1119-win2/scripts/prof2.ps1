# #1119 step 3 on win2 (prof2: the peak read from the launcher's child): a list of profile runs, one at a time. Each line of the list file: tag|name|gate GB|script args[|NAME=VALUE], with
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
    # the optional fifth field is one NAME=VALUE for the run's environment (HP_HORIZON_RELAXED=1: the relaxed products)
    Remove-Item Env:HP_HORIZON_RELAXED -ErrorAction SilentlyContinue
    if ($f.Length -gt 4 -and $f[4].Trim()) { $kv = $f[4].Trim().Split("=", 2); Set-Item "Env:$($kv[0])" $kv[1] }
    $a = @("-X", "utf8", "$run\$($args1[0])") + $args1[1..($args1.Length - 1)]
    $t1 = Get-Date
    $p = Start-Process -FilePath $py -ArgumentList $a -WorkingDirectory $hp -RedirectStandardOutput "$out\prof_$name.txt" -RedirectStandardError "$out\prof_$name.err.txt" -PassThru -NoNewWindow
    $null = $p.Handle
    # the venv's python.exe is a launcher: the peak is read from its child, found by parent id
    $ws = 0; $pc = 0; $kid = $null
    while (-not $p.HasExited) {
        Start-Sleep -Seconds 1
        try {
            if (-not $kid) {
                $k = Get-CimInstance Win32_Process -Filter "ParentProcessId=$($p.Id) and Name='python.exe'" | Select-Object -First 1
                if ($k) { $kid = Get-Process -Id $k.ProcessId; $null = $kid.Handle }
            }
            foreach ($q in @($p, $kid)) { if ($q) { $q.Refresh(); $ws = [math]::Max($ws, $q.PeakWorkingSet64); $pc = [math]::Max($pc, $q.PeakPagedMemorySize64) } }
        } catch {}
    }
    $p.WaitForExit()
    Log ("prof {0} exit {1} {2:N0} s, peak working set {3:N2} GB, peak commit {4:N2} GB, headroom at start {5} GB" -f $name, $p.ExitCode, ((Get-Date) - $t1).TotalSeconds, ($ws / 1GB), ($pc / 1GB), $h)
}
Log "prof list $(Split-Path $list -Leaf) done"
