"""
inputs.py — single source of truth for all model data and assumptions.

Every assumption below carries a SOURCE or a RATIONALE. Nothing is a magic number.
Deal: Amgen Inc. / Horizon Therapeutics plc. Announced 2022-12-12. Closed 2023-10-06.
Valuation date: 2022-12-09 (last trading day before announcement).
PV date for DCF: 2022-12-31 (matches Morgan Stanley's convention in the DEFM14A, so my
output is directly comparable to the disclosed fairness range).

All currency in USD millions unless the name says per_share. Share counts in millions.
"""
from __future__ import annotations
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")


def _load(name):
    with open(os.path.join(DATA, name)) as f:
        return json.load(f)


HZNP = _load("horizon_financials.json")
AMGN = _load("amgen_financials.json")
COMPS = _load("trading_comps.json")

try:
    PRECEDENTS = _load("precedent_transactions.json")
except FileNotFoundError:
    PRECEDENTS = None


# ---------------------------------------------------------------------------
# 1. DEAL TERMS  (source: Rule 2.7 Announcement 2022-12-12; DEFM14A 2023-01-23)
# ---------------------------------------------------------------------------
class Deal:
    offer_per_share = 116.50
    consideration = "100% cash"
    announced = "2022-12-12"
    closed = "2023-10-06"
    equity_value = 27840.4          # Rule 2.7 "Sources and Bases", FD basis
    unaffected_price = 78.76        # 2022-11-29 close, before the 11-30 leak
    unaffected_date = "2022-11-29"
    last_pre_ann_price = 97.29      # 2022-12-09 close
    premium_unaffected = 116.50 / 78.76 - 1     # 47.9%
    premium_1day = 116.50 / 97.29 - 1           # 19.7%


# ---------------------------------------------------------------------------
# 2. TARGET SHARE COUNT — treasury stock method, price dependent
#    Source: DEFM14A Annex A s.6.1(c)(i) + Rule 2.7 Sources & Bases para 3.
#    Validation: at $116.50 this reproduces 238,973,649 EXACTLY (see tests).
# ---------------------------------------------------------------------------
class ShareCount:
    basic = 226.962593              # shares outstanding 2022-12-09
    options = 4.997294              # options outstanding
    option_strike = 23.95           # wtd avg exercise price used in the Rule 2.7 TSM
    rsus = 3.581805
    psus_at_max = 1.909313          # PSUs assumed at MAXIMUM payout, per management
    anticipated_grants = 2.550000   # ordinary-course Jan-2023 grants, per management


def fully_diluted_shares(price: float) -> float:
    """Treasury-stock-method fully diluted share count at a given per-share price.

    Options are dilutive only when in the money; proceeds from exercise are assumed
    used to repurchase stock at `price`. RSUs/PSUs carry no exercise proceeds and so
    are added in full (this is the convention the Rule 2.7 announcement used).
    """
    s = ShareCount
    if price <= s.option_strike:
        net_option_shares = 0.0
    else:
        net_option_shares = s.options * (1.0 - s.option_strike / price)
    return s.basic + net_option_shares + s.rsus + s.psus_at_max + s.anticipated_grants


# ---------------------------------------------------------------------------
# 3. TARGET NET DEBT
#    Convention: use the last balance sheet PUBLICLY AVAILABLE on the valuation
#    date, i.e. Q3 2022 10-Q at 2022-09-30. Debt at FACE value (not carrying) because
#    face is what an acquirer repays. Restricted cash excluded from cash.
#    Cross-check: Morgan Stanley used $290mm; FY22 year-end actual was $237mm. The
#    spread is <$0.95/share on 239mm shares, i.e. immaterial. Disclosed in the memo.
# ---------------------------------------------------------------------------
class NetDebt:
    debt_face_2022_09_30 = 2594.0
    cash_2022_09_30 = 2130.527
    value = debt_face_2022_09_30 - cash_2022_09_30      # 463.5
    as_of = "2022-09-30"
    ms_comparison = 290.0
    fy22_actual = 2590.026 - 2352.833                   # 237.2


# ---------------------------------------------------------------------------
# 4. MANAGEMENT PROJECTIONS  (the DCF's engine)
#    Source: Horizon DEFM14A 2023-01-23, "Horizon Unaudited Prospective Financial
#    Information". Board-reviewed long-range plan updated to 2022-12-03, risk-adjusted
#    for probability of technical and regulatory success. These are the TARGET'S OWN
#    STANDALONE projections — exactly what a standalone DCF requires, and they are
#    pre-deal (no acquirer synergies embedded).
#
#    Management's UFCF definition, verbatim from the proxy: "net operating income after
#    tax minus (i) capital expenditures and (ii) tax-effected share-based compensation,
#    plus or minus changes in net working capital."
#    NOTE: there is NO depreciation & amortisation add-back in that bridge. That tells us
#    management's "net operating income" is already struck on a pre-D&A (cash) basis.
#    This matters for the exit-multiple terminal value — see dcf.py.
# ---------------------------------------------------------------------------
PROJ_YEARS = list(range(2023, 2038))
NET_SALES = HZNP["management_projections"]["total_net_sales"]
NOPAT = HZNP["management_projections"]["net_operating_income_after_tax"]
UFCF = HZNP["management_projections"]["unlevered_free_cash_flow"]


def proj(d, years):
    return [float(d[str(y)]) for y in years]


# ---------------------------------------------------------------------------
# 5. WACC ASSUMPTIONS
# ---------------------------------------------------------------------------
class WACCInputs:
    # -- Risk-free rate -----------------------------------------------------
    # 10-year US Treasury constant maturity, 2022-12-09 = 3.57%.
    # SOURCE: Federal Reserve H.15 via FRED series DGS10 (primary).
    # The 20Y (3.82%) is carried as an upside sensitivity because the forecast
    # horizon is 10-15 years, which argues for a longer-duration risk-free proxy.
    risk_free = 0.0357
    risk_free_alt_20y = 0.0382
    risk_free_source = "FRED DGS10, 2022-12-09"

    # -- Equity risk premium ------------------------------------------------
    # Base 5.75%. Range 5.50%-6.00%.
    # RATIONALE: Kroll's recommended US ERP was raised to 6.0% effective 2022-10-18
    # (it had been 5.5%); Damodaran's implied ERP for the S&P 500 at 2023-01-01 was
    # 5.94%. 5.75% sits between the historical-supply and implied estimates. This is a
    # judgement input and is flexed in the sensitivity grid.
    erp = 0.0575
    erp_low, erp_high = 0.0550, 0.0600

    # -- Beta ---------------------------------------------------------------
    # INTENDED METHOD: bottom-up beta — OLS-regress 3 years of weekly returns for each
    # comparable on the S&P 500 to 2022-12-09, unlever each (Hamada), take the median,
    # relever at Horizon's capital structure. beta.py implements this in full.
    #
    # WHAT ACTUALLY HAPPENED: no free historical price feed was reachable from this
    # environment. Yahoo Finance returned HTTP 429 (rate limited) on every attempt
    # across both hosts, Stooq served a JavaScript proof-of-work bot wall, Nasdaq's
    # historical endpoint returned zero records for 2022 dates, and FMP requires a key.
    # HZNP is also delisted (acquired), which removes several fallbacks. So the beta
    # below is an ASSUMPTION, not a regression, and the memo says so plainly. This is
    # the single largest soft input in the model and it is flagged as such.
    #
    # RANGE 0.90 - 1.15, BASE 1.00. Rationale, in both directions:
    #   Below 1.0: rare-disease demand is price- and cycle-inelastic; TEPEZZA and
    #     KRYSTEXXA volumes do not track GDP; payer-reimbursed specialty pharma is a
    #     classically defensive revenue stream.
    #   Above 1.0: Horizon carried real financial leverage (12.7% debt/cap vs a comp set
    #     that is mostly net cash), earnings were concentrated in two products, and the
    #     stock's realised volatility through 2021-22 was high — it fell from a $117.49
    #     closing high (Apr-2022) to a $57.84 closing low (Sep-2022), a 51% drawdown, on
    #     the TEPEZZA supply disruption. That is not low-beta behaviour.
    # Large-cap commercial biopharma levered betas published over this period cluster in
    # the 0.85-1.15 band. 1.00 is the centre of both that band and the two arguments above.
    #
    # CROSS-CHECK (wacc.implied_beta_from_ms_range): Morgan Stanley disclosed in the
    # DEFM14A that it discounted these same projections at a CAPM-derived WACC of
    # 8.9%-10.2%. Solving my build-up backwards for the beta that reproduces that range
    # gives an independent read on whether 0.90-1.15 is sane. That reconciliation is
    # reported in the memo rather than used to set the input, so the logic stays honest.
    beta_base = 1.00
    beta_low, beta_high = 0.90, 1.15
    beta_is_regressed = False
    beta_note = (
        "ASSUMPTION, not a regression. No historical price feed was reachable "
        "(Yahoo 429, Stooq bot-walled, Nasdaq empty, FMP key-gated; HZNP delisted). "
        "Flagged as the model's largest soft input."
    )
    fallback_relevered_beta = beta_base

    # Morgan Stanley's disclosed WACC range on these same projections (DEFM14A,
    # 2023-01-23). Used only as a reconciliation benchmark, never as an input.
    ms_wacc_low, ms_wacc_high = 0.089, 0.102

    # -- Cost of debt -------------------------------------------------------
    # Horizon's ACTUAL borrowing cost at 2022-12-31, weighted by principal:
    #   $1,572.0mm 2028 Term Loan B @ 6.19%  (L+200)
    #   $  418.0mm 2026 Term Loans  @ 6.44%  (L+225)
    #   $  600.0mm 5.50% Senior Notes due 2027
    # SOURCE: Horizon FY2022 10-K, long-term debt footnote.
    debt_tranches = [
        ("2028 Term Loan B", 1572.0, 0.0619),
        ("2026 Term Loans", 418.0, 0.0644),
        ("5.50% Senior Notes 2027", 600.0, 0.0550),
    ]

    # -- Marginal tax rate --------------------------------------------------
    # 12.5% Irish statutory trading rate. Horizon plc is Irish-domiciled.
    # NOTE: Horizon's reported GAAP ETR was 1.0% (FY22), 4.6% (FY21) — depressed by
    # intangible amortisation and Irish structuring, NOT a sustainable forward rate.
    # 12.5% is the defensible marginal rate for a going-concern standalone DCF.
    # Flexed 12.5%-21.0% in sensitivity (21% = US federal, the rate an acquirer of the
    # assets into a US group might ultimately bear).
    tax_rate = 0.125
    tax_rate_low, tax_rate_high = 0.125, 0.21

    # -- Capital structure --------------------------------------------------
    # Market-value weights at the UNAFFECTED date (2022-11-29), because the 12/9 price
    # was already inflated by the 11/30 leak and would understate the debt weight.
    #   Debt (face)  = $2,594.0mm
    #   Equity       = 226.62mm sh x $78.76 = $17,848.7mm
    #   D/(D+E)      = 12.7%
    # Cross-checked against the comp set's median D/(D+E), which is lower (most comps
    # are net cash); Horizon is the more levered of the group, so its own structure is
    # the right target. Flexed 10%-20%.
    debt_mv = 2594.0
    equity_mv_unaffected = 226.621465 * 78.76


class TerminalValue:
    # -- Perpetuity growth --------------------------------------------------
    # Base -2.0%, range -4.0% to -1.0%.
    # RATIONALE: this is a NEGATIVE growth business in perpetuity. Horizon's value is
    # concentrated in TEPEZZA and KRYSTEXXA, both of which face biologic/patent erosion,
    # and management's own plan has sales PEAKING in 2033 at $8,491mm and declining every
    # year thereafter to $7,418mm by 2037 (-3.3% CAGR over 2033-37). A positive perpetuity
    # growth rate would contradict the projections management itself prepared.
    # Morgan Stanley used -4% to -1% on the same projections (DEFM14A) — my range is set
    # to theirs, with the midpoint as base.
    g_base = -0.02
    g_low, g_high = -0.04, -0.01

    # -- Exit multiple ------------------------------------------------------
    # Applied to terminal-year (2032) implied EBITDA. Range 6.0x-8.5x, base 7.5x.
    #
    # RATIONALE, and an error worth documenting because it is the most common mistake
    # in a DCF: the trading comp set's EV/LTM EBITDA at 2022-12-09 is 9.3x-22.4x
    # (16.2x median, ex the two sub-scale names). Anchoring the EXIT multiple to that
    # range is wrong. Those are multiples for businesses the market expects to GROW.
    # The terminal multiple must be struck on the business as it exists in the terminal
    # year: by 2032 Horizon is one year from peak sales (management's own plan peaks in
    # 2033 at $8,491mm and declines every year after, -3.3% CAGR to 2037). An asset in
    # structural decline does not command a growth multiple.
    #
    # The model's own reconciliation proves the point. Feeding an 11.0x exit multiple
    # into the terminal value implies a PERPETUITY GROWTH RATE OF +1.2% — a growing
    # business in perpetuity, which flatly contradicts the projections the multiple is
    # being applied to. The two terminal methods must describe the same business.
    #
    # Calibration (at base WACC): perpetuity growth of -4.0% to -1.0% — the range
    # Morgan Stanley used on these same projections — corresponds to implied exit
    # multiples of 6.1x to 8.3x. Independently, large-cap pharma carrying heavy
    # loss-of-exclusivity exposure traded around 7x-9x EV/EBITDA over this period, and
    # a terminal-year Horizon facing biologic erosion in TEPEZZA and KRYSTEXXA belongs
    # at the low end of that. Both routes land in the same place, so the range is set
    # to 6.0x-8.5x with a 7.5x base. The two terminal methods now reconcile rather than
    # disagreeing by 25% of equity value.
    exit_multiple_base = 7.5
    exit_multiple_low, exit_multiple_high = 6.0, 8.5


# ---------------------------------------------------------------------------
# 6. ACQUIRER — Amgen, for accretion/dilution
# ---------------------------------------------------------------------------
class Acquirer:
    # FY2023 guidance as ORIGINALLY ISSUED 2023-01-31, which EXCLUDES Horizon.
    # This is the correct standalone baseline: it is what Amgen told the market it
    # would earn without the deal. SOURCE: Q4-22 earnings 8-K 0000318154-23-000011.
    fy2023_rev_low, fy2023_rev_high = 26000.0, 27200.0
    fy2023_nongaap_eps_low, fy2023_nongaap_eps_high = 17.40, 18.60
    fy2023_gaap_eps_low, fy2023_gaap_eps_high = 13.16, 14.41
    fy2023_nongaap_tax_low, fy2023_nongaap_tax_high = 0.18, 0.19

    diluted_shares_fy2023 = 538.0     # actual FY2023 wtd avg diluted (10-K)
    diluted_shares_fy2024 = 541.0     # actual FY2024 wtd avg diluted (10-K)

    # Normalised marginal tax rate for deal math. Amgen's realised GAAP ETRs of
    # 10.7/12.1/10.8% in FY20-22 were depressed by discrete items and are NOT
    # forward-looking. Amgen guided 18-19% non-GAAP for FY2023.
    marginal_tax = 0.185

    # Synergies: "at least $500 million pre-tax by the end of the third fiscal year
    # following Completion" (Rule 2.7, verified). Completion 2023-10-06, so the third
    # fiscal year ends 2026-12-31. Phasing below is MY assumption, stated as such:
    # a standard ratable ramp to the year-3 run-rate.
    synergy_run_rate = 500.0
    synergy_phasing = {2024: 0.25, 2025: 0.60, 2026: 1.00}
    synergy_phasing_note = (
        "Amgen disclosed only the year-3 run-rate ($500mm pre-tax by FY2026). The 25%/60%/100% "
        "ramp is my assumption, not company guidance, and is flexed in sensitivity."
    )


class Financing:
    """How the $27.8bn was actually paid for. All figures from filings.

    SOURCE: 424B2 (notes offering, priced 2023-02-16, settled 2023-03-02);
            8-K 2022-12-12 (bridge); Term Loan Credit Agreement 2022-12-22;
            Amgen FY2023 10-K Notes 3 and 16.
    """
    notes_principal = 24000.0
    notes_wavg_coupon = 0.054187        # principal-weighted across the 8 tranches
    term_loan_principal = 4000.0
    term_loan_rate = 0.0122 + 0.0480    # 3M SOFR + 1.225% at the Oct-2023 draw.
    term_loan_rate_note = (
        "Drawn Oct-2023 at 3M SOFR + 1.225%. 3M SOFR was ~5.40% in Oct-2023 and ~5.33% "
        "through 2024, so the all-in was ~6.5-6.6%. Modelled at 6.55% with sensitivity."
    )
    term_loan_all_in = 0.0655

    new_debt_gross = 28000.0
    new_debt_net_proceeds = 27777.0     # per FY2023 cash flow statement

    # Fees actually identifiable in filings (no aggregate is disclosed anywhere):
    underwriting_discounts = 132.875
    offering_expenses = 25.9
    bridge_cost_expensed = 98.0         # Q1-2023, other income (expense), net
    transaction_costs = 320.0           # Q4-2023, primarily SG&A
    severance_and_employee = 167.0

    # Uses
    cash_to_common = 26700.0
    cash_to_equity_awards = 523.0
    replacement_awards_noncash = 180.0
    horizon_debt_repaid = 382.0
    horizon_cash_acquired = 681.0
    net_cash_for_acquisitions_fy2023 = 26989.0

    # Foregone interest income on cash used. Amgen's cash actually ROSE over FY2023
    # (7,629 -> 10,944) and net new debt proceeds (27,777) exceeded the net cash
    # outlay (26,989), so the deal was effectively 100% debt-funded. Cash drag is
    # therefore modelled at zero, which is the conservative (less accretive) choice
    # only if cash earned less than the debt cost — it did not, so this is correct.
    cash_on_hand_used = 0.0

    # Purchase price allocation (FY2023 10-K Note 3) — drives GAAP-only charges.
    ppa_developed_technology = 19590.0
    ppa_iprd = 1060.0
    ppa_goodwill = 3111.0
    ppa_inventory_step_up = 5025.0      # inventories recognised at fair value
    intangible_life_years = 10.0
    inventory_stepup_turnover_months = 27.0

    # Amgen replacement equity awards issued to Horizon employees at close: 1.7mm shares
    # (fair value $180mm). 0.3% of the 541mm diluted base — immaterial, included for
    # completeness. SOURCE: Amgen FY2023 10-K Note 3.
    amgen_replacement_shares = 1.7
