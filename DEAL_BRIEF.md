# SHARED DEAL BRIEF — read this before doing anything

**Project:** Full-cycle M&A valuation model, portfolio-quality, mirroring a sell-side/buy-side valuation memo.
**Project root:** `<repo-root>/`

## The deal (locked — do not change)
- **Acquirer:** Amgen Inc. (NASDAQ: AMGN), CIK 0000318154
- **Target:** Horizon Therapeutics plc (NASDAQ: HZNP), Irish-domiciled, US SEC filer. CIK 0001492426
- **Announced:** December 12, 2022 (Irish Takeover Rules Rule 2.7 announcement)
- **Closed:** October 6, 2023
- **Consideration:** $116.50 per Horizon share, **100% cash**
- **Equity value:** ~$27.8 billion
- **Structure:** Irish scheme of arrangement; funded with cash on hand + new debt (Amgen issued
  senior notes in Q1 2023; there was also a bridge facility). VERIFY exact financing.
- **Unaffected date:** Nov 29, 2022 (media reports of a sale process broke Nov 30, 2022).
  HZNP closed ~$78.76 on 11/29/22 and ~$97.29 on 12/9/22 (last trading day before announcement).
  VERIFY both.

## Valuation date convention (use this everywhere)
- **Valuation date = December 9, 2022** (last trading day before announcement).
- **LTM / last fiscal year = FY2022** for comps and the target's financials where FY2022 actuals
  are used; where only FY2021A was public at announcement, note it and use FY2022E consensus-style
  estimates built from company guidance. Be explicit about which.
- All dollar figures in **USD millions** unless stated.

## Output contract — WRITE YOUR RESULTS TO FILES
Write BOTH:
1. A human-readable markdown file with full sourcing (every number gets a source: filing + statement
   line, or URL).
2. A machine-readable JSON file with clean numeric fields (no strings for numbers, no commas,
   no "$"). Use `null` for genuinely unavailable data — NEVER invent a number.

## Non-negotiable data rules
- **No fabricated numbers.** If you cannot source a figure, set it to `null` and say so in the
  markdown. A flagged gap is infinitely better than a plausible-looking invention. This model gets
  compared against a real deal price, so fake inputs destroy the whole point.
- Prefer **SEC EDGAR primary filings** (10-K, 10-Q, S-4/proxy, 8-K) over press/secondary sources.
  Useful endpoints:
  - `https://data.sec.gov/api/xbrl/companyconcept/CIK##########/us-gaap/<Tag>.json`
  - `https://data.sec.gov/api/xbrl/companyfacts/CIK##########.json`
  - `https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=...&type=10-K&dateb=&owner=include&count=40`
  - Requests need a User-Agent header, e.g. `curl -H "User-Agent: research your.email@example.com" ...`
- Distinguish **GAAP vs non-GAAP** explicitly. Horizon reported large non-GAAP adjustments
  (acquired IPR&D, intangible amortization, SBC). Give both where relevant.
- State the **as-of date** for every market data point (share price, share count, net debt).
