import re, subprocess
d = re.search(r"converged; Delta (\S+?);", open("pilot/T46.log").read()).group(1)
rss = int(re.search(r"(\d+)\s+maximum resident set size", open("build.log").read()).group(1))
msg = (f"1328s4 stage 0 done, pilot running. D46 test misses: M32 kf13 solve gives {d[:17]}, not 1.8784994391 "
       f"(+{float(d) - 1.8784994391:.1e}); yours looks own-tail, mine pins harmonics >13 to zero. Also: the hp build "
       f"peaked at {rss / 2**30:.0f} GiB, over your 8 GB limit (over now). At 48 points the centre series diverges at "
       f"x=0.3, so I added a node at 0.2. Log: {__import__('os').getcwd()}/forecast.md")
print(msg)
subprocess.run(["hc", "send", "nathans-macbook-air-m5-3/t5", msg], check=True)
