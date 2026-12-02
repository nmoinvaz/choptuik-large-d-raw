# I1087-mac: #1087's comparisons of the held chains' Delta with the ladder fit, made on the Mac
Machine: the Mac (Apple silicon laptop, t5n's session), Python 3.14.7, mpmath 1.3.0. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1087

Scripts: `hp/i1087/predict.py` (blob 686ac798) and `hp/i1087/chain_vs_ladder.py` (blob dc6ec7c0) of choptuik-large-d branch
`wip/i1087-1080` 597bc447, with `hp/ladder_fit.py` (blob 3da47744), on the 21 records of `I1098-mac-a/ladder_records`.

- `predict/pred_chain.*`: the prediction at the chain's base D 263.598712891785983761239187117553228745236992836 (20 seeds).
- `predict/pred_ks3b.*`: at 20 of ks_chain3b's points, D 250.11-263.60 (3 seeds).
- `predict/pred_i603.*`: at 37 of delta_all.csv's chain_fit rows (I603-win2 chain), D 250.17-259.90 (3 seeds).
- `chain/ks_chain3b_legs_anm_run.jsonl`: the anm_run.jsonl records of every ks_chain3b leg (I966-dh370, read from the raw
  repository's origin/main bb9c2fa2), concatenated.
- `chain/chain_vs_ladder.csv`: each matched point's Delta_chain, Delta_pred, E and chain - pred (and delta_all's err).

    cd hp && python3 i1087/predict.py RAW/I1098-mac-a/ladder_records --targets=D1,D2,... --seeds=3 --out=PREFIX
    cd hp && python3 i1087/chain_vs_ladder.py PREFIX.csv LEGS.jsonl --label ks_chain3b --out chain_vs_ladder.csv
    cd hp && python3 i1087/chain_vs_ladder.py PREFIX.csv data/delta_all.csv --label I603-win2 --out chain_vs_ladder.csv
