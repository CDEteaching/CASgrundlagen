"""
Rebmatt: Figuren-Set (Icons der Akteur:innen) für CAS NT, Kap. 0.
Gebaut mit dem cde-figures-Skill (handgezeichnete Glyphen, keine Fremd-Icons,
daher keine Attribution nötig). Ausführen: python rebmatt_figuren.py
Ergebnis: rebmatt_figuren.ai / .svg / .png, zusätzlich je Figur ein
einzelnes Icon als figur_<kurzname>.svg/.png (zum Wiederverwenden in Kapiteln).
"""

import os
import sys

import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle, Polygon, Ellipse, Wedge, FancyBboxPatch

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cde_figure_style import (
    apply_theme, new_canvas, add_title, add_ai_disclosure, draw_institution_glyph,
    draw_leaf_glyph, draw_people_glyph, save_all, BRAND, INK_PRIMARY, INK_SECONDARY, SURFACE,
)

OUT_DIR = os.path.dirname(os.path.abspath(__file__))
W = SURFACE


# ── Glyphen (zentriert auf cx, cy; s = Grösse) ───────────────────────────────
def person(ax, cx, cy, s, color=W, z=6):
    ax.add_patch(Circle((cx, cy + 0.22 * s), 0.16 * s, fc=color, ec="none", zorder=z))
    ax.add_patch(Wedge((cx, cy - 0.32 * s), 0.34 * s, 0, 180, fc=color, ec="none", zorder=z))


def g_sie(ax, cx, cy, s, bg):
    person(ax, cx - 0.08 * s, cy, s)
    draw_leaf_glyph(ax, (cx + 0.3 * s, cy - 0.12 * s), 0.42 * s, color=BRAND["olive"], zorder=7)


def g_praesident(ax, cx, cy, s, bg):
    person(ax, cx, cy, s)
    # Amtskette
    ax.add_patch(Wedge((cx, cy - 0.06 * s), 0.17 * s, 200, 340, width=0.03 * s, fc=bg, ec="none", zorder=7))
    ax.add_patch(Circle((cx, cy - 0.24 * s), 0.05 * s, fc=bg, ec="none", zorder=7))


def g_bauverwaltung(ax, cx, cy, s, bg):
    person(ax, cx - 0.17 * s, cy, s * 0.85)
    x0, y0, w, h = cx + 0.02 * s, cy - 0.36 * s, 0.34 * s, 0.42 * s
    ax.add_patch(Rectangle((x0, y0), w, h, fc=W, ec=bg, lw=1.5, zorder=7))
    for i in range(1, 3):
        ax.plot([x0 + i * w / 3] * 2, [y0, y0 + h], color=bg, lw=0.9, zorder=8)
        ax.plot([x0, x0 + w], [y0 + i * h / 3] * 2, color=bg, lw=0.9, zorder=8)


def g_gewerbe(ax, cx, cy, s, bg):
    w, h = 0.6 * s, 0.38 * s
    ax.add_patch(Rectangle((cx - w / 2, cy - 0.38 * s), w, h, fc=W, ec="none", zorder=6))
    ax.add_patch(Rectangle((cx - 0.08 * s, cy - 0.38 * s), 0.16 * s, 0.24 * s, fc=bg, ec="none", zorder=7))
    n = 5
    for i in range(n):
        ax.add_patch(Polygon([(cx - w / 2 + i * w / n, cy + 0.0 * s), (cx - w / 2 + (i + 1) * w / n, cy),
                              (cx - w / 2 + (i + 1) * w / n, cy + 0.14 * s),
                              (cx - w / 2 + i * w / n, cy + 0.14 * s)],
                             closed=True, fc=W if i % 2 == 0 else BRAND["orange"], ec="none", zorder=8))
    ax.add_patch(Rectangle((cx - w / 2 - 0.02 * s, cy + 0.14 * s), w + 0.04 * s, 0.14 * s, fc=W, ec="none", zorder=6))


def g_jugend(ax, cx, cy, s, bg):
    draw_people_glyph(ax, (cx - 0.05 * s, cy + 0.02 * s), 0.8 * s, color=W, zorder=6)
    draw_leaf_glyph(ax, (cx + 0.33 * s, cy + 0.28 * s), 0.36 * s, color=W, zorder=7)


def g_tiefbau(ax, cx, cy, s, bg):
    # Leitkegel
    ax.add_patch(Polygon([(cx - 0.22 * s, cy - 0.3 * s), (cx + 0.22 * s, cy - 0.3 * s),
                          (cx + 0.05 * s, cy + 0.36 * s), (cx - 0.05 * s, cy + 0.36 * s)],
                         closed=True, fc=W, ec="none", zorder=6))
    for yy in (-0.12, 0.1):
        hw = 0.16 * s - yy * 0.17 * s
        ax.add_patch(Rectangle((cx - hw, cy + yy * s), 2 * hw, 0.08 * s, fc=bg, ec="none", zorder=7))
    ax.add_patch(Rectangle((cx - 0.34 * s, cy - 0.38 * s), 0.68 * s, 0.09 * s, fc=W, ec="none", zorder=6))


def g_pk(ax, cx, cy, s, bg):
    x0, y0, w, h = cx - 0.3 * s, cy - 0.38 * s, 0.38 * s, 0.72 * s
    ax.add_patch(Rectangle((x0, y0), w, h, fc=W, ec="none", zorder=6))
    for r in range(4):
        for c in range(2):
            ax.add_patch(Rectangle((x0 + 0.06 * s + c * 0.16 * s, y0 + 0.08 * s + r * 0.16 * s),
                                   0.09 * s, 0.09 * s, fc=bg, ec="none", zorder=7))
    ax.add_patch(Circle((cx + 0.22 * s, cy - 0.2 * s), 0.17 * s, fc=BRAND["orange"], ec=bg, lw=1.5, zorder=8))
    ax.text(cx + 0.22 * s, cy - 0.205 * s, "Fr.", color=W, fontsize=7.5, fontweight="bold",
            ha="center", va="center", zorder=9)


def g_pendler(ax, cx, cy, s, bg):
    ax.add_patch(FancyBboxPatch((cx - 0.38 * s, cy - 0.18 * s), 0.76 * s, 0.22 * s,
                                boxstyle=f"round,pad=0,rounding_size={0.06 * s}", fc=W, ec="none", zorder=6))
    ax.add_patch(Polygon([(cx - 0.22 * s, cy + 0.04 * s), (cx - 0.12 * s, cy + 0.2 * s),
                          (cx + 0.14 * s, cy + 0.2 * s), (cx + 0.24 * s, cy + 0.04 * s)],
                         closed=True, fc=W, ec="none", zorder=6))
    for dx in (-0.22, 0.22):
        ax.add_patch(Circle((cx + dx * s, cy - 0.19 * s), 0.08 * s, fc=bg, ec=W, lw=1.5, zorder=7))
    # Bewegungslinien
    for i, yy in enumerate((-0.05, 0.08)):
        ax.plot([cx - 0.62 * s, cx - 0.45 * s], [cy + yy * s] * 2, color=W, lw=1.6, zorder=6,
                solid_capstyle="round")


# ── DATA ─────────────────────────────────────────────────────────────────────
FIGUREN = [
    ("sie", "Sie", "Gemeinderätin für\nUmwelt und Verkehr", BRAND["orange"], g_sie),
    ("praesident", "Der Gemeinde-\npräsident", "will vorwärts, aber\nkeine Abstimmung verlieren", BRAND["navy"], g_praesident),
    ("bauverwaltung", "Die Leiterin der\nBauverwaltung", "kennt Pläne, Reglemente\nund deren Grenzen", BRAND["slate"], g_bauverwaltung),
    ("gewerbe", "Der Präsident des\nGewerbevereins", "sorgt sich um Läden\nund Parkplätze", BRAND["slate"], g_gewerbe),
    ("jugend", "Der Jugend-\nklimarat", "will schneller handeln,\ndarf meist nicht abstimmen", BRAND["olive"], g_jugend),
    ("tiefbau", "Das kantonale\nTiefbauamt", "ist für die\nHauptstrasse zuständig", BRAND["teal"], g_tiefbau),
    ("pk", "Eine\nPensionskasse", "besitzt Wohnungen,\nbraucht Rendite", BRAND["teal"], g_pk),
    ("pendler", "Die\nPendler:innen", "fahren durch,\nwohnen anderswo", BRAND["navy"], g_pendler),
]

apply_theme()

# Übersicht: alle Figuren nebeneinander
fig, ax = new_canvas(figsize=(10, 7.2), xlim=(0, 12), ylim=(0, 8.6))
add_title(fig, "Wer ist wer in Rebmatt?", "Die wichtigsten Figuren des Falls", top_margin=0.11)
for i, (key, name, desc, color, glyph) in enumerate(FIGUREN):
    cx = 1.5 + 3 * (i % 4)
    cy = 7.2 if i < 4 else 3.0
    ax.add_patch(Circle((cx, cy), 0.85, fc=color, ec="none", zorder=5))
    glyph(ax, cx, cy, 1.35, color)
    ax.text(cx, cy - 1.1, name, ha="center", va="top", fontsize=11, fontweight="bold",
            color=INK_PRIMARY, linespacing=1.1)
    ax.text(cx, cy - 1.8, desc, ha="center", va="top", fontsize=9.5, color=INK_SECONDARY, linespacing=1.15)
add_ai_disclosure(fig, lang="de")
save_all(fig, OUT_DIR, "rebmatt_figuren")
plt.close(fig)

# Einzelicons (ohne Text, transparent) für die Wiederverwendung in den Kapiteln
for key, name, desc, color, glyph in FIGUREN:
    fig, ax = new_canvas(figsize=(1.2, 1.2), xlim=(-1, 1), ylim=(-1, 1), transparent=True)
    ax.add_patch(Circle((0, 0), 0.97, fc=color, ec="none", zorder=5))
    glyph(ax, 0, 0, 1.5, color)
    for ext in ("svg", "png"):
        fig.savefig(os.path.join(OUT_DIR, f"figur_{key}.{ext}"), format=ext, dpi=300, transparent=True)
    plt.close(fig)
print("Einzelicons gespeichert")
