# start prof_a8 when prof_a7's list is done (status_prof.log "prof list prof_a7.txt done" after 23:45:00 UTC); gives up after 4 h
. C:\Users\nathan\Source\i1119-run\common.ps1
$t0 = Get-Date
while (((Get-Date) - $t0).TotalHours -lt 4) {
    $l = Get-Content "$run\status_prof.log" | Where-Object { $_ -match "prof list prof_a7.txt done" -and $_.Substring(0, 19) -ge "2026-11-29 23:45:00" }
    if ($l) {
        "{0} chain: prof_a7 done, starting prof_a8" -f (Utc) | Add-Content "$run\status_prof.log"
        & "$run\launch.ps1" prof_a8
        exit 0
    }
    Start-Sleep -Seconds 20
}
"{0} chain: prof_a7 did not end in 4 h; prof_a8 not started" -f (Utc) | Add-Content "$run\status_prof.log"
