# prints "pid working_set_GB" of the rustc.exe with the largest working set ("0 0" if none): the build's stop rule reads it
$p = Get-CimInstance Win32_Process -Filter "Name='rustc.exe'" | Sort-Object WorkingSetSize -Descending | Select-Object -First 1
if ($p) { '{0} {1:N2}' -f $p.ProcessId, ($p.WorkingSetSize / 1GB) } else { '0 0' }
