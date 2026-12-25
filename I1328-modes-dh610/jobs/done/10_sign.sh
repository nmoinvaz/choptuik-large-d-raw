base64 -d near0.b64 | tar xzf - 2>/dev/null
m near/s1_d3003_M48.rts --scan=-0.045,0.045,4
for f in e8 e5; do m near0/${f}_M64.rts --scan=-0.045,0.045,4; done
echo "M 64 signs done"
for f in e8 e5; do m near0/${f}_M96.rts --scan=-0.045,0.045,4; done
echo "M 96 signs done"
