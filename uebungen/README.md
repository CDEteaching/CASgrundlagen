# Interaktive Übungen

Jede JSON-Datei ist eine Übung. Einbinden im Kapitel: `{{< uebung dateiname-ohne-endung >}}`. Nach einer Änderung das Buch neu rendern. Das Programm dazu liegt in `_extensions/uebung/`.

| `typ` | Inhalt |
|---|---|
| `zeitleiste` | `stationen` mit `jahr`, `spur`, `titel`, `text` |
| `sortieren` | `runden` mit `zonen` und `karten`; `richtig` nennt die passenden Zonen, gezählt ab 0, mehrere sind erlaubt (die erste erscheint bei "Lösung anzeigen") |
| `karten` | `karten` mit `vorne` und `hinten` |
| `szenario` | `knoten`; `ziel` einer Option nennt den nächsten Knoten, ein Knoten mit `ende` schliesst ab, `bewegt` nennt die Bedingungen, gezählt ab 0 |

Texte dürfen einfaches HTML enthalten (`<strong>`, `<em>`). Es werden keine Antworten gespeichert.
