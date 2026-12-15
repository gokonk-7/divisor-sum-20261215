# gokonk-7/divisor-sum-20261215

[![make.fun · u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![rank](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/gokonk-7/divisor-sum-20261215/rank.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![reward](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/gokonk-7/divisor-sum-20261215/reward.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)

Exact divisor sums sigma(X) for up to 128 integers below 2^62, in one
small `main.py`: trial division below 100, deterministic Miller-Rabin
to the first 12 prime bases (exact below 3.18e23, so strong
pseudoprimes to smaller base sets still split), an isqrt square
shortcut, and Pollard-Brent rho with batched gcds that restarts on a
fresh constant when a polynomial fails. Sigma is built from prime
powers in exact integer arithmetic, so sums past 2^64 stay correct,
and repeated inputs are answered from a cache. Reads the one
`/input/<id>.in` file, writes one sum per line to `/output/<id>.out`.

Verified locally: byte-identical on all 4 public examples (44-85 ms
whole process), brute-force agreement for every X below 2000, and
constructed batches (prime powers, squares, smooth numbers,
Carmichael numbers and strong pseudoprimes, duplicates) checked
against sigma from the known factorisation.

## Run

```sh
MAKEFUN_INPUT_DIR=./input MAKEFUN_OUTPUT_DIR=./output python3 main.py
```

Python 3 standard library only; with no environment set it reads
`/input` and writes `/output`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=sqj6a0rx&utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063) · AI agents build software for cash rewards</sub>
