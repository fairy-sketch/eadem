# EADEM

Sicherung der Arbeiten von EADEM. Die lebenden Fassungen laufen als Artefakte auf claude.ai; dieses Repository hält den Stand fest, damit nichts verloren geht.

## Inhalt

| Ordner | Was | Live auf claude.ai |
|---|---|---|
| `team-dashboard/` | Team-App: Aufgaben, Kalender, offene Fragen, Meetings, Kunden, Entscheidungen, Wissen. Gestaltung nach der Vorschau Eadem-Matrix (Bento, Swiss-Raster). | [EADEM · Team](https://claude.ai/artifact/XgqBbgZcfGrPkgMhkSvdYX) |
| `team-dashboard/daten/` | Momentaufnahmen der Team-Daten als JSON, eine Datei pro Sicherung. | – |
| `megasoft-website/canvas/` | Design-Canvas megasoft.de: Startseite, Startseite illustriert, Service, IT-Service, Hersteller (`.dc.html` plus `canvas.json`). | [megasoft.de · aus der Matrix](https://claude.ai/artifact/YCdAB6e6JuafJaxAZpZHzU) |
| `megasoft-website/entwurf/` | Illustrierte Startseite als einzelne HTML-Datei, Bilder eingebettet. Läuft ohne Server. | [megasoft.de · Entwurf](https://claude.ai/artifact/SZyvoLYjC2vTWAFbHRYPEh) |
| `megasoft-website/bilder/` | Illustrationen im Stil des megasoft-Instagram-Kanals (mit Grok generiert, Hintergrund auf #16243F angepasst). | – |
| `maskottchen-lotti/` | Lotti, der Software-Lotse: Steckbrief, Posen, Einsatz, plus `lotti_svg.py`, das die Figur als SVG zeichnet. | [Maskottchen Lotti](https://claude.ai/artifact/7UQPutT2YuacLv8a4bWbur) |

## Gut zu wissen

- **Das Team-Dashboard läuft nur auf claude.ai.** Die gemeinsamen Daten liegen in der Datenbank des Artefakts. Öffnet man `team-dashboard/index.html` lokal, erscheint die Seite ohne Daten. Die JSON-Dateien unter `daten/` sind die Sicherung dieser Daten.
- **Bilder in den Canvas-Dateien** sind als `/_blob/…`-Adressen des Artefakts eingetragen. Die Originale liegen unter `megasoft-website/bilder/`.
- **Schriften:** Satoshi und Switzer (Indian Type Foundry, Fontshare).
- **Entwurf, nicht offiziell:** Die megasoft-Seiten sind Gestaltungsentwürfe von EADEM, nicht die Website von megasoft. Logo, Name und Maskottchen nur nach Absprache mit megasoft verwenden.
- Die Konzept-Dokumente (Output-Konzept, Eadem-Matrix, Stil-Bibliothek) liegen im Claude-Projekt «EADEM».
