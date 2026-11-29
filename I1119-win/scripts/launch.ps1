# start a .cmd of mine detached through WMI, so that it outlives the session: launch.ps1 NAME (build or sampler)
param([string]$name)
$r = Invoke-CimMethod -ClassName Win32_Process -MethodName Create -Arguments @{ CommandLine = "cmd /c C:\Users\nathan\Source\i1119-win\$name.cmd"; CurrentDirectory = "C:\Users\nathan\Source\i1119-win" }
"started $name pid $($r.ProcessId) rc $($r.ReturnValue)"
