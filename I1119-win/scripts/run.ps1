# one ks_mem.py run, BelowNormal, under the sampler's eye: run.ps1 STATE KSLIST THREADS JAC TAG  (output $w\out\TAG.log)
param([string]$state, [string]$ks, [int]$thr, [int]$jac, [string]$tag)
. C:\Users\nathan\Source\i1119-win\common.ps1
(Get-Process -Id $PID).PriorityClass = 'BelowNormal'
New-Item -ItemType Directory -Force "$w\out" | Out-Null
$env:PYTHONPATH = "$w\site"
$env:PYTHONUNBUFFERED = "1"
Set-Location "$w\choptuik\hp"
$py = "C:\Users\nathan\AppData\Local\Programs\Python\Python310\python.exe"
"{0} start {1} ks {2} threads {3} jac {4} free {5} GB" -f (Utc), $state, $ks, $thr, $jac, (FreeGB) | Add-Content "$w\status.log"
& $py "$w\ks_mem.py" "$w\$state.npz" $ks "--threads=$thr" "--jac=$jac" "--out=$w\out\$tag" *> "$w\out\$tag.log"
"{0} run {1} exit {2}" -f (Utc), $tag, $LASTEXITCODE | Add-Content "$w\status.log"
