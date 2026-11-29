Get-CimInstance Win32_Process | Where-Object { $_.Name -match 'maturin|cargo|rustc|build2|powershell' -and $_.CommandLine -match 'maturin|cargo|rustc|build2' } |
  ForEach-Object { "{0} ppid {1} {2} ws {3:N1} GB :: {4}" -f $_.ProcessId, $_.ParentProcessId, $_.Name, ($_.WorkingSetSize / 1GB), ($_.CommandLine.Substring(0, [math]::Min(150, $_.CommandLine.Length))) }
