"""Analysis of a family run: per bin of p/N the root-number-weighted mean of a_p over all split primes, the part carried by the special primes, and the remainder, with standard errors (curves as independent units).
Statement: WB-0018.002 (Remark 2.3).
Run: python -I -B o55_family_analyze.py o55_cubic_family_300_900.json f3
Expected output: o55_cubic_family_analysis.txt
Written by Claude Opus 5.5 (Anthropic) at effort max, 29 November 2026."""
import collections
import json
import math
import sys

import numpy as np

r = json.load(open(sys.argv[1], encoding="utf-8"))
gk = sys.argv[2] if len(sys.argv) > 2 else None
cur = r["curves"]
BPO, LO = r["BPO"], r["LO"]
groups = collections.defaultdict(list)
for c in cur:
    groups[c.get(gk) if gk else "all"].append(c)
print("family %s: %d curves" % (sys.argv[1], len(cur)))
for wv in (1, -1):
    v = np.array([c["mn"] for c in cur if c["w"] == wv])
    print("  Mestre-Nagao sum, root number %+d: %d curves, mean %+.3f (s.e. %.3f)" % (wv, len(v), v.mean(), v.std(ddof=1) / math.sqrt(len(v))))
for g, cs in sorted(groups.items(), key=lambda kv: str(kv[0])):
    w = np.array([c["w"] for c in cs], dtype=float)
    S = np.array([c["S"] for c in cs])
    Cn = np.array([c["C"] for c in cs])
    Ssp = np.array([c["Ssp"] for c in cs])
    NB = S.shape[1]
    print("\n group %s = %s: %d curves (root number +1: %d)" % (gk, g, len(cs), int((w > 0).sum())))
    print("   p/N from    weighted mean (all)   s.e.   special part   remainder   s.e.  | even  odd")
    chi_rem = chi_all = 0.0
    nb = 0
    for bb in range(NB):
        use = Cn[:, bb] > 0
        if use.sum() < 0.8 * len(cs):
            continue
        tot = Cn[use, bb].sum()
        ws = w[use] * S[use, bb]
        wsp = w[use] * Ssp[use, bb]
        allm = ws.sum() / tot
        spm = wsp.sum() / tot
        rem = ws - wsp
        remm = rem.sum() / tot
        se_all = math.sqrt(((ws - allm * Cn[use, bb]) ** 2).sum()) / tot
        se_rem = math.sqrt(((rem - remm * Cn[use, bb]) ** 2).sum()) / tot
        ev = S[use & (w > 0), bb].sum() / max(Cn[use & (w > 0), bb].sum(), 1)
        od = S[use & (w < 0), bb].sum() / max(Cn[use & (w < 0), bb].sum(), 1)
        chi_rem += (remm / se_rem) ** 2
        chi_all += (allm / se_all) ** 2
        nb += 1
        print("   %8.4f      %+8.3f          %.3f    %+8.3f    %+8.3f    %.3f | %+7.2f %+7.2f" % (
            2.0 ** (LO + bb / BPO), allm, se_all, spm, remm, se_rem, ev, od))
    print("   chi^2 of zero: all %.0f, remainder %.0f, on %d bins" % (chi_all, chi_rem, nb))
