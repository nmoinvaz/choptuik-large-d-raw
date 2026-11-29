# read only: commit charge and the build processes on win2 (does not touch any process)
. C:\Users\nathan\Source\i1119-run\common.ps1
$c = Commit
"{0} commit {1} of {2} GB, headroom {3} GB" -f (Utc), $c[0], $c[1], $c[2]
Get-Process cargo, rustc, maturin, python, link -ErrorAction SilentlyContinue | Select-Object Id, ProcessName, @{n='WS_GB';e={[math]::Round($_.WorkingSet64/1GB,1)}} | Format-Table -HideTableHeaders
