$l = Get-Content C:\Users\nathan\Source\i1119-run\mem.log
$n = $l.Count
for ($i = 0; $i -lt $n; $i += 10) { $l[$i] }
$l[$n - 1]
