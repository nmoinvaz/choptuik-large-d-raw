| kernel | block wall s (9 calls: min / median / max) | dense wall s (min / median / max) | dense Jacobian entry s (min / median / max) | dense factorization entry s (median) | block cpu s (median) |
|---|---|---|---|---|---|
| v1153 | 0.793 / 0.821 / 0.858 | 0.967 / 0.992 / 1.007 | 0.729 / 0.739 / 0.762 | 0.181 | 7.58 |
| vmain | 0.881 / 0.909 / 0.990 | 1.050 / 1.075 / 1.130 | 0.807 / 0.832 / 0.891 | 0.182 | 8.47 |
| v1274 | 0.797 / 0.815 / 0.886 | 0.978 / 0.984 / 1.001 | 0.728 / 0.739 / 0.763 | 0.179 | 7.55 |

ratio to venv-1153 (medians): vmain: block wall 1.107, dense wall 1.084, dense Jacobian 1.126, block cpu 1.117; v1274: block wall 0.993, dense wall 0.992, dense Jacobian 0.999, block cpu 0.996
