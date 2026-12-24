$startup = New-CimInstance -ClassName Win32_ProcessStartup -Property @{ PriorityClass = [uint32]16384; ShowWindow = [uint16]0 } -ClientOnly
$r = Invoke-CimMethod -ClassName Win32_Process -MethodName Create -Arguments @{ CommandLine = "powershell.exe -NoProfile -ExecutionPolicy Bypass -File C:/Users/nathan/Source/out-361ms2/peaks.ps1"; ProcessStartupInformation = $startup }
"peaks pid $($r.ProcessId)"
