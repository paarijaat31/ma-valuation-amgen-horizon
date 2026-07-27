# Trading Comparable Companies — Horizon Therapeutics plc (HZNP)

**Valuation date:** December 9, 2022 (last trading day before the Rule 2.7 announcement)
**Unaffected date:** November 29, 2022
**Target:** Horizon Therapeutics plc, CIK 0001492426
**All financials in USD millions; per-share figures in actual USD; share counts in millions.**

Companion machine-readable file: `data/trading_comps.json`.

---

## 0. The banker comp set — FINDING: **it does not exist**

I searched Horizon's scheme document / DEFM14A in full.

> Horizon Therapeutics plc, **DEFM14A filed 2023-01-23**, SEC accession `0001193125-23-012549`
> https://www.sec.gov/Archives/edgar/data/1492426/000119312523012549/d418961ddefm14a.htm

There is **exactly one fairness opinion** in the document, delivered by **Morgan Stanley & Co. LLC**, dated
December 10, 2022. Its "Summary of Financial Analyses" contains only:

1. **Discounted Cash Flow Analysis** — FY2023–2032 UFCF, terminal perpetuity growth **−4% to −1%**,
   WACC **8.9%–10.2%**, discounted to 12/31/2022 with mid-year convention, adjusted for management's
   expected **net debt of ~$290mm at 12/31/2022** → implied **$101–$133 per share**.
2. **Sum-of-the-Parts DCF** — separate DCFs for TEPEZZA, KRYSTEXXA, UPLIZNA, the Rare Disease BU
   (RAVICTI/PROCYSBI/ACTIMMUNE) and development candidates (HZN-825, daxdilimab, dazodalibep, HZN-1116,
   ARO-XDH), FY2023–2037, terminal decline **−15% to −100%** → implied **$102–$113 per share**.
3. *"For reference only, and not as a component of its fairness analysis"*: **Premia Paid Analysis**
   (all-cash global biopharma targets >$10bn since 2014, announced on or before 12/8/2022; 25th–75th
   percentile premia **39%–64%** to unaffected → **$109–$130**; 45%–85% to 30-day VWAP → **$102–$131**),
   **Historical Trading Range** (52 weeks to 11/29/2022: low **$57.84** on 9/1/2022, high **$117.49** on
   4/21/2022), and **Analyst Price Targets**.

**There is no "Selected Companies Analysis", no "Comparable Companies Analysis" and no trading-comparables
list anywhere in the document.** The strings `Selected Compan`, `Comparable Compan`, `EV/` and
`Enterprise Value/` return **zero hits** in the full stripped text of the DEFM14A. Morgan Stanley simply did
not run trading comps on this deal — a defensible choice given Horizon's revenue is concentrated in two
launch-phase orphan assets with idiosyncratic patent/generic risk profiles.

Related sourcing facts from the same document:
- **Goldman Sachs did not advise on this transaction.** The only three "Goldman" hits in the DEFM14A are
  incidental. Amgen was advised by **Citi** and **PJT Partners**; Citibank was administrative agent on
  Amgen's **$28.5bn bridge credit agreement** (entered 12/12/2022).
- Horizon's second adviser, **J.P. Morgan**, worked the process alongside Morgan Stanley but **delivered no
  fairness opinion**. Amgen, as acquirer, published none either.

**Consequence:** the comp set below is entirely my own construction and **cannot be weighted toward, or
reconciled against, a banker list for this deal.** This is a genuine gap, not an omission.

Other primary-source anchors picked up from the DEFM14A and used below:

| Item | Value | Source |
|---|---|---|
| HZNP close, 12/9/2022 | **$97.29** | DEFM14A, Board reasons ("approximately 19.7% to the closing price of $97.29 per Horizon Share on December 9, 2022, the last full trading day prior to the Rule 2.7 Announcement") |
| HZNP close, 11/29/2022 (unaffected) | **$78.76** | DEFM14A ("premium of… approximately 47.9% to the closing price of $78.76 per share on November 29, 2022") |
| HZNP ordinary shares outstanding, 12/9/2022 | **226,962,593** | DEFM14A, Transaction Agreement §(c) Capitalization |
| Options / RSUs / PSUs (max), 12/9/2022 | 4,997,294 / 3,581,805 / 1,909,313 | same |
| Mgmt expected net debt, 12/31/2022 | ~$290mm | DEFM14A, MS DCF |

Both share prices in the deal brief are therefore **VERIFIED against a primary SEC filing**.

---

## 1. Selection rationale

Horizon's profile at the valuation date: ~$3.6–3.7bn LTM revenue, ~25% LTM growth, high gross margin,
US-centric, commercial-stage, rare/orphan and severe autoimmune-inflammatory, GAAP-profitable but with
large acquired-intangible amortisation, and a serial acquirer of assets.

### INCLUDED (6)

| Ticker | Why it is in |
|---|---|
| **JAZZ** | The closest *structural* analogue: Irish plc, US-centric commercial specialty pharma, levered buy-and-build, revenue almost identical to HZNP ($3,584mm LTM vs $3,701mm), same GAAP-earnings-obscured-by-amortisation profile. If you only pick one comp, this is it. |
| **BMRN** | The closest *therapeutic-area* analogue: pure-play rare/orphan disease, enzyme replacement + VOXZOGO. Commercial, profitable at the operating line, no pipeline-only distortion. Sets the top of the EV/Revenue range. |
| **NBIX** | Commercial-stage, single-franchise (INGREZZA, tardive dyskinesia — orphan-adjacent CNS), HZNP-like growth (+29.9% LTM), high gross margin, US-only. Structurally very similar to a TEPEZZA-driven Horizon. |
| **UTHR** | Rare disease (pulmonary arterial hypertension), commercial, durably and unambiguously profitable (55.1% LTM EBITDA margin). The cleanest read on what a mature rare-disease cash machine trades for, and the floor of the EV/EBITDA range. |
| **INCY** | Closest *revenue-scale* match ($3,331mm LTM). Commercial-stage, high gross margin, US-centric, concentrated lead product (JAKAFI) plus a launch asset (OPZELURA) — the same "one big drug plus one launch" shape as KRYSTEXXA plus TEPEZZA. |
| **VRTX** | Deliberate top-of-range anchor: the gold-standard high-margin rare-disease franchise (cystic fibrosis). Included because it defines what the market will pay for durable orphan economics at scale. **Flagged as a size outlier** ($70.4bn EV vs $9.5–18.5bn for the rest) carrying a monopoly/scarcity premium Horizon does not merit. |

### EXCLUDED — and why

| Ticker | Reason for exclusion |
|---|---|
| **SRPT** Sarepta | Commercial rare disease (DMD) with HZNP-like growth (+35.7%) but **deeply loss-making**: LTM GAAP operating income −$429mm, LTM EBITDA −$494mm. EV/EBITDA and P/E are mathematically NM. Shown in the memo table below; excluded from all statistics. |
| **ALNY** Alnylam | Rare-disease RNAi **platform**, commercial but pre-profit (LTM operating income −$791mm). EV/LTM revenue of 28.3x is platform/pipeline value, not an operating multiple. Memo table only. |
| **RARE** Ultragenyx | Pre-profit, ~$350mm revenue, sub-scale. Would only add noise. |
| **IONS** Ionis | Royalty/partnership-driven platform economics, loss-making, revenue quality not comparable to a wholly-owned commercial franchise. |
| **FOLD** Amicus | Sub-scale (~$300mm revenue) and loss-making. |
| **ARGX** argenx | Foreign private issuer (20-F filer, Netherlands/Belgium), essentially pre-revenue at 9/30/2022 (VYVGART launched late 2021), heavily loss-making. Not a US-GAAP LTM comp. |
| **APLS** Apellis | Effectively pre-commercial at the valuation date (SYFOVRE approved Feb 2023). No LTM revenue base. |
| **INSM** Insmed | Sub-scale (~$220mm revenue) and heavily loss-making. |
| **BPMC** Blueprint | Sub-scale and loss-making. |
| **ALKS** Alkermes | CNS specialty with a meaningful contract-manufacturing/royalty revenue mix, marginal GAAP profitability, and it was mid-proxy-fight/Mural spin planning. Business mix and margin structure are not comparable to a two-product orphan franchise. |
| **AMGN** Amgen | Acquirer, not a comp. |

Net effect: the set skews, as instructed, toward **profitable, commercial-stage, rare-disease specialty
biopharma**. Every pre-revenue and heavily loss-making name is out of the statistics; the two most
defensible loss-makers (SRPT, ALNY) are shown separately with **NM** flags so the reader can see them
without letting them move the medians.

---

## 2. EBITDA basis — read this before using any EV/EBITDA number

**EBITDA = GAAP operating income (`us-gaap:OperatingIncomeLoss`) + depreciation & amortisation taken from
the cash-flow statement.** Applied identically to all seven companies including Horizon.

- **No** add-back of stock-based compensation, acquired IPR&D, impairment, inventory step-up, restructuring
  or contingent-consideration remeasurement. This is a strictly GAAP-based EBITDA and is deliberately **not**
  the companies' own "adjusted EBITDA".
- **LTM construction:** `FY2021 (10-K) + 9M 2022 (Q3'22 10-Q) − 9M 2021 (Q3'22 10-Q comparative)`.
  Every one of these companies has a December 31 fiscal year end, so the LTM window is exactly the four
  quarters ended 9/30/2022.
- For Horizon **both** bases are shown (GAAP-based $1,064.7mm and company-reported adjusted EBITDA
  $1,429.1mm) so the target can be compared on either footing.

**Net debt basis:** total borrowings at balance-sheet **carrying** value (current + non-current) + NCI +
preferred − (cash & equivalents + short- and long-term **marketable debt** securities). **Operating and
finance lease liabilities are excluded from debt for all companies.** Restricted cash and strategic equity
securities are excluded from cash. All balance-sheet data as of **2022-09-30** from the Q3 2022 10-Q.
None of the seven companies had NCI or preferred stock outstanding.

**Share count basis:** market cap uses **cover-page shares outstanding from the Q3 2022 10-Q**
(`dei:EntityCommonStockSharesOutstanding`), i.e. actual **basic** shares outstanding — *not* a
treasury-stock-method fully diluted count. See gaps.

---

## 3. Comp table — all market data as of **2022-12-09** unless noted

### 3a. Capitalisation

| | JAZZ | BMRN | NBIX | UTHR | INCY | VRTX |
|---|---:|---:|---:|---:|---:|---:|
| Share price 12/9/22 ($) | 151.95 | 102.33 | 117.24 | 280.43 | 82.34 | 312.22 |
| Share price 11/29/22 ($) | 155.65 | 97.12 | 121.74 | 271.03 | 77.80 | 316.33 |
| Shares o/s (mm) | 62.966 | 185.849 | 96.134 | 45.577 | 222.475 | 256.691 |
| Shares as-of date | 11/2/22 | 10/25/22 | 10/28/22 | 10/26/22 | 10/25/22 | 10/21/22 |
| **Market cap** | 9,567.7 | 19,017.9 | 11,270.8 | 12,781.1 | 18,318.6 | 80,144.2 |
| Total debt | 5,726.8 | 1,082.0 | 169.2 | 800.0 | 0.0 | 0.0 |
| Cash + investments | 899.4 | 1,646.1 | 1,162.0 | 4,059.4 | 2,977.1 | 9,770.7 |
| **Net debt / (net cash)** | 4,827.5 | (564.0) | (992.8) | (3,259.4) | (2,977.1) | (9,770.7) |
| **Enterprise value** | **14,395.2** | **18,453.9** | **10,278.0** | **9,521.7** | **15,341.5** | **70,373.5** |

### 3b. LTM operating results (four quarters ended 9/30/2022)

| | JAZZ | BMRN | NBIX | UTHR | INCY | VRTX |
|---|---:|---:|---:|---:|---:|---:|
| LTM revenue | 3,584.0 | 2,008.3 | 1,388.7 | 1,860.0 | 3,330.8 | 8,700.6 |
| LTM revenue growth YoY | 25.2% | 8.6% | 29.9% | 12.4% | 14.3% | 22.0% |
| LTM GAAP operating income | 247.2 | 108.2 | 109.3 | 973.9 | 620.1 | 4,151.6 |
| + LTM D&A | 649.4 | 103.4 | 14.2 | 50.7 | 64.5 | 143.7 |
| **= LTM EBITDA (GAAP basis)** | **896.6** | **211.6** | **123.5** | **1,024.6** | **684.6** | **4,295.3** |
| EBITDA margin | 25.0% | 10.5% | 8.9% | **55.1%** | 20.6% | 49.4% |
| LTM GAAP net income | (18.7) | 83.9 | 58.2 | 707.4 | 876.0 | 3,273.2 |
| LTM wtd-avg diluted shares (mm) | 64.0 | 192.5 | 98.3 | 48.4 | 223.6 | 257.7 |
| LTM GAAP diluted EPS ($) | (0.29) | 0.44 | 0.59 | 14.62 | 3.92 | 12.70 |
| LTM non-GAAP diluted EPS ($) | 17.42 | n/a | 2.27 | n/a | 2.27 | 17.48 |

### 3c. Multiples

| | JAZZ | BMRN | NBIX | UTHR | INCY | VRTX |
|---|---:|---:|---:|---:|---:|---:|
| **EV / LTM revenue** | 4.02x | 9.19x | 7.40x | 5.12x | 4.61x | 8.09x |
| **EV / LTM EBITDA** | 16.1x | *87.2x* | *83.2x* | 9.3x | 22.4x | 16.4x |
| **P/E (GAAP LTM)** | **NM** (neg.) | **NM** (235x) | **NM** (198x) | 19.2x | 21.0x | 24.6x |
| P/E (non-GAAP LTM) | 8.7x | n/a | 51.6x | n/a | 36.3x | 17.9x |

### 3d. FY2022E / FY2023E from company guidance (labelled: **guidance, not consensus**)

| | FY2022E revenue guidance | FY2022E EBITDA guidance | FY2023E |
|---|---|---|---|
| JAZZ | $3,600–$3,700mm (total revenues, raised 11/9/22) | none | not given at Q3'22 |
| BMRN | $2,060–$2,160mm (total revenues, reaffirmed 10/26/22) | none | not given at Q3'22 |
| NBIX | **none at total-company level**; INGREZZA net product sales $1,400–$1,425mm (raised 11/1/22) | none | not given at Q3'22 |
| UTHR | **none — UTHR issues no financial guidance** | none | none |
| INCY | **none at total-company level**; JAKAFI $2,380–$2,400mm, other Heme/Onc $200–$210mm (11/1/22) | none | not given at Q3'22 |
| VRTX | $8,800–$8,900mm (product revenue, raised 10/27/22) | none | not given at Q3'22 |
| **HZNP** | **$3,590–$3,610mm net sales (raised 11/2/22)** | **$1,320–$1,340mm adjusted EBITDA (raised 11/2/22), incl. $52.5mm acquired IPR&D & milestones** | not given at Q3'22 |

No comp guided FY2023 in its Q3 2022 release — all six gave 2023 guidance at the J.P. Morgan Healthcare
Conference in January 2023, i.e. **after** the valuation date. No consensus feed was available and none has
been invented. See gaps.

---

## 4. Set statistics

Percentiles are linear-interpolated (Excel `PERCENTILE.INC` convention).

| Statistic | EV/LTM Revenue | EV/LTM EBITDA | EV/LTM EBITDA *ex sub-scale* | P/E (GAAP) | P/E (non-GAAP) |
|---|---:|---:|---:|---:|---:|
| Min | 4.02x | 9.3x | 9.3x | 19.2x | 8.7x |
| 25th pctile | 4.74x | 16.1x | 14.4x | 20.1x | 15.6x |
| **Median** | **6.26x** | **19.4x** | **16.2x** | **21.0x** | **27.1x** |
| Mean | 6.41x | 39.1x | 16.0x | 21.6x | 28.6x |
| 75th pctile | 7.92x | 68.0x | 17.9x | 22.8x | 40.1x |
| Max | 9.19x | 87.2x | 22.4x | 24.6x | 51.6x |
| n | 6 | 6 | 4 | **3** | 4 |

**Exclusions, stated explicitly:**

- **EV/LTM Revenue — nothing excluded.** All six.
- **EV/LTM EBITDA — nothing excluded under the stated rule** (exclude negative or >100x; the maximum here
  is 87.2x). *However*, BMRN (87.2x) and NBIX (83.2x) are economically meaningless: both have LTM EBITDA
  under $215mm on multi-billion enterprise values because they were reinvesting essentially all gross
  profit. The mean of 39.1x is worthless. **Use the median (19.4x), or the `ex sub-scale` column
  (median 16.2x, n=4: JAZZ, UTHR, INCY, VRTX)**, which is the honest read.
- **P/E (GAAP) — three of six excluded:** **JAZZ** (LTM GAAP net income of −$18.7mm; negative),
  **BMRN** (234.7x) and **NBIX** (198.0x) — both absurd, driven by near-zero GAAP earnings. n = 3, which
  is too thin to lean on. Note also that **INCY's 21.0x is itself low-quality**: its LTM GAAP net income of
  $876.0mm is inflated by a **$443.8mm deferred-tax valuation-allowance release in Q4 2021**.
  **The GAAP P/E row should not be used to value Horizon.** The non-GAAP P/E row is the meaningful one,
  and even that is wide (8.7x–51.6x) because these companies' non-GAAP definitions differ.
- **SRPT and ALNY are excluded from every statistic** (memo table below).

---

## 5. Memo — loss-making rare-disease names, NM, excluded from all statistics

| | SRPT | ALNY |
|---|---:|---:|
| Share price 12/9/22 ($) | 118.36 | 231.33 |
| Share price 11/29/22 ($) | 117.10 | 204.79 |
| Shares o/s (mm) | 87.783 | 123.028 |
| Market cap | 10,389.9 | 28,460.1 |
| Total debt | 1,542.8 | 1,016.0 |
| Cash + investments | 2,072.5 | 2,242.3 |
| Enterprise value | 9,860.2 | 27,233.8 |
| LTM revenue | 876.0 | 960.9 |
| LTM revenue growth YoY | 35.7% | 28.2% |
| LTM GAAP operating income | (535.2) | (791.0) |
| LTM EBITDA | **(493.7)** | n/a |
| LTM GAAP net income | (716.2) | (1,182.1) |
| **EV / LTM revenue** | 11.26x | 28.34x |
| **EV / LTM EBITDA** | **NM** (negative) | **NM** |
| **P/E** | **NM** (negative) | **NM** (negative) |

ALNY's total debt above is the $1,016.0mm convertible only. ALNY also carried **$1,267.7mm of "liability
related to the sale of future royalties"** at 9/30/2022, which a strict analyst would treat as debt-like;
including it would take ALNY's EV to ~$28.5bn. ALNY's LTM D&A is not disclosed in the Q3'22 10-Q in a form
comparable to the rest, so its LTM EBITDA is null rather than estimated.

---

## 6. Horizon's own trading multiples — same basis, both dates

Built with the identical GAAP-based methodology. HZNP financials as of Q3 2022 10-Q (filed 2022-11-02,
accession `0000950170-22-020973`).

| | **12/9/2022** (valuation date) | **11/29/2022** (unaffected) |
|---|---:|---:|
| Share price | $97.29 | $78.76 |
| Shares outstanding (mm) | 226.963 *(exact, per DEFM14A, as of 12/9/22)* | 226.621 *(10-Q cover, as of 10/27/22 — nearest available)* |
| Market cap | 22,081.2 | 17,848.7 |
| Total debt (9/30/22) | 2,565.1 | 2,565.1 |
| Cash & equivalents (9/30/22) | 2,130.5 | 2,130.5 |
| **Net debt** | 434.6 | 434.6 |
| **Enterprise value** | **22,515.8** | **18,283.3** |
| LTM revenue | 3,701.5 | 3,701.5 |
| LTM revenue growth YoY | 25.2% | 25.2% |
| LTM GAAP operating income | 676.6 | 676.6 |
| + LTM D&A | 388.2 | 388.2 |
| **LTM EBITDA (GAAP basis)** | **1,064.7** (28.8% margin) | 1,064.7 |
| *LTM adjusted EBITDA (company-defined)* | *1,429.1 (38.6% margin)* | *1,429.1* |
| LTM GAAP net income | 574.3 | 574.3 |
| LTM GAAP diluted EPS | $2.43 | $2.43 |
| LTM non-GAAP diluted EPS | $5.07 | $5.07 |
| **EV / LTM revenue** | **6.08x** | **4.94x** |
| **EV / LTM EBITDA (GAAP basis)** | **21.2x** | **17.2x** |
| *EV / LTM adjusted EBITDA* | *15.8x* | *12.8x* |
| **P/E (GAAP)** | **40.0x** | **32.4x** |
| P/E (non-GAAP) | 19.2x | 15.5x |

HZNP LTM components (all from Horizon filings): revenue = FY21 $3,226.4 + 9M22 $2,687.0 − 9M21 $2,211.9;
GAAP operating income = $543.1 + $443.5 − $310.0; D&A = $353.8 + $291.6 − $257.2; GAAP net income =
$534.5 + $401.1 − $361.3; company adjusted EBITDA = $1,284.3 + $1,013.1 − $868.3.

### Where HZNP sat versus the set

| | HZNP 11/29 (unaffected) | HZNP 12/9 (leak-affected) | Comp median | Deal at $116.50 |
|---|---:|---:|---:|---:|
| EV / LTM revenue | 4.94x | 6.08x | **6.26x** | ~7.6x |
| EV / LTM EBITDA (GAAP) | 17.2x | 21.2x | **19.4x** (16.2x ex sub-scale) | ~26.6x |
| EV / LTM adj. EBITDA | 12.8x | 15.8x | n/a | ~19.8x |
| P/E (GAAP) | 32.4x | 40.0x | 21.0x (n=3, low quality) | 47.9x |
| P/E (non-GAAP) | 15.5x | 19.2x | 27.1x | 23.0x |

**Read-through:** on an unaffected basis Horizon traded at a **~21% discount** to the comp-set median
EV/LTM revenue (4.94x vs 6.26x) and roughly in line-to-slightly-below on EV/EBITDA, despite delivering
**25.2% LTM revenue growth — the second-highest in the set** — and a **38.6% adjusted EBITDA margin**.
That discount is the gap the deal premium closed. By 12/9/2022, after the Nov 30 leak, HZNP had already
re-rated to roughly the set median on EV/revenue. The deal EV shown above uses ~238.6mm fully diluted
shares implied by the announced ~$27.8bn equity value at $116.50 plus $434.6mm of net debt (~$28.2bn EV)
and is indicative only — the M&A workstream should compute it properly.

---

## 7. Sourcing — every figure

**Share prices (all comps):** Yahoo Finance daily chart API,
`https://query2.finance.yahoo.com/v8/finance/chart/<TICKER>?period1=1668988800&period2=1671062400&interval=1d&events=div,split`,
pulled for 2022-11-21 → 2022-12-14. **No splits or dividends occurred in the window for any of the eight
comps**, so raw close = adjusted close for all of them (verified from the `events` payload; every row has
`close == adjclose`). 12/9/2022 and 11/29/2022 were both regular trading days, so **no nearest-day
substitution was needed for any name**. Yahoo has **delisted HZNP** and returns no data for it — hence the
target's prices come from the DEFM14A instead, which is a stronger source anyway.

**Horizon's two share prices are primary-sourced** from the DEFM14A (§0 above), not from a price vendor.

**Fundamentals (all comps):** SEC EDGAR XBRL company facts,
`https://data.sec.gov/api/xbrl/companyfacts/CIK##########.json`, cross-checked against the rendered
balance sheets from each Q3 2022 10-Q's XBRL viewer files (`R2.htm`/`R5.htm`).

| Ticker | CIK | Q3 2022 10-Q (balance sheet 9/30/22, 9M22 & 9M21 P&L, cover-page shares) |
|---|---|---|
| JAZZ | 0001232524 | acc. 0001232524-22-000046, filed 2022-11-09 |
| BMRN | 0001048477 | acc. 0001048477-22-000033, filed 2022-10-28 |
| NBIX | 0000914475 | acc. 0000914475-22-000058, filed 2022-11-01 |
| UTHR | 0001082554 | acc. 0001082554-22-000026, filed 2022-11-02 |
| INCY | 0000879169 | acc. 0000879169-22-000010, filed 2022-11-01 |
| VRTX | 0000875320 | acc. 0000875320-22-000038, filed 2022-10-28 |
| SRPT | 0000873303 | acc. 0000950170-22-021213, filed 2022-11-02 |
| ALNY | 0001178670 | acc. 0001178670-22-000026, filed 2022-10-27 |
| HZNP | 0001492426 | acc. 0000950170-22-020973, filed 2022-11-02 |

FY2021 and FY2020 comparatives come from each company's FY2021 Form 10-K via the same XBRL facts feed.
Guidance and non-GAAP figures come from the Q3 2022 and Q4/FY2021 earnings press releases (Form 8-K
Exhibit 99.1); exact URLs are stored per-company in `trading_comps.json` under `sources`.

**Cash figure cross-checks against company-reported totals** (a check that the net-debt build is right):

- BMRN: computed $1,646.1mm = press-release "Total cash, cash equivalents & investments $1,646.1mm" ✓
- NBIX: computed $1,162.0mm = press-release "Total cash, cash equivalents and marketable securities
  $1,162.0mm" ✓ (excludes $94.9mm of strategic equity securities, consistent with the company's own figure)
- INCY: computed $2,977.1mm vs press-release "approximately $3.0 billion" ✓ (excludes $149.1mm of
  long-term equity investments)
- HZNP: computed $2,130.5mm = press-release "Cash Position of $2.13 Billion as of Sept. 30, 2022" ✓

---

## 8. Gaps — every one

1. **No banker comp set exists** (see §0). The primary sanity check requested for this workstream is
   unavailable because Morgan Stanley ran no selected-companies analysis. This is a finding, not a failure
   to search — I read the full DEFM14A text.
2. **Share counts are basic, not treasury-stock-method diluted.** Market caps use cover-page shares
   outstanding from the Q3 2022 10-Qs, with as-of dates between **2022-10-21 and 2022-11-02** — 5 to 7 weeks
   before the 12/9/2022 valuation date. Options, RSUs and in-the-money convertibles are **not** layered in.
   Effect is immaterial for the net-cash names but understates equity value for JAZZ (exchangeable notes)
   and BMRN / NBIX / SRPT / ALNY (convertibles) by an unquantified amount. Rebuilding on a proper TSM basis
   needs strike-price data that is not in XBRL.
3. **Horizon's 11/29/2022 share count is not directly sourced.** 226,621,465 (10-Q cover, as of 10/27/2022)
   is used as the nearest pre-date figure; the 12/9/2022 count of 226,962,593 is exact. The difference moves
   the 11/29 EV by ~$27mm (0.15%) — immaterial but stated for honesty.
4. **FY2023E revenue and EBITDA are null for every comp.** None of the six issued FY2023 guidance in its
   Q3 2022 earnings release; all guided FY2023 in January 2023, after the valuation date. No consensus feed
   was available. **Nothing has been estimated.**
5. **FY2022E EBITDA is null for every comp.** None of the six guides to EBITDA at all. Only Horizon does.
6. **FY2022E revenue is null for NBIX, UTHR and INCY.** NBIX and INCY guide only at product level
   (INGREZZA, JAKAFI); UTHR issues no guidance whatsoever.
7. **UTHR and BMRN have no usable non-GAAP EPS.** UTHR discontinued non-GAAP earnings reporting in 2022;
   BMRN's "Non-GAAP Income" is an EBITDA-like measure, not an EPS. `pe_nongaap` is null for both.
8. **LTM diluted EPS is computed, not filed.** No issuer publishes an LTM EPS, so LTM diluted EPS =
   LTM net income ÷ LTM weighted-average diluted shares, where the share count is itself built additively
   (FY2021 + 9M2022 − 9M2021). This is a standard approximation, not a filed figure.
9. **Debt is at carrying value, not face.** JAZZ: $5,726.8mm carrying vs $5,836.3mm face.
   SRPT: $1,542.8mm carrying vs $1,569.4mm face. Using face would raise EV modestly for these two.
10. **Lease liabilities are excluded from debt** for all companies, for consistency. Most material for
    VRTX ($442.3mm long-term finance lease — including it would raise VRTX EV by ~0.6%) and INCY ($33.6mm).
11. **ALNY's $1,267.7mm royalty-monetisation liability is not in total debt** (memo comp only, flagged).
12. **The GAAP P/E statistic rests on n = 3** and INCY's contribution is distorted by a one-off tax item.
    Treat the GAAP P/E median (21.0x) as indicative at best.
13. **Comp prices are vendor data (Yahoo), not primary filings.** They could not be cross-checked against
    a second free source within this task — Stooq, Nasdaq and WSJ endpoints all blocked automated access.
    HZNP's prices are the exception and are primary-sourced.
14. **Horizon's own figures here are built only to the depth needed for its own multiples** and should be
    superseded by the dedicated Horizon financials workstream.
