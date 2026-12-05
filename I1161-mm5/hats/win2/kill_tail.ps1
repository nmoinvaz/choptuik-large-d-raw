# kill_tail.ps1 -RunLog FILE [-Tag TEXT] [-Kill]: the process chain of D 100000's running tail (#1098), and with -Kill its end.
#
# The tail is d100000_tail_win2.sh's form_s.py release_ls, started under  conhost --headless > cmd /c d100000_tail.cmd > bash -c >
# bash d100000_tail_win2.sh > (msys children) > python.  Its pid is the last "tail: root pid N" line of run.log. The chain is read
# from that python up through ParentProcessId, to that cmd.exe or the top (a parent created after its child is a reused pid and
# ends the walk).
#
# Without -Kill it prints the chain and ends nothing. Exit codes: 0 chain found; 2 no tail running (no root pid, the pid is gone,
# or it is not a form_s.py release_ls of this folder's tail); 3 no bash of d100000_tail_win2.sh above it.
# With -Kill, in this order:
#   1. d100000_tail.cmd's cmd.exe by Stop-Process, WITHOUT its tree: it would otherwise reach  type nul > tail.done  when its bash
#      ends, and that file stops the pusher;
#   2. the topmost bash of d100000_tail_win2.sh and everything under it by taskkill /T /F.
# Then it reads those pids again (the python, its descendants, the bash chain up to the top, and the cmd.exe): exit 0 when none is
# left, 4 when one is. The venv's python.exe is a launcher and the interpreter is its child (win2: 20076 and 29056), and run.log names
# the launcher, so the children are listed before the kill and checked after it. Only these pids are touched; other jobs on the
# machine (other form_s.py, other bash) are not matched.
param([Parameter(Mandatory = $true)][string]$RunLog, [string]$Tag = 'ladder/D100000/tail', [switch]$Kill)
$ErrorActionPreference = 'Stop'
$m = Select-String -Path $RunLog -Pattern 'tail: root pid (\d+)' | Select-Object -Last 1
if (-not $m) { 'NOT RUNNING: no "tail: root pid" line in run.log'; exit 2 }
$rootPid = [int]$m.Matches[0].Groups[1].Value
$all = @{}
foreach ($p in Get-CimInstance Win32_Process) { $all[[int]$p.ProcessId] = $p }
$py = $all[$rootPid]
if (-not $py) { "NOT RUNNING: pid $rootPid is gone"; exit 2 }
if (($py.CommandLine -notmatch 'form_s\.py release_ls') -or ($py.CommandLine.Replace('\', '/') -notmatch [regex]::Escape($Tag))) {
    "NOT RUNNING: pid $rootPid is not the tail's form_s.py release_ls ($($py.Name) $($py.CommandLine))"; exit 2
}
$chain = New-Object System.Collections.ArrayList
$q = $py
while ($q) {
    [void]$chain.Add($q)
    if (($q.Name -eq 'cmd.exe') -and ($q.CommandLine -match 'd100000_tail\.cmd')) { break }
    $par = $all[[int]$q.ParentProcessId]
    if ((-not $par) -or ($par.CreationDate -gt $q.CreationDate)) { break }
    $q = $par
}
$kids = New-Object System.Collections.ArrayList
$seen = @{ $rootPid = 1 }
$front = @($py)
while ($front.Count -gt 0) {
    $next = @()
    foreach ($f in $front) {
        foreach ($c in $all.Values) {
            if (($c.ParentProcessId -eq $f.ProcessId) -and (-not $seen.ContainsKey([int]$c.ProcessId)) -and ($c.CreationDate -ge $f.CreationDate)) {
                $seen[[int]$c.ProcessId] = 1; [void]$kids.Add($c); $next += $c
            }
        }
    }
    $front = $next
}
$cmd = $chain | Where-Object { ($_.Name -eq 'cmd.exe') -and ($_.CommandLine -match 'd100000_tail\.cmd') } | Select-Object -First 1
$top = $chain | Where-Object { ($_.Name -eq 'bash.exe') -and ($_.CommandLine -match 'd100000_tail_win2\.sh') } | Select-Object -Last 1
'chain, child first:'
foreach ($c in $chain) {
    $t = if ($c.CommandLine) { $c.CommandLine -replace '\s+', ' ' } else { '' }
    '  {0,6} {1,-12} {2}' -f $c.ProcessId, $c.Name, $t.Substring(0, [Math]::Min(140, $t.Length))
}
if (-not $top) { 'NO bash.exe of d100000_tail_win2.sh above the python'; exit 3 }
"python $rootPid; script bash $($top.ProcessId); cmd.exe $(if ($cmd) { $cmd.ProcessId } else { 'not in the chain' })"
"children of the python: $(if ($kids.Count) { ($kids | ForEach-Object { '{0} {1}' -f $_.ProcessId, $_.Name }) -join ', ' } else { 'none' })"
if (-not $Kill) { 'dry run: nothing ended'; exit 0 }
if ($cmd) { Stop-Process -Id $cmd.ProcessId -Force; "ended cmd.exe $($cmd.ProcessId), not its tree" }
& taskkill /T /F /PID $top.ProcessId | Out-Host
Start-Sleep -Seconds 5
$mine = @()
foreach ($c in $chain) { $mine += $c; if ($c.ProcessId -eq $top.ProcessId) { break } }
if ($cmd) { $mine += $cmd }
foreach ($c in $kids) { $mine += $c }
$left = @()
foreach ($c in $mine) { if (Get-Process -Id $c.ProcessId -ErrorAction SilentlyContinue) { $left += $c.ProcessId } }
if ($left.Count -gt 0) { "STILL RUNNING: pids $($left -join ', ')"; exit 4 }
'all of the python, its bash chain and the cmd.exe ended'
exit 0
