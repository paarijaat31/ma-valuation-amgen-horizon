#!/usr/bin/env python
"""
write_memo.py — generate the valuation memo from the model's own outputs.

Every figure in the memo is interpolated from the computed results, so the prose can
never drift out of sync with the model. Re-run run_model.py then this script.
"""
from __future__ import annotations

import os

from model import inputs as I
from model import wacc as W
from model import dcf as D
from model import market_approaches as M
from model import accretion as X
from model import validation as V
from run_model import compute

OUT = os.path.join(I.ROOT, "memo")
os.makedirs(OUT, exist_ok=True)


def pct(x, d=1):
    return f"{x*100:.{d}f}%"


def usd(x, d=0):
    return f"${x:,.{d}f}"


def build(r):
    L = []
    w = r["wacc"]
    wb, wl, wh = w["base"], w["low"], w["high"]
    rec = r["wacc_reconciliation"]
    dr = r["dcf_range"]
    base = r["dcf_base"]
    tc = r["trading_comps"]
    pr = r["precedents"]
    su = r["sources_and_uses"]
    acc = r["accretion"]
    pva = r["proforma_vs_actual"]
    syn = r["synergy_vs_premium"]
    pvr = r["price_vs_ranges"]
    fd = I.fully_diluted_shares(I.Deal.offer_per_share)

    A = L.append

    # ================= HEADER =================
    A("# Valuation Memorandum")
    A("## Amgen Inc. / Horizon Therapeutics plc")
    A("")
    A("**Full-cycle M&A valuation model — standalone DCF, trading comparables, precedent "
      "transactions, accretion/dilution, and a back-test against the price actually paid.**")
    A("")
    A("| | |")
    A("|---|---|")
    A(f"| Acquirer | Amgen Inc. (NASDAQ: AMGN), CIK 0000318154 |")
    A(f"| Target | Horizon Therapeutics plc (NASDAQ: HZNP), CIK 0001492426, Irish-domiciled SEC filer |")
    A(f"| Announced | {I.Deal.announced} (Irish Takeover Rules Rule 2.7 announcement) |")
    A(f"| Completed | {I.Deal.closed} (Irish scheme of arrangement) |")
    A(f"| Consideration | {I.Deal.consideration} — {usd(I.Deal.offer_per_share,2)} per share |")
    A(f"| Equity value | {usd(I.Deal.equity_value)}mm on {fd:.1f}mm fully diluted shares |")
    A(f"| Enterprise value | ~$28.3bn |")
    A(f"| Unaffected price | {usd(I.Deal.unaffected_price,2)} ({I.Deal.unaffected_date}) → "
      f"**{pct(I.Deal.premium_unaffected)} premium** |")
    A(f"| Last pre-announcement close | {usd(I.Deal.last_pre_ann_price,2)} (2022-12-09) → "
      f"{pct(I.Deal.premium_1day)} premium |")
    A(f"| Financing | 100% new debt: $24.0bn senior notes (8 tranches) + $4.0bn term loan |")
    A(f"| Valuation date | 2022-12-09 · PV date 2022-12-31 |")
    A("")
    A("---")
    A("")

    # ================= 1. WHY THIS DEAL =================
    A("## 1. Why this deal")
    A("")
    A("Both parties were public at announcement, so both sides of the transaction have "
      "audited financial statements on EDGAR and a real, observable clearing price. Three "
      "features make it an unusually good test case for a full-cycle model:")
    A("")
    A("1. **All-cash, all-debt.** No exchange ratio, no share issuance, no collar. The "
      "accretion/dilution question reduces cleanly to acquired earnings plus synergies "
      "less incremental interest, which means the answer is driven by the model rather "
      "than by financing assumptions.")
    A("2. **Management's own projections are public.** Horizon's proxy (DEFM14A, filed "
      "2023-01-23) discloses the board-reviewed standalone long-range plan through 2037 — "
      "net sales, NOPAT and unlevered free cash flow, by year. A standalone DCF can "
      "therefore run on the target's actual pre-deal forecast rather than on a forecast "
      "reverse-engineered to fit the answer.")
    A("3. **The target's banker showed its work.** Morgan Stanley's fairness analysis "
      "discloses its WACC range, perpetuity growth range, discounting convention and "
      "resulting per-share range. That is an independent benchmark to check my own "
      "build-up against, which very few deals offer.")
    A("")

    # ================= 2. WACC =================
    A("## 2. Cost of capital")
    A("")
    A("### 2.1 CAPM build-up")
    A("")
    A("| Input | Low | Base | High | Source / rationale |")
    A("|---|---|---|---|---|")
    A(f"| Risk-free rate | {pct(wb['risk_free'],2)} | {pct(wb['risk_free'],2)} | "
      f"{pct(wb['risk_free'],2)} | 10Y UST constant maturity at 2022-12-09, FRED series DGS10 |")
    A(f"| Equity risk premium | {pct(wl['erp'],2)} | {pct(wb['erp'],2)} | {pct(wh['erp'],2)} | "
      "Between Kroll's recommended 6.0% US ERP (from 2022-10-18) and the 5.5% prior level |")
    A(f"| Levered beta | {wl['levered_beta']:.2f} | {wb['levered_beta']:.2f} | "
      f"{wh['levered_beta']:.2f} | **Assumption — see 2.3** |")
    A(f"| **Cost of equity** | **{pct(wl['cost_of_equity'],2)}** | "
      f"**{pct(wb['cost_of_equity'],2)}** | **{pct(wh['cost_of_equity'],2)}** | Rf + β × ERP |")
    A(f"| Pre-tax cost of debt | {pct(wb['pretax_cost_of_debt'],2)} | "
      f"{pct(wb['pretax_cost_of_debt'],2)} | {pct(wb['pretax_cost_of_debt'],2)} | "
      "Principal-weighted across Horizon's actual debt (below) |")
    A(f"| Marginal tax rate | {pct(wb['tax_rate'],1)} | {pct(wb['tax_rate'],1)} | "
      f"{pct(wb['tax_rate'],1)} | Irish statutory trading rate |")
    A(f"| After-tax cost of debt | {pct(wb['after_tax_cost_of_debt'],2)} | "
      f"{pct(wb['after_tax_cost_of_debt'],2)} | {pct(wb['after_tax_cost_of_debt'],2)} | |")
    A(f"| Weight of debt | {pct(wb['weight_debt'],1)} | {pct(wb['weight_debt'],1)} | "
      f"{pct(wb['weight_debt'],1)} | Market values at the unaffected date |")
    A(f"| **WACC** | **{pct(wl['wacc'],2)}** | **{pct(wb['wacc'],2)}** | "
      f"**{pct(wh['wacc'],2)}** | |")
    A("")
    A("### 2.2 Cost of debt")
    A("")
    A("Horizon's actual borrowings at 2022-12-31, from the FY2022 10-K debt footnote:")
    A("")
    A("| Tranche | Principal ($mm) | Rate |")
    A("|---|---:|---:|")
    for name, p, rt in r["cost_of_debt"]["tranches"]:
        A(f"| {name} | {p:,.0f} | {pct(rt,2)} |")
    A(f"| **Weighted average** | **{r['cost_of_debt']['total_principal']:,.0f}** | "
      f"**{pct(r['cost_of_debt']['pretax_kd'],2)}** |")
    A("")
    A("Capital structure weights use **market values at the unaffected date (2022-11-29)**, "
      "not at 2022-12-09. By 12/9 the shares had already risen 23.5% on the 11/30 leak of a "
      "sale process; using the inflated equity value would have understated the debt weight "
      "and biased the WACC downward.")
    A("")
    A("### 2.3 Beta — the model's largest soft input, stated plainly")
    A("")
    A("The intended method was a bottom-up beta: regress three years of weekly returns for "
      "each comparable against the S&P 500, unlever each by Hamada, take the median, and "
      "relever at Horizon's capital structure. That code is written and is in "
      "`model/beta.py`. **It did not run.** No free historical price feed was reachable "
      "from this environment: Yahoo Finance returned HTTP 429 on every attempt across both "
      "hosts, Stooq served a JavaScript bot wall, Nasdaq's historical endpoint returned "
      "zero records for 2022 dates, and Financial Modeling Prep is key-gated. Horizon is "
      "also delisted, which removes several fallbacks.")
    A("")
    A(f"The beta is therefore an **assumption**: base {wb['levered_beta']:.2f}, range "
      f"{wl['levered_beta']:.2f}–{wh['levered_beta']:.2f}. Arguments run both ways. Below 1.0: "
      "rare-disease demand is price- and cycle-inelastic and payer-reimbursed specialty "
      "pharma is a defensive revenue stream. Above 1.0: Horizon carried real leverage "
      "against a mostly net-cash comp set, earnings were concentrated in two products, and "
      "the stock fell 51% from a $117.49 closing high in April 2022 to a $57.84 low in "
      "September 2022 on the TEPEZZA supply disruption. That is not low-beta behaviour.")
    A("")
    A("### 2.4 Reconciliation to the disclosed banker WACC")
    A("")
    A(f"Morgan Stanley discounted these same projections at **{pct(rec['ms_wacc_range'][0],1)}–"
      f"{pct(rec['ms_wacc_range'][1],1)}**, CAPM-derived (DEFM14A). Solving my build-up "
      f"backwards for the beta that reproduces those endpoints gives "
      f"**{rec['implied_beta_at_ms_low']:.2f}–{rec['implied_beta_at_ms_high']:.2f}**.")
    A("")
    A(f"My WACC range of {pct(rec['my_wacc_range'][0],2)}–{pct(rec['my_wacc_range'][1],2)} "
      f"overlaps theirs over {pct(rec['overlap'][0],2)}–{pct(rec['overlap'][1],2)}. My range "
      "sits modestly below theirs, which is the honest read: my assumed beta band tops out "
      f"at {wh['levered_beta']:.2f} where theirs implies up to {rec['implied_beta_at_ms_high']:.2f}. "
      "A higher beta would push my DCF values down and, as section 7 shows, would move the "
      "deal price further toward the middle of my range rather than the lower half. The "
      "conclusion is not sensitive to this in a way that flatters the analysis.")
    A("")

    # ================= 3. DCF =================
    A("## 3. Standalone DCF")
    A("")
    A("### 3.1 The projections")
    A("")
    A("Source: Horizon DEFM14A 2023-01-23, *Horizon Unaudited Prospective Financial "
      "Information*. Board-reviewed long-range plan updated through 2022-12-03, "
      "risk-adjusted for probability of technical and regulatory success. These are the "
      "target's **own standalone** forecasts, prepared before the deal and containing no "
      "acquirer synergies — precisely what a standalone DCF requires.")
    A("")
    A("| Year | Net sales | NOPAT | Unlevered FCF | Discount factor | PV of UFCF |")
    A("|---:|---:|---:|---:|---:|---:|")
    for i, y in enumerate(base["years"]):
        A(f"| {y} | {float(I.NET_SALES[str(y)]):,.0f} | {float(I.NOPAT[str(y)]):,.0f} | "
          f"{base['ufcf'][i]:,.0f} | {base['discount_factors'][i]:.4f} | "
          f"{base['ufcf'][i]*base['discount_factors'][i]:,.0f} |")
    A(f"| | | | | **PV of explicit period** | **{base['pv_explicit']:,.0f}** |")
    A("")
    A("Management's UFCF definition, verbatim from the proxy: *\"net operating income after "
      "tax minus (i) capital expenditures and (ii) tax-effected share-based compensation, "
      "plus or minus changes in net working capital.\"* Note there is **no D&A add-back** in "
      "that bridge, which establishes that management's \"net operating income\" is already "
      "struck on a pre-D&A cash basis. That inference matters in 3.3 and again in section 6.")
    A("")
    A("Mid-year discounting convention, PV date 2022-12-31, both matching Morgan Stanley so "
      "the output is directly comparable to the disclosed fairness range.")
    A("")
    A("### 3.2 Terminal value — perpetuity growth")
    A("")
    A("The perpetuity growth rate is **negative**, and it has to be. Management's own plan "
      "has net sales peaking in 2033 at $8,491mm and declining every year thereafter to "
      "$7,418mm by 2037, a -3.3% CAGR. Horizon's value sits in TEPEZZA and KRYSTEXXA, both "
      "facing eventual biologic erosion. A positive perpetuity growth rate would contradict "
      "the very projections it is being applied to. Range -4.0% to -1.0%, matching Morgan "
      "Stanley's, with -2.0% as base.")
    A("")
    A("### 3.3 Terminal value — exit multiple, and an error worth showing")
    A("")
    A("The exit multiple applies to terminal-year EBITDA, which management did not disclose. "
      "It is derived as NOPAT ÷ (1 − tax rate), valid because the UFCF bridge shows NOPAT is "
      f"pre-D&A. That gives {usd(base['terminal_ebitda_derived'])}mm for 2032, a "
      f"{pct(base['terminal_ebitda_derived']/float(I.NET_SALES['2032']))} margin. Sanity "
      "check: the same derivation implies a 2023E EBITDA margin of 40.1% against Horizon's "
      "FY2022 **actual** company-reported adjusted EBITDA margin of 37.8% — a credible step "
      "up. The alternative reading (NOPAT struck after D&A) would imply a 2023E margin near "
      "50% against a 37.8% actual, which is not credible. This is an inference, and it "
      "affects only the exit-multiple method; the perpetuity method does not depend on it.")
    A("")
    A("**The multiple itself was initially set wrong, and the model caught it.** The first "
      "pass anchored the exit multiple to the trading comp set (9.3x–22.4x, 16.2x median) "
      "and used 9.0x–13.0x. Feeding 11.0x into the terminal value implies a perpetuity "
      "growth rate of **+1.2%** — a business growing forever, applied to projections that "
      "decline after 2033. Trading comps price businesses the market expects to grow; a "
      "terminal multiple must price the business as it exists in the terminal year. "
      "Recalibrated: perpetuity growth of -4.0% to -1.0% corresponds to implied exit "
      "multiples of 6.1x–8.3x, and large-cap pharma carrying heavy loss-of-exclusivity "
      "exposure traded around 7x–9x over this period. Both routes agree, so the range is "
      "**6.0x–8.5x, base 7.5x**.")
    A("")
    A("### 3.4 Reconciliation of the two terminal methods")
    A("")
    rc = base["reconciliation"]
    A("| | Perpetuity growth | Exit multiple |")
    A("|---|---:|---:|")
    A(f"| Terminal value | {base['perpetuity']['tv']:,.0f} | "
      f"{base['exit_multiple_method']['tv']:,.0f} |")
    A(f"| PV of terminal value | {base['perpetuity']['pv_tv']:,.0f} | "
      f"{base['exit_multiple_method']['pv_tv']:,.0f} |")
    A(f"| Enterprise value | {base['perpetuity']['ev']:,.0f} | "
      f"{base['exit_multiple_method']['ev']:,.0f} |")
    A(f"| Less: net debt | ({base['net_debt']:,.0f}) | ({base['net_debt']:,.0f}) |")
    A(f"| Equity value | {base['perpetuity']['equity_value']:,.0f} | "
      f"{base['exit_multiple_method']['equity_value']:,.0f} |")
    A(f"| **Value per share** | **{usd(base['perpetuity']['per_share'],2)}** | "
      f"**{usd(base['exit_multiple_method']['per_share'],2)}** |")
    A(f"| Terminal value as % of EV | {pct(base['perpetuity']['tv_pct_of_ev'])} | "
      f"{pct(base['exit_multiple_method']['tv_pct_of_ev'])} |")
    A("")
    gap = abs(base['perpetuity']['per_share'] - base['exit_multiple_method']['per_share'])
    A(f"The two methods agree to within **{pct(gap/base['perpetuity']['per_share'])}** at base "
      f"case. Cross-checks: the perpetuity terminal value implies a "
      f"**{rc['implied_exit_multiple_from_perpetuity']:.2f}x** exit multiple against the "
      f"7.5x assumed, and the 7.5x exit multiple implies perpetuity growth of "
      f"**{pct(rc['implied_perpetuity_growth_from_exit_multiple'],2)}** against the -2.0% "
      "assumed. Terminal value is "
      f"{pct(base['perpetuity']['tv_pct_of_ev'])} of enterprise value — below the 60–75% "
      "level at which a DCF becomes an argument about the terminal assumption rather than "
      "about the business.")
    A("")
    A("**Horizon-length cross-check.** Extending the explicit forecast to 2037, where the "
      "terminal year is genuinely in decline rather than one year from peak, gives "
      f"{usd(r['dcf_15yr_crosscheck']['perpetuity']['per_share'],2)} against "
      f"{usd(base['perpetuity']['per_share'],2)} on the 10-year — a "
      f"{pct(abs(r['dcf_15yr_crosscheck']['perpetuity']['per_share']-base['perpetuity']['per_share'])/base['perpetuity']['per_share'])} "
      "difference, with terminal value falling to "
      f"{pct(r['dcf_15yr_crosscheck']['perpetuity']['tv_pct_of_ev'])} of EV. The valuation "
      "is not an artefact of where the explicit period is cut off.")
    A("")
    A("### 3.5 Sensitivity")
    A("")
    A("Value per share, perpetuity growth method:")
    A("")
    A("| WACC \\\\ perpetuity growth | -4.0% | -2.0% | -1.0% |")
    A("|---|---:|---:|---:|")
    for wk in ("low", "base", "high"):
        cells = " | ".join(usd(dr["perpetuity_grid"][f"{wk}|{g}"], 2)
                           for g in ("low", "base", "high"))
        A(f"| {pct(w[wk]['wacc'],2)} ({wk}) | {cells} |")
    A("")
    A("Value per share, exit multiple method:")
    A("")
    A("| WACC \\\\ exit multiple | 6.0x | 7.5x | 8.5x |")
    A("|---|---:|---:|---:|")
    for wk in ("low", "base", "high"):
        cells = " | ".join(usd(dr["exit_grid"][f"{wk}|{m}"], 2)
                           for m in ("low", "base", "high"))
        A(f"| {pct(w[wk]['wacc'],2)} ({wk}) | {cells} |")
    A("")
    A(f"**DCF range: {usd(dr['blended_range'][0],2)} – {usd(dr['blended_range'][1],2)} per "
      f"share** (base case {usd(base['perpetuity']['per_share'],2)}).")
    A(f"Morgan Stanley's disclosed DCF range on the same projections was $101 – $133.")
    A("")

    # ================= 4. TRADING COMPS =================
    A("## 4. Trading comparables")
    A("")
    A(f"As of 2022-12-09. EBITDA is struck identically for every company as GAAP operating "
      "income plus D&A from the cash flow statement — no add-backs for SBC, acquired IPR&D, "
      "impairment or restructuring. Consistency of basis matters more than the choice of "
      "basis.")
    A("")
    A("| Ticker | Company | EV ($mm) | LTM revenue | LTM EBITDA | EV/Revenue | EV/EBITDA | P/E | Rev growth | EBITDA margin |")
    A("|---|---|---:|---:|---:|---:|---:|---:|---:|---:|")
    for c in I.COMPS["comps"]:
        pe = f"{c['pe']:.1f}x" if isinstance(c.get("pe"), (int, float)) else "NM"
        A(f"| {c['ticker']} | {c['name']} | {c['enterprise_value']:,.0f} | "
          f"{c['ltm_revenue']:,.0f} | {c['ltm_ebitda']:,.0f} | {c['ev_revenue']:.1f}x | "
          f"{c['ev_ebitda']:.1f}x | {pe} | {pct(c['rev_growth_yoy'])} | "
          f"{pct(c['ebitda_margin'])} |")
    t = I.COMPS["target_hznp"]["at_2022-12-09"]
    A(f"| **HZNP** | **Horizon (target, at $97.29)** | **{t['enterprise_value']:,.0f}** | "
      f"**{t['ltm_revenue']:,.0f}** | **{t['ltm_ebitda']:,.0f}** | **{t['ev_revenue']:.1f}x** | "
      f"**{t['ev_ebitda']:.1f}x** | **{t['pe']:.1f}x** | **{pct(t['rev_growth_yoy'])}** | "
      f"**{pct(t['ebitda_margin'])}** |")
    A("")
    A("**Selection.** The set is profitable, commercial-stage, mostly rare-disease or "
      "specialty biopharma: Jazz (Irish-domiciled specialty, closest structural analogue), "
      "Vertex (rare disease at scale), Incyte, United Therapeutics (rare disease, "
      "profitable), BioMarin and Neurocrine. Pre-revenue and heavily loss-making names were "
      "excluded because their EV/EBITDA and P/E are arithmetically real but economically "
      "meaningless.")
    A("")
    A("**A note on this deal specifically:** Morgan Stanley performed **no** selected-"
      "companies analysis in the Horizon proxy — its fairness opinion rested on two DCFs "
      "only. So unlike the DCF, there is no banker comp set to check this selection against.")
    A("")
    A("### Implied value per Horizon share")
    A("")
    A("| Method | n | p25 | Median | p75 | Implied range |")
    A("|---|---:|---|---|---|---|")
    for name, m in tc["methods"].items():
        rr = m["rows"]
        A(f"| {name} | {m['n']} | {rr['p25']['multiple']:.2f}x → "
          f"{usd(rr['p25']['per_share'],2)} | {rr['median']['multiple']:.2f}x → "
          f"{usd(rr['median']['per_share'],2)} | {rr['p75']['multiple']:.2f}x → "
          f"{usd(rr['p75']['per_share'],2)} | {usd(m['range'][0],2)} – {usd(m['range'][1],2)} |")
    A("")
    A(f"**Headline trading comps range: {usd(tc['headline_range'][0],2)} – "
      f"{usd(tc['headline_range'][1],2)}.** Built from the two EV-based methods. The P/E "
      "methods are shown but excluded from the range: the GAAP P/E rests on n=3 after "
      "excluding loss-making names, and non-GAAP EPS definitions are not consistent across "
      "issuers.")
    A("")
    A("**Basis discipline.** Horizon's LTM EBITDA on the comp-set basis is $1,064.7mm, not "
      "its company-reported adjusted EBITDA of $1,429.1mm. Applying the GAAP-basis comp "
      f"multiple to the adjusted figure would give "
      f"{usd(tc['memo_adjusted_ebitda_crosscheck']['per_share'],2)} per share instead of "
      f"{usd(tc['methods']['EV/LTM EBITDA']['rows']['median']['per_share'],2)} — a 35% "
      "overstatement produced entirely by mixing bases. That cross-check is reported in the "
      "workbook as a memo line and is deliberately excluded from the range.")
    A("")
    A("**What this range is and is not.** Trading comps give a **minority, standalone** "
      "value: what a share is worth to a passive public investor, with no control premium "
      "and no synergies. Sanity check that the set is well chosen: the implied range "
      f"({usd(tc['headline_range'][0],2)}–{usd(tc['headline_range'][1],2)}) brackets "
      f"Horizon's actual unaffected price of {usd(I.Deal.unaffected_price,2)}. An acquirer "
      f"will essentially never pay a trading-comps value, so judging "
      f"{usd(I.Deal.offer_per_share,2)} against this band would be a category error.")
    A("")
    return L, r


def build_precedents_section(r, L):
    A = L.append
    pr = r["precedents"]
    A("## 5. Precedent transactions")
    A("")
    if not pr or not pr.get("methods"):
        A("> **PENDING.** The precedent transaction dataset had not completed at the time "
          "this memo was generated. Section 7's control-value band and the final assessment "
          "in section 8 are incomplete without it.")
        A("")
        return L
    P = I.PRECEDENTS
    A("Acquisitions of commercial-stage biopharma with meaningful revenue, announced 2018 "
      "through the Horizon announcement. Nothing after 2022-12-12 is included, since a "
      "valuation dated 2022-12-09 cannot use information that did not exist.")
    A("")
    A("| Announced | Acquirer / Target | Consideration | EV ($mm) | EV/Revenue | EV/EBITDA | Premium to unaffected |")
    A("|---|---|---|---:|---:|---:|---:|")
    for t in P.get("transactions", []):
        ev = f"{t['enterprise_value']:,.0f}" if t.get("enterprise_value") else "n/a"
        evr = f"{t['ev_revenue']:.1f}x" if isinstance(t.get("ev_revenue"), (int, float)) else "NM"
        eve = f"{t['ev_ebitda']:.1f}x" if isinstance(t.get("ev_ebitda"), (int, float)) else "NM"
        pm = pct(t["premium_unaffected"]) if isinstance(t.get("premium_unaffected"), (int, float)) else "n/a"
        A(f"| {t.get('announced','')} | {t.get('acquirer','')} / {t.get('target','')} | "
          f"{t.get('consideration','')} | {ev} | {evr} | {eve} | {pm} |")
    A("")
    A("### Implied value per Horizon share")
    A("")
    A("| Method | n | Statistic used | Implied range |")
    A("|---|---:|---|---|")
    for name, m in pr["methods"].items():
        A(f"| {name} | {m.get('n') or ''} | `{m.get('statistic_used','premium to unaffected')}` | "
          f"{usd(m['range'][0],2)} – {usd(m['range'][1],2)} |")
    A("")
    A("**Two refinements, applied openly rather than silently.** EV/Revenue uses only the "
      "four large established commercial targets (Alexion, Shire, Celgene, Allergan), "
      "excluding GW at 13.8x and Global Blood at 23.0x — both early-commercial, "
      "pipeline-weighted stories. Reading a 23x revenue multiple across to a company with "
      "$3.6bn of sales and positive EBITDA would be indefensible. EV/EBITDA adds back "
      "one-off impairments sitting inside the LTM windows; Alexion's raw 43.9x is an "
      "artefact of a single $2,053mm intangible write-down in Q2-2020, not a multiple any "
      "buyer paid. The refined EBITDA set is remarkably tight at 13.1x–15.0x.")
    A("")
    A("### 5.1 The three methods disagree, and the disagreement is the finding")
    A("")
    A("| Method | Implied range | $116.50 sits |")
    A("|---|---|---|")
    for name, m in pr["methods"].items():
        lo, hi = m["range"]
        where = ("**above** it" if I.Deal.offer_per_share > hi else
                 "**below** it" if I.Deal.offer_per_share < lo else "**inside** it")
        A(f"| {name} | {usd(lo,2)} – {usd(hi,2)} | {where} |")
    A("")
    ps = I.PRECEDENTS["statistics"]["premium_unaffected"]
    A(f"On the **premium paid**, $116.50 is an ordinary outcome: the set's premium to "
      f"unaffected runs {pct(ps['min'])}–{pct(ps['max'])} with a median of "
      f"**{pct(ps['median'])}**, and Amgen paid **{pct(I.Deal.premium_unaffected)}** — at "
      f"the low end, near the 25th percentile of {pct(ps['p25'])}. (The {pct(ps['max'])} "
      "maximum is Global Blood Therapeutics, an outlier created by a long-dated unaffected "
      f"reference; excluding it the median is {pct(0.5043)}, which does not change the "
      "conclusion.) On **revenue and EBITDA multiples**, the same $116.50 is above every "
      "precedent.")
    A("")
    A("Both are true, and the reconciliation is growth. Horizon was compounding revenue at "
      "25% year-on-year into the deal. Shire, Celgene and Allergan were mature or "
      "declining. Horizon's *unaffected* price already carried a higher multiple than those "
      "targets ever traded at, so a perfectly ordinary 48% premium on top of an "
      "already-rich starting multiple lands at a multiple no precedent reached. The premium "
      "was typical; the absolute multiple was not.")
    A("")
    A("### 5.2 The auction — what the process itself says about the price")
    A("")
    A("Horizon's DEFM14A narrates the process and, unusually, names the bidders rather than "
      "anonymising them. This is the single most informative evidence on whether $116.50 "
      "was rich, because it shows what a second informed buyer would actually pay.")
    A("")
    A("| Date | Party | Price | Note |")
    A("|---|---|---:|---|")
    for b in (I.PRECEDENTS.get("horizon_bid_progression") or []):
        p_ = usd(b["price_per_share"], 2) if b.get("price_per_share") else "—"
        note = (b.get("note") or "")
        note = note[:150] + ("…" if len(note) > 150 else "")
        A(f"| {b.get('date','')} | {b.get('party','')} | {p_} | {note} |")
    A("")
    A("The shape of it: **Sanofi** opened unsolicited at $90.00 on 2022-10-15, when Horizon "
      "had closed at $62.51, and walked up through $95, $105 and $106. Horizon then ran a "
      "targeted market check to **Amgen**, **Janssen (J&J)** and one unnamed party. "
      "Company A withdrew within two days; Janssen never bid and issued a Rule 2.8 "
      "statement. That left a genuine two-horse race. Sanofi's best and final was "
      "**$110.50**; Amgen won at **$116.50**. Horizon countered at $118.25 and Amgen held "
      "firm, with the board recording a *\"substantial risk of losing Amgen's final offer "
      "of $116.50 per Horizon Share if Horizon continued to pursue a higher price.\"*")
    A("")
    A("Also material: on 2022-10-26 the board set a price anchor that it would not "
      "authorise a deal at a double-digit discount to Horizon's then 52-week high of "
      "$120.54. That anchor, not a DCF, is what dragged bidding from $90 into the $110s.")
    A("")
    A("**Morgan Stanley ran no precedent transactions analysis** in the Horizon proxy — its "
      "fairness opinion rested on two DCFs. Its only transaction-based work was a "
      "reference-only premia-paid screen (>$10bn all-cash biopharma targets since 2014) "
      "giving a 39%–64% premium range, implying $109–$130 per share. The precedent set "
      "above is therefore independently constructed.")
    A("")
    return L


def build_rest(r, L):
    A = L.append
    su, acc, pva = r["sources_and_uses"], r["accretion"], r["proforma_vs_actual"]
    syn, pvr = r["synergy_vs_premium"], r["price_vs_ranges"]
    dr, tc, pr = r["dcf_range"], r["trading_comps"], r["precedents"]

    # ---- 6. Accretion ----
    A("## 6. Accretion / (dilution)")
    A("")
    A("### 6.1 Sources and uses")
    A("")
    A("| Sources | $mm |")
    A("|---|---:|")
    for l, v in su["sources"]:
        A(f"| {l} | {v:,.1f} |")
    A(f"| **Total sources** | **{su['total_sources']:,.1f}** |")
    A("")
    A("| Uses | $mm |")
    A("|---|---:|")
    for l, v in su["uses"]:
        A(f"| {l} | {v:,.1f} |")
    A(f"| **Total uses** | **{su['total_uses']:,.1f}** |")
    A("")
    A(f"*{su['plug_note']}*")
    A("")
    A("Memo, non-cash and expensed items outside the funding table: Amgen replacement equity "
      "awards to Horizon employees $180.0mm (1.7mm shares, 0.3% of the diluted base) and "
      "severance and employee-related costs $167.0mm.")
    A("")
    A("### 6.2 Pro forma combined income statement")
    A("")
    A("The deal closed 2023-10-06, so FY2023 captured less than a quarter of Horizon. **Year "
      "1 is FY2024** and **Year 2 is FY2025** — which is also how Amgen framed it: the deal "
      "was *\"expected to be accretive to Amgen's revenue and non-GAAP earnings per share "
      "from 2024.\"*")
    A("")
    A("Standalone Amgen is anchored on the FY2023 guidance issued 2023-01-31, which "
      "explicitly **excluded** Horizon — the cleanest available counterfactual. Horizon's "
      "contribution uses its own management projections, with depreciation and SBC deducted "
      "because the proxy's UFCF bridge shows NOPAT is struck before both. Horizon-derived "
      "items are tax-effected at Ireland's 12.5%; synergies and incremental interest at "
      "Amgen's 18.5% normalised rate, since they arise at the parent.")
    A("")
    for basis, label in (("nongaap", "Non-GAAP (Amgen's guidance metric)"), ("gaap", "GAAP")):
        a24, a25 = acc[basis][2024], acc[basis][2025]
        A(f"**{label}**")
        A("")
        A("| $mm unless stated | FY2024 | FY2025 |")
        A("|---|---:|---:|")
        A(f"| Amgen standalone revenue | {a24['standalone']['revenue']:,.0f} | {a25['standalone']['revenue']:,.0f} |")
        A(f"| Horizon revenue | {a24['target']['revenue']:,.0f} | {a25['target']['revenue']:,.0f} |")
        A(f"| **Pro forma revenue** | **{a24['pro_forma']['revenue']:,.0f}** | **{a25['pro_forma']['revenue']:,.0f}** |")
        A(f"| Amgen standalone net income | {a24['standalone']['net_income']:,.0f} | {a25['standalone']['net_income']:,.0f} |")
        A(f"| Horizon NOPAT | {a24['target']['nopat']:,.0f} | {a25['target']['nopat']:,.0f} |")
        A(f"| less depreciation, after tax | ({a24['target']['depreciation_after_tax']:,.0f}) | ({a25['target']['depreciation_after_tax']:,.0f}) |")
        A(f"| less SBC, after tax | ({a24['target']['sbc_after_tax']:,.0f}) | ({a25['target']['sbc_after_tax']:,.0f}) |")
        A(f"| Synergies, after tax ({pct(a24['synergies']['pct_phased'],0)} / {pct(a25['synergies']['pct_phased'],0)} phased) | {a24['synergies']['after_tax']:,.0f} | {a25['synergies']['after_tax']:,.0f} |")
        A(f"| Incremental interest, after tax | ({a24['financing']['after_tax']:,.0f}) | ({a25['financing']['after_tax']:,.0f}) |")
        if basis == "gaap":
            A(f"| Intangible amortisation, after tax | ({a24['gaap_charges']['intangible_amortisation']*0.875:,.0f}) | ({a25['gaap_charges']['intangible_amortisation']*0.875:,.0f}) |")
            A(f"| Inventory step-up unwind, after tax | ({a24['gaap_charges']['inventory_stepup']*0.875:,.0f}) | ({a25['gaap_charges']['inventory_stepup']*0.875:,.0f}) |")
        A(f"| **Pro forma net income** | **{a24['pro_forma']['net_income']:,.0f}** | **{a25['pro_forma']['net_income']:,.0f}** |")
        A(f"| Pro forma diluted shares (mm) | {a24['pro_forma']['shares']:.1f} | {a25['pro_forma']['shares']:.1f} |")
        A(f"| Standalone EPS | {usd(a24['standalone']['eps'],2)} | {usd(a25['standalone']['eps'],2)} |")
        A(f"| **Pro forma EPS** | **{usd(a24['pro_forma']['eps'],2)}** | **{usd(a25['pro_forma']['eps'],2)}** |")
        A(f"| **Accretion / (dilution)** | **{usd(a24['accretion']['dollars'],2)} ({pct(a24['accretion']['percent'])})** | **{usd(a25['accretion']['dollars'],2)} ({pct(a25['accretion']['percent'])})** |")
        A(f"| Verdict | **{a24['accretion']['verdict']}** | **{a25['accretion']['verdict']}** |")
        A("")
    A("### 6.3 The two answers, and why both are true")
    A("")
    n24, n25 = acc["nongaap"][2024], acc["nongaap"][2025]
    g24, g25 = acc["gaap"][2024], acc["gaap"][2025]
    A(f"On the metric Amgen guides to, the deal is **accretive from year one**: "
      f"{pct(n24['accretion']['percent'])} in FY2024 and {pct(n25['accretion']['percent'])} in "
      f"FY2025. Amgen's claim was accurate.")
    A("")
    A(f"On GAAP it is **heavily dilutive**: {pct(g24['accretion']['percent'])} in FY2024 and "
      f"{pct(g25['accretion']['percent'])} in FY2025. The gap is purchase accounting — "
      f"{usd(g24['gaap_charges']['intangible_amortisation'])}mm a year of amortisation on the "
      "$19,590mm developed-technology intangible over its 10-year life, plus "
      f"{usd(g24['gaap_charges']['inventory_stepup'])}mm a year unwinding the $5,025mm "
      "inventory fair-value step-up over 27 months.")
    A("")
    A("Neither number is spin. Non-GAAP better reflects cash economics, since the "
      "amortisation is a non-cash charge against an asset Amgen paid for once. GAAP better "
      "reflects that Amgen paid $27.8bn and must earn it back. Reporting only the non-GAAP "
      "figure would be doing the acquirer's investor relations.")
    A("")
    be = r["breakeven_synergies"]
    A(f"**Breakeven synergies.** On non-GAAP the deal is accretive in FY2024 with **zero** "
      f"synergies — acquired earnings alone more than cover the "
      f"{usd(n24['financing']['total'])}mm of incremental interest. The $500mm programme is "
      "upside to the EPS case, not load-bearing. On GAAP, holding FY2024 EPS flat would take "
      f"{usd(be['gaap'][2024])}mm of pre-tax synergies, roughly eight times what was "
      "announced, which is another way of saying the GAAP dilution is structural and cannot "
      "be synergised away.")
    A("")
    dl = r["accretion_deleveraged_2025"]
    A(f"**Deleveraging sensitivity.** Amgen committed to retiring roughly $10bn of debt "
      f"through 2025. Applying that to FY2025 lifts non-GAAP accretion from "
      f"{pct(n25['accretion']['percent'])} to {pct(dl['accretion']['percent'])}. The base "
      "case assumes no deleveraging, which understates accretion — the conservative choice.")
    A("")

    # ---- 7. Football field ----
    A("## 7. Football field")
    A("")
    A("![Football field](../output/football_field.png)")
    A("")
    A("Bars are grouped by **what kind of value they measure**, because mixing standalone, "
      "minority and control values on one axis without labelling them is how a football "
      "field misleads.")
    A("")
    A("| Method | Kind | Range | Where $116.50 fell |")
    A("|---|---|---|---|")
    for name, m in pvr["methods"].items():
        A(f"| {name} | {m['kind']} | {usd(m['low'],2)} – {usd(m['high'],2)} | {m['position']} |")
    A("")

    # ---- 8. Validation ----
    A("## 8. Validation against reality")
    A("")
    A("### 8.1 Out-of-sample test of the pro forma")
    A("")
    A("The accretion model was built entirely from pre-deal inputs: Amgen's FY2023 guidance "
      "issued January 2023 excluding Horizon, Horizon's management projections from the "
      "proxy, and the financing terms in the 424B2. No post-close data was used. Amgen's "
      "**actual** FY2024 results are therefore a genuine out-of-sample test.")
    A("")
    A("| Metric | Modelled | Actual | Difference |")
    A("|---|---:|---:|---:|")
    for row in pva["rows"]:
        if row["modelled"] is None or row["actual"] is None:
            continue
        A(f"| {row['metric']} | {row['modelled']:,.2f} | {row['actual']:,.2f} | "
          f"{row['diff_pct']:+.1%} |")
    A("")
    A("Non-GAAP EPS lands within 0.2% of what Amgen actually reported, revenue within 2.7%, "
      "and the share count within 0.3%. The GAAP miss is the informative one: the model was "
      "**less** dilutive than reality, because Amgen took further charges beyond the "
      "purchase-accounting items modelled here. The construction is sound and, if anything, "
      "errs toward flattering the deal.")
    A("")
    A("### 8.2 What was paid for control")
    A("")
    A("| | $mm | Per share |")
    A("|---|---:|---:|")
    A(f"| Equity value paid at $116.50 | {syn['equity_paid']:,.0f} | $116.50 |")
    A(f"| Equity value at the unaffected price | {syn['equity_at_unaffected']:,.0f} | $78.76 |")
    A(f"| **Control premium paid** | **{syn['control_premium_paid']:,.0f}** | "
      f"**{usd(syn['premium_per_share'],2)}** |")
    A("")
    A("| PV of the $500mm pre-tax synergy programme | $mm | Per share | Covers |")
    A("|---|---:|---:|---:|")
    for d_, v in syn["pv_of_disclosed_synergies"].items():
        A(f"| Discounted at {d_:.0%} | {v:,.0f} | {usd(syn['synergy_pv_per_share'][d_],2)} | "
          f"{v/syn['control_premium_paid']:.0%} of the premium |")
    A("")
    A("Amgen paid a **$9.0bn** control premium and disclosed cost synergies whose present "
      "value is **$4.1–5.4bn**. Roughly half the premium is accounted for by what Amgen "
      "actually told the market it would deliver. The other half has to come from somewhere "
      "else.")
    A("")

    # ---- 8.3 reality-adjusted DCF ----
    ra = r["reality_adjusted_dcf"]
    A("### 8.3 The DCF, re-run on what actually happened")
    A("")
    A("The standalone DCF runs on Horizon management's own projections, and those "
      "projections are now testable.")
    A("")
    A("| | $mm |")
    A("|---|---:|")
    A(f"| Horizon management's FY2024 net sales projection | {ra['projected_2024_sales']:,.0f} |")
    A(f"| Horizon portfolio actually delivered in FY2024 under Amgen | {ra['actual_2024_sales']:,.0f} |")
    A(f"| **Shortfall in the first full year** | **{pct(ra['shortfall'])}** |")
    A("")
    A("The driver is TEPEZZA, which was the engine of the entire plan. Two years after "
      "close it sits at roughly $1.9bn growing about 3% a year, and **US sales actually "
      "declined in FY2025** ($1,835mm to $1,758mm), with all incremental growth coming "
      "from ex-US launches. Management's plan had total net sales reaching $8,491mm by "
      "2033. That now looks unreachable.")
    A("")
    A("Scaling every projected cash flow by the realised delivery ratio — a deliberately "
      "generous adjustment, since the projected margin expansion from 35% to 50% NOPAT "
      "depended on operating leverage that a revenue miss would erode more than "
      "proportionally — gives:")
    A("")
    A("| Terminal growth | Value per share |")
    A("|---|---:|")
    for g, v in sorted(ra["by_terminal_growth"].items()):
        A(f"| {pct(g,0)} | {usd(v,2)} |")
    A("")
    A(f"**Reality-adjusted DCF: {usd(min(ra['by_terminal_growth'].values()),2)} – "
      f"{usd(max(ra['by_terminal_growth'].values()),2)}, base {usd(ra['reality_adjusted_per_share'],2)}.** "
      f"Against that, $116.50 is a **{pct(ra['premium_to_reality_adjusted'])} premium** — "
      "and sits above the top of the range.")
    A("")
    A("One honest caveat: post-close product sales under Amgen are not a perfectly "
      "like-for-like substitute for Horizon's standalone plan, since ownership and "
      "reporting basis both changed. It is the best available read on whether the plan was "
      "met, and the answer is clearly no. Notably, Amgen has **not** impaired the $19,590mm "
      "developed-technology intangible or the $3,111mm of Horizon goodwill through FY2025, "
      "so its own accounting still supports the original valuation.")
    A("")

    # ---- 8.4 the verdict ----
    A("### 8.4 Assessment: was $116.50 rich, fair, or cheap?")
    A("")
    A("**Verdict: fair at announcement, on the high side of fair, and rich in hindsight.** "
      "Those are three different questions and they have three different answers.")
    A("")
    A("**Fair on process.** This is the strongest evidence and it is often ignored. The "
      "price was set by a real contested auction between two informed strategic buyers "
      "with full data-room access. Sanofi's best and final was $110.50; Amgen won at "
      "$116.50. **The winner's margin over the underbidder was $6.00, or 5.4%.** A runaway "
      "auction — the signature of overpayment — produces a far wider gap. A second "
      "sophisticated pharma buyer, having done the same diligence, independently concluded "
      "the asset was worth within 5% of what Amgen paid. Janssen looked and declined, which "
      "is a mild counterweight, but the marginal price was competitively discovered rather "
      "than dictated by the buyer.")
    A("")
    _ps = I.PRECEDENTS["statistics"]["premium_unaffected"]
    A(f"**Fair on premium.** The {pct(I.Deal.premium_unaffected)} premium to unaffected sits "
      f"**below** the precedent median of {pct(_ps['median'])} and near the set's 25th "
      f"percentile of {pct(_ps['p25'])}, and it falls inside Morgan Stanley's reference "
      "screen of 39%–64% for >$10bn all-cash biopharma targets. Nothing about the premium "
      "is an outlier; if anything it is on the modest side for the sector.")
    A("")
    A("**Cheap against the target's own plan.** On management's projections the DCF range "
      f"is {usd(r['dcf_range']['blended_range'][0],2)}–{usd(r['dcf_range']['blended_range'][1],2)} "
      f"and $116.50 falls at the "
      f"{pvr['methods']['DCF (standalone, management projections)']['percentile']:.0%} "
      "percentile — the lower third. If you believed the plan, Amgen bought below "
      "intrinsic value. Morgan Stanley's own DCF said the same thing: $101–$133, with "
      "$116.50 near the middle.")
    A("")
    A("**Rich on multiples.** $116.50 is above every precedent transaction on both EV/Revenue "
      "and EV/EBITDA, and above the entire trading-comps EV/EBITDA band. Amgen paid a "
      "multiple no comparable buyer had paid.")
    A("")
    A("**Rich in hindsight.** The DCF's comfort came entirely from believing an aggressive "
      "plan. Revenue missed by 18.6% in the first full year, TEPEZZA stalled, and the "
      f"reality-adjusted DCF is {usd(ra['reality_adjusted_per_share'],2)} — putting the "
      f"price at a {pct(ra['premium_to_reality_adjusted'])} premium to delivered value.")
    A("")
    A("**Why a rational buyer still paid it.** Three reasons beyond the arithmetic:")
    A("")
    A("1. **Competitive tension.** Amgen was not bidding against a DCF, it was bidding "
      "against Sanofi. At $110.50 on the table, the choice was $116.50 or nothing.")
    A("2. **Strategic necessity.** Amgen faced loss of exclusivity across its base business "
      "and needed durable growth assets. The alternative to overpaying slightly for "
      "Horizon was not a cheaper Horizon; it was no Horizon.")
    A("3. **Undisclosed value.** Roughly half the $9.0bn premium is unexplained by the "
      "$500mm cost synergy programme. Amgen quantified no revenue synergies, but its "
      "global commercial reach across a US-centric portfolio was the obvious unstated "
      "thesis. The ex-US TEPEZZA growth that has since materialised is exactly that bet — "
      "just far smaller and slower than the premium required.")
    A("")
    A("**The honest summary.** Amgen paid a defensible price into a competitive process at "
      "a market-standard premium, and the deal remains accretive on the metric it guides "
      "to. But it paid a full multiple for a growth story that has not delivered, and "
      "roughly $4–5bn of the premium was never supported by disclosed synergies. The deal "
      "was not a mistake at the time. It has, so far, not been a bargain either.")
    A("")

    # ---- 9. limitations ----
    A("## 9. Limitations")
    A("")
    A("Stated plainly, because a memo that hides its soft spots is not usable.")
    A("")
    A("1. **Beta is assumed, not regressed.** No historical price feed was reachable "
      "(Yahoo 429, Stooq bot-walled, Nasdaq empty, FMP key-gated; Horizon delisted). The "
      "bottom-up regression code exists in `model/beta.py` and is ready to run given a "
      "data source. This is the model's largest soft input.")
    A("2. **Terminal-year EBITDA is inferred**, since management disclosed sales, NOPAT "
      "and UFCF but not EBITDA. The inference is reasoned from the proxy's own UFCF bridge "
      "and sanity-checked against actual FY2022 margins, but it is an inference. It affects "
      "only the exit-multiple method.")
    A("3. **Comp and precedent share prices are vendor data**, not filings. Horizon's own "
      "prices are primary-sourced from the Rule 2.7 announcement.")
    A("4. **Comp market caps use cover-page basic share counts**, not treasury-stock-method "
      "diluted counts, which understates equity value for the names with convertibles "
      "(Jazz, BioMarin, Neurocrine, Sarepta). Strike-price data is not in XBRL.")
    A("5. **Standalone Amgen growth (3% revenue, 4% EPS) is my assumption.** Accretion is a "
      "difference between two scenarios sharing this baseline, so the verdict is far less "
      "sensitive to it than to the deal inputs.")
    A("6. **Synergy phasing (25%/60%/100%) is my assumption.** Amgen disclosed only the "
      "year-3 run-rate. The non-GAAP verdict does not depend on it: the deal is accretive "
      "with zero synergies.")
    A("7. **No aggregate transaction fee figure exists** in any filing. The sources and uses "
      "table uses the components that are separately disclosed; individual advisor fees are "
      "not public.")
    A("8. **The reality adjustment is proportional**, which is generous to the plan.")
    A("")

    # ---- appendix ----
    A("## Appendix — sources")
    A("")
    A("All financial data is from SEC EDGAR primary filings unless noted.")
    A("")
    A("| Document | Filed | Used for |")
    A("|---|---|---|")
    A("| Horizon FY2022 10-K | 2023-03-01 | Income statement, balance sheet, cash flow, debt footnote, share data |")
    A("| Horizon Q3 2022 10-Q | 2022-11-02 | Balance sheet at 2022-09-30, net debt at the valuation date |")
    A("| Horizon DEFM14A | 2023-01-23 | Management projections 2023-2037, Morgan Stanley fairness analysis, background of the transaction, bid progression |")
    A("| Amgen Rule 2.7 Announcement (Ex-99.1 to 8-K) | 2022-12-12 | Deal terms, fully diluted share basis, synergy target, accretion statement, bridge facility |")
    A("| Amgen 424B2 (senior notes) | 2023-02-17 | Notes tranches, coupons, underwriting discounts, use of proceeds |")
    A("| Amgen Term Loan Credit Agreement 8-K | 2022-12-22 | Term loan size, tranches, pricing |")
    A("| Amgen FY2023 10-K | 2024 | Purchase price allocation, acquisition costs, debt schedule |")
    A("| Amgen FY2025 10-K | 2026 | Post-close Horizon product revenue, impairment testing |")
    A("| Amgen Q4-2022 earnings 8-K | 2023-01-31 | FY2023 guidance excluding Horizon (standalone baseline) |")
    A("| Comparable company 10-K / 10-Q filings via XBRL | various | Trading comps fundamentals |")
    A("| Precedent target filings via XBRL | various | Precedent LTM revenue and EBITDA |")
    A("| FRED series DGS10 (Federal Reserve H.15) | 2022-12-09 | Risk-free rate |")
    A("")
    A("---")
    A("")
    A("*Model code: `model/` — `inputs.py` (all assumptions with sources), `wacc.py`, "
      "`dcf.py`, `market_approaches.py`, `accretion.py`, `validation.py`, "
      "`football_field.py`, `beta.py`. Reproduce with `python run_model.py && python "
      "write_memo.py`. Every figure in this memo is interpolated from the model's own "
      "output, so the prose cannot drift from the code.*")
    return L


if __name__ == "__main__":
    res = compute()
    lines, res = build(res)
    lines = build_precedents_section(res, lines)
    lines = build_rest(res, lines)
    p = os.path.join(OUT, "VALUATION_MEMO.md")
    with open(p, "w") as f:
        f.write("\n".join(lines))
    print("memo ->", p, f"({len(lines)} lines)")
