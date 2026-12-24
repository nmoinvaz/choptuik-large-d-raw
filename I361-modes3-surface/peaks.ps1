$out = "C:/Users/nathan/Source/out-361ms2"
$peak = @{}
do {
    $procs = @(Get-CimInstance Win32_Process -Filter "Name='python.exe'" | Where-Object { $_.CommandLine -like "*out-361ms2/res/*" })
    foreach ($p in $procs) {
        if ($p.CommandLine -match "out-361ms2/res/([A-Za-z0-9_]+)") {
            $name = $Matches[1]
            $gb = $p.PeakWorkingSetSize / 1MB
            if (-not $peak.ContainsKey($name) -or $gb -gt $peak[$name]) { $peak[$name] = $gb }
        }
    }
    $peak.GetEnumerator() | Sort-Object Name | ForEach-Object { "{0}`t{1:N2}" -f $_.Name, $_.Value } | Out-File -Encoding ascii "$out/peaks.tsv"
    $lanes = @(Get-CimInstance Win32_Process -Filter "Name='python.exe'" | Where-Object { $_.CommandLine -like "*out-361ms2/runner.py*" })
    Start-Sleep -Seconds 3
} while ($lanes.Count -gt 0)
