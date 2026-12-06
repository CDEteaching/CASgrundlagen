"""
Rebmatt 2026: schematische Übersicht der fiktiven Fallgemeinde (CAS NT, Kap. 0).
Gebaut mit dem cde-figures-Skill. Ausführen: python rebmatt_2026.py
Ergebnis: rebmatt_2026.ai / .svg / .png in diesem Ordner.

Idee: Die Karte kann im Verlauf des CAS neu gezeichnet werden (z. B. Rebmatt
nach dem Pilotsommer). Dazu Datei kopieren, YEAR und die Elemente anpassen.
"""

import os
import sys

import numpy as np
from matplotlib.patches import Rectangle, Polygon, Circle, FancyBboxPatch, PathPatch
from matplotlib.path import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cde_figure_style import (
    apply_theme, new_canvas, add_title, add_ai_disclosure, draw_arrow,
    draw_institution_glyph, BRAND, INK_PRIMARY, INK_SECONDARY, SURFACE,
)

# ── DATA ─────────────────────────────────────────────────────────────────────
YEAR = "2026"
TITLE = f"Rebmatt {YEAR}"
SUBTITLE = ("Fiktive Gemeinde im Mittelland · rund 12'000 Einwohner:innen · "
            "Energiestadt · Ziel netto null 2040 · Nachhaltigkeitsbericht mit 42 Indikatoren")
LANG = "de"
OUT_NAME = "rebmatt_2026"
OUT_DIR = os.path.dirname(os.path.abspath(__file__))

FIELD = "#F1F4E6"      # helles Grün für Landschaft
ROAD = "#B9B4AA"       # Strassen
HOUSE = "#D9D4CA"      # gewöhnliche Gebäude
LABEL_FS = 9.5

# ── helpers ──────────────────────────────────────────────────────────────────
def label(ax, xy, text, *, ha="center", va="center", color=INK_PRIMARY, fs=LABEL_FS,
          weight="normal", box=True):
    kw = {}
    if box:
        kw["bbox"] = dict(boxstyle="round,pad=0.25", fc=SURFACE, ec="none", alpha=0.85)
    ax.text(*xy, text, ha=ha, va=va, color=color, fontsize=fs, fontweight=weight,
            zorder=20, linespacing=1.15, **kw)


def house(ax, x, y, w, h, color=HOUSE, roof=True, z=5, ls="-", ec="none", fill=True):
    ax.add_patch(Rectangle((x, y), w, h, fc=color if fill else "none", ec=ec,
                           lw=1.2, ls=ls, zorder=z))
    if roof:
        ax.add_patch(Polygon([(x - 0.05, y + h), (x + w / 2, y + h + h * 0.45),
                              (x + w + 0.05, y + h)], closed=True,
                             fc=color if fill else "none", ec=ec, lw=1.2, ls=ls, zorder=z))


def shop(ax, x, y, empty=False):
    w, h = 0.55, 0.45
    if empty:
        house(ax, x, y, w, h, roof=False, fill=False, ec=INK_SECONDARY, ls=(0, (2, 2)))
    else:
        house(ax, x, y, w, h, color=HOUSE, roof=False)
        # Markise
        n = 4
        for i in range(n):
            ax.add_patch(Rectangle((x + i * w / n, y + h), w / n, 0.12,
                                   fc=BRAND["orange"] if i % 2 == 0 else SURFACE,
                                   ec="none", zorder=6))


def tree(ax, x, y, r=0.22, color=BRAND["olive"]):
    ax.add_patch(Rectangle((x - 0.03, y - r * 1.4), 0.06, r * 1.2, fc="#7A6A55", ec="none", zorder=4))
    ax.add_patch(Circle((x, y), r, fc=color, ec="none", zorder=5))


def car(ax, x, y, color=BRAND["slate"], angle=0):
    w, h = 0.32, 0.17
    t = np.deg2rad(angle)
    pts = np.array([[-w / 2, -h / 2], [w / 2, -h / 2], [w / 2, h / 2], [-w / 2, h / 2]])
    rot = np.array([[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]])
    pts = pts @ rot.T + [x, y]
    ax.add_patch(Polygon(pts, closed=True, fc=color, ec="none", zorder=9))


def thick_curve(ax, pts, width, color, z=2, ls="-", alpha=1.0):
    path = Path(pts, [Path.MOVETO] + [Path.CURVE4] * (len(pts) - 1))
    ax.add_patch(PathPatch(path, fc="none", ec=color, lw=width, capstyle="butt",
                           zorder=z, ls=ls, alpha=alpha))


def bezier(pts, n=60):
    """Punkte auf einer kubischen Bezierkurve (für Autos entlang der Strasse)."""
    p0, p1, p2, p3 = map(np.array, pts)
    t = np.linspace(0, 1, n)[:, None]
    return (1 - t) ** 3 * p0 + 3 * (1 - t) ** 2 * t * p1 + 3 * (1 - t) * t ** 2 * p2 + t ** 3 * p3


# ── Zeichnen ─────────────────────────────────────────────────────────────────
apply_theme()
fig, ax = new_canvas(figsize=(12, 7.6), xlim=(0, 16), ylim=(0, 10))
add_title(fig, TITLE, SUBTITLE, top_margin=0.11)

# Landschaft
ax.add_patch(FancyBboxPatch((0.15, 0.15), 15.7, 9.7, boxstyle="round,pad=0,rounding_size=0.3",
                            fc=FIELD, ec="none", zorder=0))

# Rebberg oben rechts (Namensgeber)
ax.add_patch(Polygon([(11.2, 9.85), (15.85, 9.85), (15.85, 7.2), (13.8, 7.9)], closed=True,
                     fc="#E2E8C8", ec="none", zorder=1))
for i in range(7):
    y0 = 8.0 + i * 0.27
    ax.plot([13.0 + i * 0.22, 15.6], [y0, y0 + 0.25], color=BRAND["olive"], lw=1.6,
            ls=(0, (1, 1.6)), zorder=2, solid_capstyle="round")
label(ax, (14.2, 9.55), "Rebberg", color=BRAND["olive"], fs=9)

# Bach mit Hochstammobstgärten
bach = [(15.9, 6.4), (12.0, 5.2), (6.0, 1.0), (0.1, 2.6)]
thick_curve(ax, bach, 4.5, BRAND["teal"], z=1)
for (x, y) in [(1.0, 3.6), (1.7, 3.95), (2.4, 3.6), (1.35, 4.5), (2.1, 4.75), (2.85, 4.35)]:
    tree(ax, x, y)
label(ax, (2.0, 5.35), "Hochstammobstgärten", fs=9)
label(ax, (3.0, 1.7), "Bach", color=BRAND["teal"], fs=9, box=False)

# Autobahn oben
ax.plot([0.15, 11.0], [9.25, 9.25], color=BRAND["slate"], lw=7, zorder=3, solid_capstyle="butt")
ax.plot([0.15, 11.0], [9.25, 9.25], color=SURFACE, lw=0.8, ls=(0, (6, 6)), zorder=4)
label(ax, (5.5, 9.62), "Autobahn (Anschluss seit den 1970er-Jahren)", fs=9)

# Hauptstrasse = Kantonsstrasse (vom Anschluss quer durchs Zentrum)
haupt = [(3.2, 9.25), (4.0, 6.5), (9.0, 6.0), (15.85, 2.2)]
thick_curve(ax, haupt, 16, ROAD, z=3)
thick_curve(ax, haupt, 1.0, SURFACE, z=4, ls=(0, (6, 5)))
pts = bezier(haupt)
for k in (8, 14, 20, 26, 31, 37, 44, 50, 55):
    p, q = pts[k], pts[min(k + 1, len(pts) - 1)]
    ang = np.degrees(np.arctan2(q[1] - p[1], q[0] - p[0]))
    car(ax, p[0], p[1], angle=ang,
        color=BRAND["slate"] if k % 3 else BRAND["navy"])
label(ax, (11.85, 1.75), "Hauptstrasse = Kantonsstrasse\nzuständig: kantonales Tiefbauamt",
      fs=9, ha="left")

# Pendelverkehr (Pfeile parallel zur Strasse)
for (a, b) in [((15.8, 1.35), (14.2, 2.2)), ((3.9, 9.0), (4.25, 7.6))]:
    ax.annotate("", xy=b, xytext=a, zorder=15,
                arrowprops=dict(arrowstyle="-|>", color=INK_SECONDARY, lw=1.6, mutation_scale=14))
label(ax, (15.75, 0.95), "Pendel- und Durchgangsverkehr", fs=8.5, ha="right", color=INK_SECONDARY)

# Einkaufszentrum am Ortsrand mit Parkplatz
ax.add_patch(Rectangle((0.5, 7.3), 2.2, 1.2, fc=BRAND["slate"], ec="none", zorder=5))
label(ax, (1.6, 7.9), "Einkaufs-\nzentrum", color=SURFACE, fs=9, box=False, weight="bold")
ax.add_patch(Rectangle((0.5, 6.0), 2.2, 1.1, fc="#CFCAC0", ec="none", zorder=4))
for i in range(8):
    ax.plot([0.6 + i * 0.27, 0.6 + i * 0.27], [6.1, 6.55], color=SURFACE, lw=1, zorder=5)
    ax.plot([0.6 + i * 0.27, 0.6 + i * 0.27], [6.55, 7.0], color=SURFACE, lw=1, zorder=5)
for (x, y) in [(0.73, 6.33), (1.27, 6.33), (1.54, 6.78), (2.08, 6.33), (2.35, 6.78)]:
    car(ax, x, y, angle=90, color=INK_SECONDARY)
label(ax, (1.6, 5.75), "Parkplatz", fs=8.5, color=INK_SECONDARY, box=False)

# Zentrum entlang der Hauptstrasse
ax.add_patch(FancyBboxPatch((5.0, 4.0), 5.9, 4.45, boxstyle="round,pad=0,rounding_size=0.25",
                            fc="none", ec=BRAND["navy"], lw=1.2, ls=(0, (4, 3)), zorder=2))
label(ax, (5.6, 8.2), "Zentrum", color=BRAND["navy"], weight="bold", fs=10, ha="left")
# Läden oberhalb der Strasse, einige leer
for k, empty in zip([21, 24, 27, 30, 33], [False, True, False, True, False]):
    x, y = pts[k]
    shop(ax, x - 0.27, y + 0.42, empty=empty)
label(ax, (8.05, 7.45), "Läden, einige\nstehen leer", fs=8.5, color=INK_SECONDARY, box=False)
# Wohnungen der Pensionskasse (im Zentrum, Ersatzneubauten geplant)
for i, hgt in enumerate([1.1, 1.4, 1.1]):
    x0 = 8.85 + i * 0.6
    ax.add_patch(Rectangle((x0, 6.05), 0.5, hgt, fc=BRAND["teal"], ec="none", zorder=5))
    for r in range(int(hgt / 0.28)):
        for c in range(2):
            ax.add_patch(Rectangle((x0 + 0.08 + c * 0.2, 6.18 + r * 0.28), 0.12, 0.14,
                                   fc=SURFACE, ec="none", zorder=6))
label(ax, (9.75, 7.95), "Wohnungen einer Pensionskasse\n(rund ein Drittel im Zentrum)", fs=8.5)
# Gemeindehaus unterhalb der Strasse
ax.add_patch(Rectangle((8.1, 4.35), 1.3, 0.85, fc=BRAND["navy"], ec="none", zorder=5))
draw_institution_glyph(ax, (8.75, 4.77), 0.7, color=SURFACE)
label(ax, (8.75, 4.12), "Gemeindehaus", fs=8.5)
# Bushaltestelle
ax.plot([6.6, 6.6], [5.2, 5.75], color=INK_PRIMARY, lw=1.5, zorder=8)
ax.add_patch(Rectangle((6.42, 5.7), 0.36, 0.3, fc=BRAND["olive"], ec="none", zorder=8))
ax.text(6.6, 5.85, "B", color=SURFACE, fontsize=8, fontweight="bold", ha="center", va="center", zorder=9)
label(ax, (6.6, 4.7), "Bus im\nHalbstundentakt", fs=8.5)

# Schulhaus mit Solarpanels
house(ax, 3.2, 2.45, 1.6, 0.8, color=HOUSE)
for i in range(4):
    ax.add_patch(Polygon([(3.35 + i * 0.32, 3.31), (3.62 + i * 0.32, 3.31),
                          (3.55 + i * 0.32, 3.51), (3.28 + i * 0.32, 3.51)],
                         closed=True, fc=BRAND["navy"], ec=SURFACE, lw=0.5, zorder=7))
label(ax, (4.0, 2.05), "Schulhaus mit Solarpanels", fs=8.5)

# Repair-Café im alten Feuerwehrmagazin
house(ax, 10.0, 1.55, 1.1, 0.7, color=BRAND["orange"])
ax.add_patch(Rectangle((10.3, 1.55), 0.5, 0.45, fc=SURFACE, ec="none", zorder=6))
label(ax, (10.55, 1.05), "Repair-Café im alten\nFeuerwehrmagazin", fs=8.5)

# Wohnquartiere (Einfamilienhäuser)
rng = np.random.default_rng(3)
for (x0, y0, nx, ny) in [(6.0, 1.9, 3, 2), (13.0, 4.2, 3, 2), (3.4, 5.0, 2, 1)]:
    for i in range(nx):
        for j in range(ny):
            house(ax, x0 + i * 0.6 + rng.uniform(-0.05, 0.05), y0 + j * 0.65, 0.38, 0.28)
label(ax, (6.7, 1.45), "Wohnquartier", fs=8.5, color=INK_SECONDARY, box=False)

add_ai_disclosure(fig, lang=LANG)

if __name__ == "__main__":
    from cde_figure_style import save_all
    save_all(fig, OUT_DIR, OUT_NAME)
