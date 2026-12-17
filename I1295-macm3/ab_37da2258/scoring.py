# Scores forecast.md against the measured values: python3 -I scoring.py > scoring.md (uses result_table.py's numbers).
import runpy, os, io, contextlib, statistics as st
F = os.path.dirname(os.path.abspath(__file__))
with contextlib.redirect_stdout(io.StringIO()):
    g = runpy.run_path(F + "/result_table.py")
R, bl = g["R"], g["bl"]
pre, post = ["pre_1", "pre_4", "pre_5"], ["post_2", "post_3"]
rows = []
def row(q, fc, lo, hi, vals, fmt="{:,.1f}"):
    inr = [lo <= v <= hi for v in vals]
    rows.append(f"| {q} | {fc} | {lo:,} to {hi:,} | {' / '.join(fmt.format(v) for v in vals)} | {sum(inr)} of {len(vals)} in range |")
print("## Scoring (written after the last run, from result_table.md)\n")
print("| quantity | forecast | range | measured | in the range |")
print("|---|---|---|---|---|")
row("pre build wall, min", "9", 6, 20, [bl["pre"][0] / 60])
row("post build wall, min", "9", 6, 20, [bl["post"][0] / 60])
row("build peak sampled tree RSS, GB (pre, post)", "6", 3, 9, [bl["pre"][1], bl["post"][1]], "{:.2f}")
row("call s, pre (pre_1, pre_4, pre_5)", "4,300", 3400, 5500, [R[r]["call"] for r in pre])
row("call s, post (post_2, post_3)", "5,800", 4000, 7800, [R[r]["call"] for r in post])
row("Jacobian s, pre", "4,290", 3400, 5500, [R[r]["jac"] for r in pre])
row("Jacobian s, post", "5,790", 4000, 7800, [R[r]["jac"] for r in post])
row("LU s, all five", "3", 1, 12, [R[r]["lu"] for r in R])
row("user CPU s, pre", "24,000", 19000, 31000, [R[r]["user"] for r in pre], "{:,.0f}")
row("user CPU s, post", "33,000", 22000, 44000, [R[r]["user"] for r in post], "{:,.0f}")
row("max resident GB, pre", "2.0", 1.6, 2.8, [R[r]["rss"] for r in pre], "{:.2f}")
row("max resident GB, post", "2.5", 1.7, 3.6, [R[r]["rss"] for r in post], "{:.2f}")
row("load mean over a run, all five", "6.6", 5.5, 9.0, [R[r]["lmean"] for r in R], "{:.2f}")
pc = lambda a, b: 100 * (b - a) / a
m = lambda rs, k: st.mean(R[r][k] for r in rs)
sp = lambda rs: 100 * (max(R[r]["call"] for r in rs) - min(R[r]["call"] for r in rs)) / m(rs, "call")
row("two runs of one kernel, spread of calls as % of mean (pre of three, post of two)", "3", 0.2, 10, [sp(pre), sp(post)])
row("post minus pre, % of pre (all three pre; pre_4 and pre_5)", "+35", -5, 60, [pc(m(pre, "call"), m(post, "call")), pc(m(pre[1:], "call"), m(post, "call"))], "{:+.1f}")
print("\n".join(rows))
print()
print(f"- max abs F after: forecast 4e-28 for both (1e-28 to 2e-27; P(equal to 4 digits) 0.35). Measured pre {R['pre_1']['Fa']:.4g} (all three runs), post {R['post_2']['Fa']:.4g} (both): in range, not equal.")
print("- compare pre_1 with pre_4, post_2 with post_3: forecast both pass (P 0.97 each). Measured both pass; pre_5 also passes against pre_1 and pre_4.")
print("- compare pre_1 with post_2: forecast bits differ (P 0.85), 26,000 of 29,441 dh entries (1,000 to 29,441). Measured: all 29,441 dh entries differ (the top of the range) and all 29,441 dl entries.")
ctl = [open(f"{F}/{n}").read().count("OK   control: one ulp on dh[38] compares unequal") for n in ("compare_pre.log", "compare_post.log", "compare_pre_post.log", "compare_pre145.log")]
print(f"- control of compare fires: {sum(ctl)} of {len(ctl)} compare runs print the control line as passing.")
ex = {n: open(f"{F}/{n}.exit").read().strip() for n in ["build_pre", "build_post"] + list(R)}
print("- exit codes (from the .exit files): " + ", ".join(f"{n} {v}" for n, v in ex.items()) + "; the stopped warm pre_5 is not counted (attempt1_pre5_warm/).")
print(f"- whole schedule: forecast 5.9 h of runs for four runs (4.8 to 8.5 h). Measured: the four runs' real time {sum(R[r]['real'] for r in ['pre_1','post_2','post_3','pre_4'])/3600:.2f} h; with pre_5 {sum(R[r]['real'] for r in R)/3600:.2f} h; builds {bl['pre'][0]/60 + bl['post'][0]/60:.1f} min against 25.")
print(f"- reading rule: inconclusive with all three pre runs and with pre_1 set aside (result_table.md).")
print()
print("What missed most: the point forecast of the post-minus-pre difference (+35%) against +9.0% (all three pre) and +6.7% (pre_4 and pre_5); the pre calls (4,300) against 5,305 to 5,675; the load (6.6) against means of 8.6 to 16.2; and post's resident set (2.5 GB), which was not larger than pre's.")
