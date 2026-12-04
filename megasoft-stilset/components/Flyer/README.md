# Flyer

Eine A4-Seite mit einer Handlung, nur belegten Aussagen und fester Struktur.

- **Format** 210 × 297 mm (`flyer-w`, `flyer-h`), am Bildschirm 794 × 1123 px. Rand `space-12`.
- **Feste Reihenfolge**, damit jeder Flyer gleich aussieht:
  1. **Kopf** (400 px, `ms-insta-navy`): Logo weiss, Zeile `t-social-caps` in `ms-sky`, Titel `t-display`, ein Satz. Illustration oder Foto rechts, läuft ins Navy aus.
  2. **Termin**, falls es einen gibt, direkt unter dem Kopf. Fehlt das Datum, steht «Datum folgt» gelb markiert, bis es eingetragen ist.
  3. **Inhalt**: Punkte, Liste oder drei Schritte auf `surface-alt` (`radius-md`). Diese Abschnitte lassen sich verschieben.
  4. **Fakt**: höchstens einer auf `ms-orange`, Schrift `ms-navy`.
  5. **Kleingedrucktes**: Pflicht bei Aktionen und Gewinnspielen, `text-muted`, 11 px.
  6. **Abschluss** (`ms-footer`): Firma, Adresse, vertrieb@megasoft.de, Telefon.
- **Ausgabe nach Zweck:** Mitschicken → PDF mit klickbarem Link unter 1 MB. Website → PDF plus Download-Seite. Druck → QR-Code statt Link, 3 mm Beschnitt (`flyer-bleed`), CMYK.
- Preise, Rabatte und Gewinnspiele gehen zur Freigabe an die Geschäftsführung.
