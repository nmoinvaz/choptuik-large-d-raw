# I363-s12-mac: the sector 12 stop on the circle of radius 12

Machine: macbook-air-m5, macOS arm64.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/363
Stored points from I363-circle3-sprite and I363-circle2-sprite. See forecast.md.

Code d161498ff of choptuik-large-d. The pilot used 3674decac.
The final version reads the failed trials' contour and matching radius from
their records. Its replay logs match the first runs byte for byte.

## Setup

Clone choptuik-large-d-raw and set RAW to the absolute path of that clone.
Run from solver/inner_stokes with the project Python environment.
For a new walk, use a fresh file in a separate raw-data task folder.
The walker resumes an existing file.

```sh
A="$RAW/I363-circle3-sprite/R12K16/sector_R12_K16_12.jsonl"
B="$RAW/I363-circle3-sprite/R12K16/sector_R12_K16_11.jsonl"
T="$RAW/I363-circle2-sprite/R12K16/sector_R12_K16_14.jsonl"
O="$RAW/I363-s12-mac"
```

| Script | Arguments | Log | Exit |
|---|---|---|---|
| complex_amp_restart.py | "$A" 0.02 0.005 0.001 | steps | 0 |
| complex_amp_restart.py | "$A" 0.02 --mutate=tangent | dropped | 1 |
| complex_amp_restart.py | "$B" 0.005 --before=-1.60 | sector11 | 0 |
| complex_amp_restart.py | "$A" --failed=-2 | failed2, replay2 | 1 |
| complex_amp_restart.py | "$A" --failed=-1 | failed1, replay1 | 1 |
| complex_amp_sector.py | stall "$T" -0.5401 --mutate=tangent | tangent | 1 |
| complex_amp_sector.py | stall "$T" -0.5401 | hermite | 0 |
| complex_amp_sector.py | go 12 16 12 NEWFILE --seed="$A" --dx0=0.0125 --dxmax=0.0125 --maxpoints=5 --tmax=2400 | walk | 1 at the pilot limit |
| complex_amp_restart.py | "$O/walk.jsonl" 0.0125 --before=-1.551 | short-1.551 | 0 |
| complex_amp_restart.py | "$O/walk.jsonl" 0.0125 --before=-1.549 | short-1.549 | 0 |

The stall logs include the shell's priority warning. The priority was set
separately. The normal and mutated runs also wrote stall.csv.
The stall noise estimates differ in the last integration from the sprite's.
Both classify the same bands and give the same convergence verdicts.

## Lower band

Run poles.py and refine.py from this folder by absolute path with the working
directory set to solver/inner_stokes. The first uses the whole occupied rectangle.
Its Newton searches left the tile. The second subdivides it, follows the state
from the contour along the rectangle edges, and starts Newton on 1/Q at the
centers of occupied subcells. These scripts report observations. An exit of
zero means the search ran to completion.

| Target angle | Located candidates | Nearest sampled distance in units of r1 |
|---|---:|---:|
| -1.550483826795 | 3 | 0.00608 |
| -1.548400493462 | 4 | 0.00333 |

The counts describe the chosen paths to subcells. Nonreturn of the state
makes a winding alone insufficient for a count. The integrator failed at
the last pole evaluation after the step met the existing tolerance.
These are numerical candidates, with no certification of their number
or of an actual crossing of the contour.

## Matched targets

Each pair has the same target, contour and matching radius. The corrections
are the initial relative Newton steps. The old failure messages report the
last iteration and a rejected trial, so they need not match this table.

| Angle | Original arc length | Original first step | Short first step | Lower band, original / short |
|---|---:|---:|---:|---|
| -1.550483826795 | 0.100 | 4.386 | 5.00e-6 | occupied / clear |
| -1.548400493462 | 0.075 | 0.515 | 3.83e-7 | occupied / clear |

The short steps have arc length 0.0125. The upper band was clear in each
test. The Jacobian at the short predictions has condition number about
6e7, higher than at the failed predictions. The change in the guess
suffices to reach both points. This test does not exclude other folds.

Run compare.py from I363-s12-mac to compare the recorded targets and
evaluate the old Hermite predictions by divided differences, using the
same stored derivatives as the solver. The shift control pairs a failure
with the following point instead.

| Comparison | Exit | Largest target mismatch |
|---|---:|---:|
| compare.py | 0 | 1.78e-15 |
| compare.py --mutate=shift | 1 | 0.0125 |

## Proposed note for section 7.13

At both failed targets the original prediction puts the last radial leg
of the lower contour through an occupied band. Reducing the arc step
to 0.0125 clears the band at both predictions and reaches both roots
without changing the contour or matching radius. Five accepted points
extend sector 12 to arg −1.546317. The pilot stopped at its point limit.
The relative fit spread of S₁ stays near 2.4, so the extension gives no
bound on the circle. See I363-s12-mac, walk.log and compare.log.
