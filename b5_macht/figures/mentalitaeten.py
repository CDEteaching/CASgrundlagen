"""
Sozial-ökologische Mentalitäten im Raum der sozialen Positionen.
Eigene Darstellung nach Eversberg & Holz (2024, S. 26, Abb. 1; Daten: Eversberg u. a. 2024).
Positionen der Mentalitäten von Auge aus der Originalabbildung abgelesen (ca. +/- 0.03).
Gebaut mit dem cde-figures-Skill. Ausführen: python mentalitaeten.py -> .ai / .svg / .png
"""

import os
import sys

from matplotlib.patches import Ellipse

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cde_figure_style import (
    apply_theme, add_title, add_ai_disclosure, save_all, BRAND, INK_PRIMARY, INK_SECONDARY, GRIDLINE,
)
import matplotlib.pyplot as plt

OUT_NAME = "mentalitaeten"
OUT_DIR = os.path.dirname(os.path.abspath(__file__))

# (x = Statusgrundlage Bildung (-) vs. Besitz (+), y = sozialer Status, Label, Ausrichtung)
POINTS = [
    (0.20, 0.88, "Liberaler\nWachstumsoptimismus", "left"),
    (-0.38, 0.56, "Ökosoziale\nAktivbürgerlichkeit", "right"),
    (-0.45, 0.39, "Progressive\nSelbstverwirklichung", "right"),
    (0.12, 0.03, "Ökosoziale Reduktion", "right"),
    (0.17, -0.09, "Harmonistischer\nKonformismus", "left"),
    (0.23, -0.09, "Öko-\nKonservatismus", "right"),
    (-0.14, -0.24, "Akquieszenz", "left"),
    (-0.07, -0.28, "Instrumenteller\nWachstumsindividualismus", "right"),
    (-0.09, -0.45, "Regressive\nVeränderungsaversion", "left"),
    (0.20, -0.49, "Zurückgezogene\nNotwendigkeit", "right"),
]

# Spektren als Flächen: (Mitte, Breite, Höhe, Winkel, Farbe, Label, Labelposition)
SPECTRA = [
    ((-0.33, 0.40), 0.52, 1.10, -8, BRAND["teal"], "Ökosoziales\nSpektrum", (-0.30, 0.12)),
    ((0.16, 0.38), 0.50, 1.25, 0, "#E8B53A", "Konservativ-\nsteigerungs-\norientiertes\nSpektrum", (0.27, 0.55)),
    ((0.02, -0.40), 0.62, 0.36, 0, BRAND["orange"], "Defensiv-reaktives\nSpektrum", (0.03, -0.36)),
]

apply_theme()
fig, ax = plt.subplots(figsize=(8, 8.6))
fig.subplots_adjust(left=0.1, right=0.97, bottom=0.1)
add_title(fig, "Mentalitäten im Raum der sozialen Positionen",
          "Deutschland, Befragung Ende 2021 (n = 4000)", top_margin=0.1)

for (c, w, h, ang, col, lab, lpos) in SPECTRA:
    ax.add_patch(Ellipse(c, w, h, angle=ang, fc=col, ec="none", alpha=0.22, zorder=1))
    ax.text(*lpos, lab, ha="center", va="center", fontsize=12, fontweight="bold",
            color=col if col != "#E8B53A" else "#B8860B", zorder=3, linespacing=1.05)

ax.axhline(0, color=GRIDLINE, lw=1, zorder=0)
ax.axvline(0, color=GRIDLINE, lw=1, zorder=0)

for x, y, lab, side in POINTS:
    ax.plot(x, y, "o", ms=8, color=BRAND["slate"], zorder=4)
    dx = 0.025 if side == "right" else -0.025
    ax.text(x + dx, y, lab, ha="left" if side == "right" else "right", va="center",
            fontsize=8.8, color=INK_PRIMARY, zorder=5, linespacing=1.05)

ax.set_xlim(-0.62, 0.55)
ax.set_ylim(-0.68, 1.0)
ax.set_xlabel("Statusgrundlage: eher Bildung (links) oder eher Besitz (rechts)", fontsize=10, color=INK_SECONDARY)
ax.set_ylabel("Sozialer Status", fontsize=10, color=INK_SECONDARY)
for sp in ("top", "right"):
    ax.spines[sp].set_visible(False)
for sp in ("left", "bottom"):
    ax.spines[sp].set_color(GRIDLINE)
ax.tick_params(colors=INK_SECONDARY, labelsize=8)

fig.text(0.02, 0.035, "Quelle: Eigene Darstellung nach Eversberg & Holz (2024, S. 26); Daten: Eversberg u. a. (2024). "
         "Positionen aus der Originalabbildung übertragen.", fontsize=7.5, color=INK_SECONDARY)
add_ai_disclosure(fig, lang="de")
save_all(fig, OUT_DIR, OUT_NAME)
