# megasoft · Stil-Set

Alles, was es braucht, um für megasoft IT Präsentationen, Social Posts, Flyer und Newsletter im CI zu bauen. Quelle ist das **CI-Dokument megasoft 2026** (liegt unter `assets/CI`). Wo das CI nichts sagt (Formate, Abstände, Flächengrau), ist es ergänzt und markiert.

## Für den Entwickler

- **Tokens** in `tokens.json` und als CSS-Variablen in `tokens.css` (`--ms-primaer`, `--surface`, `--font-head`, `--space-4` …). Jede Typo-Stufe gibt es als Klasse (`.t-h1`, `.t-body` …).
- **Bausteine** in `components/bundle.css`: `.ms-btn`, `.ms-kapitel`, `.ms-em`, `.ms-verlauf`, `.ms-band`, `.ms-schraege` und die Formate `.ms-post`, `.ms-slide`, `.ms-flyer`, `.ms-mail`.
- **Zwei Themes:** `hell` (Standard: Weiss, viel Weissraum) und `primaer` (Flächen in #0C1D6B). Auf einem Wrapper `data-theme="primaer"` setzen, dann drehen `ink`, `text`, `link`, `action` auf Weiss.
- **Schriften** sind Google Fonts: Poppins Bold, Inter Regular und Bold. Im Newsletter Arial.
- **Formate** immer in voller Grösse rendern (`format`-Tokens), PNG und PDF über Playwright.

## Farben (CI)

| Rolle | Wert | Token | Wofür |
|---|---|---|---|
| Primär | #0C1D6B | `ms-primaer` | Flächen, Band, Schräge, H1 und H2, Hauptknopf |
| Sekundär | #1C39A7 | `ms-sekundaer` | H3, Hervorhebungen, Links |
| Akzent | #456DFD | `ms-akzent` | Linien, Icons, grosse Zahlen, Verlaufsende |
| Akzent-Verlauf | #0C1D6B → #456DFD | `verlauf-start`, `verlauf-ende` | Balken, Linien, ein Fakt pro Stück |
| Schrift | #1A1A1A | `ms-schrift` | Fliesstext |

- **Akzent** hat auf Weiss nur 4,3:1: nicht für kleinen Text.
- **Ergänzt von megasoft.de:** `ms-hell` (#F3F5F8) für abgesetzte Flächen, `ms-linie` (#C8D5DC).
- **Bunte Farben nur in Illustrationen:** Orange, Creme, Pflaume und Braun (`illu-*`) kommen in den Illustrationen vor. Im Layout, in Schrift und Knöpfen gibt es nur die CI-Blautöne, Weiss und #1A1A1A.

## Schrift (CI)

| Schrift | Wofür | Stufen |
|---|---|---|
| Poppins Bold | H1, H2 | `t-h1`, `t-h2`, `t-kapitel`, `t-stat`, `t-slide-title`, `t-social-title` |
| Inter Bold | H3, Hervorhebungen | `t-h3`, `t-strong`, `t-label`, `.ms-em` |
| Inter Regular | Fliesstext | `t-body`, `t-body-sm`, `t-fine`, `t-slide-body`, `t-social-text` |

## Logos (CI)

- Primäres Logo mit Farbverlauf für helle Gründe, weisses Logo für dunkle Gründe. Beide als SVG und PNG unter `assets/Logos`.

## Motive aus dem CI

- **Schräge** `.ms-schraege`: Primärfläche unten, obere Kante fällt nach rechts ab (`schraege`, 6°). Wie auf dem CI-Titelblatt. Für Titelfolien und Social Posts.
- **Band** `.ms-band`: Primär-Streifen am unteren Rand (`band-h`, 7 %), wie auf jeder Seite des CI. Trägt Logo weiss, Telefon, Seitenzahl.
- **Kapitelwort** `t-kapitel`: ein Wort, klein geschrieben, Poppins Bold, oben rechts. Wie «logos», «farben», «typo» im CI.
- **Runde Flächen** mit `radius-lg` (20 px), wie die Farbfelder und der Logo-Kasten im CI.
- **Weissraum, clean, aufgeräumt** (CI): pro Stück eine Hauptsache, keine Schatten, keine Muster.

## Was wir sagen (CI · Persona)

- megasoft spricht wie ein erfahrener Berater im persönlichen Gespräch: **ruhig, konkret, zugewandt**.
- **Klar:** kurze Sätze, ein Gedanke pro Satz, Nutzen zuerst.
- **Zugewandt:** Sie-Ansprache, «wir» für megasoft, Verständnis für den Alltag ohne eigene IT-Abteilung.
- **Belastbar:** Fakten, Quellen, keine Übertreibung.
- **Leitidee:** Ruhige Kompetenz. Ein erfahrener Partner am Tisch, nicht ein Tech-Konzern und nicht ein Startup.
- **Conversion über Vertrauen, nicht über Druck.** Telefonnummer und Terminbuchung sind immer in Reichweite.

## Wie wir schreiben (CI · Stile)

- Fachbegriffe: erst der Nutzen, dann der Begriff, bei Erstnennung kurz erklärt oder verlinkt.
- Deutsch statt Denglisch. Englisch nur, wenn die Zielgruppe es selbst nutzt (Cloud, Backup, Phishing).
- Zahlen als Ziffern, Prozent mit Leerzeichen (80 %), Uhrzeiten als «08:00 Uhr».
- Neutrale Formulierungen («Mitarbeitende», «Team») statt Sonderzeichen.
- **Keine Gedankenstriche.** Stattdessen Punkt oder Doppelpunkt.
- Deutsche Schreibweise mit ß.

## Bilder (CI)

- Echte Menschen, echte Kunden, echte Ansprechpartner.
- KI-Bilder sparsam: höchstens eine Illustration pro Stück, Foto hat Vorrang.

## Für wen (CI · Zielgruppen)

- **megasoft procurement:** KMU, Enterprise, IT-Leitung.
- **megasoft service:** KMU, Enterprise, IT-Leitung, Geschäftsführung.
- **Hersteller und Marketing:** KMU, Enterprise, IT-Leitung.

## Fakten und Kontakt

- **Belegt** (megasoft.de, 12/2026): über 35 Jahre am Markt, über 6.000 Kunden, TISAX®-zertifiziert, Großkunden und Mittelstand in der DACH-Region.
- **Gesperrt bis zur Bestätigung:** Herstellerzahl (über 900 oder 2.000).
- **Kontakt:** megasoft IT GmbH & Co. KG · Niederstr. 41 · 40789 Monheim · +49 2173 265 06 0 · vertrieb@megasoft.de · Mo. bis Do. 08:00 bis 17:00 Uhr, Fr. 08:00 bis 15:00 Uhr.

## Was tabu ist

- Farben ausserhalb des CI im Layout (Orange und Co. nur in Illustrationen).
- Gedankenstriche, Denglisch, Gendersternchen.
- Zahlen ohne Quelle, Übertreibungen, Druck («Nur heute!»).
- Erfundene Menschen, Zitate oder Kundenstimmen. Stockfotos.
- Hersteller-Logos ohne den Leitfaden des Herstellers.
- Mehr als ein Hauptknopf pro Stück.

## Offen mit megasoft

1. Echte Fotos (Team, Ansprechpartner, Kunden) für Folien, Flyer und Posts.
2. Freigabe der Illustrationen.
3. Herstellerzahl: über 900 oder mehr als 2.000?
4. Unternehmenspräsentation 2025 als .pptx (Master-Folien).
5. Welches Newsletter-Tool nutzt ihr?
