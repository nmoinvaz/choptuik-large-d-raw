cd ~/rtc; find plan q d3003 cmp *.log *.sh *.rts -type f \( -name "*.log" -o -name "*.sh" -o -name "*.rts" -o -name "*.bin" -o -name "*.csv" -o -name "*.txt" \) -size -20M ! -name "part_*" | sort > pack.lst
tar czf pack.tgz -T pack.lst; ls -la pack.tgz; wc -l pack.lst; sha256sum pack.tgz | cut -c1-16
