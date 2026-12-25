bash build.sh k
for d in 35.833229 37.28125; do ./cut.sh k own_${d}_fine st/own_${d}_qd.rts st/own_${d}_fine.rts --prec=q --weak=66 --iter=3 --cut=1e-38,1e-44 --last=1e-26; done
