| item | quoted | unit | stored json | unpatched run | patched run |
|---|---|---|---|---|---|
| smallest bound | 2.5e-10 | 1e-11 | 2.499e-10 ok | 2.153e-10 **FAIL** | 2.178e-10 **FAIL** |
| largest bound | 3.3e-10 | 1e-11 | 3.307e-10 ok | 2.702e-10 **FAIL** | 2.681e-10 **FAIL** |
| bound at 259.903, a > 0 | 2.8e-10 | 1e-11 | 2.794e-10 ok | 2.309e-10 **FAIL** | 2.29e-10 **FAIL** |
| bound at 259.903, a < 0 | 2.5e-10 | 1e-11 | 2.542e-10 ok | 2.188e-10 **FAIL** | 2.213e-10 **FAIL** |
| the chain's a over the bound | 1.3e+08 | 1e+07 | 1.253e+08 ok | 1.516e+08 **FAIL** | 1.529e+08 **FAIL** |
| the chain's fold: fits accepted | 0 | 1 | 0 ok | 0 ok | 0 ok |
| the chain's fold flagged | 1 | 1 | 1 ok | 1 ok | 1 ok |
| all bounds verified | 1 | 1 | 1 ok | 1 ok | 1 ok |
| flagged at 1.1x by D0 20 | 1 | 1 | 1 ok | 1 ok | 1 ok |
| the same three setters everywhere | 1 | 1 | 1 ok | 1 ok | 1 ok |
| a = 0 reproduces, largest difference | 5e-30 | 1e-30 | 4.848e-30 ok | 4.828e-30 ok | 3.864e-30 **FAIL** |
| shift over E, smallest | 1.6 | 0.1 | 1.63 ok | 1.401 **FAIL** | 1.208 **FAIL** |
| shift over E, largest | 2.5 | 0.1 | 2.517 ok | 2.712 **FAIL** | 2.527 ok |
| residual at 0.9x, smallest | 7.5 | 0.1 | 7.531 ok | 6.677 **FAIL** | 6.029 **FAIL** |
| residual at 0.9x, largest | 9 | 0.1 | 9.039 ok | 8.182 **FAIL** | 7.052 **FAIL** |
| real residual | 2.74 | 0.01 | 2.74 ok | 2.765 **FAIL** | 0.7211 **FAIL** |
| first change of any fit, smallest | 9e-11 | 1e-11 | 8.564e-11 ok | 6.378e-11 **FAIL** | 6.449e-11 **FAIL** |
| first change of any fit, largest | 2.3e-10 | 1e-11 | 2.348e-10 ok | 1.823e-10 **FAIL** | 1.781e-10 **FAIL** |
