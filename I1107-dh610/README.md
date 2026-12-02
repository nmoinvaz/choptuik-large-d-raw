# I1107-dh610: form S at negative n (#1107), the runs on dh610

Machine: dh610 (Fedora 45, i7-12700), at most 4 threads at nice 10. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1107

The scripts are in `hp/i1107/` of the branch `wip/i1107-negn` of choptuik-large-d; each CSV row names the commit it
ran on. The Mac's runs, the step 1 checks and the bars are in `I1107-mac/`.

## step2/

`planted.csv` (bars 1-2, rerun after the corrector's change at cfc675f5; logs in `planted/`): Bratu's fold and the pole
control, each also judged by the other's criteria, which must FAIL (exit 1).

`run_pos16.sh` starts the e > 0 marches at M 16, jP 11 and jP 9 (amendment 2), into `march16j11/` and `march16j9/`.
