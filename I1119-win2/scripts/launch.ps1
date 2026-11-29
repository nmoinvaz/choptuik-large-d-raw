# start a .cmd of mine detached through WMI, so that it outlives the session: launch.ps1 NAME
param([string]$name)
$r = Invoke-CimMethod -ClassName Win32_Process -MethodName Create -Arguments @{ CommandLine = "cmd /c C:\Users\nathan\Source\i1119-run\$name.cmd"; CurrentDirectory = "C:\Users\nathan\Source\i1119-run" }
"started $name pid $($r.ProcessId) rc $($r.ReturnValue)"
