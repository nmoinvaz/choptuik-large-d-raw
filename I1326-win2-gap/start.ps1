param([string]$Script, [string]$Log)
# starts a bash script outside the session (WMI), at below-normal priority, its output in $Log
$si = New-CimInstance -ClassName Win32_ProcessStartup -ClientOnly -Property @{ PriorityClass = [uint32]16384; ShowWindow = [uint16]0 }
$cmd = '"C:\Program Files\Git\bin\bash.exe" -lc "' + $Script + ' >> ' + $Log + ' 2>&1"'
$r = Invoke-CimMethod -ClassName Win32_Process -MethodName Create -Arguments @{ CommandLine = $cmd; ProcessStartupInformation = $si }
"pid $($r.ProcessId) return $($r.ReturnValue)"
