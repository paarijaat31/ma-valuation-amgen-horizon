"""
beta.py — levered beta for Horizon, built properly rather than assumed.

Method (standard bottom-up beta):
  1. OLS-regress 3 years of WEEKLY total returns for each comparable company on the
     S&P 500 over the window ending 2022-12-09. Weekly (not daily) returns are used
     because daily returns for mid-cap biotech are noisy and suffer from non-synchronous
     trading, which biases beta downward.
  2. UNLEVER each comp's raw beta with the Hamada relation, using each comp's own
     market-value capital structure and marginal tax rate:
        Bu = Bl / (1 + (1 - t) * D/E)
     Debt is assumed to have zero beta (standard for investment-grade / net-cash names).
  3. Take the MEDIAN unlevered beta of the set (median, not mean, so one outlier cannot
     drive the WACC).
  4. RELEVER at Horizon's own target capital structure and marginal tax rate:
        Bl = Bu * (1 + (1 - t) * D/E)

Horizon's own regressed beta is computed too, and reported as a cross-check, but the
bottom-up comp beta is used in the WACC. Rationale: a single-name regression over a
period containing Horizon's own TEPEZZA supply disruption and the Nov-2022 bid leak is
contaminated by idiosyncratic events; the bottom-up estimate is more stable and is
standard practice on the sell side.

If the price feed is unavailable, this module reports unavailable and the WACC falls
back to the documented assumption in inputs.WACCInputs. The memo states which path ran.
"""
from __future__ import annotations
import json, os
from statistics import median

import numpy as np

from . import inputs as I

PRICE_DIR = os.path.join(I.DATA, "prices")
MARKET_FILE = "IDX_GSPC.json"

# Comp-level capital structure at 2022-09-30 (from trading_comps.json) and the
# marginal tax rate used to unlever. US federal 21% + a light state burden is the
# convention; Jazz is Irish-domiciled so 12.5% is used for it.
COMP_TAX = {"JAZZ": 0.125, "VRTX": 0.21, "INCY": 0.21,
            "UTHR": 0.21, "BMRN": 0.21, "NBIX": 0.21}


def _load_series(sym):
    p = os.path.join(PRICE_DIR, f"{sym}.json")
    if not os.path.exists(p):
        return None
    try:
        d = json.load(open(p))
        r = d["chart"]["result"][0]
        ts = r["timestamp"]
        close = r["indicators"]["adjclose"][0]["adjclose"]
    except Exception:
        return None
    pairs = [(t, c) for t, c in zip(ts, close) if c is not None]
    if len(pairs) < 60:
        return None
    return dict(pairs)


def _returns(series_a, series_b):
    """Aligned weekly log-free simple returns for two {timestamp: price} dicts."""
    common = sorted(set(series_a) & set(series_b))
    if len(common) < 60:
        return None, None
    a = np.array([series_a[t] for t in common], dtype=float)
    b = np.array([series_b[t] for t in common], dtype=float)
    ra = a[1:] / a[:-1] - 1.0
    rb = b[1:] / b[:-1] - 1.0
    return ra, rb


def regress_beta(stock, market):
    """OLS slope of stock returns on market returns, plus R-squared and n."""
    rs, rm = _returns(stock, market)
    if rs is None:
        return None
    slope, intercept = np.polyfit(rm, rs, 1)
    pred = slope * rm + intercept
    ss_res = float(np.sum((rs - pred) ** 2))
    ss_tot = float(np.sum((rs - np.mean(rs)) ** 2))
    r2 = 1.0 - ss_res / ss_tot if ss_tot else float("nan")
    return {"beta": float(slope), "alpha": float(intercept), "r2": r2, "n": int(len(rs))}


def unlever(bl, debt, equity, tax):
    de = debt / equity if equity else 0.0
    return bl / (1.0 + (1.0 - tax) * de)


def relever(bu, debt, equity, tax):
    de = debt / equity if equity else 0.0
    return bu * (1.0 + (1.0 - tax) * de)


def build():
    """Returns the bottom-up relevered beta plus the full working, or availability=False."""
    mkt = _load_series(MARKET_FILE.replace(".json", ""))
    if mkt is None:
        return {"available": False,
                "reason": "S&P 500 weekly price history could not be retrieved."}

    rows = []
    for c in I.COMPS["comps"]:
        tk = c["ticker"]
        s = _load_series(tk)
        if s is None:
            rows.append({"ticker": tk, "available": False})
            continue
        reg = regress_beta(s, mkt)
        if reg is None:
            rows.append({"ticker": tk, "available": False})
            continue
        tax = COMP_TAX.get(tk, 0.21)
        # Use total debt (not net debt) and market cap at the same 2022-12-09 basis.
        bu = unlever(reg["beta"], c["total_debt"], c["market_cap"], tax)
        rows.append({"ticker": tk, "available": True, "levered_beta": reg["beta"],
                     "r2": reg["r2"], "n_weeks": reg["n"], "tax": tax,
                     "total_debt": c["total_debt"], "market_cap": c["market_cap"],
                     "de_ratio": c["total_debt"] / c["market_cap"],
                     "unlevered_beta": bu})

    usable = [r for r in rows if r.get("available")]
    if len(usable) < 3:
        return {"available": False,
                "reason": f"Only {len(usable)} comparable betas could be regressed; "
                          "need at least 3 for a defensible median.",
                "rows": rows}

    median_bu = median(r["unlevered_beta"] for r in usable)

    # Relever at Horizon's target structure (market values at the unaffected date).
    d = I.WACCInputs.debt_mv
    e = I.WACCInputs.equity_mv_unaffected
    t = I.WACCInputs.tax_rate
    relevered = relever(median_bu, d, e, t)

    # Cross-check: Horizon's own regressed beta.
    hz = _load_series("HZNP")
    hz_reg = regress_beta(hz, mkt) if hz else None

    return {"available": True,
            "rows": rows,
            "median_unlevered_beta": median_bu,
            "relevered_beta": relevered,
            "target_debt_mv": d, "target_equity_mv": e,
            "target_de": d / e, "target_tax": t,
            "horizon_own_regression": hz_reg,
            "window": "weekly returns, 3 years to 2022-12-09",
            "market_index": "S&P 500 (^GSPC)"}
