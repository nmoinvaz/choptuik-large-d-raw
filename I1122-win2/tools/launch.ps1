# launch.ps1 <variant> : start winbuild.ps1 through WMI (Win32_Process.Create: Normal priority, outside the caller's session)
param([string]$V = "A")
$R = "C:\Users\nathan\Source\i1122"
$cmd = "powershell.exe -NoProfile -ExecutionPolicy Bypass -File $R\winbuild.ps1 $V"
$r = Invoke-CimMethod -ClassName Win32_Process -MethodName Create -Arguments @{ CommandLine = $cmd; CurrentDirectory = $R }
"ReturnValue $($r.ReturnValue) ProcessId $($r.ProcessId)"
