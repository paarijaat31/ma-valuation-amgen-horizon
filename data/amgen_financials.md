# Amgen Inc. (AMGN, CIK 0000318154) — Acquirer Financials & Horizon Deal Financing

**Prepared for:** `<repo-root>` accretion/dilution model + sources & uses table
**Valuation date convention:** December 9, 2022 (last trading day before the Dec 12, 2022 Rule 2.7 announcement)
**Units:** USD millions unless stated. Fiscal year = calendar year.
**Data rule compliance:** every figure below carries a source. Anything not sourced is marked `null` / listed in
[Gaps & Unsourced Items](#gaps--unsourced-items). Nothing has been estimated or invented.

---

## Source key

| ID | Filing | Accession | Filed | Link |
|----|--------|-----------|-------|------|
| `10K22` | Amgen FY2022 Form 10-K | 0000318154-23-000017 | 2023-02-09 | https://www.sec.gov/Archives/edgar/data/318154/000031815423000017/amgn-20221231.htm |
| `10K23` | Amgen FY2023 Form 10-K | 0000318154-24-000011 | 2024-02-14 | https://www.sec.gov/Archives/edgar/data/318154/000031815424000011/ |
| `10K24` | Amgen FY2024 Form 10-K | 0000318154-25-000010 | 2025-02 | https://www.sec.gov/Archives/edgar/data/318154/000031815425000010/ |
| `10K25` | Amgen FY2025 Form 10-K | 0000318154-26-000010 | 2026-02 | https://www.sec.gov/Archives/edgar/data/318154/000031815426000010/ |
| `10Q3-22` | Amgen Q3 2022 Form 10-Q (9/30/2022) | 0000318154-22-000055 | 2022-11-04 | https://www.sec.gov/Archives/edgar/data/318154/000031815422000055/amgn-20220930.htm |
| `8K-1212` | 8-K — Transaction Agreement + Bridge Credit Facility; Ex-99.1 = Rule 2.7 Announcement | 0001193125-22-302256 | 2022-12-12 | https://www.sec.gov/Archives/edgar/data/318154/000119312522302256/d346985d8k.htm |
| `R2.7` | Rule 2.7 Announcement (Ex-99.1 to `8K-1212`) | — | 2022-12-12 | https://www.sec.gov/Archives/edgar/data/318154/000119312522302256/d346985dex991.htm |
| `8K-1222` | 8-K — $4.0bn Term Loan Credit Agreement | 0001193125-22-311112 | 2022-12-22 | https://www.sec.gov/Archives/edgar/data/318154/000119312522311112/d429654d8k.htm |
| `424B2` | Prospectus supplement — $24bn senior notes offering | 0001193125-23-041276 | 2023-02-17 | https://www.sec.gov/Archives/edgar/data/318154/000119312523041276/d451212d424b2.htm |
| `ER20` | Q4/FY2020 earnings release (8-K 0000318154-21-000005) | — | 2021-02-02 | https://www.sec.gov/Archives/edgar/data/318154/000031815421000005/amgn-20201231xq4ex991.htm |
| `ER21` | Q4/FY2021 earnings release (8-K 0000318154-22-000005) | — | 2022-02-07 | https://www.sec.gov/Archives/edgar/data/318154/000031815422000005/amgenq42021earningsrelease.htm |
| `ER22` | Q4/FY2022 earnings release + FY2023 guidance (8-K 0000318154-23-000011) | — | 2023-01-31 | https://www.sec.gov/Archives/edgar/data/318154/000031815423000011/amgn-20221231earningsrelea.htm |
| `ER23` | Q4/FY2023 earnings release (8-K 0000318154-24-000004) | — | 2024-02-06 | https://www.sec.gov/Archives/edgar/data/318154/000031815424000004/amgn-20231231earningsrelea.htm |
| `ER24` | Q4/FY2024 earnings release (8-K 0000318154-25-000005) | — | 2025-02-04 | https://www.sec.gov/Archives/edgar/data/318154/000031815425000005/amgn-20241231earningsrelea.htm |
| `HZNP-PROXY` | Horizon DEFM14A (scheme document / proxy) | 0001193125-23-012549 | 2023-01-23 | https://www.sec.gov/Archives/edgar/data/1492426/000119312523012549/d418961ddefm14a.htm |
| `XBRL` | SEC XBRL companyfacts API | — | — | https://data.sec.gov/api/xbrl/companyfacts/CIK0000318154.json |
| `YF` | Yahoo Finance chart API (AMGN daily closes) — **secondary source** | — | — | https://query1.finance.yahoo.com/v8/finance/chart/AMGN |
| `RTG` | Rating actions — **secondary sources** (cbonds, StreetInsider, Moody's abstracts) | — | — | see Part C.7 |

---

# PART A — Amgen standalone income statement (GAAP)

All lines below are the **as-presented** Consolidated Statements of Income line items from `10K22` (FY2020/21/22)
and `10K23` (FY2023), and `XBRL` for FY2024.

| $M | FY2020 | FY2021 | FY2022 | FY2023 | FY2024 |
|---|---:|---:|---:|---:|---:|
| Product sales | 24,240 | 24,297 | 24,801 | 26,910 | 32,026 |
| Other revenues | 1,184 | 1,682 | 1,522 | 1,280 | 1,398 |
| **Total revenues** | **25,424** | **25,979** | **26,323** | **28,190** | **33,424** |
| Cost of sales | 6,159 | 6,454 | 6,406 | 8,451 | 12,858 |
| Research and development | 4,207 | 4,819 | 4,434 | 4,784 | 5,964 |
| Acquired in-process R&D | 0 | 1,505 | 0 | 0 | 0 |
| Selling, general and administrative | 5,730 | 5,368 | 5,414 | 6,179 | 7,096 |
| Other operating expenses | 189 | 194 | 503 | 879 | 248 |
| **Total operating expenses** | **16,285** | **18,340** | **16,757** | **20,293** | **26,166** |
| **Operating income** | **9,139** | **7,639** | **9,566** | **7,897** | **7,258** |
| Interest expense, net | (1,262) | (1,197) | (1,406) | (2,875) | (3,155) |
| Other income (expense), net | 256 | 259 | (814) | 2,833 | 506 |
| **Income before income taxes** | **8,133** | **6,701** | **7,346** | **7,855** | **4,609** |
| Provision for income taxes | 869 | 808 | 794 | 1,138 | 519 |
| **Net income (GAAP)** | **7,264** | **5,893** | **6,552** | **6,717** | **4,090** |

Source: `10K22` Consolidated Statements of Income (R3) for FY2020–FY2022; `10K23` R3 for FY2023; `XBRL`
(`RevenueFromContractWithCustomerExcludingAssessedTax`, `CostOfGoodsAndServicesSold`,
`ResearchAndDevelopmentExpenseExcludingAcquiredInProcessCost`, `SellingGeneralAndAdministrativeExpense`,
`OperatingIncomeLoss`, `InterestExpenseDebt`, `NonoperatingIncomeExpense`,
`IncomeLossFromContinuingOperationsBeforeIncomeTaxes...`, `IncomeTaxExpenseBenefit`, `NetIncomeLoss`); FY2024 column
verified line-by-line against `10K24` Consolidated Statements of Income (R3) — every FY2024 figure above is an
as-presented statement line, none is derived.

**Structure check (verifies the statement layout):** Operating income − Interest expense, net + Other income (expense), net
= Income before income taxes, for every year. e.g. FY2022: 9,566 − 1,406 − 814 = 7,346 ✓.

> **Note on "interest expense" vs "interest and other income":** Amgen does **not** split gross interest expense from
> interest income on the face of the income statement. The single line is **"Interest expense, net"**. There is no
> separately disclosed "interest and other income" line. Non-operating investment/FX/equity-method items sit in
> **"Other income (expense), net"**. FY2022's −814 is driven by losses on the BeiGene equity investment; FY2023's
> +2,833 by gains on it. Gross interest expense is `null` (not disclosed as a separate line).

## A.1 Tax rates

| | FY2020 | FY2021 | FY2022 | FY2023 | FY2024 |
|---|---:|---:|---:|---:|---:|
| **GAAP effective tax rate** | 10.7% | 12.1% | 10.8% | 14.5% | 11.3% |
| **Non-GAAP effective tax rate** | 13.8% | 14.5% (recast) | 13.8% | n/a here | n/a here |

GAAP ETR source: `XBRL` `EffectiveIncomeTaxRateContinuingOperations` (0.107 / 0.121 / 0.108 / 0.145 / 0.113), cross-checked
against `ER22` ("GAAP tax as a percentage of income before taxes … 10.8% [FY22] … 12.1% [FY21]").
Non-GAAP ETR source: `ER22` GAAP-to-non-GAAP reconciliation ("Non-GAAP tax as a percentage of income before taxes …
13.8% [FY22] … 14.5% [FY21]"); `ER20` for FY2020 (13.8%). Note `ER21` shows FY2020 at 13.5% and FY2021 at 12.8%
under the then-current non-GAAP policy — the numbers were later recast (see A.3).

**Guided / normalized rate (what to use in a forward model):** For FY2023 Amgen guided a **GAAP tax rate of 17.0%–18.5%**
and a **non-GAAP tax rate of 18.0%–19.0%** (`ER22`, 2023 Guidance section). This is materially above the ~11–12%
realised rates of FY2020–FY2022, which were depressed by discrete items. **Use ~18–19% as the normalized marginal
rate for deal accretion math, not the ~11% historical GAAP ETR.**

## A.2 EPS and share counts

| | FY2020 | FY2021 | FY2022 | FY2023 | FY2024 |
|---|---:|---:|---:|---:|---:|
| GAAP basic EPS | $12.40 | $10.34 | $12.18 | $12.56 | $7.62 |
| **GAAP diluted EPS** | **$12.31** | **$10.28** | **$12.11** | **$12.49** | **$7.56** |
| **Non-GAAP diluted EPS (as reported at the time)** | **$16.60** | **$17.10** | **$17.69** | **$18.65** | **$19.84** |
| Non-GAAP diluted EPS (as later recast) | $16.07 (per `ER21`) | $13.92 (per `ER22`) | — | — | — |
| Non-GAAP net income | 9,795 | 7,978 (recast) | 9,570 | n/a | n/a |
| Basic WASO (m) | 586 | 570 | 538 | 535 | 537 |
| **Diluted WASO (m)** | **590** | **573** | **541** | **538** | **541** |

Sources: `10K22`/`10K23` R3 and `XBRL` (`EarningsPerShareBasic`, `EarningsPerShareDiluted`,
`WeightedAverageNumberOfSharesOutstandingBasic`, `WeightedAverageNumberOfDilutedSharesOutstanding`).
Non-GAAP EPS: `ER20` ($16.60 FY2020), `ER21` ($17.10 FY2021; FY2020 revised to $16.07), `ER22` ($17.69 FY2022;
FY2021 recast to $13.92), `ER23` ($18.65 FY2023), `ER24` ($19.84 FY2024).

## A.3 ⚠️ Non-GAAP EPS comparability warning — read before using these in a model

Amgen changed its non-GAAP policy **twice** in this window, so the three FY2020/21/22 non-GAAP EPS figures are
**not on a consistent basis**:

1. Effective 2021: non-GAAP now **excludes** gains/losses on certain equity investments → FY2020 non-GAAP EPS
   revised from **$16.60 → $16.07** (`ER21`: "non-GAAP net income and non-GAAP EPS amounts for 2020 have been
   revised to reflect the update to our non-GAAP policy that excludes gains and losses on certain equity investments").
2. Effective January 1, 2022: non-GAAP **no longer adds back acquired IPR&D** → FY2021 non-GAAP EPS recast from
   **$17.10 → $13.92**, a **$3.18 decrease** (`ER22`).

FY2020 was **never publicly recast onto the FY2022 policy basis**. So a FY2020 non-GAAP EPS comparable to $17.69
is `null` — do not derive one.

## A.4 Cash flow, capital returns, EBITDA

| $M | FY2020 | FY2021 | FY2022 | FY2023 | FY2024 |
|---|---:|---:|---:|---:|---:|
| Depreciation, amortization and other (CF stmt) | 3,601 | 3,398 | 3,417 | 4,071 | 5,592 |
| — of which amortization of acquired intangibles | 2,800 | 2,600 | 2,600 | 3,200 | 4,800 |
| Stock-based compensation | 330 | 341 | 401 | 431 | 530 |
| Capital expenditures | 608 | 880 | 936 | 1,112 | 1,096 |
| Cash from operations | 10,497 | 9,261 | 9,721 | 8,471 | 11,490 |
| **Free cash flow (OCF − capex)** | **9,889** | **8,381** | **8,785** | **7,359** | **10,394** |
| Dividends paid (cash) | 3,755 | 4,013 | 4,196 | 4,556 | 4,832 |
| Dividends per share — declared | $6.56 | $7.22 | $7.95 | $8.64 | $9.13 |
| Dividends per share — paid | $6.40 | $7.04 | $7.76 | $8.52 † | n/a |
| Share repurchases (cash flow stmt) | 3,486 | 4,975 | 6,360 | 0 | 200 |
| Share repurchases (trade-date basis) | 3,497 / 15.2m sh | 4,987 / 21.7m sh | 6,310 / 26.1m sh | 0 | n/a |
| **EBITDA (Amgen's own definition)** ‡ | 12,996 | 11,296 | **12,169** | 14,801 | 13,356 |

Sources: `10K22`/`10K23` Consolidated Statements of Cash Flows (R9); `XBRL`
(`DepreciationDepletionAndAmortization`, `AmortizationOfIntangibleAssets`, `ShareBasedCompensation`,
`PaymentsToAcquirePropertyPlantAndEquipment`, `NetCashProvidedByUsedInOperatingActivities`,
`PaymentsOfDividendsCommonStock`, `CommonStockDividendsPerShareDeclared`, `PaymentsForRepurchaseOfCommonStock`).
FCF cross-checked to `ER20`/`ER21`/`ER22`/`ER23`/`ER24` ("$9.9bn / $8.4bn / $8.8bn / $7.4bn / $10.4bn").
Repurchase trade-date detail: `10K22` Stockholders' equity footnote. DPS paid: `ER20`/`ER21`/`ER22`.

† FY2023 DPS **paid** is computed as 4 × $2.13 quarterly = $8.52; the quarterly rate is sourced (`XBRL`
`CommonStockDividendsPerShareCashPaid` Q1-2023 = 2.13), the annual sum is arithmetic, not a quoted figure.

‡ **EBITDA is Amgen's own non-GAAP definition** = GAAP net income + D&A + interest expense, net + provision for
income taxes (`ER22`, "Reconciliation of GAAP Net Income to EBITDA and Debt Leverage Ratio Calculation").
The FY2022 value of **12,169** is directly disclosed in `ER22`; the other four years are computed by me using
the identical formula and sourced inputs. Amgen's disclosed FY2022 debt leverage ratio was **3.2x**
(38,945 total debt / 12,169 EBITDA) — `ER22`.

---

# PART B — Balance sheet

| $M | 12/31/2021 | 9/30/2022 | 12/31/2022 | 12/31/2023 |
|---|---:|---:|---:|---:|
| Cash and cash equivalents | 7,989 | 9,502 | 7,629 | 10,944 |
| Marketable securities (current) | 48 | 1,976 | 1,676 | 0 |
| **Cash + marketable securities** | **8,037** | **11,478** | **9,305** | **10,944** |
| Trade receivables, net | 4,895 | 5,326 | 5,563 | 7,268 |
| Inventories | 4,086 | 4,757 | 4,930 | 9,518 |
| Total current assets | 19,385 | 24,062 | 22,186 | 30,332 |
| PP&E, net | 5,184 | 5,188 | 5,427 | 5,941 |
| **Intangible assets, net** | **15,182** | **13,266** | **16,080** | **32,641** |
| **Goodwill** | **14,890** | **14,845** | **15,529** | **18,629** |
| Other noncurrent assets | 6,524 | 6,339 | 5,899 | 9,611 |
| **Total assets** | **61,165** | **63,700** | **65,121** | **97,154** |
| Current portion of long-term debt | 87 | 1,543 | 1,591 | 1,443 |
| Long-term debt | 33,222 | 37,161 | 37,354 | 63,170 |
| **Total debt (carrying value)** | **33,309** | **38,704** | **38,945** | **64,613** |
| **Net debt (total debt − cash & MS)** | **25,272** | **27,226** | **29,640** | **53,669** |
| Common stock + APIC | 32,096 | 32,371 | 32,514 | 33,070 |
| Accumulated deficit | (24,600) | (28,066) | (28,622) | (26,549) |
| AOCI | (796) | (652) | (231) | (289) |
| **Total stockholders' equity** | **6,700** | **3,653** | **3,661** | **6,232** |
| Shares outstanding (m, balance-sheet date) | 558.3 | 533.5 | 534.0 | 535.4 |

Sources: `10K22` Consolidated Balance Sheets (R5) for 12/31/2021 and 12/31/2022; `10Q3-22` Condensed Consolidated
Balance Sheets (R4) for 9/30/2022; `10K23` R5 for 12/31/2023. Commercial paper outstanding was **$0** at every one
of these dates (`XBRL` `CommercialPaper`), so total debt = current + long-term portions of long-term debt.
Net debt is computed (total debt − cash − marketable securities).

## B.1 ⚠️ Correction to the brief's premise: Amgen did **NOT** have negative stockholders' equity

The task brief states "Amgen had NEGATIVE equity in this period — confirm." **This is incorrect.** Total
stockholders' equity was **positive at every reporting date** in the window:

- 12/31/2020: $9,409M · 12/31/2021: **$6,700M** · 9/30/2022: **$3,653M** · 12/31/2022: **$3,661M** ·
  12/31/2023: **$6,232M** · 12/31/2024: $5,877M

Equity got *thin* (down to ~$3.7bn against $65bn of assets, i.e. ~5.6% of assets, driven by a
**$28.6bn accumulated deficit** from years of buybacks charged against retained earnings), but it never went
negative. Sources: `10K22` R5, `10Q3-22` R4, `10K23` R5, `XBRL` `StockholdersEquity`. If the model has a
"negative book equity" assumption anywhere, fix it.

## B.2 Debt schedule at 12/31/2022 — pre-deal (Amgen standalone)

Every tranche as listed in `10K22` Note "Financing arrangements" (R24). Amounts are USD-equivalent carrying
principal (FX-denominated tranches translated at period-end rates).

| Tranche | Principal ($M) | Coupon | Maturity |
|---|---:|---:|---|
| 0.41% CHF700m bonds | 757 | 0.41% | 2023 |
| 2.25% notes | 750 | 2.25% | 2023 |
| 3.625% notes | 1,400 | 3.625% | 2024 |
| 1.90% notes | 500 | 1.90% | 2025 |
| 3.125% notes | 1,000 | 3.125% | 2025 |
| 2.00% €750m notes | 803 | 2.00% | 2026 |
| 2.60% notes | 1,250 | 2.60% | 2026 |
| 5.50% £475m notes | 574 | 5.50% | 2026 |
| 2.20% notes | 1,724 | 2.20% | 2027 |
| 3.20% notes | 1,000 | 3.20% | 2027 |
| 1.65% notes | 1,234 | 1.65% | 2028 |
| 3.00% notes | 750 | 3.00% | 2029 |
| 4.05% notes | 1,250 | 4.05% | 2029 |
| 4.00% £700m notes | 846 | 4.00% | 2029 |
| 2.45% notes | 1,250 | 2.45% | 2030 |
| 2.30% notes | 1,250 | 2.30% | 2031 |
| 2.00% notes | 1,051 | 2.00% | 2032 |
| 3.35% notes | 1,000 | 3.35% | 2032 |
| 4.20% notes | 750 | 4.20% | 2033 |
| 6.375% notes | 478 | 6.375% | 2037 |
| 6.90% notes | 254 | 6.90% | 2038 |
| 6.40% notes | 333 | 6.40% | 2039 |
| 3.15% notes | 2,000 | 3.15% | 2040 |
| 5.75% notes | 373 | 5.75% | 2040 |
| 2.80% notes | 1,110 | 2.80% | 2041 |
| 4.95% notes | 600 | 4.95% | 2041 |
| 5.15% notes | 729 | 5.15% | 2041 |
| 5.65% notes | 415 | 5.65% | 2042 |
| 5.375% notes | 185 | 5.375% | 2043 |
| 4.40% notes | 2,250 | 4.40% | 2045 |
| 4.563% notes | 1,415 | 4.563% | 2048 |
| 3.375% notes | 2,250 | 3.375% | 2050 |
| 4.663% notes | 3,541 | 4.663% | 2051 |
| 3.00% notes | 1,254 | 3.00% | 2052 |
| 4.20% notes | 1,000 | 4.20% | 2052 |
| 4.875% notes | 1,000 | 4.875% | 2053 |
| 2.77% notes | 940 | 2.77% | 2053 |
| 4.40% notes | 1,250 | 4.40% | 2062 |
| Other notes | 100 | not disclosed | 2097 |
| Other | 12 | — | — |
| Unamortized discounts/premiums/issuance costs, net | (1,246) | — | — |
| Fair value adjustments | (437) | — | — |
| **Total carrying value of debt** | **38,945** | | |
| *Memo: gross contractual principal (per maturity table)* | *40,628* | | |

**Weighted-average coupon at 12/31/2022 = 3.539%** (principal-weighted across the 38 coupon-bearing tranches
totalling $40,516M; the $100M 2097 notes carry no disclosed coupon and are excluded). *Computed by me from the
sourced tranche table — Amgen does not disclose a weighted-average coupon.*

Interest rate swaps: at 12/31/2022, $6,650M notional of fixed-to-floating swaps converted six tranches
(3.625% 2024, 3.125% 2025, 2.60% 2026, 2.45% 2030, 2.30% 2031, 4.663% 2051) to LIBOR-based floating — so the
effective cash cost differs from the coupon-weighted number above. Source: `10K22` R24.

Interest paid (cash), per `10K23`: FY2021 $1.2bn, FY2022 $1.2bn, FY2023 $2.4bn.

## B.3 Debt schedule at 12/31/2023 — post-close

Full tranche list in `10K23` Note "Financing arrangements" (R25). New items added vs 12/31/2022:

| New tranche | Principal ($M) | Coupon | Maturity |
|---|---:|---:|---|
| 5.25% notes | 2,000 | 5.25% | 2025 |
| **Term loan** | 2,000 | 3M SOFR + 1.225% | April 2025 |
| 5.507% notes | 1,500 | 5.507% | 2026 |
| **Term loan** | 2,000 | 3M SOFR + 1.225% | October 2026 |
| 5.15% notes | 3,750 | 5.15% | 2028 |
| 5.25% notes | 2,750 | 5.25% | 2030 |
| 5.25% notes | 4,250 | 5.25% | 2033 |
| 5.60% notes | 2,750 | 5.60% | 2043 |
| 5.65% notes | 4,250 | 5.65% | 2053 |
| 5.75% notes | 2,750 | 5.75% | 2063 |

Totals at 12/31/2023: **total carrying value of debt $64,613M**; gross contractual principal **$66,347M**
(maturities: 2024 $1,403 · 2025 $5,500 · 2026 $6,183 · 2027 $2,724 · 2028 $4,984 · thereafter $45,553).

**Weighted-average coupon on the fixed-rate note stack at 12/31/2023 = 4.324%** (principal-weighted, $62,230M
of fixed-coupon notes; excludes the $4,000M floating-rate term loans and the $100M 2097 notes). *Computed by me
from the sourced tranche table.*

---

# PART C — Deal financing (the critical part)

## C.1 Bridge credit facility — announced with the deal

| Item | Value | Source |
|---|---|---|
| Size at signing | **$28.5 billion** | `8K-1212` Item 1.01; `R2.7` §14 |
| Date | December 12, 2022 (the "Effective Date") | `8K-1212` |
| Administrative agent | **Citibank, N.A.** | `8K-1212` |
| Syndication agent | **Bank of America, N.A.** | `8K-1212` |
| Lead arrangers / bookrunners | Citibank, N.A. and Bank of America, N.A. | `8K-1212` |
| Tenor | 364 days from the first advance | `8K-1212` |
| Pricing (SOFR option) | Term SOFR + 0.10%, **plus 0.875%–2.125%** depending on senior unsecured rating and days elapsed since initial funding | `8K-1212` |
| Pricing (ABR option) | Highest of (a) Citibank base rate, (b) fed funds + 0.50%, (c) 1M adj. term SOFR + 1.00%, plus 0.000%–1.125% | `8K-1212` |
| Ticking fee | **0.125% p.a.** on undrawn commitments, starting on the 90th day after the Effective Date | `8K-1212` |
| Covenant | Minimum consolidated interest coverage ratio (EBITDA / total interest expense) | `8K-1212` |
| Commitment reduction mechanic | Automatically reduced by net cash proceeds of debt/equity issuances and non-ordinary-course asset sales | `8K-1212` |
| Size at 12/31/2022 | **$24.5 billion** (reduced by the $4.0bn term loan signed 12/22/2022) | `10K23` R25 |
| Outcome | **Never drawn.** Terminated after the March 2023 notes issuance | `10K23` R25 |
| Cost actually incurred | **$98 million** of bridge financing cost recognised in Q1 2023, primarily in Other income (expense), net | `10K23` R25 |

## C.2 Term loan credit facility

| Item | Value | Source |
|---|---|---|
| Agreement date | December 22, 2022 | `8K-1222` |
| Total size | **$4.0 billion**, two tranches: **$2.0bn 18-month** + **$2.0bn 3-year** | `8K-1222` |
| Agents | Citibank (admin), Bank of America (syndication); lead arrangers/bookrunners Citibank, BofA, Goldman Sachs Bank USA, Mizuho Bank; documentation agents Goldman Sachs Bank USA, Mizuho Bank | `8K-1222` |
| Committed pricing | Term SOFR + 0.10%, **plus 0.875%–1.375%** by rating (or ABR + 0.000%–0.375%) | `8K-1222` |
| Ticking fee | 0.125% p.a. on undrawn commitments from March 12, 2023 | `8K-1222` |
| Effect on bridge | Bridge commitments automatically reduced by $4.0bn on the Effective Date (28.5 → 24.5) | `8K-1222` |
| **Actually drawn** | **$4.0 billion in October 2023**, at closing | `10K23` R25 |
| **Actual rate at draw** | **three-month SOFR + 1.225%** | `10K23` R25 |
| Maturities as drawn | $2.0bn due April 2025; $2.0bn due October 2026 | `10K23` R25 |
| Outstanding at 12/31/2022 | $0 | `10K23` R25 |

## C.3 The senior notes offering — priced February 2023, settled March 2, 2023

**Total: exactly $24,000 million across 8 tranches.** (The brief said "roughly $24 billion" — confirmed exact.)

| Tranche | Principal ($M) | Coupon | Maturity | Price to public | Underwriting discount | Discount ($M) |
|---|---:|---:|---|---:|---:|---:|
| 5.25% notes due 2025 | 2,000 | 5.250% | 2025 | 99.934% | 0.200% | 4.000 |
| 5.507% notes due 2026 | 1,500 | 5.507% | 2026 | 100.000% | 0.250% | 3.750 |
| 5.15% notes due 2028 | 3,750 | 5.150% | 2028 | 99.826% | 0.350% | 13.125 |
| 5.25% notes due 2030 | 2,750 | 5.250% | 2030 | 99.769% | 0.400% | 11.000 |
| 5.25% notes due 2033 | 4,250 | 5.250% | 2033 | 99.685% | 0.450% | 19.125 |
| 5.60% notes due 2043 | 2,750 | 5.600% | 2043 | 99.441% | 0.750% | 20.625 |
| 5.65% notes due 2053 | 4,250 | 5.650% | 2053 | 99.856% | 0.875% | 37.188 |
| 5.75% notes due 2063 | 2,750 | 5.750% | 2063 | 99.072% | 0.875% | 24.063 |
| **Total** | **24,000** | | | | | **132.875** |

- **Weighted-average coupon = 5.4187%** (principal-weighted; = $1,300.48M annual coupon / $24,000M).
  *Computed by me from the sourced tranche table.* Round number for the model: **≈5.42%**.
- Gross proceeds at issue price: **$23,925.4M** (i.e. issued at a ~$74.6M aggregate discount to par).
- Underwriting discounts: **$132.9M**. Proceeds before expenses: **$23,792.5M**.
- **Net proceeds as stated by Amgen: $23,766,627,500** ("after deducting the underwriting discounts and our
  estimated expenses related to the offering") → implied offering expenses ≈ **$25.9M**.
- Settlement date March 2, 2023; special mandatory redemption applied to all series **except** the 2063 notes if
  the acquisition failed.
- Stated use of proceeds: "together with borrowings under the Term Loan Credit Agreement and cash on hand, to pay
  the cash consideration for the Acquisition and the payment of fees and expenses related to the Acquisition."

Source for the whole table: `424B2` cover page + Use of Proceeds; tranche list cross-checked to `10K23` R25
("In March 2023, in connection with the acquisition of Horizon, we issued the following series of notes … Total $24,000").

## C.4 Cash on hand vs new debt — how the $27.8bn was actually funded

| $M | Amount | Source |
|---|---:|---|
| Total consideration (purchase price) | **27,833** | `10K23` Note 3 |
| — cash to common shareholders | 26,700 | `10K23` Note 3 |
| — cash to vested options / RSU / PSU holders | 523 | `10K23` Note 3 |
| — fair value of Amgen replacement RSU awards (**non-cash**, 1.7m awards) | 180 | `10K23` Note 3 |
| — Horizon debt settled by Amgen at closing | 382 | `10K23` Note 3 |
| Horizon cash & equivalents acquired | 681 | `10K23` Note 3 |
| **Cash paid for acquisitions, net of cash acquired (FY2023 CF stmt)** | **26,989** | `10K23` R9 |
| New debt gross | **28,000** (24,000 notes + 4,000 term loan) | `424B2`, `10K23` R25 |
| **Net proceeds from issuance of debt (FY2023 CF stmt)** | **27,777** | `10K23` R9 |

**Conclusion for the sources & uses table:** the acquisition was **effectively 100% debt-funded**. Net new debt
proceeds of $27,777M exceed the $26,989M net cash outlay for acquisitions. Amgen's own words: "The acquisition was
funded primarily through our March 2023 debt issuance and borrowings from our term loan credit agreement"
(`10K23` Note 3). Cash on hand was the residual plug for fees/expenses and for the $1,454M of debt repaid and
$647M of debt repurchased in FY2023. Amgen's balance-sheet cash actually **rose** from $7,629M to $10,944M over
FY2023. **There is no disclosed dollar figure for a "cash on hand" contribution to the purchase price** — the
prospectus and Rule 2.7 language says "together with … cash on hand" but never quantifies it. That number is `null`.

## C.5 Transaction fees and expenses

| Item | Amount | Source |
|---|---:|---|
| Acquisition costs recognised in Q4 2023 (closing quarter) | **$487M** total | `10K23` Note 3 |
| — share-based payments for post-combination service, severance, employee-related | 167 | `10K23` Note 3 |
| — **transaction costs** (advisory/legal/other) | **320** | `10K23` Note 3 |
| Bridge facility financing cost expensed Q1 2023 | **98** | `10K23` R25 |
| Notes offering underwriting discounts | **132.9** | `424B2` |
| Notes offering estimated expenses | **~25.9** (derived: 23,792.5 − 23,766.6) | `424B2` |
| **Identifiable one-time deal + financing cost (sum of above)** | **~1,064** | computed |
| Reverse termination fee (antitrust break fee payable by Amgen) | **$974,415,054** | `R2.7` §13; `HZNP-PROXY` |
| Horizon expense-reimbursement cap payable to Amgen | **$278,404,301** (= 1% of the aggregate Horizon-share consideration, implying **$27,840,430,100** of share consideration) | `HZNP-PROXY` |

**Not found:** the scheme document / DEFM14A does **not** disclose an aggregate estimated fees-and-expenses
figure for the transaction (unlike some UK schemes). The expense clause only allocates who bears which category
of cost. Amgen's advisory fees to PJT Partners (lead financial advisor) and Horizon's to Morgan Stanley are
**not disclosed as dollar amounts** in any filing I searched → `null`.

## C.6 Financial advisors

- **Amgen:** PJT Partners (lead financial advisor); Citi and Bank of America as financing leads. `R2.7` §14 —
  "PJT Partners, lead financial advisor to Amgen, is satisfied that sufficient resources are available to
  Acquirer Sub to satisfy in full the consideration payable."
- **Horizon:** Morgan Stanley (rendered the fairness opinion; Rule 3 adviser). `R2.7` §5.

## C.7 Credit ratings actions — SECONDARY SOURCES ONLY, treat with caution

Nothing in Amgen's SEC filings states a rating level or a rating action. From secondary sources:

- **S&P Global Ratings: downgraded Amgen to `BBB+` from `A-`, outlook negative, on/around December 12, 2022**,
  citing the planned Horizon acquisition.
  ([cbonds](https://cbonds.com/news/2091186/), [StreetInsider](https://www.streetinsider.com/Credit+Ratings/S&P+Cuts+Amgen+(AMGN)+Rating+to+BBB++from+A-,+Outlook+Negative/20957691.html))
  The March 2023 senior notes were rated **`BBB+`** by S&P ([S&P Global Ratings](https://www.spglobal.com/ratings/en/regulatory/article/-/view/type/HTML/id/3518200)).
- **Moody's: placed Amgen's `Baa1` rating on review for downgrade on December 12/13, 2022**, and subsequently
  **confirmed `Baa1` with a negative outlook** (review concluded without a downgrade). Moody's assigned `Baa1`
  to the new notes. ([Moody's PR_472274](https://www.moodys.com/research/Moodys-places-Amgens-Baa1-rating-on-review-for-downgrade-affirms--PR_472274),
  [Moody's via Yahoo](https://finance.yahoo.com/news/amgen-inc-moodys-assigns-baa1-143506142.html),
  [researchpool abstract](https://app.researchpool.com/provider/moodys-investors-service/amgen-inc-amgn-moodys-confirms-amgens-baa1-rating-outlook-is-negative-iPs8xR6GnL))

I could not open the primary rating agency releases (paywalled / 403). **Do not treat the exact dates as filing-grade.**
The direction (S&P one notch down to BBB+; Moody's held at Baa1 with negative outlook) is consistent across sources
and consistent with Amgen's stated goal to "maintain a strong investment grade credit profile" (`R2.7`).

## C.8 Amgen's stated deal economics — EXACT LANGUAGE

**Accretion (verbatim, from `R2.7`):**

> "The Acquisition is expected to be accretive to Amgen's revenue and non-GAAP earnings per share **from 2024**."

And in Bradway's quote in the same announcement:

> "The acquisition of Horizon will drive growth in Amgen's revenue and non-GAAP EPS and is expected to be
> **accretive from 2024**."

Section heading in the same document: *"Strong financial profile with non-GAAP EPS accretion from 2024 and
significant cash flow generation…"*

⚠️ **Accretion was promised on a NON-GAAP EPS basis only, and from FY2024 — not FY2023, and not on GAAP EPS.**
Model this accordingly.

**Cost synergies (verbatim, from `R2.7`) — VERIFIED, and the brief's "~$500M by year 3" is right but the exact
wording is "at least $500 million … by the end of the third fiscal year following Completion":**

> "The Acquisition is expected to deliver annual pre-tax cost synergies of **at least $500 million by the end of
> the third fiscal year following Completion**."

Completion was October 6, 2023 → third fiscal year following completion ends **December 31, 2026**.
Note it is a **floor** ("at least"), **pre-tax**, and **cost** synergies only — no revenue synergies were quantified.

**Other stated commitments (all `R2.7`):**
- Combined-group FCF of "approximately $10 billion over the twelve months through Q3 2022" would enable de-levering.
- "Amgen's goal is to maintain a strong investment grade credit profile with debt leverage that is in-line with
  current levels by the end of 2025," supported by "**over $10 billion of debt retirement** through that period."
- "Amgen remains committed to growing its annual dividend over time."
- "Amgen is not providing or updating 2022 or 2030 guidance as a result of the Acquisition."

---

# PART D — Amgen market data at the valuation date

| Item | Value | As-of | Source |
|---|---:|---|---|
| AMGN closing price | **$281.99** | 11/29/2022 (unaffected date) | `YF` — **secondary** |
| AMGN closing price | **$278.65** | 12/9/2022 (valuation date) | `YF` — **secondary** |
| AMGN closing price | $276.78 | 12/12/2022 (announcement day) | `YF` — **secondary** |
| Shares outstanding | **533,579,206** | 10/31/2022 (latest practicable date disclosed pre-announcement) | `10Q3-22` cover page / `XBRL` `dei:EntityCommonStockSharesOutstanding` |
| Shares outstanding (balance-sheet) | 533.5m | 9/30/2022 | `10Q3-22` R4 |
| Diluted WASO | 541m (FY2022) / 539m (Q4 2022) | FY2022 | `10K22` R3 / `ER22` |
| **Market capitalization** | **$148,682M** | 12/9/2022 | computed: 533,579,206 × $278.65 |
| Market capitalization | $150,463M | 11/29/2022 | computed: 533,579,206 × $281.99 |
| Total debt | 38,704 | 9/30/2022 | `10Q3-22` R4 |
| Cash + marketable securities | 11,478 | 9/30/2022 | `10Q3-22` R4 |
| Net debt | 27,226 | 9/30/2022 | computed |
| **Enterprise value** | **$175,908M** | 12/9/2022 price + 9/30/2022 net debt | computed |

⚠️ The share prices come from Yahoo Finance, not a filing. They are **unadjusted closes** (Yahoo's adjusted-close
series is dividend-adjusted and would be wrong for market-cap math). The 12/9/2022 and 11/29/2022 *Horizon* prices
in the deal brief ($97.29 and $78.76) **are confirmed in a primary source** — `R2.7` states the offer represented
"a premium of approximately 47.9% to the closing price of **$78.76** per Company Share on November 29, 2022 … and
a premium of approximately 19.7% to the closing price of **$97.29** per Company Share on December 9, 2022."
`R2.7` also states the deal "values the entire issued and to be issued ordinary share capital of the Company at
approximately **$27.8 billion** on a fully diluted basis and implies an **enterprise value of approximately
$28.3 billion**."

## D.1 Amgen FY2023 guidance as originally issued (January 31, 2023, `ER22`)

> "For the full year 2023, **excluding any contribution from the announced acquisition of Horizon Therapeutics**,
> the Company expects: Total revenues in the range of **$26.0 billion to $27.2 billion**. On a GAAP basis, EPS in
> the range of **$13.16 to $14.41**, and a tax rate in the range of **17.0% to 18.5%**. On a non-GAAP basis, EPS
> in the range of **$17.40 to $18.60**, and a tax rate in the range of **18.0% to 19.0%**. Capital expenditures to
> be approximately **$925 million**. Share repurchases **not to exceed $500 million**."

GAAP→non-GAAP bridge as given: acquisition-related expenses of **$4.19–$4.24** per share (net of ~$1.15/share of
related tax). **Critical modelling note: this guidance explicitly EXCLUDES Horizon.** It is the correct
"standalone acquirer" baseline for an accretion/dilution model with a 2023 pro-forma year.

Actual FY2023: revenue $28,190M, GAAP diluted EPS $12.49, non-GAAP diluted EPS $18.65 (top of the guided range),
with Horizon included from October 6.

---

# PART E — Post-close reality check

## E.1 Revenue

| $M | FY2022 (Amgen standalone) | FY2023 | FY2024 | FY2025 |
|---|---:|---:|---:|---:|
| Total revenues | 26,323 | 28,190 | **33,424** | 36,751 |
| Product sales | 24,801 | 26,910 | 32,026 | 35,148 |

Horizon contributed **$955M of total revenues** ($954M of product sales) and a **$1.2bn net loss** in the
Oct 6 – Dec 31, 2023 stub period, "inclusive of $633 million of inventory fair value step-up amortization and
$479 million of intangible asset amortization recorded in Cost of sales" (`10K23` Note 3; `ER23`).

**Pro forma (unaudited) as if Horizon had been owned from 1/1/2022** (`10K23` R56):
FY2023 pro forma revenue **$30,969M**, pro forma net income **$5,383M**; FY2022 pro forma revenue **$29,964M**,
pro forma net income **$2,381M**.

## E.2 Horizon product contribution

| Product ($M) | FY2023 (Oct 6–Dec 31 only) | FY2024 | FY2025 |
|---|---:|---:|---:|
| **TEPEZZA** | 448 | **1,851** | **1,903** |
| KRYSTEXXA | 272 | 1,185 | 1,340 |
| UPLIZNA | 65 | 379 | not separately disclosed |
| Ultra-Rare products (RAVICTI, PROCYSBI, etc.) | 164 | 758 | not separately disclosed |
| **Horizon-derived total** | **949** | **4,173** | n/a |

Sources: `10K25` R55 (revenue disaggregation by product, FY2023/24/25 for TEPEZZA and KRYSTEXXA);
`ER24` product sales table (UPLIZNA $379M FY2024, Ultra-Rare $758M FY2024; FY2023 comparatives $65M / $164M).
UPLIZNA and the Ultra-Rare bundle are folded into "Other products" in the FY2025 10-K disaggregation → `null`
for FY2025.

## E.3 Did the TEPEZZA growth thesis hold? — **No, not the growth part.**

| | TEPEZZA sales | Note |
|---|---:|---|
| FY2021 (Horizon standalone) | $1,661M | Horizon reported — *not sourced here; see gaps* |
| FY2022 (Horizon standalone) | ~$1,966M | Horizon reported — *not sourced here; see gaps* |
| FY2023 (Amgen, Oct 6–Dec 31 stub) | $448M | `10K25` R55 |
| FY2024 (first full Amgen year) | **$1,851M** | `10K25` R55 |
| FY2025 | **$1,903M** (+2.8% YoY) | `10K25` R55 |

The deal thesis at announcement was that Amgen's "global presence and world-class biologics capabilities will
enable us to reach many more patients with first-in-class medicines like TEPEZZA" (`R2.7`). Two full years after
close, **TEPEZZA is running at ~$1.9bn and growing ~3% a year** — essentially flat versus its pre-deal run rate,
with the incremental growth coming almost entirely from ex-US launches (ROW went $7M → $16M → $145M) while
**US TEPEZZA sales declined in 2025** ($1,835M FY2024 → $1,758M FY2025). The rest of the Horizon portfolio has
done better: KRYSTEXXA grew from $1,185M (FY2024) to $1,340M (FY2025), +13%.

## E.4 Impairments on Horizon assets through FY2025 — **NONE FOUND**

Amgen recognised these intangible-asset impairments in the post-close period, and **none of them relate to
Horizon-acquired assets**:

| Year | Charge | Asset | Source |
|---|---:|---|---|
| FY2023 | $783M (IPR&D) | **AMG 340 (Teneobio acquisition)** — development terminated | `10K24` R22 |
| FY2023 | $851M total intangible impairment | includes the AMG 340 write-off | `XBRL` `ImpairmentOfIntangibleAssetsExcludingGoodwill` |
| FY2024 | $159M | not attributed to Horizon in the footnote | `XBRL` |
| FY2025 | **$1,200M** (finite-lived) | **OTEZLA** developed-product-technology rights — $800M in Q1-2025 (fair value $4.0bn vs $4.8bn carrying) + $400M in Q3-2025 (fair value $3.0bn vs $3.4bn carrying), driven by IRA Medicare price setting effective 1/1/2027 | `10K25` R22/R92 |

Otezla came from the 2019 Celgene deal, not Horizon. The Horizon developed-product-technology rights
($19,590M at acquisition) and IPR&D ($1,060M) had **not been impaired through FY2025**. Amgen's total intangibles
went $32,641M (12/31/2023) → $27,699M (12/31/2024) → $22,276M (12/31/2025) — that decline is **amortization**
($4.8bn FY2024, $4.3bn FY2025), plus the Otezla charge, not Horizon write-downs.

Goodwill from Horizon was $3,111M; total goodwill $18,629M (12/31/2023) → $18,637M (12/31/2024), no impairment.

## E.5 Horizon purchase price allocation (for the model's PPA/DTA mechanics)

| $M | Amount |
|---|---:|
| Cash and cash equivalents | 681 |
| Inventories (incl. fair value step-up, ~27-month turnover) | 5,025 |
| Property, plant and equipment, net | 318 |
| **Finite-lived intangibles — developed-product-technology rights** (WA life ~10 yrs, straight-line) | **19,590** |
| IPR&D | 1,060 |
| **Goodwill** (not tax-deductible) | **3,111** |
| Deferred tax asset (anticipatory foreign tax credits) | 834 |
| Deferred tax liability | (2,492) |
| Other assets and liabilities, net | (294) |
| **Total assets acquired, net = total consideration** | **27,833** |

Source: `10K23` Note 3, "Summary of Total Consideration for Horizon Therapeutics plc".

---

# Gaps & Unsourced Items

Set to `null` in the JSON. Nothing below has been estimated.

1. **Gross interest expense / interest income split.** Amgen reports only "Interest expense, net." No separate
   "interest and other income" line exists on the income statement. `null`.
2. **Dollar amount of cash on hand used to fund the acquisition.** Never quantified in any filing; the prospectus
   and Rule 2.7 both say "together with … cash on hand" without a number. `null`.
3. **Aggregate transaction fees and expenses (advisory + legal + financing, all-in).** No filing discloses a total.
   The recoverable pieces are: $320M transaction costs (Q4-2023), $98M bridge cost (Q1-2023), $132.9M underwriting
   discounts, ~$25.9M offering expenses. Individual advisor fees (PJT Partners, Citi, BofA, Morgan Stanley) are
   `null`. The Irish scheme document does not carry an aggregate-expenses disclosure.
4. **FY2020 non-GAAP EPS on the FY2022 policy basis.** Never published. `null`. Use $16.60 (as reported) or
   $16.07 (as revised in Feb-2022) with an explicit caveat, but do not compare either to FY2022's $17.69.
5. **AMGN share prices** are from Yahoo Finance, not a filing. Flagged as secondary. If a filing-grade price is
   required for the memo, replace with a Nasdaq/Bloomberg tearsheet.
6. **Credit rating actions** are secondary-source only; the primary Moody's/S&P releases are paywalled. Exact
   action dates should not be treated as verified.
7. **Amgen's non-GAAP effective tax rate for FY2023 and FY2024** was not extracted (only FY2020–FY2022). `null`.
8. **Horizon standalone TEPEZZA FY2021/FY2022 sales** are from Horizon's own filings (CIK 0001492426) which are
   outside this workstream — the FY2021 $1,661M / FY2022 ~$1,966M figures above are **flagged as not verified here**
   and are set to `null` in the JSON. Pull them from Horizon's FY2022 10-K in the target workstream.
9. **Coupon on the $100M "Other notes due 2097"** is not disclosed. Excluded from weighted-average coupon math.
10. **Weighted-average cost of debt** as a *cash* measure is complicated by $6,650M notional of fixed-to-floating
    swaps at 12/31/2022 and 12/31/2023. The coupon-weighted averages given (3.539% / 4.324%) are pre-swap.
    A post-swap effective rate is `null` (Amgen discloses the swap spreads but not a blended all-in rate).
    Cross-check available: FY2022 interest paid $1.2bn on ~$38.9bn debt ≈ 3.1% cash cost; FY2023 interest paid
    $2.4bn (`10K23` R25).
