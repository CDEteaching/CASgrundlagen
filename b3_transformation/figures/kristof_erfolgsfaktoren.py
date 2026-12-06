"""
Erfolgsfaktoren für Veränderungsprozesse, vereinfachte eigene Darstellung
nach Kristof (2010, 2022). Gebaut mit dem cde-figures-Skill.
Ausführen: python kristof_erfolgsfaktoren.py -> .ai / .svg / .png
"""

import os
import sys

from matplotlib.patches import Circle, Wedge

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cde_figure_style import (
    apply_theme, new_canvas, add_title, add_ai_disclosure, draw_arrow,
    save_all, BRAND, INK_PRIMARY, INK_SECONDARY, SURFACE,
)

TITLE = "Was Veränderungsprozesse erfolgreich macht"
SUBTITLE = "Vereinfachte Darstellung nach Kristof (2010, 2022)"
OUT_NAME = "kristof_erfolgsfaktoren"
OUT_DIR = os.path.dirname(os.path.abspath(__file__))

# Zentrum und vier Erfolgsfaktoren: (Position, Titel, Stichworte, Farbe)
CENTER = (6.0, 4.1)
FACTORS = [
    ((6.0, 7.05), "Tragfähige Ideen\nentwickeln",
     "anschlussfähige Veränderungsidee,\npassgenaue Umsetzung", BRAND["olive"]),
    ((9.6, 4.1), "Akteure\neinbinden",
     "Change Agents, Zielgruppe,\nweitere Akteure; Rollen klären", BRAND["orange"]),
    ((6.0, 1.15), "Prozess\nprofessionell\ngestalten",
     "Orientierung, Interaktion im\nNetzwerk, Rahmen anpassen", BRAND["navy"]),
    ((2.4, 4.1), "Zeit\nberücksichtigen",
     "Pfadabhängigkeiten, Zeitfenster,\nTiming, Zeitressourcen", BRAND["teal"]),
]
R_FACTOR = 1.05

apply_theme()
fig, ax = new_canvas(figsize=(9, 8.2), xlim=(0, 12), ylim=(-1.2, 9.4))
add_title(fig, TITLE, SUBTITLE, top_margin=0.1)

# Rahmen: Rahmenbedingungen, Veränderungskultur, Lernprozesse
ax.add_patch(Circle(CENTER, 4.75, fc="#EEF3F3", ec="none", zorder=0))
ax.add_patch(Wedge(CENTER, 4.75, 200, 340, width=0.45, fc=BRAND["teal"], ec="none", alpha=0.35, zorder=1))
ax.text(CENTER[0], CENTER[1] - 4.53, "Politische Rahmenbedingungen, Veränderungskultur, Lernprozesse",
        ha="center", va="center", fontsize=9.5, color=BRAND["navy"], zorder=3)

# Verbindungen
for (pos, *_rest) in FACTORS:
    draw_arrow(ax, CENTER, pos, color=INK_SECONDARY, lw=1.3, style="-", shrink=48)

# Zentrum
ax.add_patch(Circle(CENTER, 1.3, fc=SURFACE, ec=BRAND["slate"], lw=2, zorder=4))
ax.text(CENTER[0], CENTER[1] + 0.25, "Widerstände\nnutzen", ha="center", va="center",
        fontsize=12, fontweight="bold", color=BRAND["slate"], zorder=5, linespacing=1.1)
ax.text(CENTER[0], CENTER[1] - 0.6, "um Idee und Prozess\nweiterzuentwickeln", ha="center", va="center",
        fontsize=8.5, color=INK_SECONDARY, zorder=5, linespacing=1.1)

# Faktoren
for (x, y), title, desc, color in FACTORS:
    ax.add_patch(Circle((x, y), R_FACTOR, fc=color, ec="none", zorder=4))
    ax.text(x, y, title, ha="center", va="center", fontsize=10.5, fontweight="bold",
            color=SURFACE, zorder=5, linespacing=1.1)
    # Stichworte ausserhalb des Kreises
    if y > CENTER[1] + 1:      # oben
        tx, ty, ha, va = x + 1.25, y + 0.2, "left", "center"
    elif y < CENTER[1] - 1:    # unten
        tx, ty, ha, va = x + 1.25, y - 0.1, "left", "center"
    elif x > CENTER[0]:        # rechts
        tx, ty, ha, va = x, y - 1.25, "center", "top"
    else:                      # links
        tx, ty, ha, va = x, y - 1.25, "center", "top"
    ax.text(tx, ty, desc, ha=ha, va=va, fontsize=8.8, color=INK_PRIMARY, zorder=5, linespacing=1.15)

# Eigenschaften des Wandels
for (dx, dy, word, rot) in [(-1.75, 1.75, "komplex", 45), (1.75, 1.75, "dynamisch", -45),
                            (-1.75, -1.75, "systemisch", -45), (1.75, -1.75, "interaktiv", 45)]:
    ax.text(CENTER[0] + dx, CENTER[1] + dy, word, ha="center", va="center", fontsize=9.5,
            style="italic", color=INK_SECONDARY, rotation=rot, zorder=5)

add_ai_disclosure(fig, lang="de")
save_all(fig, OUT_DIR, OUT_NAME)
