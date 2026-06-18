#!/usr/bin/env python3
"""
PRISMA 2009 flow diagram for Leander's BA.
Edit the NUMBERS dict below as Scholar/Cochrane counts and screening results
come in, then re-run:  python3 prisma_flowchart.py
Outputs prisma-flowchart.png (and .svg) in this folder.

Known so far (2026-06-11): PubMed = 477; included = 10; 6 full-text exclusions
documented (no post-operative population). Everything marked "____" is pending
the Scholar/Cochrane runs and the actual title/abstract + full-text screening.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

# ---- EDIT THESE AS RESULTS COME IN -------------------------------------------
N = {
    "db_total":      "____",                  # PubMed + Scholar + Cochrane (after you have all three)
    "pubmed":        "477",
    "scholar":       "____",
    "cochrane":      "____",
    "other":         "____",                  # hand-search of reference lists, etc.
    "after_dupes":   "____",
    "screened":      "____",
    "screen_excl":   "____",                  # excluded at title/abstract
    "fulltext":      "____",                  # full texts assessed
    "fulltext_excl": "____",                  # total full texts excluded
    "included":      "10",
}
# Full-text exclusion reasons (documented so far). Add/adjust after screening.
EXCL_REASONS = [
    "Keine postoperative Population (n = 6)",
    "  – präoperativ / Prähabilitation: Jones 2007, Patel 2023",
    "  – während Chemo / inoperabel: Quist 2012/2015/2005, Gouez 2026",
    "Weitere Gründe (n = ____)",
]
# ------------------------------------------------------------------------------

fig, ax = plt.subplots(figsize=(9.2, 8.6))
ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")

def box(cx, cy, w, h, text, fs=9.2, fc="white"):
    ax.add_patch(FancyBboxPatch((cx-w/2, cy-h/2), w, h,
        boxstyle="square,pad=0", linewidth=1.1, edgecolor="black", facecolor=fc))
    ax.text(cx, cy, text, ha="center", va="center", fontsize=fs, wrap=True, zorder=5)

def sidelabel(cy, h, text):
    ax.add_patch(FancyBboxPatch((1, cy-h/2), 6.5, h,
        boxstyle="round,pad=0.1,rounding_size=2", linewidth=0, facecolor="#cdd9ec"))
    ax.text(4.2, cy, text, ha="center", va="center", fontsize=11.5,
            fontweight="bold", rotation=90)

def arrow(x1, y1, x2, y2):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>",
        mutation_scale=16, linewidth=1.1, color="black"))

# Side labels
sidelabel(88, 22, "Identification")
sidelabel(63, 14, "Screening")
sidelabel(43, 16, "Eligibility")
sidelabel(17, 14, "Included")

# Identification row
box(38, 88, 46, 20,
    "Records identified through\ndatabase searching (n = %s)\n\nPubMed = %s   Google Scholar = %s\nCochrane / CENTRAL = %s"
    % (N["db_total"], N["pubmed"], N["scholar"], N["cochrane"]))
box(82, 88, 30, 20,
    "Additional records identified\nthrough other sources\n(n = %s)" % N["other"])

# Duplicates removed
box(55, 68, 50, 9, "Records after duplicates removed\n(n = %s)" % N["after_dupes"])
arrow(38, 78, 50, 72.5); arrow(82, 78, 64, 72.5)

# Screening
box(40, 55, 38, 9, "Records screened\n(n = %s)" % N["screened"])
box(83, 55, 30, 9, "Records excluded\n(n = %s)" % N["screen_excl"])
arrow(55, 63.5, 40, 59.5)
arrow(59, 55, 68, 55)

# Eligibility
box(40, 39, 38, 9, "Full-text articles assessed\nfor eligibility (n = %s)" % N["fulltext"])
box(83, 37, 32, 18,
    "Full-text articles excluded,\nwith reasons (n = %s):\n\n%s"
    % (N["fulltext_excl"], "\n".join(EXCL_REASONS)), fs=7.6)
arrow(40, 50.5, 40, 43.5)
arrow(59, 39, 67, 39)

# Included
box(40, 19, 38, 9, "Studies included in\nqualitative synthesis (n = %s)" % N["included"])
arrow(40, 34.5, 40, 23.5)

plt.tight_layout()
fig.savefig("prisma-flowchart.png", dpi=200, bbox_inches="tight")
fig.savefig("prisma-flowchart.svg", bbox_inches="tight")
print("wrote prisma-flowchart.png and prisma-flowchart.svg")
