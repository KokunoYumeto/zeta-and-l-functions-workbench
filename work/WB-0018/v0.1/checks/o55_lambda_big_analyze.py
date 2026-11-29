"""Merges the three runs of o55_lambda_big.py (lambda = 41..105, 106..131, 132..150) into one file and summarizes them.
Statement: WB-0018.016.
Run: python -I -B o55_lambda_big_analyze.py
Expected output: o55_lambda_big_analyze_out.txt and o55_lambda_big_41_150.json
Written by Claude Opus 5.5 (Anthropic) at effort max, 29 November 2026."""
import collections
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
rows = []
for f in ("o55_lambda_big_41_105.json", "o55_lambda_big_106_131.json", "o55_lambda_big_132_150.json"):
    rows += json.load(open(os.path.join(HERE, f), encoding="utf-8"))
rows.sort(key=lambda r: (r["lambda"], r["family"]))
json.dump(rows, open(os.path.join(HERE, "o55_lambda_big_41_150.json"), "w", encoding="utf-8"), indent=1)
print("curves:", len(rows), " errors:", [(r["family"], r["lambda"], r["error"]) for r in rows if "error" in r])
ranks = collections.Counter((r["family"], str(r.get("rank_an"))) for r in rows)
print("ranks:", dict(sorted(ranks.items())))
nobasis = [(r["family"], r["lambda"], r["D"], r["rank_an"], r.get("points_found")) for r in rows if r.get("rank_an") in (2, 3) and r.get("sha_an") is None]
print("rank 2/3 without a basis:", nobasis)
odd = []
for r in rows:
    s = r.get("sha_an")
    if isinstance(s, float) and abs(s - 1) > 0.01:
        odd.append(r)
print("Sha_an != 1:")
for r in odd:
    lam, D = r["lambda"], r["D"]
    comp = r.get("companion", {}).get("sha_an")
    print("  %-7s lambda=%3d D=%6d = %s  lambda-1=%d  N=%d w=%+d r=%s Sha=%.6f  P=%sG sat=%s  Sha(Ybar)=%s" % (
        r["family"], lam, D, factor(D) if False else "", lam - 1, r["N"], r["w"], r["rank_an"], r["sha_an"],
        r.get("divided_by"), r.get("sieve_saturated"), ("%.4f" % comp) if isinstance(comp, float) else comp))
comp_odd = [(r["lambda"], r["D"], r["companion"].get("sha_an")) for r in rows
            if r["family"] == "cubic" and isinstance(r.get("companion", {}).get("sha_an"), float) and abs(r["companion"]["sha_an"] - 1) > 0.01]
print("cubic companions Ybar with Sha_an != 1:", comp_odd)
comp_missing = [(r["lambda"], r["D"]) for r in rows if r["family"] == "cubic" and r.get("rank_an") in (0, 1) and r.get("companion", {}).get("sha_an") is None]
print("cubic companions without a generator:", comp_missing)
divs = [(r["family"], r["lambda"], r["divided_by"]) for r in rows if r.get("divided_by", 1) != 1]
print("P = kG with k > 1:", divs)
unsat = [(r["family"], r["lambda"], r.get("sieve_saturated")) for r in rows if r.get("rank_an") == 1 and len(r.get("sieve_saturated", [])) < 7]
print("rank 1 with sieve saturation incomplete (5..23):", unsat)
