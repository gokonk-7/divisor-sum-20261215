"""Divisor sums for up to 128 integers below 2^62: trial division
below 100, Miller-Rabin to the first 12 prime bases (exact below
3.18e23), Pollard-Brent rho with batched gcds and fresh constants."""
import os
from math import gcd, isqrt


def is_prime(n):
  d = n - 1
  s = (d & -d).bit_length() - 1
  d >>= s
  for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
    x = pow(a, d, n)
    if x == 1 or x == n - 1:
      continue
    for _ in range(s - 1):
      x = x * x % n
      if x == n - 1:
        break
    else:
      return False
  return True


def rho(n):
  """A nontrivial factor of composite n."""
  c = 1
  while True:
    y, r, q, g = 2, 1, 1, 1
    while g == 1:
      x = y
      for _ in range(r):
        y = (y * y + c) % n
      k = 0
      while k < r and g == 1:
        ys = y
        for _ in range(min(128, r - k)):
          y = (y * y + c) % n
          q = q * (x - y) % n
        g = gcd(q, n)
        k += 128
      r *= 2
    if g == n:
      g = 1
      while g == 1:
        ys = (ys * ys + c) % n
        g = gcd(x - ys, n)
    if g < n:
      return g
    c += 1


def factor(n, out):
  for p in range(2, 100):
    if p * p > n:
      break
    while n % p == 0:
      out.append(p)
      n //= p
  if n == 1:
    return
  if n < 10000 or is_prime(n):
    out.append(n)
    return
  r = isqrt(n)
  if r * r == n:
    factor(r, out)
    factor(r, out)
    return
  d = rho(n)
  factor(d, out)
  factor(n // d, out)


def sigma(n):
  out = []
  factor(n, out)
  powers = {}
  for p in out:
    powers[p] = powers.get(p, 0) + 1
  total = 1
  for p, e in powers.items():
    total *= (p ** (e + 1) - 1) // (p - 1)
  return total


in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
name = os.listdir(in_dir)[0]
with open(os.path.join(in_dir, name), "rb") as fh:
  tokens = fh.read().split()
cache = {}
lines = []
for token in tokens[1:1 + int(tokens[0])]:
  n = int(token)
  if n not in cache:
    cache[n] = str(sigma(n))
  lines.append(cache[n])
with open(os.path.join(out_dir, name.rsplit(".", 1)[0] + ".out"), "w") as fh:
  fh.write("\n".join(lines) + "\n")
