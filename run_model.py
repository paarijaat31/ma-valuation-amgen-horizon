#!/usr/bin/env python
"""
run_model.py — build the whole valuation and write every deliverable.

    output/football_field.png    the summary chart
    output/model_outputs.xlsx    all tables, one sheet per analysis
    output/results.json          every computed number, for the memo
"""
from __future__ import annotations

import json
import os

from model import inputs as I
from model import wacc as W
from model import dcf as D
from model import market_approaches as M
from model import accretion as X
from model import validation as V
from model import football_field as FF

OUT = os.path.join(I.ROOT, "output")
os.makedirs(OUT, exist_ok=True)


def compute():
    r = {}

    # ---- WACC -----------------------------------------------------------
    wr = W.range_of_wacc()
    r["wacc"] = {k: {kk: vv for kk, vv in v.items() if kk != "beta_detail"}
                 for k, v in wr.items()}
    r["wacc_reconciliation"] = W.reconcile_to_morgan_stanley()
    r["cost_of_debt"] = W.cost_of_debt()

    # ---- DCF ------------------------------------------------------------
    w_lo, w_bs, w_hi = wr["low"]["wacc"], wr["base"]["wacc"], wr["high"]["wacc"]
    vr = D.valuation_range(w_lo, w_bs, w_hi)
    vr["perpetuity_grid"] = {f"{a}|{b}": v for (a, b), v in vr["perpetuity_grid"].items()}
    vr["exit_grid"] = {f"{a}|{b}": v for (a, b), v in vr["exit_grid"].items()}
    r["dcf_range"] = vr
    base = D.run(w_bs)
    r["dcf_base"] = base
    r["dcf_15yr_crosscheck"] = D.run(w_bs, last_year=2037)

    # ---- Market approaches ----------------------------------------------
    r["trading_comps"] = M.trading_comps_valuation()
    r["precedents"] = M.precedent_transactions_valuation()

    # ---- Accretion ------------------------------------------------------
    r["sources_and_uses"] = X.sources_and_uses()
    r["accretion"] = {b: {y: X.run_year(y, basis=b) for y in (2024, 2025)}
                      for b in ("nongaap", "gaap")}
    r["accretion_no_synergies"] = {
        b: {y: X.run_year(y, basis=b, synergy_pct=0.0) for y in (2024, 2025)}
        for b in ("nongaap", "gaap")}
    r["breakeven_synergies"] = {b: {y: X.breakeven_synergies(y, b) for y in (2024, 2025)}
                                for b in ("nongaap", "gaap")}
    # Deleveraging sensitivity: Amgen committed to retiring ~$10bn of debt through 2025.
    r["accretion_deleveraged_2025"] = X.run_year(2025, basis="nongaap", deleverage=10000.0)

    # ---- Validation -----------------------------------------------------
    r["proforma_vs_actual"] = V.proforma_vs_actual()
    r["reality_adjusted_dcf"] = V.reality_adjusted_dcf(w_bs)
    r["synergy_vs_premium"] = V.implied_synergy_value()
    prec_rng = r["precedents"]["headline_range"] if (
        r["precedents"] and "headline_range" in r["precedents"]) else None
    r["price_vs_ranges"] = V.price_vs_ranges(
        vr["blended_range"], r["trading_comps"]["headline_range"], prec_rng,
        comps_detail=r["trading_comps"], precedent_detail=r["precedents"])

    # ---- Chart ----------------------------------------------------------
    bars = FF.build_bars(vr, r["trading_comps"], r["precedents"],
                         r["reality_adjusted_dcf"])
    r["football_field_bars"] = [{"label": l.replace("\n", " "), "low": lo, "high": hi,
                                 "group": g} for l, (lo, hi), g in bars]
    FF.plot(bars, os.path.join(OUT, "football_field.png"))
    return r


def write_xlsx(r):
    try:
        from openpyxl import Workbook
        from openpyxl.styles import Font, Alignment
    except ImportError:
        return None
    wb = Workbook()
    bold = Font(bold=True)

    def sheet(title, rows, widths=None):
        ws = wb.create_sheet(title[:31])
        for row in rows:
            ws.append(row)
        for c in ws[1]:
            c.font = bold
        for i, wdt in enumerate(widths or [], start=1):
            ws.column_dimensions[chr(64 + i)].width = wdt
        ws.freeze_panes = "A2"
        return ws

    wb.remove(wb.active)

    # Deal summary
    sheet("Deal Summary", [
        ["Item", "Value"],
        ["Acquirer", "Amgen Inc. (NASDAQ: AMGN)"],
        ["Target", "Horizon Therapeutics plc (NASDAQ: HZNP)"],
        ["Announced", I.Deal.announced], ["Closed", I.Deal.closed],
        ["Consideration", I.Deal.consideration],
        ["Offer per share", I.Deal.offer_per_share],
        ["Fully diluted shares (mm)", I.fully_diluted_shares(I.Deal.offer_per_share)],
        ["Equity value ($mm)", I.Deal.equity_value],
        ["Unaffected price (2022-11-29)", I.Deal.unaffected_price],
        ["Premium to unaffected", I.Deal.premium_unaffected],
        ["Last pre-announcement close (2022-12-09)", I.Deal.last_pre_ann_price],
        ["Premium to 1-day prior", I.Deal.premium_1day],
        ["Net debt at 2022-09-30 ($mm)", I.NetDebt.value],
    ], [42, 30])

    # WACC
    rows = [["Case", "Beta", "ERP", "Risk-free", "Cost of equity",
             "Pre-tax Kd", "After-tax Kd", "Weight debt", "WACC"]]
    for k in ("low", "base", "high"):
        w = r["wacc"][k]
        rows.append([k, w["levered_beta"], w["erp"], w["risk_free"],
                     w["cost_of_equity"], w["pretax_cost_of_debt"],
                     w["after_tax_cost_of_debt"], w["weight_debt"], w["wacc"]])
    rows += [[], ["Morgan Stanley disclosed WACC range",
                  *r["wacc_reconciliation"]["ms_wacc_range"]],
             ["Implied beta at MS endpoints",
              r["wacc_reconciliation"]["implied_beta_at_ms_low"],
              r["wacc_reconciliation"]["implied_beta_at_ms_high"]]]
    sheet("WACC", rows, [12, 10, 10, 11, 15, 12, 13, 12, 10])

    # DCF cash flows
    b = r["dcf_base"]
    rows = [["Year", "Net sales", "NOPAT", "Unlevered FCF", "Discount factor", "PV of UFCF"]]
    for i, y in enumerate(b["years"]):
        rows.append([y, float(I.NET_SALES[str(y)]), float(I.NOPAT[str(y)]),
                     b["ufcf"][i], b["discount_factors"][i],
                     b["ufcf"][i] * b["discount_factors"][i]])
    rows += [[], ["PV of explicit period", b["pv_explicit"]],
             ["Derived terminal EBITDA", b["terminal_ebitda_derived"]],
             [], ["Method", "TV", "PV of TV", "EV", "Equity", "Per share", "TV % of EV"]]
    for k, lbl in (("perpetuity", "Perpetuity growth"), ("exit_multiple_method", "Exit multiple")):
        m = b[k]
        rows.append([lbl, m["tv"], m["pv_tv"], m["ev"], m["equity_value"],
                     m["per_share"], m["tv_pct_of_ev"]])
    rec = b["reconciliation"]
    rows += [[], ["Exit multiple implied by the perpetuity TV",
                  rec["implied_exit_multiple_from_perpetuity"]],
             ["Perpetuity growth implied by the exit multiple",
              rec["implied_perpetuity_growth_from_exit_multiple"]]]
    sheet("DCF", rows, [30, 14, 14, 15, 15, 14, 12])

    # Sensitivity grids
    rows = [["Perpetuity growth method — value per share"],
            ["WACC \\ g", "-4.0%", "-2.0%", "-1.0%"]]
    for wk in ("low", "base", "high"):
        rows.append([f"{wk} ({r['wacc'][wk]['wacc']:.2%})"] +
                    [r["dcf_range"]["perpetuity_grid"][f"{wk}|{g}"]
                     for g in ("low", "base", "high")])
    rows += [[], ["Exit multiple method — value per share"],
             ["WACC \\ multiple", "6.0x", "7.5x", "8.5x"]]
    for wk in ("low", "base", "high"):
        rows.append([f"{wk} ({r['wacc'][wk]['wacc']:.2%})"] +
                    [r["dcf_range"]["exit_grid"][f"{wk}|{m}"]
                     for m in ("low", "base", "high")])
    sheet("DCF Sensitivity", rows, [22, 14, 14, 14])

    # Trading comps
    rows = [["Ticker", "Company", "Price", "Diluted sh (mm)", "Market cap", "Total debt",
             "Cash", "Net debt", "EV", "LTM revenue", "LTM EBITDA", "LTM net income",
             "LTM EPS", "EV/Revenue", "EV/EBITDA", "P/E", "Rev growth", "EBITDA margin"]]
    for c in I.COMPS["comps"]:
        rows.append([c["ticker"], c["name"], c["share_price"], c["diluted_shares_mm"],
                     c["market_cap"], c["total_debt"], c["cash"], c["net_debt"],
                     c["enterprise_value"], c["ltm_revenue"], c["ltm_ebitda"],
                     c["ltm_net_income"], c.get("ltm_diluted_eps"), c.get("ev_revenue"),
                     c.get("ev_ebitda"), c.get("pe"), c.get("rev_growth_yoy"),
                     c.get("ebitda_margin")])
    t = I.COMPS["target_hznp"]["at_2022-12-09"]
    rows.append([])
    rows.append(["HZNP", "Horizon Therapeutics (target)", t["share_price"],
                 t["diluted_shares_mm"], t["market_cap"], t["total_debt"], t["cash"],
                 t["net_debt"], t["enterprise_value"], t["ltm_revenue"], t["ltm_ebitda"],
                 t["ltm_net_income"], t["ltm_diluted_eps"], t["ev_revenue"],
                 t["ev_ebitda"], t["pe"], t["rev_growth_yoy"], t["ebitda_margin"]])
    rows += [[], ["Implied value per share from comp multiples"],
             ["Method", "n", "p25 mult", "p25 $/sh", "median mult", "median $/sh",
              "p75 mult", "p75 $/sh"]]
    for name, m in r["trading_comps"]["methods"].items():
        rr = m["rows"]
        rows.append([name, m["n"], rr["p25"]["multiple"], rr["p25"]["per_share"],
                     rr["median"]["multiple"], rr["median"]["per_share"],
                     rr["p75"]["multiple"], rr["p75"]["per_share"]])
    sheet("Trading Comps", rows, [10, 32] + [13] * 16)

    # Precedents
    if r["precedents"]:
        rows = [["Announced", "Acquirer", "Target", "Consideration", "Equity value",
                 "EV", "Offer/sh", "Unaffected", "Premium", "LTM revenue", "LTM EBITDA",
                 "EV/Revenue", "EV/EBITDA", "Competitive"]]
        for t_ in (I.PRECEDENTS or {}).get("transactions", []):
            rows.append([t_.get("announced"), t_.get("acquirer"), t_.get("target"),
                         t_.get("consideration"), t_.get("equity_value"),
                         t_.get("enterprise_value"), t_.get("offer_per_share"),
                         t_.get("unaffected_price"), t_.get("premium_unaffected"),
                         t_.get("ltm_revenue"), t_.get("ltm_ebitda"),
                         t_.get("ev_revenue"), t_.get("ev_ebitda"),
                         t_.get("competitive_process")])
        rows += [[], ["Implied value per share"],
                 ["Method", "n", "p25 $/sh", "median $/sh", "p75 $/sh"]]
        for name, m in r["precedents"]["methods"].items():
            rr = m["rows"]
            rows.append([name, m.get("n")] +
                        [rr[p]["per_share"] if p in rr else None
                         for p in ("p25", "median", "p75")])
        sheet("Precedent Transactions", rows, [12, 26, 30, 16] + [13] * 10)

    # Sources & uses
    su = r["sources_and_uses"]
    rows = [["SOURCES", "$mm"]] + [[l, v] for l, v in su["sources"]]
    rows += [["TOTAL SOURCES", su["total_sources"]], [],
             ["USES", "$mm"]] + [[l, v] for l, v in su["uses"]]
    rows += [["TOTAL USES", su["total_uses"]], [],
             ["Memo — non-cash / expensed items", "$mm"]] + \
            [[l, v] for l, v in su["non_cash_memo"]]
    sheet("Sources and Uses", rows, [66, 14])

    # Accretion
    rows = [["Pro forma combined income statement and EPS accretion"]]
    for basis in ("nongaap", "gaap"):
        rows += [[], [f"--- {basis.upper()} BASIS ---"],
                 ["Line", "FY2024", "FY2025"]]
        a24, a25 = r["accretion"][basis][2024], r["accretion"][basis][2025]
        def pair(f):
            return [f(a24), f(a25)]
        rows += [
            ["Amgen standalone revenue"] + pair(lambda a: a["standalone"]["revenue"]),
            ["Horizon revenue (management projections)"] + pair(lambda a: a["target"]["revenue"]),
            ["Pro forma combined revenue"] + pair(lambda a: a["pro_forma"]["revenue"]),
            [],
            ["Amgen standalone net income"] + pair(lambda a: a["standalone"]["net_income"]),
            ["Horizon NOPAT"] + pair(lambda a: a["target"]["nopat"]),
            ["  less Horizon depreciation, after tax"] + pair(lambda a: -a["target"]["depreciation_after_tax"]),
            ["  less Horizon SBC, after tax"] + pair(lambda a: -a["target"]["sbc_after_tax"]),
            ["Horizon net income contribution"] + pair(lambda a: a["target"]["net_income"]),
            ["Synergies, after tax"] + pair(lambda a: a["synergies"]["after_tax"]),
            ["Incremental interest, after tax"] + pair(lambda a: -a["financing"]["after_tax"]),
        ]
        if basis == "gaap":
            rows += [["Intangible amortisation, after tax"] +
                     pair(lambda a: -a["gaap_charges"]["intangible_amortisation"] * (1 - 0.125)),
                     ["Inventory step-up unwind, after tax"] +
                     pair(lambda a: -a["gaap_charges"]["inventory_stepup"] * (1 - 0.125))]
        rows += [
            ["Pro forma net income"] + pair(lambda a: a["pro_forma"]["net_income"]),
            ["Pro forma diluted shares (mm)"] + pair(lambda a: a["pro_forma"]["shares"]),
            [],
            ["Amgen standalone EPS"] + pair(lambda a: a["standalone"]["eps"]),
            ["Pro forma EPS"] + pair(lambda a: a["pro_forma"]["eps"]),
            ["Accretion / (dilution) $"] + pair(lambda a: a["accretion"]["dollars"]),
            ["Accretion / (dilution) %"] + pair(lambda a: a["accretion"]["percent"]),
            ["Verdict"] + pair(lambda a: a["accretion"]["verdict"]),
            ["Breakeven pre-tax synergies ($mm)"] +
            [r["breakeven_synergies"][basis][2024], r["breakeven_synergies"][basis][2025]],
        ]
    sheet("Accretion Dilution", rows, [46, 16, 16])

    # Validation
    rows = [["FY2024 pro forma vs actual — out-of-sample test"],
            ["Metric", "Modelled", "Actual", "Difference", "Note"]]
    for row in r["proforma_vs_actual"]["rows"]:
        rows.append([row["metric"], row["modelled"], row["actual"],
                     row["diff_pct"], row["note"]])
    s = r["synergy_vs_premium"]
    rows += [[], ["Control premium vs disclosed synergies", "$mm"],
             ["Equity value paid at $116.50", s["equity_paid"]],
             ["Equity value at unaffected $78.76", s["equity_at_unaffected"]],
             ["Control premium paid", s["control_premium_paid"]]]
    for d_, v in s["pv_of_disclosed_synergies"].items():
        rows.append([f"PV of $500mm pre-tax synergies at {d_:.0%}", v,
                     f"covers {v / s['control_premium_paid']:.0%} of the premium"])
    rows += [[], ["Where $116.50 fell", "Low", "High", "Position"]]
    for name, m in r["price_vs_ranges"]["methods"].items():
        rows.append([name, m["low"], m["high"], m["position"]])
    sheet("Validation", rows, [46, 16, 16, 16, 60])

    # Football field data
    rows = [["Label", "Low", "High", "Group"]] + \
           [[b_["label"], b_["low"], b_["high"], b_["group"]]
            for b_ in r["football_field_bars"]]
    rows += [[], ["Deal price", I.Deal.offer_per_share],
             ["Unaffected price", I.Deal.unaffected_price],
             ["1-day prior close", I.Deal.last_pre_ann_price]]
    sheet("Football Field", rows, [56, 12, 12, 16])

    p = os.path.join(OUT, "model_outputs.xlsx")
    wb.save(p)
    return p


if __name__ == "__main__":
    res = compute()

    def default(o):
        if isinstance(o, tuple):
            return list(o)
        return str(o)

    with open(os.path.join(OUT, "results.json"), "w") as f:
        json.dump(res, f, indent=1, default=default)
    xp = write_xlsx(res)
    print("football field ->", os.path.join(OUT, "football_field.png"))
    print("workbook       ->", xp)
    print("results        ->", os.path.join(OUT, "results.json"))
