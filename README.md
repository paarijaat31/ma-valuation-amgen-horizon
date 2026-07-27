# Full-Cycle M&A Valuation Model — Amgen / Horizon Therapeutics

A complete sell-side-style valuation of **Amgen's $27.8bn all-cash acquisition of Horizon
Therapeutics plc** (announced 12 Dec 2022, closed 6 Oct 2023), built from SEC EDGAR primary
filings and back-tested against the price Amgen actually paid and the results it actually
reported.

**Headline result:** on Horizon management's own projections the DCF range is **$103.62–$144.90**
and the $116.50 paid falls at the **31st percentile** — the lower third. Re-run on what the
business actually delivered (FY2024 revenue missed the plan by 18.6%), the DCF is
**$92.91–$107.57** and $116.50 sits **above** it. The premium paid (47.9%) was below the
precedent median (52.2%), and the winning bid was only 5.4% above Sanofi's best and final.

## Read this first

| File | What it is |
|---|---|
| [`memo/VALUATION_MEMO.md`](memo/VALUATION_MEMO.md) | **The deliverable.** Full valuation memorandum, ~6,600 words. |
| [`output/football_field.png`](output/football_field.png) | Summary chart, bars grouped by standalone / minority / control. |
| [`output/model_outputs.xlsx`](output/model_outputs.xlsx) | Every table, one sheet per analysis. |

## Reproduce

```bash
uv venv --python 3.12 .venv
uv pip install --python .venv/bin/python numpy pandas matplotlib openpyxl
.venv/bin/python run_model.py     # computes everything, writes chart + workbook + results.json
.venv/bin/python write_memo.py    # regenerates the memo from those results
.venv/bin/python test_model.py    # 25 internal consistency checks
```

Every figure in the memo is interpolated from the model's own output, so the prose cannot
drift out of sync with the code.

## Layout

```
model/
  inputs.py            all data and assumptions, each with a source or a written rationale
  wacc.py              CAPM build-up, cost of debt, reconciliation to the disclosed banker WACC
  beta.py              bottom-up beta via OLS regression + Hamada (written; see limitation 1)
  dcf.py               DCF with both terminal methods and a two-way reconciliation
  market_approaches.py trading comps and precedent transactions
  accretion.py         sources & uses, pro forma P&L, EPS accretion on GAAP and non-GAAP
  validation.py        out-of-sample back-test, control premium vs synergies, reality-adjusted DCF
  football_field.py    the chart
data/                  research output: financials, comps, precedents (markdown + JSON, fully sourced)
run_model.py           builds everything
write_memo.py          generates the memo from the results
test_model.py          consistency checks
```

## What the model does that a template would not

- **Ties to the filing.** The treasury-stock-method share count reproduces the Rule 2.7
  announcement's 238,973,649 fully diluted shares to within 15 shares, which validates the
  whole equity-value bridge.
- **Runs the target's own pre-deal projections.** Horizon's board-reviewed 2023–2037 plan is
  disclosed in the DEFM14A, so the DCF is not a forecast reverse-engineered to fit the answer.
- **Reconciles the two terminal methods in both directions**, and caught a real error doing
  so: an exit multiple anchored to trading comps implied +1.2% perpetuity growth for a
  business whose sales decline after 2033.
- **Reports GAAP and non-GAAP accretion side by side.** +5.7% and −39.6% in FY2024. Both are
  true; reporting only the first would be doing the acquirer's investor relations.
- **Back-tests out of sample.** Modelled FY2024 non-GAAP EPS of $19.79 against Amgen's
  actual $19.84.
- **Uses the auction record.** The proxy names the bidders and the bid-by-bid progression,
  which is stronger evidence on "rich or fair" than any multiple.

## Known limitations

Beta is an assumption, not a regression — no historical price feed was reachable from the
build environment. Terminal-year EBITDA is inferred from the proxy's UFCF bridge. Comp and
precedent share prices are vendor data. All eight limitations are stated in section 9 of the
memo.

## Sources

SEC EDGAR primary filings throughout: Horizon FY2022 10-K, Q3-2022 10-Q and DEFM14A
(23 Jan 2023); Amgen Rule 2.7 announcement, 424B2, term loan 8-K, FY2023 and FY2025 10-Ks,
and Q4-2022 earnings 8-K; comparable and precedent-target filings via the XBRL companyfacts
API. Risk-free rate from FRED series DGS10.
