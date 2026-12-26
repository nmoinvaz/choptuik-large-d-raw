param([string]$jobs)
$cmd = 'C:\Users\nathan\Source\venv-i1326u\Scripts\python.exe C:\Users\nathan\Source\out-361d200\lane.py ' + $jobs
$si = New-CimInstance -ClassName Win32_ProcessStartup -ClientOnly -Property @{PriorityClass=[uint32]16384; ShowWindow=[uint16]0}
$r = Invoke-CimMethod -ClassName Win32_Process -MethodName Create -Arguments @{CommandLine=$cmd; CurrentDirectory='C:\Users\nathan\Source\choptuik-361d200\solver\inner_conv'; ProcessStartupInformation=$si}
"lane pid $($r.ProcessId) return $($r.ReturnValue)"
