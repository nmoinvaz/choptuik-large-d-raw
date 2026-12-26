"""scalar_check.py [--mutate=...]: mode_hlu.py's check with the double-double kernel built without AVX-512, into dd/scalar"""
import os, runpy, subprocess, sys, tempfile

here = os.path.dirname(os.path.abspath(__file__))
tempfile.tempdir = os.path.join(here, "scalar")
run = subprocess.run


def without(cmd, **kw):
    if "-o" in cmd:
        cmd = cmd[:1] + ["-mno-avx512f"] + cmd[1:]
        print("built with -mno-avx512f:", cmd[0], flush=True)
    return run(cmd, **kw)


subprocess.run = without
script = "C:/Users/nathan/Source/choptuik-361s4modes/solver/inner_conv/mode_hlu.py"
sys.path.insert(0, os.path.dirname(script)); sys.argv = [script, "check", *sys.argv[1:]]; runpy.run_path(script, run_name="__main__")
