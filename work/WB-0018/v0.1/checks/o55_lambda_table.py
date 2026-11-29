"""The table of Appendix A from o55_lambda_rule_2_40.json, o55_lambda_rule_extra.json and o55_lambda_rule_extra2.json.
Statement: WB-0018.016.
Run: python -I -B o55_lambda_table.py
Expected output: the Markdown table of Appendix A
Written by Claude Opus 5.5 (Anthropic) at effort max, 29 November 2026."""
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
main = json.load(open(os.path.join(HERE, "o55_lambda_rule_2_40.json"), encoding="utf-8"))
ex = json.load(open(os.path.join(HERE, "o55_lambda_rule_extra.json"), encoding="utf-8"))
ex2p = os.path.join(HERE, "o55_lambda_rule_extra2.json")
ex2 = json.load(open(ex2p, encoding="utf-8")) if os.path.exists(ex2p) else {}

rows = {}
for r in main["rows"]:
    rows[(r["lambda"], r["family"])] = r


def fmt(v, n=6):
    return ("%." + str(n) + "f") % v if isinstance(v, (int, float)) else str(v)


print("| $\\lambda$ | $D$ | quartic: $N$, $w$, $r$, $L^{(r)}/r!$, $P$ | $\\lvert Ш\\rvert_{\\rm an}$ | cubic: $N$, $w$, $r$, $L^{(r)}/r!$, $P$ | $\\lvert Ш\\rvert_{\\rm an}$ |")
print("|---|---|---|---|---|---|")
for lam in range(2, 41):
    cells = []
    for fam in ("quartic", "cubic"):
        r = rows[(lam, fam)]
        key = "%s_%d" % (fam, lam)
        rank = r["rank_an"]
        Lr = r["Lr"]
        sha = r.get("sha_an_with_G", r.get("sha_an_with_P_Q", r.get("sha_an")))
        note = ""
        if key in ex:
            e = ex[key]
            if e["rank_assumed"] == 3:
                rank, Lr = 3, e["L3s"]
            sha = e.get("sha_an", sha)
            if sha is None:
                note = " (no full basis found)"
        if fam == "cubic" and str(lam) in ex2:
            e2 = ex2[str(lam)]
            if e2.get("sha_an") is not None:
                sha = e2["sha_an"]
                note = " (basis via the companion)"
            elif sha is None:
                note = " (no full basis found)"
        if r.get("point_torsion"):
            pdesc = "torsion"
        else:
            k = r.get("divided_by", 1)
            pdesc = "$P$ generates" if (rank == 1 and k == 1) else ("$P = %dG$" % k if k != 1 else "$P$ primitive")
        cells.append("%d, %+d, %s, %s, %s" % (r["N"], r["w"], rank, fmt(Lr, 6), pdesc))
        cells.append((fmt(sha, 4) if isinstance(sha, float) else "—") + note)
    print("| %d | %d | %s | %s | %s | %s |" % (lam, lam * (lam - 1), cells[0], cells[1], cells[2], cells[3]))
