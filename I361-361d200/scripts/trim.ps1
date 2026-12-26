param([int]$id)
# hand the pages of one of my own suspended processes back to the system
Add-Type -Namespace W -Name K -MemberDefinition '[System.Runtime.InteropServices.DllImport("psapi.dll")] public static extern bool EmptyWorkingSet(System.IntPtr h);'
$c = (Get-CimInstance Win32_Process -Filter "ProcessId=$id").CommandLine
if ($c -notmatch 'out-361d200') { "pid $id is not mine"; exit 1 }
$p = Get-Process -Id $id
"before WS {0:N2} GB" -f ($p.WorkingSet64 / 1GB)
[W.K]::EmptyWorkingSet($p.Handle)
$p.Refresh()
"after WS {0:N2} GB" -f ($p.WorkingSet64 / 1GB)
