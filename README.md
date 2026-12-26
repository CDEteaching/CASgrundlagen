# CASgrundlagen

e-Learning zu **Modul 1 (Grundlagen)** des CAS Nachhaltigkeitstransformation, Centre for Development and Environment (CDE), Universität Bern. Sprache: Deutsch.

Autor:innen: Christoph Bader, Sabin Bieri, Björn Müller, Lara Lundsgaard-Hansen

Online-Version (nach dem ersten Render): <https://cdeteaching.github.io/CASgrundlagen/>

## Inhalt

- **Nachhaltigkeit und Transformation** (Kapitel 0-6, Ordner `b*`): Haupt-e-Skript mit dem durchgehenden Fall der fiktiven Gemeinde Rebmatt
- **Wissenschaftliches Arbeiten** (Kapitel W1-W4, Ordner `a*`): kurzes e-Skript zur Auffrischung und Orientierung, wie wir im CAS arbeiten

Stand: Kapitel 0-6 sind ausgearbeitet (Entwurf, Review läuft), W1-W4 liegen als Text vor.

Abschluss: kurzer Test auf ILIAS (nicht Teil dieses Repos).

## Aufbau

- Quarto-Book, Ausgabe nach `docs/` (GitHub Pages)
- Kapitelnummern stehen im Titel, `number-sections` ist ausgeschaltet
- Pro Kapitel: `X_chapter.qmd` bindet die Abschnittsdateien mit `{{< include >}}` ein
- Quizfragen: eine `.Rmd`-Datei pro Frage im Unterordner `quiz/`, eingebunden mit `exams2forms` (R-Pakete `exams` und `exams2forms` nötig)
- Interaktive Übungen (Kapitel 1, 2, 4, 5, 6): Inhalte in `uebungen/*.json`, eingebunden mit `{{< uebung name >}}`, siehe `uebungen/README.md`
- H5P (zurzeit nicht verwendet): `.h5p`-Exporte aus Lumi nach `h5p/source/`, dann `h5p/extract-h5p.ps1` ausführen und mit `{{< h5p name >}}` einbinden
- Drehbücher der Übungen: `h5p/drehbuecher/`

## Lizenz

[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.de)
