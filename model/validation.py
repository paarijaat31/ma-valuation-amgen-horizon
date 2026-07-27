"""
validation.py — back-test the model against what actually happened.

Two independent reality checks:

  1. PRO FORMA vs ACTUAL. The accretion model was built entirely from pre-deal inputs:
     Amgen's FY2023 guidance issued 2023-01-31 (which excluded Horizon), Horizon's own
     management projections from the proxy, and the financing terms in the 424B2. None
     of it used post-close data. Amgen's ACTUAL FY2024 results are therefore an
     out-of-sample test of whether the pro forma construction was sound.

  2. VALUATION vs PRICE PAID. Where the $116.50 fell against each method's range.

A valuation memo that never checks itself against the outturn is an exercise. This is
the part that makes the model credible rather than theoretical.
"""
from __future__ import annotations

from . import inputs as I
from . import accretion as X


def proforma_vs_actual():
    """Compare the FY2024 pro forma against Amgen's reported FY2024."""
    a_is = I.AMGN["income_statement"]
    actual = a_is.get("FY2024", {})

    pf_gaap = X.run_year(2024, basis="gaap")
    pf_ng = X.run_year(2024, basis="nongaap")

    rows = []

    def add(label, modelled, actual_v, note=""):
        if actual_v in (None, 0) or modelled is None:
            rows.append({"metric": label, "modelled": modelled, "actual": actual_v,
                         "diff_pct": None, "note": note})
        else:
            rows.append({"metric": label, "modelled": modelled, "actual": actual_v,
                         "diff_pct": modelled / actual_v - 1.0, "note": note})

    add("FY2024 total revenue ($mm)", pf_gaap["pro_forma"]["revenue"],
        actual.get("total_revenues"),
        "Pro forma = Amgen FY2023 guidance midpoint grown 3% + Horizon management's "
        "own 2024 projection of $5,128mm.")
    add("FY2024 GAAP diluted EPS", pf_gaap["pro_forma"]["eps"],
        I.AMGN["share_data"]["gaap_diluted_eps"].get("FY2024"),
        "Tests whether the purchase-accounting drag was sized correctly.")
    add("FY2024 non-GAAP diluted EPS", pf_ng["pro_forma"]["eps"],
        I.AMGN["share_data"]["non_gaap_diluted_eps_as_reported"].get("FY2024"),
        "Tests the accretion claim on Amgen's own guidance metric.")
    add("FY2024 diluted shares (mm)", pf_gaap["pro_forma"]["shares"],
        I.AMGN["share_data"]["diluted_waso_millions"].get("FY2024"),
        "All-cash deal, so essentially no share issuance.")
    add("FY2024 interest expense, net ($mm)", None,
        abs(actual.get("interest_expense_net")) if actual.get("interest_expense_net") else None,
        "Amgen consolidated, not directly comparable to the incremental-only figure "
        f"of ${X.incremental_interest(2024)['total']:,.0f}mm modelled here.")
    return {"rows": rows,
            "modelled_incremental_interest": X.incremental_interest(2024)["total"]}


def price_vs_ranges(dcf_range, comps_range, precedent_range=None,
                    comps_detail=None, precedent_detail=None):
    """Where did $116.50 fall in each method's range?"""
    price = I.Deal.offer_per_share
    out = {"deal_price": price,
           "unaffected_price": I.Deal.unaffected_price,
           "last_pre_announcement_price": I.Deal.last_pre_ann_price,
           "premium_unaffected": I.Deal.premium_unaffected,
           "premium_1day": I.Deal.premium_1day,
           "methods": {}}

    def place(name, rng, kind):
        if rng is None:
            return
        lo, hi = rng
        if price < lo:
            pos, pct = "BELOW the range", None
        elif price > hi:
            pos, pct = "ABOVE the range", None
        else:
            pct = (price - lo) / (hi - lo)
            pos = f"INSIDE the range, at the {pct:.0%} percentile"
        out["methods"][name] = {"low": lo, "high": hi, "position": pos,
                                "percentile": pct, "kind": kind,
                                "premium_to_midpoint": price / ((lo + hi) / 2) - 1.0}

    place("DCF (standalone, management projections)", dcf_range, "standalone")
    place("Trading comparables", comps_range, "minority / standalone")
    place("Precedent transactions (all methods)", precedent_range, "control")

    # A single min-max across precedent methods spans $57-$121 and says almost nothing,
    # because the three methods disagree for a substantive reason (see the memo: Horizon
    # was a high-growth target being compared to mature ones). Place the price against
    # each method separately so the disagreement is visible rather than averaged away.
    if precedent_detail:
        for name, m in precedent_detail.get("methods", {}).items():
            place(f"  ↳ {name}", m["range"], "control")
    if comps_detail:
        for name, m in comps_detail.get("methods", {}).items():
            if name.startswith("P/E"):
                continue
            place(f"  ↳ Trading comps — {name}", m["range"], "minority / standalone")
    return out


def implied_synergy_value():
    """What the buyer paid ABOVE the standalone value, and whether disclosed synergies
    justify it.

    Control premium paid over the unaffected market value, versus the present value of
    the $500mm/yr pre-tax synergy programme Amgen actually disclosed. If the premium far
    exceeds the PV of synergies, the buyer either believed in undisclosed value or
    overpaid — and the memo has to say which it thinks.
    """
    fd = I.fully_diluted_shares(I.Deal.offer_per_share)
    equity_paid = I.Deal.offer_per_share * fd
    equity_unaffected = I.Deal.unaffected_price * fd
    premium_paid = equity_paid - equity_unaffected

    # PV of $500mm pre-tax run-rate, tax-effected at Amgen's 18.5%, phased 25/60/100%
    # from FY2024 and perpetual thereafter, discounted at Amgen's own cost of capital.
    # Amgen's WACC is not computed in this model; 8.0% is used as a stated assumption
    # for a large-cap investment-grade pharma and is flexed below.
    results = {}
    for disc in (0.07, 0.08, 0.09):
        after_tax = I.Acquirer.synergy_run_rate * (1 - I.Acquirer.marginal_tax)
        pv = 0.0
        for i, yr in enumerate([2024, 2025, 2026], start=1):
            pv += after_tax * I.Acquirer.synergy_phasing[yr] / (1 + disc) ** i
        # perpetuity of the full run-rate from 2027, no growth
        pv += (after_tax / disc) / (1 + disc) ** 3
        results[disc] = pv

    return {"fd_shares": fd, "equity_paid": equity_paid,
            "equity_at_unaffected": equity_unaffected,
            "control_premium_paid": premium_paid,
            "premium_per_share": I.Deal.offer_per_share - I.Deal.unaffected_price,
            "pv_of_disclosed_synergies": results,
            "synergy_pv_per_share": {d: v / fd for d, v in results.items()},
            "note": ("Amgen disclosed cost synergies of AT LEAST $500mm pre-tax by FY2026 "
                     "and quantified no revenue synergies. The comparison below is "
                     "premium paid vs the PV of what was actually disclosed.")}


def reality_adjusted_dcf(wacc):
    """Re-run the DCF after haircutting management's plan to what actually happened.

    The standalone DCF runs on Horizon management's own projections. Those projections
    are now testable: management forecast FY2024 net sales of $5,128mm, and the Horizon
    portfolio actually delivered $4,173mm under Amgen ownership in FY2024 (10-K FY2025
    revenue disaggregation; Q4-2024 earnings product table). That is an 18.6% shortfall
    in the first full year.

    The driver is TEPEZZA. It was the engine of the plan and it stalled: ~$1.9bn two
    years post-close growing ~3%/yr, with US sales DECLINING in FY2025 ($1,835mm ->
    $1,758mm) and all incremental growth coming from ex-US launches.

    This function scales every projected UFCF by the realised delivery ratio. That is
    GENEROUS to the plan: Horizon's projected NOPAT margin expansion (35% in 2023 rising
    to 50% by 2033) was predicated on operating leverage over a growing revenue base, so
    a revenue miss should compress margins MORE than proportionally. A proportional
    haircut therefore sets an upper bound on the reality-adjusted value.

    Caveat, stated: post-close product sales under Amgen are not a perfectly like-for-like
    substitute for Horizon's standalone plan (ownership changed, and Amgen reports on its
    own basis). It is the best available read on whether the plan was met, and the answer
    is clearly no.
    """
    from . import dcf as D
    projected_2024 = float(I.NET_SALES["2024"])
    actual_2024 = 4173.0
    ratio = actual_2024 / projected_2024

    orig = dict(I.UFCF)
    try:
        I.UFCF.update({k: v * ratio for k, v in orig.items()})
        res = D.run(wacc)
        per_share = res["perpetuity"]["per_share"]
        rng = {}
        for g in (I.TerminalValue.g_low, I.TerminalValue.g_base, I.TerminalValue.g_high):
            rng[g] = D.run(wacc, terminal_growth=g)["perpetuity"]["per_share"]
    finally:
        I.UFCF.update(orig)

    return {"projected_2024_sales": projected_2024, "actual_2024_sales": actual_2024,
            "delivery_ratio": ratio, "shortfall": 1 - ratio,
            "reality_adjusted_per_share": per_share,
            "by_terminal_growth": rng,
            "deal_price": I.Deal.offer_per_share,
            "premium_to_reality_adjusted": I.Deal.offer_per_share / per_share - 1.0}
