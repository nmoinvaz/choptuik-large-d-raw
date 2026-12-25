# I1328-large-dh610: the RT shooting solver at large D, Newton without the weak directions

Machine: dh610-fedora (Linux, x86-64), 4 threads. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1328
Code: branch wip/i1328-rt-large-d, solver/rt/shoot (rtshoot). The binary's letter in a log's first line is the build.

- `log/cut_NAME.log`: the solve NAME, its command on the first line, `rc` its exit code; `log/sig1.log` the singular values;
  `log/dirs_NAME.csv` the weak directions at the solution.
- `st/`: states of rtshoot (text, f64 bit patterns); `jobs/N.sh`: the queue of runs.
- `forecast.md`: forecasts and scores; `progress.md`: dated lines.
