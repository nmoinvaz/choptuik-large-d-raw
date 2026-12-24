$startup = New-CimInstance -ClassName Win32_ProcessStartup -Property @{ PriorityClass = [uint32]16384; ShowWindow = [uint16]0 } -ClientOnly
$r = Invoke-CimMethod -ClassName Win32_Process -MethodName Create -Arguments @{ CommandLine = "cmd.exe /c C:\Users\nathan\Source\out-361ms2\rounding.cmd"; CurrentDirectory = "C:\Users\nathan\Source\out-361ms2"; ProcessStartupInformation = $startup }
"$($r.ProcessId)"
