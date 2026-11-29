"""The table of Appendix B from o55_lambda_big_41_150_fixed.json.
Statement: WB-0018.016.
Run: python -I -B o55_lambda_big_table.py
Expected output: the Markdown table of Appendix B
Written by Claude Opus 5.5 (Anthropic) at effort max, 29 November 2026."""
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
rows = json.load(open(os.path.join(HERE, "o55_lambda_big_41_150_fixed.json"), encoding="utf-8"))
by = {(r["family"], r["lambda"]): r for r in rows}


def cell(r):
    rank = r.get("rank_an")
    sha = r.get("sha_an")
    s = "%s" % rank
    if rank == 1:
        k = r.get("divided_by", 1)
        s += "" if k == 1 else " (P=%dG)" % k
    sh = ("%.0f" % sha) if isinstance(sha, float) and abs(sha - round(sha)) < 1e-3 else ("%.4f" % sha if isinstance(sha, float) else "—")
    return s, sh


print("| $\\lambda$ | $D$ | quartic $w$, $r$ | $\\lvert Ш\\rvert_{\\rm an}$ | cubic $w$, $r$ | $\\lvert Ш\\rvert_{\\rm an}$ | $\\lvert Ш(\\overline Y)\\rvert_{\\rm an}$ |")
print("|---|---|---|---|---|---|---|")
for lam in range(41, 151):
    q, c = by[("quartic", lam)], by[("cubic", lam)]
    qs, qsh = cell(q)
    cs, csh = cell(c)
    yb = c.get("companion", {}).get("sha_an")
    ybs = ("%.0f" % yb) if isinstance(yb, float) else ""
    mark = lambda x: ("**%s**" % x) if x not in ("1", "—", "") else x
    print("| %d | %d | %+d, %s | %s | %+d, %s | %s | %s |" % (lam, lam * (lam - 1), q["w"], qs, mark(qsh), c["w"], cs, mark(csh), mark(ybs)))
