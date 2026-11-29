foreach ($v in Get-ChildItem C:\Users\nathan\Source -Directory -Filter "venv-*") {
    $d = Get-ChildItem "$($v.FullName)\Lib\site-packages" -Directory -Filter "multidouble*" -ErrorAction SilentlyContinue
    foreach ($x in $d) { "{0}: {1}" -f $v.Name, $x.Name }
}
Get-Content C:\Users\nathan\Source\multidouble-i1119-r51\Cargo.toml | Select-String -Pattern '^version|python|pyo3|crate-type|\[features\]' | Select-Object -First 8
