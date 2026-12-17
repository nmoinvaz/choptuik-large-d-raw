# #382 on win2: steps 1-6; stops at the first failing step among 1, 2, 3 and 5 (4 and 6 are findings, not stops)
(Get-Process -Id $PID).PriorityClass = 'BelowNormal'
$env:OMP_NUM_THREADS='1'; $env:OPENBLAS_NUM_THREADS='1'; $env:MKL_NUM_THREADS='1'
$py = 'C:/Users/nathan/Source/venv-i1239/Scripts/python.exe'
$RAW = 'D:/choptuik-raw-i1070'; $F = 'D:/i382-runs/out'
New-Item -ItemType Directory -Force $F | Out-Null
Set-Location 'D:/choptuik-large-d/solver/proof'
$ex = "$F/exits.txt"
function Utc { (Get-Date).ToUniversalTime().ToString('yyyy-MM-dd HH:mm:ss') }
$box = "$RAW/I104-win2/A_M2_6a_M5_sub1e-18.json"
$P5 = (& $py -c "import json;print(','.join(json.load(open('$box'))['p']))")
$J = @('-u','lemma6_jump_M.py','--M=5',"--box=$box","--x=$P5",'--rp=0.08','--k=20')
function Step($name, $argv, $stop) {
  "$(Utc) start $name" | Out-File $ex -Append -Encoding ascii
  & $py @argv > "$F/$name.log" 2>&1
  $c = $LASTEXITCODE
  "$(Utc) end $name exit=$c" | Out-File $ex -Append -Encoding ascii
  if ($c -ne 0 -and $stop) { "$(Utc) STOP at $name" | Out-File $ex -Append -Encoding ascii; exit 1 }
  return $c
}
$null = Step 'step1_save' ($J + @("--save-B=$F/B_M5_sub1e-18_phat.json","--json=$F/lemma6a_M5_sub1e-18_phat.json")) $true
$null = Step 'step2_loadB' ($J + @("--load-B=$F/B_M5_sub1e-18_phat.json","--json=$F/lemma6a_M5_sub1e-18_phat_loadB.json")) $true
$null = Step 'step3_compare_own' @('-u','lemma6_jump_M.py',"--compare-rho6a=$F/lemma6a_M5_sub1e-18_phat.json,$F/lemma6a_M5_sub1e-18_phat_loadB.json") $true
$null = Step 'step4_compare_mac' @('-u','lemma6_jump_M.py',"--compare-rho6a=$RAW/I381-mac/lemma6a_M5_sub1e-18_phat.json,$F/lemma6a_M5_sub1e-18_phat.json") $false
$null = Step 'step5_reload_check_I104' @('-u','lemma6_jump_M.py',"--reload-check=$RAW/I104-win2/B_M5_sub1e-18.json") $true
$null = Step 'step6_X_B_equal' @('-u','D:/i382-runs/xb_equal.py',"$RAW/I381-mac/B_M5_sub1e-18_phat.json","$F/B_M5_sub1e-18_phat.json") $false
"$(Utc) ALL DONE" | Out-File $ex -Append -Encoding ascii
