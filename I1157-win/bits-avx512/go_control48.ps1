# the second ref control (run by hand from the session, BelowNormal): ref --Ms=48 against ref_new_tampered48.json must exit 1 and name residual_hi.
# check_ref_control48.log / .exit are its output. PowerShell 5.1 reads ExitCode as empty unless the process handle is taken first (the first run of this, at 08:03:16 UTC, wrote an empty .exit; the log was the same).
$env:OMP_NUM_THREADS='1'; $env:OPENBLAS_NUM_THREADS='1'; $env:MKL_NUM_THREADS='1'; $env:RAYON_NUM_THREADS='4'; $env:PYTHONDONTWRITEBYTECODE='1'
$out='C:\Users\nathan\Source\choptuik-large-d-raw-754\I1157-win\bits-avx512'
Set-Location C:\choptuik-main-avx512\hp
$p = Start-Process -FilePath 'C:\choptuik-main-avx512-venv\Scripts\python.exe' -ArgumentList 'highm_check.py','ref','--compare=C:\choptuik-main-avx512-refs\ref_new_tampered48.json','--Ms=48' -PassThru -NoNewWindow -RedirectStandardOutput "$out\check_ref_control48.log" -RedirectStandardError "$out\check_ref_control48.err"
$null = $p.Handle
$p.PriorityClass = 'BelowNormal'
$p.WaitForExit()
$p.Refresh()
"$($p.ExitCode)" | Out-File "$out\check_ref_control48.exit" -Encoding ascii
