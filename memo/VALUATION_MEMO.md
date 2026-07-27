# Valuation Memorandum
## Amgen Inc. / Horizon Therapeutics plc

**Full-cycle M&A valuation model — standalone DCF, trading comparables, precedent transactions, accretion/dilution, and a back-test against the price actually paid.**

| | |
|---|---|
| Acquirer | Amgen Inc. (NASDAQ: AMGN), CIK 0000318154 |
| Target | Horizon Therapeutics plc (NASDAQ: HZNP), CIK 0001492426, Irish-domiciled SEC filer |
| Announced | 2022-12-12 (Irish Takeover Rules Rule 2.7 announcement) |
| Completed | 2023-10-06 (Irish scheme of arrangement) |
| Consideration | 100% cash — $116.50 per share |
| Equity value | $27,840mm on 239.0mm fully diluted shares |
| Enterprise value | ~$28.3bn |
| Unaffected price | $78.76 (2022-11-29) → **47.9% premium** |
| Last pre-announcement close | $97.29 (2022-12-09) → 19.7% premium |
| Financing | 100% new debt: $24.0bn senior notes (8 tranches) + $4.0bn term loan |
| Valuation date | 2022-12-09 · PV date 2022-12-31 |

---

## 1. Why this deal

Both parties were public at announcement, so both sides of the transaction have audited financial statements on EDGAR and a real, observable clearing price. Three features make it an unusually good test case for a full-cycle model:

1. **All-cash, all-debt.** No exchange ratio, no share issuance, no collar. The accretion/dilution question reduces cleanly to acquired earnings plus synergies less incremental interest, which means the answer is driven by the model rather than by financing assumptions.
2. **Management's own projections are public.** Horizon's proxy (DEFM14A, filed 2023-01-23) discloses the board-reviewed standalone long-range plan through 2037 — net sales, NOPAT and unlevered free cash flow, by year. A standalone DCF can therefore run on the target's actual pre-deal forecast rather than on a forecast reverse-engineered to fit the answer.
3. **The target's banker showed its work.** Morgan Stanley's fairness analysis discloses its WACC range, perpetuity growth range, discounting convention and resulting per-share range. That is an independent benchmark to check my own build-up against, which very few deals offer.

## 2. Cost of capital

### 2.1 CAPM build-up

| Input | Low | Base | High | Source / rationale |
|---|---|---|---|---|
| Risk-free rate | 3.57% | 3.57% | 3.57% | 10Y UST constant maturity at 2022-12-09, FRED series DGS10 |
| Equity risk premium | 5.50% | 5.75% | 6.00% | Between Kroll's recommended 6.0% US ERP (from 2022-10-18) and the 5.5% prior level |
| Levered beta | 0.90 | 1.00 | 1.15 | **Assumption — see 2.3** |
| **Cost of equity** | **8.52%** | **9.32%** | **10.47%** | Rf + β × ERP |
| Pre-tax cost of debt | 6.07% | 6.07% | 6.07% | Principal-weighted across Horizon's actual debt (below) |
| Marginal tax rate | 12.5% | 12.5% | 12.5% | Irish statutory trading rate |
| After-tax cost of debt | 5.31% | 5.31% | 5.31% | |
| Weight of debt | 12.7% | 12.7% | 12.7% | Market values at the unaffected date |
| **WACC** | **8.11%** | **8.81%** | **9.82%** | |

### 2.2 Cost of debt

Horizon's actual borrowings at 2022-12-31, from the FY2022 10-K debt footnote:

| Tranche | Principal ($mm) | Rate |
|---|---:|---:|
| 2028 Term Loan B | 1,572 | 6.19% |
| 2026 Term Loans | 418 | 6.44% |
| 5.50% Senior Notes 2027 | 600 | 5.50% |
| **Weighted average** | **2,590** | **6.07%** |

Capital structure weights use **market values at the unaffected date (2022-11-29)**, not at 2022-12-09. By 12/9 the shares had already risen 23.5% on the 11/30 leak of a sale process; using the inflated equity value would have understated the debt weight and biased the WACC downward.

### 2.3 Beta — the model's largest soft input, stated plainly

The intended method was a bottom-up beta: regress three years of weekly returns for each comparable against the S&P 500, unlever each by Hamada, take the median, and relever at Horizon's capital structure. That code is written and is in `model/beta.py`. **It did not run.** No free historical price feed was reachable from this environment: Yahoo Finance returned HTTP 429 on every attempt across both hosts, Stooq served a JavaScript bot wall, Nasdaq's historical endpoint returned zero records for 2022 dates, and Financial Modeling Prep is key-gated. Horizon is also delisted, which removes several fallbacks.

The beta is therefore an **assumption**: base 1.00, range 0.90–1.15. Arguments run both ways. Below 1.0: rare-disease demand is price- and cycle-inelastic and payer-reimbursed specialty pharma is a defensive revenue stream. Above 1.0: Horizon carried real leverage against a mostly net-cash comp set, earnings were concentrated in two products, and the stock fell 51% from a $117.49 closing high in April 2022 to a $57.84 low in September 2022 on the TEPEZZA supply disruption. That is not low-beta behaviour.

### 2.4 Reconciliation to the disclosed banker WACC

Morgan Stanley discounted these same projections at **8.9%–10.2%**, CAPM-derived (DEFM14A). Solving my build-up backwards for the beta that reproduces those endpoints gives **1.02–1.28**.

My WACC range of 8.11%–9.82% overlaps theirs over 8.90%–9.82%. My range sits modestly below theirs, which is the honest read: my assumed beta band tops out at 1.15 where theirs implies up to 1.28. A higher beta would push my DCF values down and, as section 7 shows, would move the deal price further toward the middle of my range rather than the lower half. The conclusion is not sensitive to this in a way that flatters the analysis.

## 3. Standalone DCF

### 3.1 The projections

Source: Horizon DEFM14A 2023-01-23, *Horizon Unaudited Prospective Financial Information*. Board-reviewed long-range plan updated through 2022-12-03, risk-adjusted for probability of technical and regulatory success. These are the target's **own standalone** forecasts, prepared before the deal and containing no acquirer synergies — precisely what a standalone DCF requires.

| Year | Net sales | NOPAT | Unlevered FCF | Discount factor | PV of UFCF |
|---:|---:|---:|---:|---:|---:|
| 2023 | 4,244 | 1,489 | 770 | 0.9587 | 738 |
| 2024 | 5,128 | 2,004 | 1,453 | 0.8810 | 1,280 |
| 2025 | 5,707 | 2,410 | 1,909 | 0.8097 | 1,546 |
| 2026 | 6,098 | 2,588 | 2,225 | 0.7441 | 1,656 |
| 2027 | 6,300 | 2,694 | 2,401 | 0.6839 | 1,642 |
| 2028 | 6,667 | 2,964 | 2,684 | 0.6285 | 1,687 |
| 2029 | 7,118 | 3,217 | 2,872 | 0.5776 | 1,659 |
| 2030 | 7,399 | 3,632 | 3,307 | 0.5308 | 1,755 |
| 2031 | 7,773 | 3,891 | 3,541 | 0.4878 | 1,727 |
| 2032 | 8,168 | 4,073 | 3,712 | 0.4483 | 1,664 |
| | | | | **PV of explicit period** | **15,354** |

Management's UFCF definition, verbatim from the proxy: *"net operating income after tax minus (i) capital expenditures and (ii) tax-effected share-based compensation, plus or minus changes in net working capital."* Note there is **no D&A add-back** in that bridge, which establishes that management's "net operating income" is already struck on a pre-D&A cash basis. That inference matters in 3.3 and again in section 6.

Mid-year discounting convention, PV date 2022-12-31, both matching Morgan Stanley so the output is directly comparable to the disclosed fairness range.

### 3.2 Terminal value — perpetuity growth

The perpetuity growth rate is **negative**, and it has to be. Management's own plan has net sales peaking in 2033 at $8,491mm and declining every year thereafter to $7,418mm by 2037, a -3.3% CAGR. Horizon's value sits in TEPEZZA and KRYSTEXXA, both facing eventual biologic erosion. A positive perpetuity growth rate would contradict the very projections it is being applied to. Range -4.0% to -1.0%, matching Morgan Stanley's, with -2.0% as base.

### 3.3 Terminal value — exit multiple, and an error worth showing

The exit multiple applies to terminal-year EBITDA, which management did not disclose. It is derived as NOPAT ÷ (1 − tax rate), valid because the UFCF bridge shows NOPAT is pre-D&A. That gives $4,655mm for 2032, a 57.0% margin. Sanity check: the same derivation implies a 2023E EBITDA margin of 40.1% against Horizon's FY2022 **actual** company-reported adjusted EBITDA margin of 37.8% — a credible step up. The alternative reading (NOPAT struck after D&A) would imply a 2023E margin near 50% against a 37.8% actual, which is not credible. This is an inference, and it affects only the exit-multiple method; the perpetuity method does not depend on it.

**The multiple itself was initially set wrong, and the model caught it.** The first pass anchored the exit multiple to the trading comp set (9.3x–22.4x, 16.2x median) and used 9.0x–13.0x. Feeding 11.0x into the terminal value implies a perpetuity growth rate of **+1.2%** — a business growing forever, applied to projections that decline after 2033. Trading comps price businesses the market expects to grow; a terminal multiple must price the business as it exists in the terminal year. Recalibrated: perpetuity growth of -4.0% to -1.0% corresponds to implied exit multiples of 6.1x–8.3x, and large-cap pharma carrying heavy loss-of-exclusivity exposure traded around 7x–9x over this period. Both routes agree, so the range is **6.0x–8.5x, base 7.5x**.

### 3.4 Reconciliation of the two terminal methods

| | Perpetuity growth | Exit multiple |
|---|---:|---:|
| Terminal value | 33,648 | 34,911 |
| PV of terminal value | 15,085 | 15,652 |
| Enterprise value | 30,439 | 31,006 |
| Less: net debt | (463) | (463) |
| Equity value | 29,976 | 30,542 |
| **Value per share** | **$125.40** | **$127.76** |
| Terminal value as % of EV | 49.6% | 50.5% |

The two methods agree to within **1.9%** at base case. Cross-checks: the perpetuity terminal value implies a **7.23x** exit multiple against the 7.5x assumed, and the 7.5x exit multiple implies perpetuity growth of **-1.65%** against the -2.0% assumed. Terminal value is 49.6% of enterprise value — below the 60–75% level at which a DCF becomes an argument about the terminal assumption rather than about the business.

**Horizon-length cross-check.** Extending the explicit forecast to 2037, where the terminal year is genuinely in decline rather than one year from peak, gives $127.44 against $125.40 on the 10-year — a 1.6% difference, with terminal value falling to 29.6% of EV. The valuation is not an artefact of where the explicit period is cut off.

### 3.5 Sensitivity

Value per share, perpetuity growth method:

| WACC \\ perpetuity growth | -4.0% | -2.0% | -1.0% |
|---|---:|---:|---:|
| 8.11% (low) | $123.24 | $136.26 | $144.90 |
| 8.81% (base) | $114.50 | $125.40 | $132.51 |
| 9.82% (high) | $103.62 | $112.17 | $117.63 |

Value per share, exit multiple method:

| WACC \\ exit multiple | 6.0x | 7.5x | 8.5x |
|---|---:|---:|---:|
| 8.11% (low) | $120.28 | $134.15 | $143.39 |
| 8.81% (base) | $114.72 | $127.76 | $136.45 |
| 9.82% (high) | $107.27 | $119.23 | $127.20 |

**DCF range: $103.62 – $144.90 per share** (base case $125.40).
Morgan Stanley's disclosed DCF range on the same projections was $101 – $133.

## 4. Trading comparables

As of 2022-12-09. EBITDA is struck identically for every company as GAAP operating income plus D&A from the cash flow statement — no add-backs for SBC, acquired IPR&D, impairment or restructuring. Consistency of basis matters more than the choice of basis.

| Ticker | Company | EV ($mm) | LTM revenue | LTM EBITDA | EV/Revenue | EV/EBITDA | P/E | Rev growth | EBITDA margin |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| JAZZ | Jazz Pharmaceuticals plc | 14,395 | 3,584 | 897 | 4.0x | 16.1x | NM | 25.2% | 25.0% |
| BMRN | BioMarin Pharmaceutical Inc. | 18,454 | 2,008 | 212 | 9.2x | 87.2x | 234.7x | 8.6% | 10.5% |
| NBIX | Neurocrine Biosciences, Inc. | 10,278 | 1,389 | 124 | 7.4x | 83.2x | 198.0x | 29.9% | 8.9% |
| UTHR | United Therapeutics Corporation | 9,522 | 1,860 | 1,025 | 5.1x | 9.3x | 19.2x | 12.4% | 55.1% |
| INCY | Incyte Corporation | 15,342 | 3,331 | 685 | 4.6x | 22.4x | 21.0x | 14.3% | 20.5% |
| VRTX | Vertex Pharmaceuticals Incorporated | 70,374 | 8,701 | 4,295 | 8.1x | 16.4x | 24.6x | 22.0% | 49.4% |
| **HZNP** | **Horizon (target, at $97.29)** | **22,516** | **3,702** | **1,065** | **6.1x** | **21.1x** | **40.0x** | **25.2%** | **28.8%** |

**Selection.** The set is profitable, commercial-stage, mostly rare-disease or specialty biopharma: Jazz (Irish-domiciled specialty, closest structural analogue), Vertex (rare disease at scale), Incyte, United Therapeutics (rare disease, profitable), BioMarin and Neurocrine. Pre-revenue and heavily loss-making names were excluded because their EV/EBITDA and P/E are arithmetically real but economically meaningless.

**A note on this deal specifically:** Morgan Stanley performed **no** selected-companies analysis in the Horizon proxy — its fairness opinion rested on two DCFs only. So unlike the DCF, there is no banker comp set to check this selection against.

### Implied value per Horizon share

| Method | n | p25 | Median | p75 | Implied range |
|---|---:|---|---|---|---|
| EV/LTM Revenue | 6 | 4.74x → $71.67 | 6.26x → $95.11 | 7.92x → $120.72 | $71.67 – $120.72 |
| EV/LTM EBITDA | 4 | 14.37x → $62.32 | 16.22x → $70.52 | 17.89x → $77.93 | $62.32 – $77.93 |
| P/E (GAAP) | 3 | 20.10x → $48.84 | 21.00x → $51.03 | 22.80x → $55.40 | $48.84 – $55.40 |
| P/E (non-GAAP) | 4 | 15.60x → $79.09 | 27.10x → $137.40 | 40.12x → $203.41 | $79.09 – $203.41 |

**Headline trading comps range: $62.32 – $120.72.** Built from the two EV-based methods. The P/E methods are shown but excluded from the range: the GAAP P/E rests on n=3 after excluding loss-making names, and non-GAAP EPS definitions are not consistent across issuers.

**Basis discipline.** Horizon's LTM EBITDA on the comp-set basis is $1,064.7mm, not its company-reported adjusted EBITDA of $1,429.1mm. Applying the GAAP-basis comp multiple to the adjusted figure would give $95.15 per share instead of $70.52 — a 35% overstatement produced entirely by mixing bases. That cross-check is reported in the workbook as a memo line and is deliberately excluded from the range.

**What this range is and is not.** Trading comps give a **minority, standalone** value: what a share is worth to a passive public investor, with no control premium and no synergies. Sanity check that the set is well chosen: the implied range ($62.32–$120.72) brackets Horizon's actual unaffected price of $78.76. An acquirer will essentially never pay a trading-comps value, so judging $116.50 against this band would be a category error.

## 5. Precedent transactions

Acquisitions of commercial-stage biopharma with meaningful revenue, announced 2018 through the Horizon announcement. Nothing after 2022-12-12 is included, since a valuation dated 2022-12-09 cannot use information that did not exist.

| Announced | Acquirer / Target | Consideration | EV ($mm) | EV/Revenue | EV/EBITDA | Premium to unaffected |
|---|---|---|---:|---:|---:|---:|
| 2020-12-12 | AstraZeneca PLC / Alexion Pharmaceuticals, Inc. | Cash and stock: $60.00 in cash plus 2.1243 AstraZeneca ADSs for each Alexion share; implied $175.00 per share | 39,295 | 6.7x | 43.9x | 44.6% |
| 2018-05-08 | Takeda Pharmaceutical Company Limited / Shire plc | Cash and stock: $30.33 in cash plus either 0.839 new Takeda shares or 1.678 Takeda ADSs for each Shire share; implied GBP 49.01 per Shire share | 82,350 | 5.4x | 16.3x | 64.4% |
| 2019-01-03 | Bristol-Myers Squibb Company / Celgene Corporation | Cash and stock plus CVR: $50.00 in cash plus 1.000 BMS share for each Celgene share (stated value $102.43 based on the BMS close of $52.43 on 2 Jan 2019), plus one tradeable Contingent Value Right paying $9.00 on FDA approval of all three of ozanimod, liso-cel and ide-cel by specified dates | 89,430 | 6.1x | 17.3x | 54.0% |
| 2019-06-25 | AbbVie Inc. / Allergan plc | Cash and stock: $120.30 in cash plus 0.8660 AbbVie shares for each Allergan share; stated value $188.24 per share based on the AbbVie close of $78.45 on 24 Jun 2019 | 84,742 | 5.4x | NM | 45.0% |
| 2021-02-03 | Jazz Pharmaceuticals plc / GW Pharmaceuticals plc | Cash and stock: $200.00 in cash plus $20.00 in Jazz ordinary shares for each GW American Depositary Share (1 ADS = 12 ordinary shares); $220.00 per ADS | 6,720 | 13.8x | NM | 50.4% |
| 2022-08-08 | Pfizer Inc. / Global Blood Therapeutics, Inc. | 100% cash: $68.50 per share | 5,470 | 23.3x | NM | 101.9% |

### Implied value per Horizon share

| Method | n | Statistic used | Implied range |
|---|---:|---|---|
| EV/LTM Revenue (precedents) | 4 | `ev_revenue_commercial_scale_only` | $81.54 – $94.65 |
| EV/LTM EBITDA (precedents) | 3 | `ev_ebitda_ex_impairment` | $57.17 – $61.30 |
| Premium paid to unaffected price | 6 | `premium to unaffected` | $115.27 – $127.43 |

**Two refinements, applied openly rather than silently.** EV/Revenue uses only the four large established commercial targets (Alexion, Shire, Celgene, Allergan), excluding GW at 13.8x and Global Blood at 23.0x — both early-commercial, pipeline-weighted stories. Reading a 23x revenue multiple across to a company with $3.6bn of sales and positive EBITDA would be indefensible. EV/EBITDA adds back one-off impairments sitting inside the LTM windows; Alexion's raw 43.9x is an artefact of a single $2,053mm intangible write-down in Q2-2020, not a multiple any buyer paid. The refined EBITDA set is remarkably tight at 13.1x–15.0x.

### 5.1 The three methods disagree, and the disagreement is the finding

| Method | Implied range | $116.50 sits |
|---|---|---|
| EV/LTM Revenue (precedents) | $81.54 – $94.65 | **above** it |
| EV/LTM EBITDA (precedents) | $57.17 – $61.30 | **above** it |
| Premium paid to unaffected price | $115.27 – $127.43 | **inside** it |

On the **premium paid**, $116.50 is an ordinary outcome: the set's premium to unaffected runs 44.6%–101.9% with a median of **52.2%**, and Amgen paid **47.9%** — at the low end, near the 25th percentile of 46.4%. (The 101.9% maximum is Global Blood Therapeutics, an outlier created by a long-dated unaffected reference; excluding it the median is 50.4%, which does not change the conclusion.) On **revenue and EBITDA multiples**, the same $116.50 is above every precedent.

Both are true, and the reconciliation is growth. Horizon was compounding revenue at 25% year-on-year into the deal. Shire, Celgene and Allergan were mature or declining. Horizon's *unaffected* price already carried a higher multiple than those targets ever traded at, so a perfectly ordinary 48% premium on top of an already-rich starting multiple lands at a multiple no precedent reached. The premium was typical; the absolute multiple was not.

### 5.2 The auction — what the process itself says about the price

Horizon's DEFM14A narrates the process and, unusually, names the bidders rather than anonymising them. This is the single most informative evidence on whether $116.50 was rich, because it shows what a second informed buyer would actually pay.

| Date | Party | Price | Note |
|---|---|---:|---|
| 2022-10-15 | Sanofi | $90.00 | Horizon closed at $62.51 on 14 Oct 2022. Board rejected on 16 Oct as substantially undervaluing Horizon. |
| 2022-10-19 | Sanofi | $95.00 | Requested diligence access. Board rejected on 26 Oct as significantly undervaluing Horizon and refused diligence; conveyed price guidance that it woul… |
| 2022-11-12 | Sanofi | $105.00 | Horizon closed at $72.93 on 3 Nov 2022. Sanofi said it would not go further without non-public information. On 13 Nov the board granted limited dilige… |
| 2022-11-19 | Sanofi | $106.00 | Asked for full diligence from 21 Nov and announcement by 5 Dec. Horizon told Amgen, JNJ and Company A a higher proposal was in and required indication… |
| 2022-11-25 | Amgen | $105.00 | Preceded by a call from Robert Bradway (Amgen Chairman/CEO) to Tim Walbert (Horizon Chairman/President/CEO). Submitted in writing via PJT Partners. |
| 2022-11-25 | Sanofi | $106.00 | Sanofi said the proposal should be considered withdrawn if not accepted by 26 Nov 2022. Horizon did not accept; on 26 Nov the board gave Sanofi and Am… |
| 2022-12-03 | Janssen Global Services, LLC (Johnson & Johnson) | — | Never submitted a proposal. Issued a Rule 2.8 statement on 3 Dec 2022 that it did not intend to make an offer. |
| 2022-12-09 | Sanofi | $109.00 | Submitted with a draft transaction agreement and Rule 2.7 announcement. |
| 2022-12-09 | Amgen | $112.75 | $112.75 cash plus potential Horizon-paid dividends of $2.75 per share to holders of record 30 Jun 2023 and $2.75 per share to holders of record 30 Sep… |
| 2022-12-10 | Sanofi | $110.50 | Confirmed later the same day as Sanofi's best and final. |
| 2022-12-10 | Amgen | $115.50 | Headline maximum $121.00. Walbert judged neither dividend likely to be paid because closing was expected before 30 Jun 2023, and directed the advisers… |
| 2022-12-10 | Horizon (counter to Amgen) | $118.25 | Horizon proposed $118.25 clean; confirmed by Walbert to Bradway by telephone. |
| 2022-12-10 | Amgen | $116.00 | Amgen's counter to Horizon's $118.25. |
| 2022-12-10 | Horizon (counter to Amgen) | $116.50 | Walbert directed Morgan Stanley and J.P. Morgan to counter at $116.50; Amgen agreed. Morgan Stanley delivered its fairness opinion the same day and th… |
| 2022-12-11 | Sanofi | — | Issued a Rule 2.8 statement that it no longer intended to make an offer because the transaction price expectations did not meet its value criteria. |
| 2022-12-12 | Amgen | $116.50 | Transaction Agreement executed 11 Dec 2022; bridge financing documents executed 12 Dec 2022; announced the morning of 12 Dec 2022. |

The shape of it: **Sanofi** opened unsolicited at $90.00 on 2022-10-15, when Horizon had closed at $62.51, and walked up through $95, $105 and $106. Horizon then ran a targeted market check to **Amgen**, **Janssen (J&J)** and one unnamed party. Company A withdrew within two days; Janssen never bid and issued a Rule 2.8 statement. That left a genuine two-horse race. Sanofi's best and final was **$110.50**; Amgen won at **$116.50**. Horizon countered at $118.25 and Amgen held firm, with the board recording a *"substantial risk of losing Amgen's final offer of $116.50 per Horizon Share if Horizon continued to pursue a higher price."*

Also material: on 2022-10-26 the board set a price anchor that it would not authorise a deal at a double-digit discount to Horizon's then 52-week high of $120.54. That anchor, not a DCF, is what dragged bidding from $90 into the $110s.

**Morgan Stanley ran no precedent transactions analysis** in the Horizon proxy — its fairness opinion rested on two DCFs. Its only transaction-based work was a reference-only premia-paid screen (>$10bn all-cash biopharma targets since 2014) giving a 39%–64% premium range, implying $109–$130 per share. The precedent set above is therefore independently constructed.

## 6. Accretion / (dilution)

### 6.1 Sources and uses

| Sources | $mm |
|---|---:|
| Senior notes issued 2023-03-02 (8 tranches, wtd avg coupon 5.42%) | 24,000.0 |
| Term loan drawn Oct-2023 ($2.0bn 18-month + $2.0bn 3-year) | 4,000.0 |
| Horizon cash acquired at close | 681.0 |
| **Total sources** | **28,681.0** |

| Uses | $mm |
|---|---:|
| Cash consideration to Horizon common shareholders | 26,700.0 |
| Cash consideration to Horizon option/RSU/PSU holders | 523.0 |
| Repayment of Horizon debt at close | 382.0 |
| Underwriting discounts on the notes | 132.9 |
| Notes offering expenses | 25.9 |
| Bridge facility cost (expensed Q1-2023) | 98.0 |
| Transaction costs (advisory, legal) | 320.0 |
| Retained on balance sheet / cash on hand contribution (balancing item) | 499.2 |
| **Total uses** | **28,681.0** |

*Amgen never disclosed a dollar figure for cash on hand applied to the purchase price. Net new debt proceeds ($27,777mm) EXCEEDED the net cash outlay for acquisitions ($26,989mm) and Amgen's cash balance ROSE from $7,629mm to $10,944mm over FY2023, so the deal was effectively 100% debt-funded and the balancing item is a surplus, not a cash draw. Foregone interest income on cash is therefore modelled at zero.*

Memo, non-cash and expensed items outside the funding table: Amgen replacement equity awards to Horizon employees $180.0mm (1.7mm shares, 0.3% of the diluted base) and severance and employee-related costs $167.0mm.

### 6.2 Pro forma combined income statement

The deal closed 2023-10-06, so FY2023 captured less than a quarter of Horizon. **Year 1 is FY2024** and **Year 2 is FY2025** — which is also how Amgen framed it: the deal was *"expected to be accretive to Amgen's revenue and non-GAAP earnings per share from 2024."*

Standalone Amgen is anchored on the FY2023 guidance issued 2023-01-31, which explicitly **excluded** Horizon — the cleanest available counterfactual. Horizon's contribution uses its own management projections, with depreciation and SBC deducted because the proxy's UFCF bridge shows NOPAT is struck before both. Horizon-derived items are tax-effected at Ireland's 12.5%; synergies and incremental interest at Amgen's 18.5% normalised rate, since they arise at the parent.

**Non-GAAP (Amgen's guidance metric)**

| $mm unless stated | FY2024 | FY2025 |
|---|---:|---:|
| Amgen standalone revenue | 27,398 | 28,220 |
| Horizon revenue | 5,128 | 5,707 |
| **Pro forma revenue** | **32,526** | **33,927** |
| Amgen standalone net income | 10,128 | 10,533 |
| Horizon NOPAT | 2,004 | 2,410 |
| less depreciation, after tax | (25) | (28) |
| less SBC, after tax | (193) | (212) |
| Synergies, after tax (25% / 60% phased) | 102 | 244 |
| Incremental interest, after tax | (1,273) | (1,273) |
| **Pro forma net income** | **10,742** | **11,674** |
| Pro forma diluted shares (mm) | 542.7 | 542.7 |
| Standalone EPS | $18.72 | $19.47 |
| **Pro forma EPS** | **$19.79** | **$21.51** |
| **Accretion / (dilution)** | **$1.07 (5.7%)** | **$2.04 (10.5%)** |
| Verdict | **ACCRETIVE** | **ACCRETIVE** |

**GAAP**

| $mm unless stated | FY2024 | FY2025 |
|---|---:|---:|
| Amgen standalone revenue | 27,398 | 28,220 |
| Horizon revenue | 5,128 | 5,707 |
| **Pro forma revenue** | **32,526** | **33,927** |
| Amgen standalone net income | 7,756 | 8,066 |
| Horizon NOPAT | 2,004 | 2,410 |
| less depreciation, after tax | (25) | (28) |
| less SBC, after tax | (193) | (212) |
| Synergies, after tax (25% / 60% phased) | 102 | 244 |
| Incremental interest, after tax | (1,273) | (1,273) |
| Intangible amortisation, after tax | (1,714) | (1,714) |
| Inventory step-up unwind, after tax | (1,954) | (1,954) |
| **Pro forma net income** | **4,702** | **5,539** |
| Pro forma diluted shares (mm) | 542.7 | 542.7 |
| Standalone EPS | $14.34 | $14.91 |
| **Pro forma EPS** | **$8.66** | **$10.21** |
| **Accretion / (dilution)** | **$-5.67 (-39.6%)** | **$-4.70 (-31.5%)** |
| Verdict | **DILUTIVE** | **DILUTIVE** |

### 6.3 The two answers, and why both are true

On the metric Amgen guides to, the deal is **accretive from year one**: 5.7% in FY2024 and 10.5% in FY2025. Amgen's claim was accurate.

On GAAP it is **heavily dilutive**: -39.6% in FY2024 and -31.5% in FY2025. The gap is purchase accounting — $1,959mm a year of amortisation on the $19,590mm developed-technology intangible over its 10-year life, plus $2,233mm a year unwinding the $5,025mm inventory fair-value step-up over 27 months.

Neither number is spin. Non-GAAP better reflects cash economics, since the amortisation is a non-cash charge against an asset Amgen paid for once. GAAP better reflects that Amgen paid $27.8bn and must earn it back. Reporting only the non-GAAP figure would be doing the acquirer's investor relations.

**Breakeven synergies.** On non-GAAP the deal is accretive in FY2024 with **zero** synergies — acquired earnings alone more than cover the $1,562mm of incremental interest. The $500mm programme is upside to the EPS case, not load-bearing. On GAAP, holding FY2024 EPS flat would take $3,902mm of pre-tax synergies, roughly eight times what was announced, which is another way of saying the GAAP dilution is structural and cannot be synergised away.

**Deleveraging sensitivity.** Amgen committed to retiring roughly $10bn of debt through 2025. Applying that to FY2025 lifts non-GAAP accretion from 10.5% to 15.0%. The base case assumes no deleveraging, which understates accretion — the conservative choice.

## 7. Football field

![Football field](../output/football_field.png)

Bars are grouped by **what kind of value they measure**, because mixing standalone, minority and control values on one axis without labelling them is how a football field misleads.

| Method | Kind | Range | Where $116.50 fell |
|---|---|---|---|
| DCF (standalone, management projections) | standalone | $103.62 – $144.90 | INSIDE the range, at the 31% percentile |
| Trading comparables | minority / standalone | $62.32 – $120.72 | INSIDE the range, at the 93% percentile |
| Precedent transactions (all methods) | control | $57.17 – $127.43 | INSIDE the range, at the 84% percentile |
|   ↳ EV/LTM Revenue (precedents) | control | $81.54 – $94.65 | ABOVE the range |
|   ↳ EV/LTM EBITDA (precedents) | control | $57.17 – $61.30 | ABOVE the range |
|   ↳ Premium paid to unaffected price | control | $115.27 – $127.43 | INSIDE the range, at the 10% percentile |
|   ↳ Trading comps — EV/LTM Revenue | minority / standalone | $71.67 – $120.72 | INSIDE the range, at the 91% percentile |
|   ↳ Trading comps — EV/LTM EBITDA | minority / standalone | $62.32 – $77.93 | ABOVE the range |

## 8. Validation against reality

### 8.1 Out-of-sample test of the pro forma

The accretion model was built entirely from pre-deal inputs: Amgen's FY2023 guidance issued January 2023 excluding Horizon, Horizon's management projections from the proxy, and the financing terms in the 424B2. No post-close data was used. Amgen's **actual** FY2024 results are therefore a genuine out-of-sample test.

| Metric | Modelled | Actual | Difference |
|---|---:|---:|---:|
| FY2024 total revenue ($mm) | 32,526.00 | 33,424.00 | -2.7% |
| FY2024 GAAP diluted EPS | 8.66 | 7.56 | +14.6% |
| FY2024 non-GAAP diluted EPS | 19.79 | 19.84 | -0.2% |
| FY2024 diluted shares (mm) | 542.70 | 541.00 | +0.3% |

Non-GAAP EPS lands within 0.2% of what Amgen actually reported, revenue within 2.7%, and the share count within 0.3%. The GAAP miss is the informative one: the model was **less** dilutive than reality, because Amgen took further charges beyond the purchase-accounting items modelled here. The construction is sound and, if anything, errs toward flattering the deal.

### 8.2 What was paid for control

| | $mm | Per share |
|---|---:|---:|
| Equity value paid at $116.50 | 27,840 | $116.50 |
| Equity value at the unaffected price | 18,822 | $78.76 |
| **Control premium paid** | **9,019** | **$37.74** |

| PV of the $500mm pre-tax synergy programme | $mm | Per share | Covers |
|---|---:|---:|---:|
| Discounted at 7% | 5,393 | $22.57 | 60% of the premium |
| Discounted at 8% | 4,671 | $19.55 | 52% of the premium |
| Discounted at 9% | 4,110 | $17.20 | 46% of the premium |

Amgen paid a **$9.0bn** control premium and disclosed cost synergies whose present value is **$4.1–5.4bn**. Roughly half the premium is accounted for by what Amgen actually told the market it would deliver. The other half has to come from somewhere else.

### 8.3 The DCF, re-run on what actually happened

The standalone DCF runs on Horizon management's own projections, and those projections are now testable.

| | $mm |
|---|---:|
| Horizon management's FY2024 net sales projection | 5,128 |
| Horizon portfolio actually delivered in FY2024 under Amgen | 4,173 |
| **Shortfall in the first full year** | **18.6%** |

The driver is TEPEZZA, which was the engine of the entire plan. Two years after close it sits at roughly $1.9bn growing about 3% a year, and **US sales actually declined in FY2025** ($1,835mm to $1,758mm), with all incremental growth coming from ex-US launches. Management's plan had total net sales reaching $8,491mm by 2033. That now looks unreachable.

Scaling every projected cash flow by the realised delivery ratio — a deliberately generous adjustment, since the projected margin expansion from 35% to 50% NOPAT depended on operating leverage that a revenue miss would erode more than proportionally — gives:

| Terminal growth | Value per share |
|---|---:|
| -4% | $92.91 |
| -2% | $101.78 |
| -1% | $107.57 |

**Reality-adjusted DCF: $92.91 – $107.57, base $101.78.** Against that, $116.50 is a **14.5% premium** — and sits above the top of the range.

One honest caveat: post-close product sales under Amgen are not a perfectly like-for-like substitute for Horizon's standalone plan, since ownership and reporting basis both changed. It is the best available read on whether the plan was met, and the answer is clearly no. Notably, Amgen has **not** impaired the $19,590mm developed-technology intangible or the $3,111mm of Horizon goodwill through FY2025, so its own accounting still supports the original valuation.

### 8.4 Assessment: was $116.50 rich, fair, or cheap?

**Verdict: fair at announcement, on the high side of fair, and rich in hindsight.** Those are three different questions and they have three different answers.

**Fair on process.** This is the strongest evidence and it is often ignored. The price was set by a real contested auction between two informed strategic buyers with full data-room access. Sanofi's best and final was $110.50; Amgen won at $116.50. **The winner's margin over the underbidder was $6.00, or 5.4%.** A runaway auction — the signature of overpayment — produces a far wider gap. A second sophisticated pharma buyer, having done the same diligence, independently concluded the asset was worth within 5% of what Amgen paid. Janssen looked and declined, which is a mild counterweight, but the marginal price was competitively discovered rather than dictated by the buyer.

**Fair on premium.** The 47.9% premium to unaffected sits **below** the precedent median of 52.2% and near the set's 25th percentile of 46.4%, and it falls inside Morgan Stanley's reference screen of 39%–64% for >$10bn all-cash biopharma targets. Nothing about the premium is an outlier; if anything it is on the modest side for the sector.

**Cheap against the target's own plan.** On management's projections the DCF range is $103.62–$144.90 and $116.50 falls at the 31% percentile — the lower third. If you believed the plan, Amgen bought below intrinsic value. Morgan Stanley's own DCF said the same thing: $101–$133, with $116.50 near the middle.

**Rich on multiples.** $116.50 is above every precedent transaction on both EV/Revenue and EV/EBITDA, and above the entire trading-comps EV/EBITDA band. Amgen paid a multiple no comparable buyer had paid.

**Rich in hindsight.** The DCF's comfort came entirely from believing an aggressive plan. Revenue missed by 18.6% in the first full year, TEPEZZA stalled, and the reality-adjusted DCF is $101.78 — putting the price at a 14.5% premium to delivered value.

**Why a rational buyer still paid it.** Three reasons beyond the arithmetic:

1. **Competitive tension.** Amgen was not bidding against a DCF, it was bidding against Sanofi. At $110.50 on the table, the choice was $116.50 or nothing.
2. **Strategic necessity.** Amgen faced loss of exclusivity across its base business and needed durable growth assets. The alternative to overpaying slightly for Horizon was not a cheaper Horizon; it was no Horizon.
3. **Undisclosed value.** Roughly half the $9.0bn premium is unexplained by the $500mm cost synergy programme. Amgen quantified no revenue synergies, but its global commercial reach across a US-centric portfolio was the obvious unstated thesis. The ex-US TEPEZZA growth that has since materialised is exactly that bet — just far smaller and slower than the premium required.

**The honest summary.** Amgen paid a defensible price into a competitive process at a market-standard premium, and the deal remains accretive on the metric it guides to. But it paid a full multiple for a growth story that has not delivered, and roughly $4–5bn of the premium was never supported by disclosed synergies. The deal was not a mistake at the time. It has, so far, not been a bargain either.

## 9. Limitations

Stated plainly, because a memo that hides its soft spots is not usable.

1. **Beta is assumed, not regressed.** No historical price feed was reachable (Yahoo 429, Stooq bot-walled, Nasdaq empty, FMP key-gated; Horizon delisted). The bottom-up regression code exists in `model/beta.py` and is ready to run given a data source. This is the model's largest soft input.
2. **Terminal-year EBITDA is inferred**, since management disclosed sales, NOPAT and UFCF but not EBITDA. The inference is reasoned from the proxy's own UFCF bridge and sanity-checked against actual FY2022 margins, but it is an inference. It affects only the exit-multiple method.
3. **Comp and precedent share prices are vendor data**, not filings. Horizon's own prices are primary-sourced from the Rule 2.7 announcement.
4. **Comp market caps use cover-page basic share counts**, not treasury-stock-method diluted counts, which understates equity value for the names with convertibles (Jazz, BioMarin, Neurocrine, Sarepta). Strike-price data is not in XBRL.
5. **Standalone Amgen growth (3% revenue, 4% EPS) is my assumption.** Accretion is a difference between two scenarios sharing this baseline, so the verdict is far less sensitive to it than to the deal inputs.
6. **Synergy phasing (25%/60%/100%) is my assumption.** Amgen disclosed only the year-3 run-rate. The non-GAAP verdict does not depend on it: the deal is accretive with zero synergies.
7. **No aggregate transaction fee figure exists** in any filing. The sources and uses table uses the components that are separately disclosed; individual advisor fees are not public.
8. **The reality adjustment is proportional**, which is generous to the plan.

## Appendix — sources

All financial data is from SEC EDGAR primary filings unless noted.

| Document | Filed | Used for |
|---|---|---|
| Horizon FY2022 10-K | 2023-03-01 | Income statement, balance sheet, cash flow, debt footnote, share data |
| Horizon Q3 2022 10-Q | 2022-11-02 | Balance sheet at 2022-09-30, net debt at the valuation date |
| Horizon DEFM14A | 2023-01-23 | Management projections 2023-2037, Morgan Stanley fairness analysis, background of the transaction, bid progression |
| Amgen Rule 2.7 Announcement (Ex-99.1 to 8-K) | 2022-12-12 | Deal terms, fully diluted share basis, synergy target, accretion statement, bridge facility |
| Amgen 424B2 (senior notes) | 2023-02-17 | Notes tranches, coupons, underwriting discounts, use of proceeds |
| Amgen Term Loan Credit Agreement 8-K | 2022-12-22 | Term loan size, tranches, pricing |
| Amgen FY2023 10-K | 2024 | Purchase price allocation, acquisition costs, debt schedule |
| Amgen FY2025 10-K | 2026 | Post-close Horizon product revenue, impairment testing |
| Amgen Q4-2022 earnings 8-K | 2023-01-31 | FY2023 guidance excluding Horizon (standalone baseline) |
| Comparable company 10-K / 10-Q filings via XBRL | various | Trading comps fundamentals |
| Precedent target filings via XBRL | various | Precedent LTM revenue and EBITDA |
| FRED series DGS10 (Federal Reserve H.15) | 2022-12-09 | Risk-free rate |

---

*Model code: `model/` — `inputs.py` (all assumptions with sources), `wacc.py`, `dcf.py`, `market_approaches.py`, `accretion.py`, `validation.py`, `football_field.py`, `beta.py`. Reproduce with `python run_model.py && python write_memo.py`. Every figure in this memo is interpolated from the model's own output, so the prose cannot drift from the code.*