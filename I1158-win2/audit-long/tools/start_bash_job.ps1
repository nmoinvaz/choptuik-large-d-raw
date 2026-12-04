# start_bash_job.ps1 -Script run_x.sh -Out x.out [-Jobs N]: runs tools\<Script> of the #1158 audit batch through WMI at BelowNormal.
param([string]$Script, [string]$Out, [int]$Jobs = 4)
$d = 'D:\choptuik-i1098-raw-live\I1158-win2\audit-long'
$os = Get-CimInstance Win32_OperatingSystem; $head = $os.FreeVirtualMemory / 1MB
if ($head -lt 30) { "refuse: commit headroom {0:N1} GB is under 30 GB" -f $head; exit 2 }
$n = [IO.Path]::GetFileNameWithoutExtension($Script)
$txt = '@echo off' + "`r`n" + "start `"`" /wait /belownormal /b `"C:\Program Files\Git\bin\bash.exe`" -c `"export PATH=/usr/bin:/bin:/mingw64/bin:`$PATH JOBS=$Jobs; cd /d/choptuik-i1098-raw-live/I1158-win2/audit-long/tools && bash $Script`" 1>> $d\$Out 2>&1`r`n"
[IO.File]::WriteAllText("$d\tools\$n.cmd", $txt, [Text.Encoding]::ASCII)
$r = Invoke-CimMethod -ClassName Win32_Process -MethodName Create -Arguments @{ CommandLine = "conhost.exe --headless cmd.exe /c $d\tools\$n.cmd"; CurrentDirectory = $d }
"{0} {1} cmd.exe pid {2} return {3}" -f (Get-Date).ToUniversalTime().ToString('HH:mm:ss'), $n, $r.ProcessId, $r.ReturnValue
