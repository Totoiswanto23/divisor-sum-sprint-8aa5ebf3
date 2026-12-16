# Divisor Sum Sprint: Fastest Python

![make.fun](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3.svg)
![rank](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/Totoiswanto23/divisor-sum-sprint-8aa5ebf3/rank.svg)
![reward](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/Totoiswanto23/divisor-sum-sprint-8aa5ebf3/reward.svg)

Exact sum-of-divisors sigma(X) for up to 128 integers X below 2^62.
Factorisation: small-prime trial division, deterministic Miller-Rabin
(exact below 2^64), and Pollard-Brent with batched gcd. Duplicate
inputs are answered from a cache.

Reads `/input/<id>.in` (or `$MAKEFUN_INPUT_DIR`) — first line N, then
N integers — and writes one sigma per line to `/output/<id>.out`
(or `$MAKEFUN_OUTPUT_DIR`).

## Run

```bash
python3 main.py
```

## Bounty

[Divisor Sum Sprint: Fastest Python on make.fun](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3?utm_source=github&utm_medium=readme&utm_campaign=divisor-sum-sprint-8aa5ebf3)

---
Built for make.fun — join with ref=r011v8ch: https://make.fun/?ref=r011v8ch
