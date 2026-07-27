"""
accretion.py — sources & uses, pro forma income statement, and EPS accretion/dilution.

Deal structure: 100% CASH, financed with new debt. No equity issued to Horizon holders,
so there is NO share-count dilution — the entire EPS effect runs through the P&L as
acquired earnings + synergies less incremental interest. (1.7mm Amgen replacement awards
were issued to Horizon employees; at 0.3% of 541mm shares this is immaterial but is
included for completeness.)

Timing: the deal closed 2023-10-06, so FY2023 caught less than one quarter of Horizon.
Year 1 is therefore FY2024 (first full year of ownership) and Year 2 is FY2025. This
also matches how Amgen framed it: "expected to be accretive to Amgen's revenue and
non-GAAP earnings per share from 2024" (Rule 2.7 Announcement).

Two bases are run, and they give OPPOSITE answers — which is the point:
  NON-GAAP (Amgen's own guidance metric): excludes acquisition-related intangible
    amortisation and the inventory fair-value step-up. This is the basis on which Amgen
    claimed accretion.
  GAAP: includes $1,959mm/yr of intangible amortisation (the $19,590mm developed
    technology asset over its 10-year life) and the unwind of the $5,025mm inventory
    step-up over 27 months. Both are real charges under GAAP and both are enormous.
A memo that reports only the non-GAAP answer is doing the acquirer's PR. This model
reports both and says which is which.

TAX CONVENTION (stated, not hidden): Horizon-derived earnings and Horizon-asset charges
are tax-effected at Horizon's 12.5% Irish marginal rate, because the acquired business
and the intangibles recognised against it are Irish-domiciled. Synergies and incremental
interest are tax-effected at Amgen's 18.5% normalised marginal rate, because they arise
at the parent. Amgen guided 18-19% non-GAAP for FY2023.
"""
from __future__ import annotations

from . import inputs as I

A = I.Acquirer
F = I.Financing


# ---------------------------------------------------------------------------
# Standalone acquirer baseline
# ---------------------------------------------------------------------------
class StandaloneAssumptions:
    """Amgen WITHOUT Horizon.

    Anchor: FY2023 guidance as originally issued 2023-01-31, which explicitly EXCLUDED
    Horizon. That is the cleanest possible standalone baseline — it is what Amgen itself
    told the market it would earn without the deal.
      revenue      $26,000 - $27,200mm   (midpoint $26,600mm)
      non-GAAP EPS $17.40 - $18.60       (midpoint $18.00)
      GAAP EPS     $13.16 - $14.41       (midpoint $13.785)

    Growth to FY2024/FY2025 is MY assumption and is flexed in sensitivity:
      revenue +3.0%/yr  — Amgen's own FY2020-FY2022 standalone revenue CAGR was 1.8%;
        3.0% gives modest credit for the maturing pipeline without being heroic.
      non-GAAP EPS +4.0%/yr — revenue growth plus continued buyback, consistent with the
        FY2020-FY2022 non-GAAP EPS CAGR of 3.2%.
    Because accretion is a DIFFERENCE between two scenarios that share this baseline,
    the result is far less sensitive to these rates than to the deal inputs themselves.
    """
    rev_growth = 0.030
    eps_growth = 0.040
    fy2023_revenue = (A.fy2023_rev_low + A.fy2023_rev_high) / 2
    fy2023_nongaap_eps = (A.fy2023_nongaap_eps_low + A.fy2023_nongaap_eps_high) / 2
    fy2023_gaap_eps = (A.fy2023_gaap_eps_low + A.fy2023_gaap_eps_high) / 2

    @classmethod
    def revenue(cls, year):
        return cls.fy2023_revenue * (1 + cls.rev_growth) ** (year - 2023)

    @classmethod
    def nongaap_eps(cls, year):
        return cls.fy2023_nongaap_eps * (1 + cls.eps_growth) ** (year - 2023)

    @classmethod
    def gaap_eps(cls, year):
        return cls.fy2023_gaap_eps * (1 + cls.eps_growth) ** (year - 2023)


class TargetAssumptions:
    """Horizon's contribution, from its own management projections.

    NOPAT comes straight from the DEFM14A projections. But per the proxy's UFCF bridge,
    that NOPAT is struck BEFORE depreciation and BEFORE share-based compensation (the
    bridge subtracts tax-effected SBC separately and never adds D&A back). Both are real
    expenses for EPS purposes, so both are deducted here. Amgen's non-GAAP, like almost
    all of large-cap pharma, treats SBC as an expense.

    Depreciation and SBC are grown off Horizon's FY2022 actuals ($23.9mm and $182.1mm)
    at 10%/yr. These are estimates, flagged as such; together they move pro forma EPS by
    only a few cents, so the estimate does not drive the conclusion.
    """
    d_fy2022, sbc_fy2022 = 23.9, 182.1
    growth = 0.10

    @classmethod
    def depreciation(cls, year):
        return cls.d_fy2022 * (1 + cls.growth) ** (year - 2022)

    @classmethod
    def sbc(cls, year):
        return cls.sbc_fy2022 * (1 + cls.growth) ** (year - 2022)

    @classmethod
    def revenue(cls, year):
        return float(I.NET_SALES[str(year)])

    @classmethod
    def nopat(cls, year):
        return float(I.NOPAT[str(year)])


# ---------------------------------------------------------------------------
# Sources & uses
# ---------------------------------------------------------------------------
def sources_and_uses():
    sources = [
        ("Senior notes issued 2023-03-02 (8 tranches, wtd avg coupon 5.42%)", F.notes_principal),
        ("Term loan drawn Oct-2023 ($2.0bn 18-month + $2.0bn 3-year)", F.term_loan_principal),
        ("Horizon cash acquired at close", F.horizon_cash_acquired),
    ]
    uses = [
        ("Cash consideration to Horizon common shareholders", F.cash_to_common),
        ("Cash consideration to Horizon option/RSU/PSU holders", F.cash_to_equity_awards),
        ("Repayment of Horizon debt at close", F.horizon_debt_repaid),
        ("Underwriting discounts on the notes", F.underwriting_discounts),
        ("Notes offering expenses", F.offering_expenses),
        ("Bridge facility cost (expensed Q1-2023)", F.bridge_cost_expensed),
        ("Transaction costs (advisory, legal)", F.transaction_costs),
    ]
    ts, tu = sum(v for _, v in sources), sum(v for _, v in uses)
    plug = ts - tu
    uses.append((
        "Retained on balance sheet / cash on hand contribution (balancing item)", plug))
    return {"sources": sources, "uses": uses,
            "total_sources": ts, "total_uses": tu + plug, "plug": plug,
            "plug_note": (
                "Amgen never disclosed a dollar figure for cash on hand applied to the "
                "purchase price. Net new debt proceeds ($27,777mm) EXCEEDED the net cash "
                "outlay for acquisitions ($26,989mm) and Amgen's cash balance ROSE from "
                "$7,629mm to $10,944mm over FY2023, so the deal was effectively 100% "
                "debt-funded and the balancing item is a surplus, not a cash draw. "
                "Foregone interest income on cash is therefore modelled at zero."),
            "non_cash_memo": [
                ("Amgen replacement equity awards issued to Horizon employees (non-cash)",
                 F.replacement_awards_noncash),
                ("Severance and employee-related costs (Q4-2023)", F.severance_and_employee)],
            "purchase_price_memo": {
                "price_per_share": I.Deal.offer_per_share,
                "fully_diluted_shares": I.fully_diluted_shares(I.Deal.offer_per_share),
                "equity_value": I.Deal.equity_value,
                "total_consideration_per_10K": 27833.0}}


# ---------------------------------------------------------------------------
# Financing cost
# ---------------------------------------------------------------------------
def incremental_interest(year, deleverage=0.0):
    """Annual incremental interest expense on the acquisition debt.

    `deleverage` is principal repaid by the start of `year`, applied against the term
    loan first (it is the cheapest to prepay and had the nearest maturities). Base case
    assumes NO deleveraging, which understates accretion — the conservative choice.
    Amgen publicly committed to retiring ~$10bn of debt through 2025, so a deleveraging
    sensitivity is run separately.
    """
    tl = max(0.0, F.term_loan_principal - deleverage)
    notes_repaid = max(0.0, deleverage - F.term_loan_principal)
    notes = max(0.0, F.notes_principal - notes_repaid)
    return {"notes_balance": notes, "notes_interest": notes * F.notes_wavg_coupon,
            "term_loan_balance": tl, "term_loan_interest": tl * F.term_loan_all_in,
            "total": notes * F.notes_wavg_coupon + tl * F.term_loan_all_in}


# ---------------------------------------------------------------------------
# GAAP-only purchase accounting charges
# ---------------------------------------------------------------------------
def gaap_charges(year):
    """Intangible amortisation and inventory step-up unwind — GAAP only.

    Developed product technology rights of $19,590mm are amortised straight-line over
    10 years = $1,959mm/yr. The $5,025mm inventory fair-value step-up unwinds through
    cost of sales over 27 months from the 2023-10-06 close, i.e. $186.1mm/month running
    to approximately 2026-01. IPR&D of $1,060mm is indefinite-lived and is not amortised.
    Goodwill of $3,111mm is not amortised and is not tax-deductible.
    SOURCE: Amgen FY2023 10-K Note 3.
    """
    intangible = F.ppa_developed_technology / F.intangible_life_years
    monthly = F.ppa_inventory_step_up / F.inventory_stepup_turnover_months
    # Months of unwind falling in each fiscal year, from a 2023-10-06 close.
    months = {2023: 3.0, 2024: 12.0, 2025: 12.0, 2026: 0.0}
    stepup = monthly * months.get(year, 0.0)
    return {"intangible_amortisation": intangible, "inventory_stepup": stepup,
            "total": intangible + stepup}


# ---------------------------------------------------------------------------
# Pro forma
# ---------------------------------------------------------------------------
def run_year(year, basis="nongaap", deleverage=0.0, synergy_pct=None):
    """Build the pro forma combined P&L and the EPS accretion for one year."""
    assert basis in ("nongaap", "gaap")
    S, T = StandaloneAssumptions, TargetAssumptions

    # --- standalone acquirer ---------------------------------------------
    shares_standalone = (A.diluted_shares_fy2023 if year == 2023
                         else A.diluted_shares_fy2024 if year == 2024
                         else A.diluted_shares_fy2024)
    eps_standalone = S.nongaap_eps(year) if basis == "nongaap" else S.gaap_eps(year)
    ni_standalone = eps_standalone * shares_standalone
    rev_standalone = S.revenue(year)

    # --- target contribution ---------------------------------------------
    tax_t = I.WACCInputs.tax_rate          # 12.5% Irish
    tax_a = A.marginal_tax                 # 18.5% Amgen
    rev_target = T.revenue(year)
    nopat_target = T.nopat(year)
    d_after_tax = T.depreciation(year) * (1 - tax_t)
    sbc_after_tax = T.sbc(year) * (1 - tax_t)
    ni_target = nopat_target - d_after_tax - sbc_after_tax

    # --- synergies --------------------------------------------------------
    if synergy_pct is None:
        synergy_pct = A.synergy_phasing.get(year, 1.0 if year > 2026 else 0.0)
    synergy_pretax = A.synergy_run_rate * synergy_pct
    synergy_after_tax = synergy_pretax * (1 - tax_a)

    # --- financing --------------------------------------------------------
    inter = incremental_interest(year, deleverage)
    interest_after_tax = inter["total"] * (1 - tax_a)

    # --- GAAP-only charges ------------------------------------------------
    gc = gaap_charges(year)
    gaap_after_tax = gc["total"] * (1 - tax_t) if basis == "gaap" else 0.0

    # --- combine ----------------------------------------------------------
    ni_pf = (ni_standalone + ni_target + synergy_after_tax
             - interest_after_tax - gaap_after_tax)
    shares_pf = shares_standalone + F.amgen_replacement_shares
    eps_pf = ni_pf / shares_pf

    return {
        "year": year, "basis": basis,
        "standalone": {"revenue": rev_standalone, "net_income": ni_standalone,
                       "shares": shares_standalone, "eps": eps_standalone},
        "target": {"revenue": rev_target, "nopat": nopat_target,
                   "depreciation_after_tax": d_after_tax,
                   "sbc_after_tax": sbc_after_tax, "net_income": ni_target},
        "synergies": {"pct_phased": synergy_pct, "pretax": synergy_pretax,
                      "after_tax": synergy_after_tax},
        "financing": {**inter, "after_tax": interest_after_tax},
        "gaap_charges": {**gc, "after_tax": gaap_after_tax} if basis == "gaap" else None,
        "pro_forma": {"revenue": rev_standalone + rev_target,
                      "net_income": ni_pf, "shares": shares_pf, "eps": eps_pf},
        "accretion": {"dollars": eps_pf - eps_standalone,
                      "percent": eps_pf / eps_standalone - 1.0,
                      "verdict": "ACCRETIVE" if eps_pf > eps_standalone else "DILUTIVE"},
    }


def breakeven_synergies(year, basis="nongaap"):
    """Pre-tax synergies required to hold EPS flat in `year`. Zero if already accretive
    before any synergies at all."""
    r0 = run_year(year, basis=basis, synergy_pct=0.0)
    gap = r0["standalone"]["eps"] - r0["pro_forma"]["eps"]
    if gap <= 0:
        return 0.0
    shares = r0["pro_forma"]["shares"]
    return gap * shares / (1 - A.marginal_tax)
