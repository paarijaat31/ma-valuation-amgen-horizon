"""
football_field.py — the summary valuation chart.

Bars are ordered and grouped by WHAT KIND OF VALUE they measure, because mixing
standalone, minority and control values on one axis without labelling them is how a
football field misleads:

    STANDALONE   — DCF (intrinsic value of the business as it stands alone)
    MINORITY     — trading comparables (no control premium, no synergies)
    CONTROL      — precedent transactions (premium and synergies already embedded)
    REFERENCE    — 52-week range, analyst targets, Morgan Stanley's disclosed DCF

The deal price is only fairly judged against the CONTROL band.
"""
from __future__ import annotations

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

from . import inputs as I

GROUP_COLOR = {"STANDALONE": "#2F6F8F", "MINORITY": "#6BA292",
               "CONTROL": "#C2703D", "REFERENCE": "#9A9A9A"}


def build_bars(dcf_res, comps_res, prec_res, reality_res=None):
    bars = []

    # --- STANDALONE: DCF --------------------------------------------------
    bars.append(("DCF — perpetuity growth\n(g -4% to -1%, WACC 8.1%-9.8%)",
                 dcf_res["perpetuity_range"], "STANDALONE"))
    bars.append(("DCF — exit multiple\n(6.0x-8.5x terminal EBITDA)",
                 dcf_res["exit_range"], "STANDALONE"))

    if reality_res:
        vals = list(reality_res["by_terminal_growth"].values())
        bars.append(("DCF — reality-adjusted\n(plan haircut to actual FY2024 delivery)",
                     (min(vals), max(vals)), "STANDALONE"))

    # --- MINORITY: trading comps -----------------------------------------
    for name in ("EV/LTM Revenue", "EV/LTM EBITDA"):
        m = comps_res["methods"].get(name)
        if m:
            bars.append((f"Trading comps — {name}\n(p25-p75, n={m['n']})",
                         m["range"], "MINORITY"))

    # --- CONTROL: precedent transactions ---------------------------------
    if prec_res:
        for name, m in prec_res["methods"].items():
            label = name.replace(" (precedents)", "")
            n = m.get("n")
            bars.append((f"Precedents — {label}" + (f"\n(p25-p75, n={n})" if n else ""),
                         m["range"], "CONTROL"))

    # --- REFERENCE --------------------------------------------------------
    md = I.HZNP["market_data"]
    bars.append((f"52-week trading range\n(to {md['week52_period_end']})",
                 (md["week52_closing_low"], md["week52_closing_high"]), "REFERENCE"))
    ba = I.HZNP["banker_assumptions"]
    ms = ba["discounted_cash_flow"]
    bars.append(("Morgan Stanley DCF (disclosed)\nDEFM14A fairness opinion",
                 (ms["implied_value_per_share_low"], ms["implied_value_per_share_high"]),
                 "REFERENCE"))
    sotp = ba["sum_of_the_parts_dcf"]
    bars.append(("Morgan Stanley sum-of-parts (disclosed)",
                 (sotp["implied_value_per_share_low"], sotp["implied_value_per_share_high"]),
                 "REFERENCE"))
    return bars


def plot(bars, path):
    n = len(bars)
    fig, ax = plt.subplots(figsize=(13.5, 1.05 * n + 2.6))
    ypos = list(range(n))[::-1]

    for y, (label, (lo, hi), group) in zip(ypos, bars):
        c = GROUP_COLOR[group]
        ax.barh(y, hi - lo, left=lo, height=0.56, color=c, alpha=0.85,
                edgecolor="white", linewidth=1.2, zorder=3)
        ax.text(lo - 1.6, y, f"${lo:,.0f}", va="center", ha="right",
                fontsize=9, color="#333", zorder=4)
        ax.text(hi + 1.6, y, f"${hi:,.0f}", va="center", ha="left",
                fontsize=9, color="#333", zorder=4)

    # Axis limits driven by the data, with headroom for the end labels.
    lo_all = min(b[1][0] for b in bars)
    hi_all = max(b[1][1] for b in bars)
    span = hi_all - lo_all
    ax.set_xlim(max(0, lo_all - 0.16 * span), hi_all + 0.16 * span)

    # Reference prices. Labels sit in a dedicated band ABOVE the top bar so they can
    # never collide with a bar, and the band is created by extending the y-limit.
    deal = I.Deal.offer_per_share
    ax.axvline(deal, color="#B3122E", lw=2.4, zorder=5)
    ax.axvline(I.Deal.unaffected_price, color="#555", lw=1.4, ls="--", zorder=5)
    ax.axvline(I.Deal.last_pre_ann_price, color="#555", lw=1.0, ls=":", zorder=5)

    ax.set_ylim(-0.7, n - 1 + 1.35)
    band = n - 1 + 0.55
    ax.text(deal, band + 0.34, f"DEAL PRICE ${deal:.2f}", color="#B3122E",
            fontsize=11, fontweight="bold", va="bottom", ha="center")
    ax.text(I.Deal.unaffected_price, band + 0.34,
            f"Unaffected ${I.Deal.unaffected_price:.2f}",
            color="#555", fontsize=9, va="bottom", ha="center")
    ax.text(I.Deal.last_pre_ann_price, band - 0.16,
            f"1-day prior ${I.Deal.last_pre_ann_price:.2f}",
            color="#777", fontsize=8.5, va="bottom", ha="center")

    ax.set_yticks(ypos)
    ax.set_yticklabels([b[0] for b in bars], fontsize=9)
    ax.set_xlabel("Implied value per Horizon share (USD)", fontsize=10.5)
    ax.set_title("Horizon Therapeutics plc — Valuation Football Field\n"
                 "Valuation date 9 December 2022 (last close before the Amgen announcement)",
                 fontsize=13, fontweight="bold", loc="left", pad=14)
    ax.grid(axis="x", alpha=0.25, zorder=0)
    ax.set_axisbelow(True)
    ax.spines[["top", "right", "left"]].set_visible(False)

    handles = [Patch(facecolor=GROUP_COLOR[g], label=lbl) for g, lbl in [
        ("STANDALONE", "Standalone / intrinsic (DCF)"),
        ("MINORITY", "Minority — no control premium (trading comps)"),
        ("CONTROL", "Control — premium & synergies embedded (precedents)"),
        ("REFERENCE", "Reference (market, disclosed banker analyses)")]]
    ax.legend(handles=handles, loc="upper center", bbox_to_anchor=(0.5, -0.075),
              ncol=2, fontsize=9, frameon=False)

    fig.text(0.008, 0.008,
             "Source: SEC EDGAR (Horizon 10-K/10-Q, DEFM14A 23-Jan-2023; Amgen 10-K, 424B2, 8-K), "
             "FRED DGS10. DCF runs Horizon management's own pre-deal projections.",
             fontsize=7.4, color="#666")
    fig.tight_layout(rect=[0, 0.075, 1, 1])
    fig.savefig(path, dpi=200, facecolor="white")
    plt.close(fig)
    return path
