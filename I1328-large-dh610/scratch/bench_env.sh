# load before a timed run
echo "$(date -u '+%F %T') $(uptime | sed 's/.*load/load/'); busy: $(process-arriba list 2>/dev/null | awk '$4+0 > 50 {print $4, $5, $NF}' | head -6 | tr '\n' ';')"
