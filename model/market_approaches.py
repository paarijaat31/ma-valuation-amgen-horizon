"""
market_approaches.py — trading comparables and precedent transactions.

The critical distinction between the two, which drives how the football field is read:

  TRADING COMPS give a MINORITY / standalone value. They tell you what one share of
  Horizon is worth to a passive public investor. They contain NO control premium and NO
  synergies. An acquirer will essentially never pay a trading-comps value.

  PRECEDENT TRANSACTIONS give a CONTROL value. The multiples paid already embed the
  control premium, the buyer's synergies and whatever competitive tension existed in
  each process. This is the right benchmark for a takeover price.

Reading the deal price against the trading-comps range and concluding "expensive" would
therefore be a category error. The memo makes this point explicitly.
"""
from __future__ import annotations

from . import inputs as I
from .dcf import equity_to_per_share


def _stat(d, key):
    return d["statistics"][key]


def trading_comps_valuation():
    """Apply the comp set's multiples to Horizon's own LTM financials.

    CONSISTENCY RULE: the comp multiples were built on GAAP operating income + D&A
    (see trading_comps.json `ebitda_basis`). Horizon's LTM EBITDA must be struck on the
    SAME basis — $1,064.7mm — not on its company-reported adjusted EBITDA of $1,429.1mm.
    Applying a GAAP-basis multiple to an adjusted-basis metric would inflate the answer
    by ~34%. The adjusted-basis result is computed too, but only as a clearly-labelled
    memo line, never as the headline.
    """
    c = I.COMPS
    t = c["target_hznp"]["at_2022-12-09"]
    nd = I.NetDebt.value

    ltm_rev = t["ltm_revenue"]
    ltm_ebitda_gaap = t["ltm_ebitda"]
    ltm_ebitda_adj = t["ltm_adjusted_ebitda_company"]
    ltm_eps = t["ltm_diluted_eps"]
    ltm_eps_ng = t["ltm_nongaap_diluted_eps"]

    out = {"basis": {"ltm_revenue": ltm_rev, "ltm_ebitda_gaap": ltm_ebitda_gaap,
                     "ltm_ebitda_adjusted": ltm_ebitda_adj,
                     "ltm_eps_gaap": ltm_eps, "ltm_eps_nongaap": ltm_eps_ng,
                     "net_debt": nd},
           "methods": {}}

    def ev_method(name, multiple_stats, metric, note):
        rows = {}
        for pt in ("p25", "median", "p75"):
            m = multiple_stats[pt]
            ev = m * metric
            ps = equity_to_per_share(ev - nd)
            rows[pt] = {"multiple": m, "ev": ev, "equity": ev - nd,
                        "per_share": ps["per_share"]}
        out["methods"][name] = {"rows": rows, "n": multiple_stats["n"],
                                "excluded": multiple_stats.get("excluded", []),
                                "note": note,
                                "range": (rows["p25"]["per_share"], rows["p75"]["per_share"])}

    def pe_method(name, multiple_stats, eps, note):
        rows = {}
        for pt in ("p25", "median", "p75"):
            m = multiple_stats[pt]
            rows[pt] = {"multiple": m, "per_share": m * eps}
        out["methods"][name] = {"rows": rows, "n": multiple_stats["n"],
                                "excluded": multiple_stats.get("excluded", []),
                                "note": note,
                                "range": (rows["p25"]["per_share"], rows["p75"]["per_share"])}

    ev_method("EV/LTM Revenue", _stat(c, "ev_revenue"), ltm_rev,
              "Full 6-company set; no exclusions needed.")

    # EV/EBITDA: use the ex-sub-scale statistic. BMRN (87x) and NBIX (83x) have EBITDA so
    # depressed by heavy R&D that their multiples are arithmetically real but
    # economically meaningless; leaving them in drags the mean to 39x.
    ev_method("EV/LTM EBITDA", _stat(c, "ev_ebitda_ex_subscale"), ltm_ebitda_gaap,
              "Ex BMRN and NBIX, whose >80x multiples reflect sub-scale EBITDA, not value. "
              "Applied to Horizon's GAAP-basis LTM EBITDA of $1,064.7mm to match the "
              "basis on which the comp multiples were built.")

    pe_method("P/E (GAAP)", _stat(c, "pe"), ltm_eps,
              "WEAK: n=3 after excluding loss-making or near-zero-EPS names. Indicative only.")
    pe_method("P/E (non-GAAP)", _stat(c, "pe_nongaap"), ltm_eps_ng,
              "n=4. Non-GAAP definitions are not uniform across issuers; treat as indicative.")

    # Memo line only — deliberately not part of the headline range.
    adj = _stat(c, "ev_ebitda_ex_subscale")["median"] * ltm_ebitda_adj
    out["memo_adjusted_ebitda_crosscheck"] = {
        "multiple": _stat(c, "ev_ebitda_ex_subscale")["median"],
        "metric": ltm_ebitda_adj,
        "per_share": equity_to_per_share(adj - nd)["per_share"],
        "warning": "BASIS MISMATCH — a GAAP-basis comp multiple on an adjusted-basis "
                   "metric. Shown to size the distortion, not used in the range."}

    # Headline range: the two EV-based methods, which are the defensible ones. The P/E
    # methods are reported but excluded from the range because n=3/n=4 with
    # non-comparable definitions is too thin to anchor a valuation.
    lo = min(out["methods"]["EV/LTM Revenue"]["range"][0],
             out["methods"]["EV/LTM EBITDA"]["range"][0])
    hi = max(out["methods"]["EV/LTM Revenue"]["range"][1],
             out["methods"]["EV/LTM EBITDA"]["range"][1])
    out["headline_range"] = (lo, hi)
    out["headline_basis"] = ("p25-p75 of EV/LTM Revenue and EV/LTM EBITDA. P/E methods "
                             "reported but excluded from the range (n too small).")
    out["control_premium_warning"] = (
        "This is a MINORITY/standalone range. It excludes any control premium and any "
        "synergies, and is therefore NOT the benchmark for judging a takeover price.")
    return out


def precedent_transactions_valuation():
    """Apply precedent-transaction multiples to Horizon's LTM financials.

    Returns None if the precedent dataset has not been produced yet.
    """
    if I.PRECEDENTS is None:
        return None
    p = I.PRECEDENTS
    t = I.COMPS["target_hznp"]["at_2022-12-09"]
    nd = I.NetDebt.value
    ltm_rev, ltm_ebitda = t["ltm_revenue"], t["ltm_ebitda"]

    out = {"basis": {"ltm_revenue": ltm_rev, "ltm_ebitda_gaap": ltm_ebitda,
                     "net_debt": nd},
           "methods": {}, "n_transactions": len(p.get("transactions", []))}

    stats = p.get("statistics", {})

    # Prefer the ANALYTICALLY CORRECT statistic over the raw one where the dataset
    # supplies both:
    #  - ev_revenue_commercial_scale_only excludes GW (13.8x) and Global Blood (23.0x),
    #    which were early-commercial, pipeline-weighted stories. Horizon had $3.6bn of
    #    net sales and positive EBITDA; reading a 23x revenue multiple across to it would
    #    be indefensible.
    #  - ev_ebitda_ex_impairment adds back the one-off impairments that sit inside the
    #    LTM window. Alexion's raw 43.9x is an artefact of a single $2,053mm Q2-2020
    #    intangible write-down, not a multiple any buyer actually paid.
    # Both refinements are disclosed in the memo rather than applied silently.
    preferred = {"ev_revenue": "ev_revenue_commercial_scale_only",
                 "ev_ebitda": "ev_ebitda_ex_impairment"}

    for key, metric, label in (("ev_revenue", ltm_rev, "EV/LTM Revenue (precedents)"),
                               ("ev_ebitda", ltm_ebitda, "EV/LTM EBITDA (precedents)")):
        s = stats.get(preferred[key]) or stats.get(key)
        if not s:
            continue
        used_refined = bool(stats.get(preferred[key]))
        rows = {}
        for pt in ("p25", "median", "p75"):
            if s.get(pt) is None:
                continue
            m = s[pt]
            ev = m * metric
            rows[pt] = {"multiple": m, "ev": ev, "equity": ev - nd,
                        "per_share": equity_to_per_share(ev - nd)["per_share"]}
        if rows:
            pts = [v["per_share"] for v in rows.values()]
            out["methods"][label] = {"rows": rows, "n": s.get("n"),
                                     "excluded": s.get("excluded", []),
                                     "statistic_used": preferred[key] if used_refined else key,
                                     "note": s.get("note"),
                                     "range": (min(pts), max(pts))}

    # Premium-paid approach: apply the precedent premium range to Horizon's UNAFFECTED
    # price. This is the purest control-value read and needs no financial metric at all.
    prem = stats.get("premium_unaffected")
    if prem and prem.get("p25") is not None:
        rows = {pt: {"premium": prem[pt],
                     "per_share": I.Deal.unaffected_price * (1.0 + prem[pt])}
                for pt in ("p25", "median", "p75") if prem.get(pt) is not None}
        pts = [v["per_share"] for v in rows.values()]
        out["methods"]["Premium paid to unaffected price"] = {
            "rows": rows, "n": prem.get("n"), "range": (min(pts), max(pts)),
            "note": f"Applied to Horizon's unaffected close of ${I.Deal.unaffected_price:.2f} "
                    f"on {I.Deal.unaffected_date}."}

    if out["methods"]:
        los = [m["range"][0] for m in out["methods"].values()]
        his = [m["range"][1] for m in out["methods"].values()]
        out["headline_range"] = (min(los), max(his))
    out["control_value_note"] = (
        "These multiples ALREADY embed control premia and buyer synergies. This is the "
        "correct benchmark against which to judge the $116.50 paid.")
    return out
