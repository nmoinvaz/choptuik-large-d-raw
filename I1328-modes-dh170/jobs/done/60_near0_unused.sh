base64 -d near0.b64 | tar xzf - 2>/dev/null
for f in e8 e5; do a=${f}_M64
m near0/$a.rts --beyn=0.2,0,0.23,0.12,32,12 --out=bey/a_$a.bin
$P zeros near0/$a.rts bey/a_$a.bin --im=-0.15,0.15 --out=bey/v_$a.bin
m near0/$a.rts --vectors=bey/v_$a.bin --refine=2 --out=bey/r_$a.bin > bey/r_$a.log 2>&1; cat bey/r_$a.log
$P kinds 1 near0/$a.rts bey/r_$a.bin bey/r_$a.log --csv=near0.csv
done
for f in e8 e5; do m near0/${f}_M96.rts --scan=0.02,0.42,11; done
echo "near0 done $(date -u)"
