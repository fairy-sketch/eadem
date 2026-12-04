# Newsletter

Der monatliche Newsletter als HTML-Vorlage, 640 px breit und Outlook-tauglich.

- **Breite** `mail-w` (640 px), Handy-Vorschau `mail-w-mobile` (375 px). Bauen mit MJML (Tabellen), nicht mit Flexbox. Die Vorschau hier zeigt nur das Aussehen.
- **Schrift** `font-mail` (Arial). Poppins und Montserrat laden in Outlook nicht, deshalb von Anfang an Arial.
- **Aufbau fest:** Kopf (Logo farbig, Monat) · Bild (Illustration auf `ms-insta-navy` oder Foto) · **Aufmacher** (Label, `t-mail-title`, zwei Sätze, ein Hauptknopf) · **Termin-Karte** auf `surface-alt` mit Dauer, Zielgruppe, Knopf · **Kurz** (Titel + ein Link, getrennt mit `line`) · **Fuss** auf `ms-footer`.
- Eadem entscheidet die Form aus der Position: erster Punkt = Aufmacher, Termin mit Handlung = Termin-Karte, Rest = Kurz.
- **Fehlende Angaben** gelb markieren (#fff4c2, Schrift `ms-navy`), z. B. «Datum folgt». Nichts erfinden.
- **Pflicht im Fuss:** Impressum, Datenschutz, Abmeldelink. Betreff höchstens 70 Zeichen, jedes Bild mit Alt-Text.
- Knöpfe als `mj-button` mit `border-radius:30px`, Fläche `action`, Schrift Weiss.
- Übergabe als Entwurf an das Newsletter-Tool von megasoft (noch offen, welches).
