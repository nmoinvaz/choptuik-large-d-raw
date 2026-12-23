import json, numpy as np, sys
R="/home/sprite/raw363u/I363-bridge-sprite/ramp/"
for k in (167,159,155):
    rows=[json.loads(l) for l in open(R+f"v2_13_{k}.jsonl")]
    rows=[w for w in rows if w["stage"].startswith("ramp")]
    u0=[complex(*rows[0]["u"][0]),complex(*rows[0]["u"][1])]
    # include the starting record (r1=0.22041) from the sector file implicitly: first state is at 0.2202
    r=np.array([w["r1"] for w in rows]); U=np.array([[complex(*w["u"][0]),complex(*w["u"][1])] for w in rows])
    ph=np.unwrap(np.angle(U),axis=0); ab=np.abs(U)
    i=len(r)-1
    print(f"record {k}: r1 {r[0]:.5f} -> {r[i]:.5f}: phase u_3 {ph[i,0]-ph[0,0]:+.4f}, u_-3 {ph[i,1]-ph[0,1]:+.4f}; |u_3| {ab[0,0]:.4f}->{ab[i,0]:.4f}, |u_-3| {ab[0,1]:.4f}->{ab[i,1]:.4f}; d(phase u_-3)/d r1 at the end {(ph[i,1]-ph[i-2,1])/(r[i]-r[i-2]):+.1f}")
