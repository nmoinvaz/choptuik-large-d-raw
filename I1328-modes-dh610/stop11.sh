cd ~/Source/out-rtC
$HOME/.local/bin/wait-arriba log --timeout 3h --pattern "M 64 signs done" jobs/10_sign.log
echo "next: $(date -u +%H:%M:%S)"
p=$(systemctl --user show -p MainPID --value rtc-queue); ps --forest -o pid,ppid,args -g $(ps -o sid= $p) | cut -c1-150
c=$(ps -eo pid,args | awk '$2=="bash" && $3=="jobs/done/10_sign.sh" {print $1}'); echo "job shell $c"
k=$(ps -o pid= --ppid $c); kill $c; for q in $k; do ps -o pid,args $q | tail -1; kill $q; done; sleep 1; ps -eo pid,ppid,args | grep "[r]tshoot_ref"
