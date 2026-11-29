"""Search for rational points with |V|, |W| <= 3000 on U^3 - 3V^3 + 290W^3 = 0, a twin of x^3 + y^3 = 870 (none must exist).
Statement: WB-0018.014.
Run: python -I -B o55_lambda30_nopoint.py
Expected output: o55_lambda30_nopoint_out.txt
Written by Claude Opus 5.5 (Anthropic) at effort max, 29 November 2026."""
import numpy as np
B = 3000
hits = []
W = np.arange(-B, B + 1, dtype=np.int64)
for V in range(-B, B + 1):
    s = 3 * V ** 3 - 290 * W ** 3
    u = np.rint(np.cbrt(s.astype(np.float64))).astype(np.int64)
    ok = np.nonzero(u ** 3 == s)[0]
    for i in ok.tolist():
        if not (V == 0 and W[i] == 0):
            hits.append((int(u[i]), V, int(W[i])))
print("points with |V|, |W| <= %d: %s" % (B, hits[:10]))
