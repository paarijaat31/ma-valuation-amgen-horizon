"""
wacc.py — Horizon Therapeutics standalone WACC.

    Cost of equity (CAPM):   Ke = Rf + Bl * ERP
    Cost of debt:            Kd  = principal-weighted coupon on Horizon's actual debt
    After-tax cost of debt:  Kd * (1 - t)
    WACC = E/(D+E) * Ke + D/(D+E) * Kd * (1 - t)

Weights are MARKET values at the unaffected date (2022-11-29), not book values, and
not the post-leak 2022-12-09 price which already embedded takeover speculation.
"""
from __future__ import annotations

from . import inputs as I
from . import beta as beta_mod


def cost_of_debt():
    """Principal-weighted pre-tax cost of Horizon's actual debt stack at 2022-12-31."""
    tr = I.WACCInputs.debt_tranches
    total = sum(p for _, p, _ in tr)
    wavg = sum(p * r for _, p, r in tr) / total
    return {"tranches": tr, "total_principal": total, "pretax_kd": wavg}


def build(risk_free=None, erp=None, levered_beta=None, tax=None,
          debt_weight=None, kd=None):
    """Compute WACC. Any argument left as None uses the documented base assumption."""
    wi = I.WACCInputs
    rf = wi.risk_free if risk_free is None else risk_free
    mrp = wi.erp if erp is None else erp
    t = wi.tax_rate if tax is None else tax

    # --- beta -------------------------------------------------------------
    beta_detail = None
    if levered_beta is None:
        beta_detail = beta_mod.build()
        if beta_detail.get("available"):
            bl = beta_detail["relevered_beta"]
            beta_source = "bottom-up: median unlevered comp beta, relevered (Hamada)"
        else:
            bl = wi.fallback_relevered_beta
            beta_source = "FALLBACK ASSUMPTION — price history unavailable"
    else:
        bl = levered_beta
        beta_source = "override"

    # --- weights ----------------------------------------------------------
    if debt_weight is None:
        d, e = wi.debt_mv, wi.equity_mv_unaffected
        wd = d / (d + e)
    else:
        wd = debt_weight
    we = 1.0 - wd

    # --- cost of debt -----------------------------------------------------
    cd = cost_of_debt()
    pretax_kd = cd["pretax_kd"] if kd is None else kd
    after_tax_kd = pretax_kd * (1.0 - t)

    ke = rf + bl * mrp
    wacc = we * ke + wd * after_tax_kd

    return {
        "risk_free": rf, "erp": mrp, "levered_beta": bl, "beta_source": beta_source,
        "beta_detail": beta_detail,
        "cost_of_equity": ke,
        "pretax_cost_of_debt": pretax_kd, "tax_rate": t,
        "after_tax_cost_of_debt": after_tax_kd,
        "weight_debt": wd, "weight_equity": we,
        "debt_mv": wi.debt_mv, "equity_mv": wi.equity_mv_unaffected,
        "wacc": wacc,
        "debt_detail": cd,
    }


def range_of_wacc():
    """Low/base/high WACC used to set the DCF valuation range.

    The two genuinely uncertain CAPM inputs are flexed together, since both move the
    cost of equity the same way and treating them independently would understate the
    width of the range:
        Low WACC  = low beta  (0.90) + low ERP  (5.50%)  -> higher value
        High WACC = high beta (1.15) + high ERP (6.00%)  -> lower value
    Capital structure and cost of debt are held at base and flexed separately in the
    sensitivity grid, so each driver stays separable.
    """
    wi = I.WACCInputs
    return {
        "low": build(erp=wi.erp_low, levered_beta=wi.beta_low),
        "base": build(erp=wi.erp, levered_beta=wi.beta_base),
        "high": build(erp=wi.erp_high, levered_beta=wi.beta_high),
    }


def implied_beta_from_wacc(target_wacc: float) -> float:
    """Solve the build-up backwards: what levered beta reproduces `target_wacc`?

    WACC = We*(Rf + B*ERP) + Wd*Kd*(1-t)  =>  B = ((WACC - Wd*Kd*(1-t))/We - Rf)/ERP
    """
    b = build()
    debt_leg = b["weight_debt"] * b["after_tax_cost_of_debt"]
    ke_required = (target_wacc - debt_leg) / b["weight_equity"]
    return (ke_required - b["risk_free"]) / b["erp"]


def reconcile_to_morgan_stanley() -> dict:
    """Cross-check my CAPM build-up against Morgan Stanley's disclosed WACC range.

    MS discounted these same management projections at 8.9%-10.2% (DEFM14A). Solving my
    build-up for the beta that reproduces those endpoints shows whether my assumed
    0.90-1.15 beta band is consistent with what the target's own banker used.
    """
    wi = I.WACCInputs
    lo, hi = wi.ms_wacc_low, wi.ms_wacc_high
    b_lo, b_hi = implied_beta_from_wacc(lo), implied_beta_from_wacc(hi)
    mine = range_of_wacc()
    my_lo, my_hi = mine["low"]["wacc"], mine["high"]["wacc"]
    return {
        "ms_wacc_range": (lo, hi),
        "implied_beta_at_ms_low": b_lo,
        "implied_beta_at_ms_high": b_hi,
        "my_wacc_range": (my_lo, my_hi),
        "my_beta_range": (wi.beta_low, wi.beta_high),
        "overlap": (max(lo, my_lo), min(hi, my_hi)),
        "ranges_overlap": max(lo, my_lo) < min(hi, my_hi),
    }
