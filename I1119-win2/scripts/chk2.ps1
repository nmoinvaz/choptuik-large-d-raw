Get-ChildItem C:\Users\nathan\Source\i1119-run\dist_ref | Select-Object Name, Length, LastWriteTime
Get-ChildItem C:\Users\nathan\Source\i1119-run\site_ref -Recurse | Select-Object -First 6 FullName
Get-Content C:\Users\nathan\Source\i1119-run\build_ref.err.log -Tail 4
git -C C:\Users\nathan\Source\choptuik-i1119-mem status --short
