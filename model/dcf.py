"""
dcf.py — standalone DCF of Horizon Therapeutics on management's own pre-deal projections.

Discounting convention
----------------------
PV date 2022-12-31. MID-YEAR convention: cash flow in year i is discounted at
(1 + w) ** (i - 0.5), i.e. t = 0.5, 1.5, ... This matches Morgan Stanley's stated
convention in the DEFM14A, so my output is directly comparable to the disclosed
fairness range of $101-$133.

The terminal value is discounted at the SAME mid-year factor as the final explicit
year (t = N - 0.5). That is the internally consistent choice when explicit-period flows
are mid-year: the perpetuity is a continuation of mid-year cash flows. Discounting the
TV at the year-end factor (t = N) instead reduces value by roughly (1+w)^0.5, about
4-5%; that alternative is reported as `tv_discounted_at_year_end` for transparency.

Terminal EBITDA derivation (needed only for the exit-multiple method)
--------------------------------------------------------------------
Management disclosed net sales, NOPAT and UFCF by year — but NOT EBIT or EBITDA.
The proxy's UFCF bridge is:
    UFCF = NOPAT - capex - tax-effected SBC +/- change in NWC
There is NO depreciation & amortisation add-back in that bridge. If NOPAT were struck
after D&A, UFCF would have to add D&A back. It does not. Therefore management's
"net operating income" is already a PRE-D&A (cash) measure, and:
    implied EBITDA(t) = NOPAT(t) / (1 - marginal tax rate)
Sanity check on that inference: it implies a 2023E EBITDA margin of 40.1% against
Horizon's FY2022 ACTUAL company-reported adjusted EBITDA margin of 37.8% — a modest,
credible step up. The alternative reading (NOPAT is post-D&A) would imply a 2023E
EBITDA margin near 50% against a 37.8% actual, which is not credible.
This derivation is an INFERENCE, is flagged as such in the memo, and only affects the
exit-multiple terminal value — the perpetuity-growth method does not depend on it.
"""
from __future__ import annotations

from . import inputs as I


def implied_ebitda(year: int, tax_rate: float) -> float:
    """Derived, not disclosed. See module docstring."""
    return float(I.NOPAT[str(year)]) / (1.0 - tax_rate)


def _pv_factors(n, wacc):
    return [(1.0 + wacc) ** -(i - 0.5) for i in range(1, n + 1)]


def equity_to_per_share(equity_value: float) -> dict:
    """Solve the fixed point price = equity_value / FD_shares(price) under the TSM.

    The diluted share count depends on the price (options are only dilutive in the
    money and their proceeds buy back stock at that price), so this must be iterated
    rather than divided once by a fixed count.
    """
    price = equity_value / I.ShareCount.basic     # seed
    for _ in range(100):
        sh = I.fully_diluted_shares(price)
        new = equity_value / sh
        if abs(new - price) < 1e-10:
            price = new
            break
        price = new
    return {"per_share": price, "fd_shares": I.fully_diluted_shares(price)}


def run(wacc: float,
        terminal_growth: float = None,
        exit_multiple: float = None,
        last_year: int = 2032,
        tax_rate: float = None,
        net_debt: float = None):
    """Run the DCF for one parameter set. Returns both TV methods and the reconciliation."""
    tax_rate = I.WACCInputs.tax_rate if tax_rate is None else tax_rate
    net_debt = I.NetDebt.value if net_debt is None else net_debt
    g = I.TerminalValue.g_base if terminal_growth is None else terminal_growth
    xm = I.TerminalValue.exit_multiple_base if exit_multiple is None else exit_multiple

    years = list(range(2023, last_year + 1))
    ufcf = [float(I.UFCF[str(y)]) for y in years]
    n = len(years)
    dfs = _pv_factors(n, wacc)
    pv_explicit = sum(cf * df for cf, df in zip(ufcf, dfs))
    tv_df = dfs[-1]                              # mid-year factor of the final year
    tv_df_year_end = (1.0 + wacc) ** -n

    # --- Method 1: perpetuity growth --------------------------------------
    if wacc <= g:
        raise ValueError("WACC must exceed the perpetuity growth rate.")
    tv_perp = ufcf[-1] * (1.0 + g) / (wacc - g)
    pv_tv_perp = tv_perp * tv_df
    ev_perp = pv_explicit + pv_tv_perp

    # --- Method 2: exit multiple ------------------------------------------
    ebitda_term = implied_ebitda(last_year, tax_rate)
    tv_exit = xm * ebitda_term
    pv_tv_exit = tv_exit * tv_df
    ev_exit = pv_explicit + pv_tv_exit

    # --- Reconciliation between the two methods ---------------------------
    # What exit multiple is the perpetuity-growth TV actually implying?
    implied_exit_mult = tv_perp / ebitda_term
    # What perpetuity growth rate is the chosen exit multiple actually implying?
    #   U*(1+g) = (w - g)*M   =>   g = (w*M - U) / (U + M)
    U, M = ufcf[-1], tv_exit
    implied_g = (wacc * M - U) / (U + M)

    out = {"wacc": wacc, "terminal_growth": g, "exit_multiple": xm,
           "years": years, "ufcf": ufcf, "discount_factors": dfs,
           "pv_explicit": pv_explicit,
           "terminal_ebitda_derived": ebitda_term,
           "tax_rate": tax_rate, "net_debt": net_debt,
           "perpetuity": {"tv": tv_perp, "pv_tv": pv_tv_perp, "ev": ev_perp,
                          "tv_pct_of_ev": pv_tv_perp / ev_perp,
                          "tv_discounted_at_year_end": pv_explicit + tv_perp * tv_df_year_end},
           "exit_multiple_method": {"tv": tv_exit, "pv_tv": pv_tv_exit, "ev": ev_exit,
                                    "tv_pct_of_ev": pv_tv_exit / ev_exit,
                                    "tv_discounted_at_year_end": pv_explicit + tv_exit * tv_df_year_end},
           "reconciliation": {"implied_exit_multiple_from_perpetuity": implied_exit_mult,
                              "implied_perpetuity_growth_from_exit_multiple": implied_g}}

    for k in ("perpetuity", "exit_multiple_method"):
        ev = out[k]["ev"]
        eq = ev - net_debt
        ps = equity_to_per_share(eq)
        out[k]["equity_value"] = eq
        out[k]["per_share"] = ps["per_share"]
        out[k]["fd_shares"] = ps["fd_shares"]
    return out


def valuation_range(wacc_low, wacc_base, wacc_high):
    """Full DCF range: WACC on one axis, terminal assumption on the other.

    Low value  = high WACC + low terminal growth / low exit multiple
    High value = low WACC  + high terminal growth / high exit multiple
    """
    tvv = I.TerminalValue
    grid_perp, grid_exit = {}, {}
    for wname, w in (("low", wacc_low), ("base", wacc_base), ("high", wacc_high)):
        for gname, gval in (("low", tvv.g_low), ("base", tvv.g_base), ("high", tvv.g_high)):
            grid_perp[(wname, gname)] = run(w, terminal_growth=gval)["perpetuity"]["per_share"]
        for mname, mval in (("low", tvv.exit_multiple_low),
                            ("base", tvv.exit_multiple_base),
                            ("high", tvv.exit_multiple_high)):
            grid_exit[(wname, mname)] = run(w, exit_multiple=mval)["exit_multiple_method"]["per_share"]

    pv = list(grid_perp.values())
    xv = list(grid_exit.values())
    return {
        "perpetuity_grid": grid_perp, "exit_grid": grid_exit,
        "perpetuity_range": (min(pv), max(pv)),
        "exit_range": (min(xv), max(xv)),
        "blended_range": (min(min(pv), min(xv)), max(max(pv), max(xv))),
        "base_perpetuity": grid_perp[("base", "base")],
        "base_exit": grid_exit[("base", "base")],
    }
