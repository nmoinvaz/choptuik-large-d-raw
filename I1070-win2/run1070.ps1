param([string]$Tag,[string]$State,[string]$Lam0)
# runs hp/lowD_gamma.py for one D (BelowNormal, 6 threads); memwatch.ps1 samples the python child; writes the exit line
$env:HP_DENSE_M_MAX = '160'
$py = 'C:/Users/nathan/Source/venv-i1239/Scripts/python.exe'
$out = "D:/i1070-runs/$Tag.jsonl"
$pargs = @('-u','lowD_gamma.py',$out,$State,'--threads=6','--polish=2','--xtol=1e-11',"--lam0=$Lam0")
$t0 = Get-Date
$p = Start-Process -FilePath $py -ArgumentList $pargs -WorkingDirectory 'D:/choptuik-large-d/hp' -RedirectStandardOutput "D:/i1070-runs/$Tag.log" -RedirectStandardError "D:/i1070-runs/$Tag.err" -PassThru -NoNewWindow
$p.PriorityClass = 'BelowNormal'
"start $($t0.ToUniversalTime().ToString('yyyy-MM-dd HH:mm:ss')) UTC launcher pid $($p.Id) tag $Tag lam0 $Lam0 state $State" | Out-File "D:/i1070-runs/$Tag.memlog" -Encoding ascii
$kid = $null
for ($i = 0; $i -lt 30 -and -not $kid; $i++) { Start-Sleep -Seconds 1; $kid = (Get-CimInstance Win32_Process -Filter "ParentProcessId=$($p.Id)" | Select-Object -First 1).ProcessId }
if (-not $kid) { $kid = $p.Id }
$w = Start-Process powershell.exe -ArgumentList @('-NoProfile','-ExecutionPolicy','Bypass','-File','D:/i1070-runs/memwatch.ps1','-Pid2',$kid,'-Tag',$Tag) -PassThru -WindowStyle Hidden
$p.WaitForExit(); $w.WaitForExit()
$wall = [int]((Get-Date) - $t0).TotalSeconds
$pk = Get-Content "D:/i1070-runs/$Tag.peak"
"exit=$($p.ExitCode) wall=${wall}s $pk" | Out-File "D:/i1070-runs/$Tag.exit" -Encoding ascii
