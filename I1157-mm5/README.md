# I1157-mm5: native release build of main's hp on the Mac mini M5 Pro and its bit checks against the stored references

Machine: mm5 (Mac mini M5 Pro, 18 cores, 48 GB, macOS 27.2.1, NEON). Issue:
https://github.com/nmoinvaz/choptuik-large-d/issues/1157

`bits/` holds the build of main (8fd4c93b, hp as at 740b026d) with `hp/build.sh` and the `highm_check.py` runs (`ref`,
`scaled`, `jets`, `jets --mutate=kappa`); its README has the bar and the results.
