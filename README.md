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

## Regeln für neue Funktionen im Team-Dashboard

Damit nie Daten verloren gehen:

1. **Nie endgültig löschen.** «Löschen» setzt nur das Feld `geloescht`; der Eintrag landet im Papierkorb und lässt sich wiederherstellen. «Fertig» bei «Woran wir arbeiten» verschiebt den Eintrag in den Verlauf (`fertig`).
2. **Nur hinzufügen.** Neue Sammlungen und Felder kommen dazu; bestehende werden nie umbenannt, umgebaut oder entfernt. Neuer Code muss mit alten Einträgen ohne die neuen Felder umgehen können.
3. **Vor jeder Änderung sichern.** Vor einer neuen Fassung der Seite eine Momentaufnahme nach `team-dashboard/daten/` legen. Zusätzlich sichert eine geplante Aufgabe jeden Freitag.
4. Eine neue Fassung der Seite ändert nur den Code. Die Daten liegen getrennt in der Datenbank des Artefakts und bleiben erhalten.

## Gut zu wissen

- **Das Team-Dashboard läuft nur auf claude.ai.** Die gemeinsamen Daten liegen in der Datenbank des Artefakts. Öffnet man `team-dashboard/index.html` lokal, erscheint die Seite ohne Daten. Die JSON-Dateien unter `daten/` sind die Sicherung dieser Daten.
- **Bilder in den Canvas-Dateien** sind als `/_blob/…`-Adressen des Artefakts eingetragen. Die Originale liegen unter `megasoft-website/bilder/`.
- **Schriften:** Satoshi und Switzer (Indian Type Foundry, Fontshare).
- **Entwurf, nicht offiziell:** Die megasoft-Seiten sind Gestaltungsentwürfe von EADEM, nicht die Website von megasoft. Logo, Name und Maskottchen nur nach Absprache mit megasoft verwenden.
- Die Konzept-Dokumente (Output-Konzept, Eadem-Matrix, Stil-Bibliothek) liegen im Claude-Projekt «EADEM».
