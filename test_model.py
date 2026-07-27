#!/usr/bin/env python
"""
test_model.py — internal consistency checks.

These do not test whether the valuation is *right* (no test can). They test that the
model is internally coherent: that identities hold, that stated reconciliations actually
reconcile, and that the share-count build ties to the figure in the filing.
Run with: python test_model.py
"""
from model import inputs as I, wacc as W, dcf as D, accretion as X

results = []


def chk(name, cond, detail=""):
    results.append((name, bool(cond), detail))


def main():
    # The share-count build must reproduce the Rule 2.7 announcement exactly. This is the
    # single best external check available: if the TSM is wrong, this fails loudly.
    fd = I.fully_diluted_shares(116.50)
    chk("TSM share count ties to Rule 2.7", abs(fd * 1e6 - 238_973_649) < 100,
        f"{fd*1e6:,.0f} vs 238,973,649")
    chk("Implied equity value ties to $27,840.4mm", abs(fd * 116.50 - 27840.4) < 1.0)

    w = W.build()["wacc"]
    b = D.run(w)
    for k in ("perpetuity", "exit_multiple_method"):
        m = b[k]
        chk(f"{k}: EV - net debt = equity", abs((m["ev"] - b["net_debt"]) - m["equity_value"]) < 1e-6)
        chk(f"{k}: equity / FD shares = per share", abs(m["equity_value"] / m["fd_shares"] - m["per_share"]) < 1e-6)
        chk(f"{k}: PV explicit + PV TV = EV", abs(b["pv_explicit"] + m["pv_tv"] - m["ev"]) < 1e-6)

    # The two terminal methods claim to reconcile. Prove it round-trips both directions.
    g = b["reconciliation"]["implied_perpetuity_growth_from_exit_multiple"]
    chk("implied g reproduces the exit-multiple TV",
        abs(b["ufcf"][-1] * (1 + g) / (w - g) - b["exit_multiple_method"]["tv"]) < 1e-3)
    mm = b["reconciliation"]["implied_exit_multiple_from_perpetuity"]
    chk("implied multiple reproduces the perpetuity TV",
        abs(mm * b["terminal_ebitda_derived"] - b["perpetuity"]["tv"]) < 1e-3)

    su = X.sources_and_uses()
    chk("sources = uses", abs(su["total_sources"] - su["total_uses"]) < 1e-6)

    for basis in ("nongaap", "gaap"):
        for y in (2024, 2025):
            a = X.run_year(y, basis=basis)
            chk(f"{basis} FY{y}: PF EPS = PF NI / PF shares",
                abs(a["pro_forma"]["net_income"] / a["pro_forma"]["shares"] - a["pro_forma"]["eps"]) < 1e-9)
            chk(f"{basis} FY{y}: accretion = PF EPS - standalone EPS",
                abs((a["pro_forma"]["eps"] - a["standalone"]["eps"]) - a["accretion"]["dollars"]) < 1e-9)
            comp = (a["standalone"]["net_income"] + a["target"]["net_income"]
                    + a["synergies"]["after_tax"] - a["financing"]["after_tax"]
                    - (a["gaap_charges"]["after_tax"] if a["gaap_charges"] else 0))
            chk(f"{basis} FY{y}: PF NI = sum of components",
                abs(comp - a["pro_forma"]["net_income"]) < 1e-6)

    i = X.incremental_interest(2024)
    chk("incremental interest = notes + term loan",
        abs(i["notes_interest"] + i["term_loan_interest"] - i["total"]) < 1e-9)
    chk("notes interest = principal x weighted coupon",
        abs(24000 * 0.054187 - i["notes_interest"]) < 1e-6)

    for name, passed, detail in results:
        print(f"{'PASS' if passed else 'FAIL'}  {name}  {detail}")
    n = sum(p for _, p, _ in results)
    print(f"\n{n}/{len(results)} checks passed")
    return 0 if n == len(results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
