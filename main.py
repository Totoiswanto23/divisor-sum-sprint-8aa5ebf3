import os, math

# Primes below 1000 for cheap trial division (strips smooth factors).
_s = bytearray(b"\x01") * 1000
for _p in range(2, 32):
    if _s[_p]:
        _s[_p * _p:1000:_p] = b"\x00" * len(range(_p * _p, 1000, _p))
P = [p for p in range(2, 1000) if _s[p]]
# Deterministic Miller-Rabin bases, exact for n < 2^64 (Sinclair set).
B = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def prime(n):
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in B:
        if a % n == 0:
            continue
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def rho(n):
    # Pollard-Brent, gcd batched every 128 steps; restart with next c
    # if a batch collapses to g == n and backtracking also fails.
    gcd = math.gcd
    c = 1
    while True:
        y, r, q, g = 2, 1, 1, 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r:
                ys = y
                lim = 128 if r - k > 128 else r - k
                for _ in range(lim):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                if g != 1:
                    break
                k += 128
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g < n:
            return g
        c += 1


def fac(n):
    # Iterative factorisation: trial division, Miller-Rabin, Pollard-Brent.
    f, stack = [], [n]
    while stack:
        n = stack.pop()
        for p in P:
            while n % p == 0:
                f.append(p)
                n //= p
        if n == 1:
            continue
        if prime(n):
            f.append(n)
        else:
            # Perfect square (e.g. p**2, p**4): split via isqrt instead
            # of Pollard-Brent, which needs ~sqrt(p) steps on p**2.
            r = math.isqrt(n)
            if r * r == n:
                stack.append(r)
                stack.append(r)
            else:
                d = rho(n)
                stack.append(d)
                stack.append(n // d)
    return f


def sigma(n):
    f = fac(n)
    return math.prod((p ** (f.count(p) + 1) - 1) // (p - 1) for p in set(f))


i = os.getenv("MAKEFUN_INPUT_DIR", "/input")
o = os.getenv("MAKEFUN_OUTPUT_DIR", "/output")
for name in os.listdir(i):
    if name.endswith(".in"):
        d = open(i + "/" + name).read().split()
        nums = list(map(int, d[1:1 + int(d[0])]))
        cache = {n: sigma(n) for n in set(nums)}
        open(o + "/" + name[:-3] + ".out", "w").write(
            "\n".join(str(cache[n]) for n in nums) + "\n")
