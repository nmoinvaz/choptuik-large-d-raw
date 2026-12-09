# #1235 on dh610: shared paths and environment (sourced by the other scripts)
R=/home/nathan/Source/choptuik-large-d-raw/I1235-dh610
Q=/home/nathan/Source/choptuik-large-d-raw-push/I1222-dh170
HP=/home/nathan/Source/choptuik-1235/hp
PY=/home/nathan/Source/venv-1235/bin/python
S=/home/nathan/scratch1235/start
STATE=$S/release_ls_h15_D32000.0000_step.npz
CSTATE=$S/release_ls_h13_D10000.0000.npz
CODE=63076f180141dbd4e2b45ec8f985309350017621
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1
# alert-only memory watch: appends to $1/mem_alert.txt when MemAvailable falls below 6 GB; kills nothing
memwatch() {
  local O=$1 PID=$2 CG=/sys/fs/cgroup$(cut -d: -f3 /proc/self/cgroup)
  while kill -0 $PID 2>/dev/null; do
    echo "$(date -u '+%F %T') cg_cur_kb $(( $(cat $CG/memory.current) / 1024 )) cg_peak_kb $(( $(cat $CG/memory.peak 2>/dev/null || echo 0) / 1024 )) avail_kb $(awk '/MemAvailable/{print $2}' /proc/meminfo)" >> $O/mem.log
    [ "$(awk '/MemAvailable/{print $2}' /proc/meminfo)" -lt 6000000 ] && echo "$(date -u '+%F %T') ALERT MemAvailable below 6 GB" >> $O/mem_alert.txt
    sleep 60
  done
}
