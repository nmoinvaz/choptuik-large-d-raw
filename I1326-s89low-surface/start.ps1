# start.ps1 NAME...: run NAME.cmd outside this session, at below-normal priority
foreach ($n in $args) {
    $si = New-CimInstance -ClassName Win32_ProcessStartup -ClientOnly -Property @{ PriorityClass = [uint32]16384 }
    $r = Invoke-CimMethod -ClassName Win32_Process -MethodName Create -Arguments @{ CommandLine = "conhost.exe --headless cmd.exe /c $PSScriptRoot\$n.cmd"; ProcessStartupInformation = $si }
    "$n pid $($r.ProcessId) rc $($r.ReturnValue)"
}
