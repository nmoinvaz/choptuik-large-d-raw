$ErrorActionPreference = "Stop"
$py = "C:/Users/nathan/Source/venv-i1326u/Scripts/python.exe"
$out = "C:/Users/nathan/Source/out-361s4modes"
$startup = New-CimInstance -ClassName Win32_ProcessStartup -Property @{ PriorityClass = [uint32]16384; ShowWindow = [uint16]0 } -ClientOnly
foreach ($lane in $args) {
    $r = Invoke-CimMethod -ClassName Win32_Process -MethodName Create -Arguments @{ CommandLine = "$py -I -B $out/runner.py $out/$lane"; CurrentDirectory = $out; ProcessStartupInformation = $startup }
    "$lane pid $($r.ProcessId) rc $($r.ReturnValue)"
}
