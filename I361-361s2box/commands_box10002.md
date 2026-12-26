# Commands for the second solution's box [0, 1/10000] (every real D >= 10002)

K = 9 nodes, N = 27 samples, block (90, 41). Nothing here has closed yet. The forecast is `logs/fc_k3.log`, `logs/plan.log`.

## Setup, on every machine

- Code: branch `wip/i361-second-box` at `e098552f3` or later, run from `solver/inner_conv/`.
- Line endings must be LF on every machine (the default on Linux and macOS). The samples' tag hashes the program files.
- Python with numpy and python-flint 0.9.0. No long double is used.
- `OPENBLAS_NUM_THREADS` and `OMP_NUM_THREADS` may be set above 1. The thread count is not in the tag.
- `START` = `centre_36_m131.json` of raw folder `I361-second-nk-mm5`
  (sha256 `5981245316894f4e0f1d6ef59bf104021eced83925287a1d93ba2d321214f731`).

```bash
OPT="--rho=1/36 --Jc=130 --Mc=121 --M2=161 --dN=80 --dL=130 --xsum=small --ell=3,5,8,12,16,20,25,30,35 --tol=1e-14 --errv=weighted"
DIR=box10002; mkdir -p $DIR
```

`--tol=1e-14` is needed by the samples, the join and the controls: at the default 2e-9 the columns of a sample are about 45
and nothing closes (`logs/point_20002.log`, `logs/tol_test.log`). Inverses formed at the default are good.

`--errv=weighted` (commit b58842676 or later) is needed too: without it a constant of 1.8 sits on every column
(`logs/point_20002_tol.log`). The join takes the section 12 center and its radius, see the note.

## 1. Centres: 9 independent jobs, about 20 min each at one thread, 1.6 GB

```bash
python3 nk_box.py nodes 0 1/10000 9          # prints "k D"
python3 nk_point.py START D 90 41 $OPT --centre=1 --goal=1e-27 --save=$DIR/c$k.json
```

Each exits 0 with a last `|F|` below 1e-26.

## 2. Inverses: 9 independent jobs, k = 0..8, each writes X<k>.npy of 234 MB

```bash
python3 nk_box.py inverse 0 1/10000 9 $DIR 90 41 $k $OPT --M2=55
```

`--M2=55`, on these jobs only, leaves out columns the block's inverse does not use. The matrices still hold every power and
harmonic up to the cuts, about 2.2 GB, and one job took 38 min at one thread on surface-laptop-4 (a laptop shared with
other runs). With `M2 = 161` it would be about 6 GB.

## 3. Polynomial: one job, with all c<k>.json and X<k>.npy in $DIR; writes poly.json and X.npy (2.1 GB)

```bash
python3 nk_box.py poly 0 1/10000 9 $DIR 90 41 $OPT
```

The printed `|Y_m|` must fall to about 1e-20 or below by m = 8.

## 4. Samples: 27 independent jobs, i = 0..26, about 8 GB and about 2 h each at one thread (43 min at 4 threads)

Copy `poly.json` and `X.npy` of step 3 to each machine's `$DIR`. Never remake them on a second machine: their bytes are in
the tag. Run `i = 13` first: it is the middle sample, which also bounds B on the ellipses.

```bash
python3 nk_box.py sample 0 1/10000 9 $DIR 90 41 27 $i $OPT
```

Each writes `$DIR/s27_$i.npz`. Expected: `near columns` at most 0.70, `R` about 4e-17 (stop if above 2e-16), tau about 0.01.

## 5. Join

```bash
python3 nk_box.py join 0 1/10000 9 $DIR 90 41 27 $OPT
```

Exit 0 means it closes.

## 6. Controls, both must exit 1

```bash
for m in center inverse0; do
  python3 nk_box.py sample 0 1/10000 9 $DIR 90 41 27 0 $OPT --mutate=$m
  for i in $(seq 1 26); do cp $DIR/s27_$i.npz $DIR/s27_$i$m.npz; done
  python3 nk_box.py join 0 1/10000 9 $DIR 90 41 27 $OPT --mutate=$m; echo "$m exit $?"
done
```

## 7. Contraction constant on its ball: no separate run

This nk_point.py bounds the constant on the whole ball of every enclosure of E and asserts it (`assert s.q1 * (1 + 1e-9) <= q`),
so each sample that ends has passed it. `nk_box.py margin` is what the older ranges of A_all.md section 7 needed.

## Send back

`s27_*.npz`, `poly.json`, `c*.json` and each job's log.
