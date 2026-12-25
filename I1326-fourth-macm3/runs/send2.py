import re, subprocess
log = open("pilot/T46n6qq.log").read()
dz = float(re.search(r"it 0: .*?\|dz\| (\S+?),", log).group(1))
msg = (f"1328s4: your D46 test is still open. The direct 48-point kf23 solve did not converge (Newton step {dz:.0f}, "
       f"refused at every halving), so no Delta yet, neither hit nor miss. Now freeing harmonics 15..23 one at a time "
       f"from kf13 (forecast 30-60 min).")
print(msg)
subprocess.run(["hc", "send", "nathans-macbook-air-m5-3/t5", msg], check=True)
