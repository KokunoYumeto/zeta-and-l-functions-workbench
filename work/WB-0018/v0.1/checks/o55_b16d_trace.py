"""The point-count identity over P^1(F_p) on the S6 surface, the fibre at infinity included.
Statement: WB-0018.023.
Run: python -I -B o55_b16d_trace.py
Expected output: o55_b16d_trace_out.txt
Written by Claude Opus 5.5 (Anthropic) at effort max, 29 November 2026."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import o55_ec as E  # noqa: E402

ok = tot = 0
rows = []
for p in [q for q in E.primes_upto(200).tolist() if q > 5]:
    s = 0
    for j in range(p):
        u = 4 * (1728 - j)
        A = (27 ** 3 * j ** 3 * u) % p
        B = (27 ** 4 * j ** 4 * u * u) % p
        s += E.ap_brute((0, 0, 0, A, B), p)
    ainf = E.ap_brute((0, 0, 0, (-4 * 27 ** 3) % p, (16 * 27 ** 4) % p), p)
    tot += 1
    ok += int(s + ainf == -p)
    rows.append((p, s, ainf))
print("S6 surface: sum over P^1(F_p) of a_t = -p at %d of %d primes 7 <= p < 200" % (ok, tot))
print("first rows (p, sum over F_p, a_infinity):", rows[:8])
