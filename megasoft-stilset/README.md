# megasoft · Stil-Set

Alles, was es braucht, um für megasoft IT Präsentationen, Social Posts, Flyer und Newsletter zu bauen, die aussehen wie megasoft. Die Werte sind auf megasoft.de gemessen (Elementor-Einstellungen der Website, 4. Dezember 2026) und mit dem Look der megasoft-Posts auf Instagram ergänzt.

## Für den Entwickler

- **Tokens** stehen in `tokens.json` (Liste pro Familie) und als CSS-Variablen in `tokens.css` (`--ms-navy`, `--surface`, `--font-head`, `--space-4` …). Jede Typo-Stufe gibt es als Klasse (`.t-display`, `.t-body` …).
- **Bausteine** in `components/bundle.css` (`.ms-btn`, `.ms-kicker`, `.ms-post`, `.ms-slide`, `.ms-flyer`, `.ms-mail`). Sie lesen nur Tokens.
- **Zwei Themes:** `hell` (Website, Print, Inhaltsfolien, Newsletter) und `navy` (Social Posts, Titelfolien, Flyer-Kopf). Umschalten mit `data-theme="navy"` auf dem Wrapper: `surface`, `ink`, `text`, `link`, `action` drehen sich von selbst.
- **Formate** rendern immer in voller Grösse (`format`-Tokens), PNG und PDF über Playwright.
- **Schriften** sind Google Fonts, keine Dateien: Poppins, Montserrat, League Spartan, Lobster Two, Roboto Condensed (Import steht oben in `bundle.css`). Im Newsletter Arial.

## Welcher Look für welches Stück

| Stück | Look | Grund | Überschrift | Text |
|---|---|---|---|---|
| Social Post 1080 × 1080 / 1350 | navy | `ms-insta-navy` | `t-social-display` | `t-social-caps`, `t-social-script` |
| Titelfolie 1920 × 1080 | navy | `ms-navy` | `t-slide-title` | `t-slide-body` |
| Inhaltsfolie | hell | `surface` | `t-slide-title` | `t-slide-body`, `t-slide-source` |
| Flyer A4 | Kopf navy, Rest hell | `ms-insta-navy` → `surface` | `t-display` | `t-body-sm` |
| Newsletter 640 px | hell | `surface` | `t-mail-title` | `t-mail-body` |
| Signatur-Banner 1200 × 240 | navy | `ms-insta-navy` | `t-social-display` (kleiner) | `t-social-caps` |

## Was wir sagen

- **Claims, wörtlich von megasoft.de:** «Your IT Procurement Partner!» · «Software. Solutions. Service.» · «#wirlebensoftware».
- **Name:** im Fliesstext «megasoft», in Titeln und rechtlich «MEGASOFT® IT» bzw. «megasoft IT GmbH & Co. KG».
- **Anrede:** Sie. **Ton:** sachlich, mit einem Augenzwinkern, wo es um Hinweise geht. Bei Preisen, Rabatten und Recht immer sachlich.
- **Schreibweise:** Deutsch mit ß («Maßnahmen», «Großkunden»), Zahlen mit Punkt (6.000), Datum 17.12.2026.
- **Belegte Zahlen:** über 35 Jahre am Markt · über 6.000 Kunden · TISAX®-zertifiziert · Großkunden und Mittelstand in der DACH-Region. Partnerstatus wie auf megasoft.de (z. B. Microsoft Silver Partner, TeamViewer Gold Partner, Paessler Certified Gold Partner, CodeTwo Platinum Reseller, Veeam ProPartner Silver Reseller).
- **Kontakt:** megasoft IT GmbH & Co. KG · Niederstr. 41 · 40789 Monheim · +49 2173 265 06 0 · vertrieb@megasoft.de · Mo. bis Do. 08:00 bis 17:00 Uhr, Fr. 08:00 bis 15:00 Uhr.

## Was tabu ist

- Zahlen ohne Quelle. Die Herstellerzahl (900 oder 2.000) erst nach Bestätigung.
- Erfundene Menschen, Zitate oder Kundenstimmen. Ohne Foto steht «Foto folgt».
- Hersteller-Logos ohne den Leitfaden des Herstellers. Hersteller sonst nur als Text nennen.
- Stockfotos. Es gibt eigene Fotos oder die Illustrationen.
- Das alte Logo (2016) und die Weihnachtsversion ausserhalb des Dezembers.
- Mehr als ein Hauptknopf pro Stück.

## Farben

- **Marke:** `ms-navy` (#1C244B) ist die Primärfarbe der Website, `ms-indigo` (#2D3359) die Fläche für Abschnitte und den Hauptknopf. Das Logo läuft von `logo-blue-deep` über `logo-blue` zu `logo-blue-light`.
- **Akzent auf Hell:** `ms-blue` (#467FF7) nur für Flächen, Striche und Schrift ab 24 px. Kleiner Text bleibt `ink`, `text` oder `link`.
- **Instagram:** Grund `ms-insta-navy` (#16243F). Warm dazu `ms-orange`, für Abfolgen `ms-peach`, `ms-pink`, `ms-mint`, für Hashtags `ms-sky`. Diese vier nur auf Navy.
- **Auf Orange** steht immer `ms-navy`, nie Weiss (2,5:1).
- Pro Stück ein Akzent (`highlight`). Farbe nur, wenn sie etwas bedeutet.

## Schrift

- **Website und Print:** Poppins für Überschriften (800 / 700 / 600), Montserrat für Text (300 im Fliesstext, wie auf megasoft.de). Kicker in Poppins 300, Grossbuchstaben, weit gesperrt.
- **Social:** League Spartan 800 für Headlines, Roboto Condensed in Grossbuchstaben für Zeilen, Lobster Two kursiv für ein Wort oder Hashtag. Diese drei sind nach den Instagram-Posts gewählt und **noch nicht von megasoft bestätigt**.
- Hinweis: Der Titel auf der Startseite von megasoft.de läuft heute in Montserrat 700, die Einstellungen der Website sagen Poppins. Wir nehmen Poppins.

## Form

- Website: kleine Rundungen (`radius-xs` 3 px, `radius-sm` 6 px), Schatten `shadow-card`.
- Social und Folien: weichere Kacheln (`radius-lg` 20 px), keine Schatten auf Navy.
- Knöpfe als Pille (`radius-pill`), Beschriftung in Grossbuchstaben.
- Raster: Abstände in 4er-Schritten (`space-1` bis `space-24`).

## Bilder

- **Illustrationen** (`assets/Illustrationen`): flach, auf Navy, warmes Orange. Für Social, Flyer-Köpfe, Titelfolien und Newsletter.
- **Fotos** nur eigene (Team, Büro, Veranstaltungen). Auf Titelfolien und Flyer-Köpfen läuft das Foto in `logo-blue-deep` aus. Sehr bunte Fotos werden gedämpft.
- **Logos** (`assets/Logos`): farbig auf Hell, weiss auf Dunkel.

## Offen mit megasoft

1. Logo als Vektor (SVG/EPS) und die Freigabe für die Weihnachtsversion.
2. Welche Schriften nutzt ihr auf Instagram? (Hier stehen Stellvertreter.)
3. Herstellerzahl: über 900 oder mehr als 2.000?
4. Unternehmenspräsentation 2025 als .pptx, damit die Folien auf euren Master-Folien laufen.
5. Freigabe der Illustrationen und ob ihr eigene Fotos habt.
6. Welches Newsletter-Tool nutzt ihr?
