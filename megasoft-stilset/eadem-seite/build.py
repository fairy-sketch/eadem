import json, html
t=json.load(open('dl/tokens.json'))
mscss=open('ms-scoped.css').read()
E=html.escape
L='img/megasoft-logo.svg'; LW='img/megasoft-logo-weiss.svg'

# --- Farben
ci=[("Primär","#0C1D6B","ms-primaer","Flächen, Band, Schräge, H1 und H2, Hauptknopf.","Weiss darauf 15:1"),
    ("Sekundär","#1C39A7","ms-sekundaer","H3, Hervorhebungen, Links.","Weiss darauf 9,6:1"),
    ("Akzent","#456DFD","ms-akzent","Linien, Icons, grosse Zahlen, Verlaufsende.","Auf Weiss 4,3:1: nur ab 24 px"),
    ("Schrift","#1A1A1A","ms-schrift","Fliesstext auf Weiss.","Auf Weiss 17:1")]
sw=''.join(f'''<div class="sw"><div class="chip" style="background:{h}"></div><div class="swt"><b>{r}</b><span class="hex">{h}</span><span>{u}</span><span class="pl quiet">{c} · <code>{n}</code></span></div></div>''' for r,h,n,u,c in ci)
sw+='''<div class="sw"><div class="chip" style="background:linear-gradient(90deg,#0C1D6B,#456DFD)"></div><div class="swt"><b>Akzent-Verlauf</b><span class="hex">#0C1D6B → #456DFD</span><span>Balken, Linien, ein Fakt pro Stück. Nie hinter kleinem Text.</span><span class="pl quiet"><code>verlauf-start</code> · <code>verlauf-ende</code></span></div></div>'''
extra=[("Flächengrau","#F3F5F8","ms-hell","Abgesetzte Flächen."),("Linie","#C8D5DC","ms-linie","Trennlinien, Feldrahmen.")]
ex=''.join(f'<div class="mini"><i style="background:{h}"></i><span><b>{r}</b> {h}<br><span class="lbl">{u} <code>{n}</code></span></span></div>' for r,h,n,u in extra)
il=[("Orange","#F07324"),("Creme","#F1DECE"),("Pflaume","#633F71"),("Braun","#5C4045")]
ilh=''.join(f'<div class="mini"><i style="background:{h}"></i><span><b>{r}</b> {h}</span></div>' for r,h in il)

# --- Schrift
rows=[("Poppins Bold","H1","48 / 1.1","t-h1","Ihr Partner für IT-Beschaffung"),
      ("Poppins Bold","H2","32 / 1.2","t-h2","Lizenzen verwalten"),
      ("Poppins Bold","Kapitelwort","72 / 1, klein","t-kapitel","farben"),
      ("Inter Bold","H3, Hervorhebung","22 / 1.3","t-h3","Was der Check zeigt"),
      ("Inter Regular","Fliesstext","18 / 1.6","t-body","Wir beschaffen die passende Software und kümmern uns um die Lizenzen."),
      ("Inter Regular","Nebentext","14 / 1.5","t-body-sm","Mo. bis Do. 08:00 bis 17:00 Uhr"),
      ("Arial Bold","Newsletter-Titel","26 / 1.25","t-mail-title","Neu im Dezember")]
ty=''.join(f'''<div class="tr"><div class="msx spec"><span class="{c}" style="color:var(--ink)">{E(s)}</span></div><div class="t"><b>{E(f)}</b><span>{E(r)}</span></div><span class="m">{E(z)} px</span><code class="m">.{c}</code></div>''' for f,r,z,c,s in rows)

# --- Vorlagen (megasoft-CI, in voller Grösse, skaliert)
post=f'''<div class="ms-post">
 <div style="position:absolute;left:64px;right:64px;top:64px;display:flex;flex-direction:column;gap:40px">
  <img src="{L}" alt="megasoft, Your IT Procurement Partner" style="height:64px;width:auto;align-self:flex-start">
  <h2 class="ms-h t-social-title" style="max-width:860px">Wie sicher ist Ihr Netzwerk wirklich?</h2>
  <p class="t-social-text" style="margin:0;color:var(--text);max-width:760px">Beim IT Health Check testen wir Ihre Systeme wie ein Angreifer. <span class="ms-em">Unter allen Teilnehmenden verlosen wir 1.000 € Zuschuss.</span></p>
 </div>
 <div class="ms-schraege" data-theme="primaer" style="height:430px">
  <img src="img/absichern.jpg" alt="" style="position:absolute;right:0;bottom:0;width:560px;height:auto">
  <div style="position:absolute;left:64px;bottom:64px;display:flex;flex-direction:column;gap:12px">
   <b style="font-family:var(--font-head);font-size:40px;line-height:1.1">Teilnahme bis 31.01.2027</b>
   <span style="font-size:26px;color:var(--text-muted)">Termin buchen: +49 2173 265 06 0</span>
  </div>
 </div>
</div>'''
slides=f'''<div style="display:flex;flex-direction:column;gap:40px">
 <section class="ms-slide">
  <img src="{L}" alt="megasoft, Your IT Procurement Partner" style="position:absolute;left:96px;top:88px;height:92px;width:auto">
  <div style="position:absolute;left:96px;top:300px;max-width:1100px;display:flex;flex-direction:column;gap:28px">
   <h1 class="ms-h t-slide-title" style="font-size:96px">NinjaOne für 200 Arbeitsplätze</h1>
   <p class="t-slide-body" style="margin:0;color:var(--text)">Vertriebstermin Maschinenbau · 20 Minuten</p>
  </div>
  <div class="ms-schraege" data-theme="primaer" style="height:420px">
   <img src="img/workshop.jpg" alt="" style="position:absolute;right:40px;bottom:0;height:400px;width:auto">
   <span class="t-slide-body" style="position:absolute;left:96px;bottom:72px">Ihr Ziel heute: ein Testlauf, der zeigt, was NinjaOne bei Ihnen leistet.</span>
  </div>
 </section>
 <section class="ms-slide">
  <p class="ms-kapitel t-kapitel" style="position:absolute;right:96px;top:64px;font-size:96px">nutzen</p>
  <div style="position:absolute;left:96px;top:240px;width:1000px;display:flex;flex-direction:column;gap:40px">
   <h2 class="ms-h t-slide-title">Ein Partner für Beschaffung, Lizenzen und Sicherheit.</h2>
   <ul class="t-slide-body" style="margin:0;padding-left:1.1em;color:var(--text);display:flex;flex-direction:column;gap:16px"><li>Über 35 Jahre am Markt</li><li>Über 6.000 Kunden in der DACH-Region</li><li><span class="ms-em">TISAX®-zertifiziert</span></li></ul>
   <span class="t-slide-source" style="color:var(--text-muted)">Quelle: megasoft.de, Stand 12/2026</span>
  </div>
  <div style="position:absolute;right:96px;top:260px;width:620px;border-radius:var(--radius-lg);overflow:hidden;background:var(--ms-primaer)"><img src="img/verwalten.jpg" alt="" style="width:100%;height:auto;display:block"></div>
  <div class="ms-band" style="display:flex;align-items:center;justify-content:space-between;padding:0 96px;font-size:20px"><img src="{LW}" alt="megasoft" style="height:36px;width:auto"><span>Termin buchen: +49 2173 265 06 0 · vertrieb@megasoft.de</span><span>2</span></div>
 </section>
</div>'''
flyer=f'''<article class="ms-flyer">
 <div style="padding:48px 48px 0;display:flex;justify-content:space-between;align-items:flex-start"><img src="{L}" alt="megasoft, Your IT Procurement Partner" style="height:52px;width:auto"><p class="ms-kapitel t-kapitel" style="font-size:44px">check</p></div>
 <div style="padding:36px 48px 0;display:flex;flex-direction:column;gap:14px"><h1 class="ms-h t-h1" style="font-size:42px">IT Health Check: Wir testen Ihr Netzwerk wie ein Angreifer.</h1><p class="t-body" style="margin:0;font-size:16px">Sie erfahren, wo Ihre Systeme angreifbar sind, und erhalten <span class="ms-em">priorisierte Maßnahmen</span>.</p></div>
 <div style="margin:28px 48px 0;border-radius:var(--radius-lg);overflow:hidden;background:var(--ms-primaer);height:250px;position:relative"><img src="img/absichern.jpg" alt="" style="position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:440px;height:auto"></div>
 <div style="margin:28px 48px 0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px">
  <div style="background:var(--ms-hell);border-radius:var(--radius-lg);padding:16px"><b class="t-h3" style="color:var(--emphasis);font-size:16px">1. Anmelden</b><p class="t-body-sm" style="margin:6px 0 0">Formular ausfüllen. Wir melden uns für den Termin.</p></div>
  <div style="background:var(--ms-hell);border-radius:var(--radius-lg);padding:16px"><b class="t-h3" style="color:var(--emphasis);font-size:16px">2. Testen</b><p class="t-body-sm" style="margin:6px 0 0">Wir simulieren Angriffe auf Ihre Systeme.</p></div>
  <div style="background:var(--ms-hell);border-radius:var(--radius-lg);padding:16px"><b class="t-h3" style="color:var(--emphasis);font-size:16px">3. Bericht</b><p class="t-body-sm" style="margin:6px 0 0">Sie erhalten Maßnahmen nach Dringlichkeit.</p></div>
 </div>
 <div class="ms-verlauf" style="margin:22px 48px 0;border-radius:var(--radius-lg);padding:18px 24px;display:flex;gap:18px;align-items:center;color:var(--ms-weiss)"><b style="font-family:var(--font-head);font-size:38px;white-space:nowrap">1.000 €</b><span style="font-size:15px;font-weight:700;line-height:1.4">Zuschuss zum IT Health Check zu gewinnen. Teilnahme bis 31.01.2027.</span></div>
 <p class="t-fine" style="margin:16px 48px 0;color:var(--text-muted)">Eine Teilnahme pro Unternehmen. Der Zuschuss wird mit dem IT Health Check verrechnet und nicht ausgezahlt. Vollständige Teilnahmebedingungen auf megasoft.de.</p>
 <div class="ms-band" style="height:80px;display:flex;align-items:center;justify-content:space-between;padding:0 48px;font-size:13px"><span>megasoft IT GmbH &amp; Co. KG · Niederstr. 41 · 40789 Monheim</span><b>Termin buchen: +49 2173 265 06 0</b></div>
</article>'''
mail=f'''<div class="ms-mail">
 <div style="padding:28px 32px;display:flex;justify-content:space-between;align-items:center"><img src="{L}" alt="megasoft, Your IT Procurement Partner" style="height:40px;width:auto"><span style="font-size:12px;color:var(--text-muted)">Dezember 2026</span></div>
 <div style="margin:0 32px;border-radius:var(--radius-lg);overflow:hidden;background:var(--ms-primaer)"><img src="img/beschaffen.jpg" alt="Illustration: Software beschaffen" style="width:100%;height:auto;display:block"></div>
 <div style="padding:28px 32px;display:flex;flex-direction:column;gap:14px"><h1 class="t-mail-title" style="margin:0;color:var(--ink)">macmon für Neukunden: 10 % bis 17.12.2026</h1><p class="t-mail-body" style="margin:0">Wer bis zum 17. Dezember bestellt, erhält 10 % auf macmon. Wir beraten Sie gern zur passenden Lizenz.</p><a class="ms-btn" href="#vorlagen" style="align-self:flex-start;font-family:Arial, sans-serif">Erstgespräch buchen</a></div>
 <div style="margin:0 32px;padding:24px;background:var(--ms-hell);border-radius:var(--radius-lg);display:flex;flex-direction:column;gap:8px"><span style="font-size:13px;font-weight:700;color:var(--emphasis)">Workshop · 60 Minuten in Teams</span><b style="font-size:20px;color:var(--ink)">Identity Security Workshop</b><span style="font-size:15px;line-height:1.5">Für Geschäftsführung, IT-Leitung und Sicherheitsverantwortliche. <mark style="background:#fff4c2;color:var(--ink);padding:0 4px">Datum folgt</mark></span></div>
 <div style="padding:28px 32px;display:flex;flex-direction:column;gap:14px"><b style="font-size:13px;color:var(--emphasis)">Kurz</b><div style="display:flex;flex-direction:column;gap:4px;padding-bottom:14px;border-bottom:1px solid var(--line)"><b style="color:var(--ink)">Neu: Partnerschaft mit Docusign</b><a href="#vorlagen" style="color:var(--link);font-size:15px">Zum Beitrag</a></div><div style="display:flex;flex-direction:column;gap:4px"><b style="color:var(--ink)">IT Health Check: 1.000 € Zuschuss gewinnen</b><a href="#vorlagen" style="color:var(--link);font-size:15px">Teilnahme bis 31.01.2027</a></div></div>
 <div style="background:var(--ms-primaer);color:var(--ms-weiss);padding:28px 32px;font-size:12px;line-height:1.7"><img src="{LW}" alt="megasoft" style="height:28px;width:auto;display:block;margin-bottom:12px"><b>Termin buchen: +49 2173 265 06 0</b> · vertrieb@megasoft.de<br>megasoft IT GmbH &amp; Co. KG · Niederstr. 41 · 40789 Monheim<br><a href="#vorlagen" style="color:var(--ms-weiss)">Impressum</a> · <a href="#vorlagen" style="color:var(--ms-weiss)">Datenschutz</a> · <a href="#vorlagen" style="color:var(--ms-weiss)">Newsletter abbestellen</a></div>
</div>'''
V=[("social","Social Post","1080 × 1080",1080,1080,post,
    ["Oben Weiss mit viel Weissraum: Logo, Headline in Poppins Bold, ein Satz in Inter.","Unten die Primär-Schräge vom CI-Titelblatt. Darin Datum oder Handlung und die Telefonnummer.","Bild in der Schräge: echtes Foto vor Illustration. Höchstens eine Illustration pro Post.","Instagram auch 1080 × 1350. Webinare nur auf LinkedIn."]),
   ("folien","Folien","1920 × 1080",1920,2200,slides,
    ["Titelfolie wie das CI-Titelblatt: Logo, Titel, unten die Schräge mit dem Ziel des Termins.","Inhaltsfolie: Kapitelwort oben rechts, eine Aussage, höchstens fünf Punkte, Quelle.","Unten das Primär-Band mit Logo weiss, Telefon und Seitenzahl.","Diagramme in Primär, Sekundär, Akzent. Als echte Diagramme in die .pptx."]),
   ("flyer","Flyer","A4 · 794 × 1123",794,1123,flyer,
    ["Feste Reihenfolge: Logo und Kapitelwort, Titel, Bild, Inhalt, ein Fakt im Verlauf, Kleingedrucktes, Band.","Im Band immer «Termin buchen» mit Telefonnummer.","Fehlt eine Angabe, steht «Datum folgt» gelb markiert.","Druck: QR-Code statt Link, 3 mm Beschnitt, CMYK."]),
   ("newsletter","Newsletter","640 px · Arial",640,1500,mail,
    ["Mit MJML bauen (Tabellen). Arial, weil Outlook Poppins und Inter nicht lädt.","Aufmacher, Termin-Kasten, Kurz, Fuss in Primär.","Fuss immer mit Telefon, Impressum, Datenschutz, Abmeldelink.","Betreff höchstens 70 Zeichen, Bilder mit Alt-Text."])]
chips=''.join(f'<button class="ch" data-tab="{k}" aria-pressed="{str(i==0).lower()}">{n} <span class="lbl">{f}</span></button>' for i,(k,n,f,*_) in enumerate(V))
panes=''.join(f'''<div class="pane" data-pane="{k}"{'' if i==0 else ' hidden'}><div class="stage" data-w="{w}" data-h="{h}"><div class="fit msx" style="width:{w}px">{body}</div></div><div class="rules"><div class="th"><span>{n} · {f}</span></div>{''.join(f'<div class="wrow"><span class="t"><b>{E(r)}</b></span></div>' for r in rules)}</div></div>''' for i,(k,n,f,w,h,body,rules) in enumerate(V))

illus=["beschaffen","verwalten","absichern","workshop","fragen","kontakt","safeguard","activeroles"]
gal=''.join(f'<figure class="ill"><img src="img/{n}.jpg" alt="Illustration {n}"><figcaption>{n}</figcaption></figure>' for n in illus)

NAV=[("start","Übersicht","M4 11l8-7 8 7v9H4z"),("farben","Farben","M12 3a9 9 0 1 0 0 18c1 0 1.5-.7 1.5-1.5 0-1-.8-1.4-.8-2.3 0-.9.7-1.6 1.6-1.6H17a4 4 0 0 0 4-4C21 6.7 17 3 12 3z"),("schrift","Schrift","M5 19 10.5 5h1L17 19M7.5 14h7"),("logos","Logos","M4 6h16v12H4zM8 10h8M8 14h5"),("motive","Motive","M3 20 21 15V21H3z"),("vorlagen","Vorlagen","M4 4h7v7H4zM13 4h7v7h-7zM4 13h7v7H4zM13 13h7v7h-7z"),("sprache","Sprache","M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12z"),("bilder","Bilder","M4 5h16v14H4zM4 15l5-5 5 5 2-2 4 4"),("entwickler","Für den Entwickler","M8 8l-4 4 4 4M16 8l4 4-4 4M13 6l-2 12"),("offen","Offen mit megasoft","M12 8v5M12 16h.01M12 3l9 16H3z")]
ico=lambda d:f'<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{d}"/></svg>'
nav=''.join(f'<a href="#{k}"{" aria-current=\"page\"" if i==0 else ""}><span>{ico(d)}{n}</span></a>' for i,(k,n,d) in enumerate(NAV))

page=f'''<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>megasoft · Stil-Set</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Poppins:wght@700&family=Inter:wght@400;700&display=swap">
<style>
/* VOICE  ruhig, präzise, einfach. Du-Form, Schweizer Schreibweise.
   IDEA   das Stil-Set von megasoft, gezeigt in Eadems Werkbank: Rahmen in Eadem, Inhalte im megasoft-CI
   COLOUR Papier EFEEEA, Tinte 151514, Blau = steht an, Lime = ihr seid dran, Sand = Marke
   TYPE   Satoshi für Titel, Switzer für Text */
@font-face{{font-family:"Satoshi";src:url("fonts/satoshi.woff2") format("woff2");font-weight:300 900;font-display:swap}}
@font-face{{font-family:"Switzer";src:url("fonts/switzer.woff2") format("woff2");font-weight:100 900;font-display:swap}}
:root{{color-scheme:light;--paper:#EFEEEA;--card:#fff;--ink:#151514;--soft:#6B6A64;--line:#E7E5DF;--fill:#F4F3EF;--fill2:#EAE8E2;--row:#F0EEE9;
--sans:"Switzer",system-ui,sans-serif;--head:"Satoshi","Switzer",system-ui,sans-serif;
--anl:#DCE4FB;--anlT:#25407F;--wait:#E7F5C6;--waitT:#3D5A0A;--brand:#F3E9DA;--brandT:#6B4A1D;--lime:#C8F560;
--rx:28px;--rl:22px;--rm:16px;--sh:0 1px 2px rgba(21,21,20,.04),0 10px 30px -18px rgba(21,21,20,.14)}}
*{{box-sizing:border-box;min-width:0}}
html{{scroll-behavior:smooth;scroll-padding-top:24px}}
html,body{{margin:0}}
body{{background:var(--paper);color:var(--ink);font:15px/1.5 var(--sans);-webkit-font-smoothing:antialiased;letter-spacing:-.003em;overflow-x:clip}}
button{{font:inherit;color:inherit}}
:focus-visible{{outline:2px solid var(--ink);outline-offset:2px}}
h1,h2,h3{{font-family:var(--head);margin:0;text-wrap:balance}}
h1{{font-size:34px;line-height:1.15;font-weight:700;letter-spacing:-.035em}}
h2{{font-size:26px;line-height:1.2;font-weight:700;letter-spacing:-.03em}}
p{{margin:0}}
code{{font:12.5px/1.4 ui-monospace,SFMono-Regular,Menlo,monospace;background:var(--fill);padding:1px 6px;border-radius:6px}}
.sub{{font-size:15px;color:var(--soft);max-width:680px}}
.lbl{{font-size:13px;color:var(--soft)}}
.shell{{display:grid;grid-template-columns:240px minmax(0,1fr);min-height:100vh}}
.zs{{display:flex;flex-direction:column;gap:22px;padding:22px 14px;position:sticky;top:0;height:100vh;overflow-y:auto}}
.zbrand{{display:flex;align-items:center;gap:10px;padding:0 8px}}
.zlogo{{font-weight:700;font-size:21px;letter-spacing:-.04em;font-family:var(--head)}}
.zbrand .sep{{width:1px;height:18px;background:#DAD7D1}}
.zbrand b{{font-size:15px;font-weight:600;white-space:nowrap}}
.znav{{display:flex;flex-direction:column;gap:2px}}
.znav a{{display:flex;align-items:center;gap:10px;height:40px;padding:0 12px;border-radius:14px;font-size:14.5px;color:var(--soft);text-decoration:none;transition:background-color .2s,color .2s}}
.znav a>span{{display:flex;align-items:center;gap:10px}}
.znav a:hover{{background:rgba(255,255,255,.6);color:var(--ink)}}
.znav a[aria-current=page]{{background:#fff;color:var(--ink);font-weight:600;box-shadow:var(--sh)}}
.znote{{margin-top:auto;padding:14px;border-radius:20px;background:#fff;box-shadow:var(--sh);font-size:12.5px;color:var(--soft);line-height:1.45}}
main{{padding:48px 40px 96px}}
.col{{width:100%;max-width:1160px;margin:0 auto;display:flex;flex-direction:column;gap:56px}}
section.sec{{display:flex;flex-direction:column;gap:18px}}
.hd{{display:flex;flex-direction:column;gap:8px}}
.bb{{display:inline-flex;align-items:center;justify-content:center;height:46px;padding:0 22px;border:0;border-radius:var(--rm);background:var(--ink);color:#fff;font-size:15px;font-weight:600;text-decoration:none;white-space:nowrap}}
.bb.sm{{height:38px;border-radius:12px;padding:0 16px;font-size:13.5px}}
.bo{{display:inline-flex;align-items:center;justify-content:center;height:38px;padding:0 14px;border:0;border-radius:12px;background:var(--fill);font-size:13.5px;font-weight:500;color:var(--ink);text-decoration:none;white-space:nowrap;transition:background-color .2s}}
.bo{{cursor:pointer}}
.flash{{position:fixed;bottom:24px;left:50%;transform:translateX(-50%);z-index:60;display:flex;align-items:center;gap:10px;min-height:36px;padding:6px 16px;border-radius:999px;background:var(--ink);color:#fff;font-size:13px;box-shadow:0 8px 24px rgba(0,0,0,.18);opacity:0;pointer-events:none;transition:opacity .3s}}
.flash::before{{content:"";width:8px;height:8px;border-radius:50%;background:var(--lime)}}
.flash.show{{opacity:1}}
.bo:hover,.ch:hover{{background:var(--fill2)}}
.ch{{min-height:40px;padding:8px 16px;border:0;border-radius:999px;background:var(--fill);font-size:14px;cursor:pointer;transition:background-color .2s}}
.ch[aria-pressed=true]{{background:var(--ink);color:#fff}}.ch[aria-pressed=true] .lbl{{color:#BDBBB4}}
.chs{{display:flex;flex-wrap:wrap;gap:6px}}
.bento{{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px}}
.tile{{display:flex;flex-direction:column;gap:14px;padding:26px;border-radius:var(--rx);background:#fff;box-shadow:var(--sh)}}
.s1{{grid-column:span 1}}.s2{{grid-column:span 2}}.s3{{grid-column:span 3}}.s4{{grid-column:span 4}}
.tile.anl{{background:var(--anl);box-shadow:none}}.tile.wait{{background:var(--wait);box-shadow:none}}.tile.brand{{background:var(--brand);box-shadow:none}}
.th{{display:flex;justify-content:space-between;align-items:center;gap:10px;font-size:13px;font-weight:600}}
.anl .th{{color:var(--anlT)}}.wait .th{{color:var(--waitT)}}.brand .th{{color:var(--brandT)}}
.big{{font:700 24px/1.15 var(--head);letter-spacing:-.025em}}
.anl .big{{color:#0C1D6B}}
.wrow{{display:flex;gap:12px;align-items:center;padding:12px 14px;border-radius:18px;background:var(--fill)}}
.wrow .t{{flex:1;display:flex;flex-direction:column;gap:2px}}.wrow .t b{{font-weight:500;font-size:14.5px}}.wrow .t span{{font-size:12.5px;color:var(--soft)}}
.anl .wrow,.wait .wrow,.brand .wrow{{background:rgba(255,255,255,.72)}}
.pl{{display:inline-flex;align-items:center;gap:6px;font-size:12px;color:var(--soft)}}
.hero-strip{{display:flex;gap:10px;margin-top:auto}}.hero-strip i{{flex:1;height:56px;border-radius:16px}}
/* Farben */
.swg{{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:14px}}
.sw{{display:flex;flex-direction:column;gap:14px;padding:14px;border-radius:var(--rx);background:#fff;box-shadow:var(--sh)}}
.chip{{height:120px;border-radius:20px}}
.swt{{display:flex;flex-direction:column;gap:4px;padding:0 4px 4px}}.swt b{{font:700 17px/1.2 var(--head);letter-spacing:-.02em}}.swt>span{{font-size:13px;color:var(--soft)}}
.hex{{font:600 14px/1 var(--sans)!important;color:var(--ink)!important;font-variant-numeric:tabular-nums;text-transform:uppercase}}
.mini{{display:flex;gap:12px;align-items:center;padding:10px;border-radius:18px;background:var(--fill);font-size:14px}}.mini i{{width:44px;height:44px;border-radius:14px;flex:none;box-shadow:inset 0 0 0 1px rgba(0,0,0,.06)}}
.minis{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}}
/* Schrift */
.rows{{display:flex;flex-direction:column;background:#fff;border-radius:var(--rl);box-shadow:var(--sh);padding:4px 0}}
.tr{{display:grid;grid-template-columns:minmax(0,1fr) 190px 110px 130px;column-gap:18px;align-items:center;min-height:84px;padding:14px 22px;border-top:1px solid var(--row)}}.tr:first-child{{border-top:0}}
.tr .t{{display:flex;flex-direction:column}}.tr .t b{{font-size:14.5px;font-weight:600}}.tr .t span,.tr .m{{font-size:13px;color:var(--soft)}}
.spec{{overflow:hidden;white-space:nowrap;text-overflow:ellipsis}}.spec span{{display:block;overflow:hidden;text-overflow:ellipsis}}
/* Logos */
.logo-stage{{display:grid;place-items:center;height:200px;border-radius:20px;background:var(--fill);padding:28px}}.logo-stage img{{max-width:100%;max-height:96px}}
.logo-stage.dark{{background:#0C1D6B}}
.acts{{display:flex;gap:8px;flex-wrap:wrap}}
/* Motive */
.motif{{height:150px;border-radius:20px;background:#fff;position:relative;overflow:hidden;box-shadow:inset 0 0 0 1px var(--line)}}
/* Vorlagen */
.pane[hidden]{{display:none!important}}
.pane{{display:grid;grid-template-columns:minmax(0,1.7fr) minmax(0,1fr);gap:14px;align-items:start}}
.stage{{position:relative;overflow:hidden;border-radius:20px;background:var(--fill2)}}
.fit{{transform-origin:0 0;position:absolute;left:0;top:0}}
.rules{{display:flex;flex-direction:column;gap:8px;padding:22px;border-radius:var(--rx);background:#fff;box-shadow:var(--sh);position:sticky;top:24px}}
/* Bilder */
.gal{{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px}}
.ill{{margin:0;display:flex;flex-direction:column;gap:6px}}.ill img{{width:100%;height:auto;border-radius:16px;display:block}}.ill figcaption{{font-size:12.5px;color:var(--soft)}}
pre{{margin:0;padding:18px;border-radius:18px;background:#151514;color:#EFEEEA;font:12.5px/1.6 ui-monospace,SFMono-Regular,Menlo,monospace;overflow:auto}}
ol.op{{margin:0;padding:0;list-style:none;display:flex;flex-direction:column;gap:8px;counter-reset:o}}
ol.op li{{counter-increment:o;display:flex;gap:12px;align-items:center;padding:12px 14px;border-radius:18px;background:rgba(255,255,255,.72);font-size:14.5px}}
ol.op li::before{{content:counter(o);width:26px;height:26px;border-radius:50%;background:var(--waitT);color:#fff;display:grid;place-items:center;font-size:12px;font-weight:700;flex:none}}
@media (max-width:1000px){{.bento{{grid-template-columns:repeat(2,minmax(0,1fr))}}.s3,.s4{{grid-column:span 2}}.swg{{grid-template-columns:repeat(2,minmax(0,1fr))}}.pane{{grid-template-columns:minmax(0,1fr)}}.rules{{position:static}}.tr{{grid-template-columns:minmax(0,1fr) 160px}}.tr .m{{display:none}}.gal{{grid-template-columns:repeat(2,minmax(0,1fr))}}}}
@media (max-width:820px){{.shell{{display:block}}.zs{{position:sticky;z-index:5;height:auto;flex-direction:row;align-items:center;gap:12px;padding:10px 16px;background:var(--paper)}}.znav{{flex-direction:row;overflow-x:auto}}.znav a{{flex:none}}.znote{{display:none}}main{{padding:24px 16px 64px}}}}
@media (max-width:640px){{.bento,.swg,.minis{{grid-template-columns:minmax(0,1fr)}}.s1,.s2,.s3,.s4{{grid-column:auto}}.tr{{grid-template-columns:minmax(0,1fr)}}.tr .t{{display:none}}}}
/* megasoft-CI, nur innerhalb von .msx */
{mscss}
</style>
</head>
<body>
<div class="shell">
<aside class="zs" aria-label="Navigation">
<div class="zbrand"><span class="zlogo">e_</span><span class="sep"></span><b>Stil-Set</b></div>
<nav class="znav" id="nav" aria-label="Kapitel">{nav}</nav>
<p class="znote">Der Rahmen ist Eadem. Alles in den Vorlagen ist megasoft, genau nach ihrem CI 2026.</p>
</aside>
<main><div class="col">

<section class="sec" id="start">
<div class="bento">
 <div class="tile s3"><div class="th"><span>megasoft IT · für Eadem</span><span class="lbl">Stand 4. Dezember 2026</span></div>
  <h1 style="font-size:44px;line-height:1.05">megasoft · Stil-Set</h1>
  <p class="sub">Alles, was Dennis braucht, um Präsentation, Social Posts, Flyer und Newsletter für megasoft zu bauen. Quelle ist das CI-Dokument von megasoft (2026). Was es nicht regelt, ist ergänzt und markiert.</p>
  <div class="hero-strip"><i style="background:#0C1D6B"></i><i style="background:#1C39A7"></i><i style="background:#456DFD"></i><i style="background:linear-gradient(90deg,#0C1D6B,#456DFD)"></i><i style="background:#1A1A1A"></i></div>
 </div>
 <div class="tile anl s1"><div class="th"><span>Das steht an</span></div><b class="big">Präsentation bei megasoft</b><span style="font-size:14px;color:var(--anlT)">Montag, 7. Dezember, 14:00 Uhr</span><a class="bb sm" href="#vorlagen" style="margin-top:auto;align-self:flex-start">Zu den Vorlagen</a></div>
 <div class="tile brand s2"><div class="th"><span>Die Marke in drei Sätzen</span></div>
  <div class="wrow"><span class="t"><b>Ruhige Kompetenz: ein erfahrener Partner am Tisch.</b><span>Nicht Tech-Konzern, nicht Startup.</span></span></div>
  <div class="wrow"><span class="t"><b>Klar, zugewandt, belastbar.</b><span>Kurze Sätze, Sie-Form, Fakten mit Quelle.</span></span></div>
  <div class="wrow"><span class="t"><b>Vertrauen statt Druck.</b><span>Telefon und Terminbuchung sind immer in Reichweite.</span></span></div>
 </div>
 <div class="tile s1"><div class="th"><span>Für den Entwickler</span></div><span class="lbl">Tokens, CSS und das CI-PDF zum Herunterladen.</span><a class="bo" href="#entwickler" style="margin-top:auto;align-self:flex-start">Dateien ansehen</a></div>
 <div class="tile wait s1"><div class="th"><span>Ihr seid dran</span><span>5</span></div><span style="font-size:14px;color:var(--waitT)">Fünf Punkte müssen wir mit megasoft klären, vor allem echte Fotos.</span><a class="bb sm" href="#offen" style="margin-top:auto;align-self:flex-start">Ansehen</a></div>
</div>
</section>

<section class="sec" id="farben">
<div class="hd"><h2>Farben</h2><p class="sub">Vier Farben und ein Verlauf, genau wie im CI. Im Layout gibt es nur diese Blautöne, Weiss und das Schriftschwarz.</p></div>
<div class="swg">{sw}</div>
<div class="bento">
 <div class="tile s2"><div class="th"><span>Ergänzt, nicht im CI</span><span class="lbl">von megasoft.de</span></div><div class="minis">{ex}</div></div>
 <div class="tile brand s2"><div class="th"><span>Nur in Illustrationen</span></div><span style="font-size:14px;color:var(--brandT)">Diese Töne kommen in den Illustrationen vor. Im Layout, in Schrift und Knöpfen nie.</span><div class="minis">{ilh}</div></div>
</div>
</section>

<section class="sec" id="schrift">
<div class="hd"><h2>Schrift</h2><p class="sub">Poppins Bold für H1 und H2, Inter Bold für H3 und Hervorhebungen, Inter Regular für Fliesstext. Im Newsletter Arial, weil Outlook keine Webfonts lädt.</p></div>
<div class="rows">{ty}</div>
</section>

<section class="sec" id="logos">
<div class="hd"><h2>Logos</h2><p class="sub">Beide Varianten als Vektor aus dem CI-Dokument. Die Unterzeile gehört immer dazu.</p></div>
<div class="bento">
 <div class="tile s2"><div class="th"><span>Primäres Logo</span><span class="lbl">auf Weiss und hellen Flächen</span></div><div class="logo-stage"><img src="{L}" alt="megasoft-Logo, primär"></div><div class="acts"><button class="bo" data-dl="img/megasoft-logo.svg">SVG</button><button class="bo" data-dl="img/megasoft-logo.png">PNG</button></div></div>
 <div class="tile s2"><div class="th"><span>Weisses Logo</span><span class="lbl">auf Primär, Sekundär, dunklen Fotos</span></div><div class="logo-stage dark"><img src="{LW}" alt="megasoft-Logo, weiss"></div><div class="acts"><button class="bo" data-dl="img/megasoft-logo-weiss.svg">SVG</button><button class="bo" data-dl="img/megasoft-logo-weiss.png">PNG</button></div></div>
 <div class="tile s4"><div class="th"><span>Regeln</span></div><div class="bento" style="gap:8px">
  <div class="wrow s2"><span class="t"><b>Schutzraum rundum mindestens die Höhe des «M».</b></span></div>
  <div class="wrow s2"><span class="t"><b>Mindesthöhe 32 px am Bildschirm, 12 mm im Druck.</b></span></div>
  <div class="wrow s2"><span class="t"><b>Nie verzerren, nie umfärben, nie auf unruhige Fotos.</b></span></div>
  <div class="wrow s2"><span class="t"><b>Für Druck und grosse Folien immer die SVG.</b></span></div>
 </div></div>
</div>
</section>

<section class="sec" id="motive">
<div class="hd"><h2>Motive aus dem CI</h2><p class="sub">Vier Formen, die im CI-Dokument immer wieder vorkommen. Sie machen jedes Stück als megasoft erkennbar.</p></div>
<div class="bento">
 <div class="tile s1"><div class="motif"><div style="position:absolute;inset:0;background:#0C1D6B;clip-path:polygon(0 55%,100% 72%,100% 100%,0 100%)"></div></div><b>Schräge</b><span class="lbl">Primärfläche unten, Kante fällt nach rechts ab (6°). Titelfolien, Social Posts. <code>.ms-schraege</code></span></div>
 <div class="tile s1"><div class="motif"><div style="position:absolute;left:0;right:0;bottom:0;height:16%;background:#0C1D6B"></div></div><b>Band</b><span class="lbl">Primär-Streifen unten, 7 % der Höhe. Logo, Telefon, Seitenzahl. <code>.ms-band</code></span></div>
 <div class="tile s1"><div class="motif msx"><span class="t-kapitel" style="position:absolute;right:16px;top:12px;font-size:40px;color:#0C1D6B">farben</span></div><b>Kapitelwort</b><span class="lbl">Ein Wort, klein, Poppins Bold, oben rechts. <code>.t-kapitel</code></span></div>
 <div class="tile s1"><div class="motif" style="display:flex;gap:10px;align-items:center;justify-content:center"><i style="width:64px;height:48px;border-radius:12px;background:#0C1D6B"></i><i style="width:64px;height:48px;border-radius:12px;background:#1C39A7"></i><i style="width:64px;height:48px;border-radius:12px;background:#456DFD"></i></div><b>Runde Flächen</b><span class="lbl">Rundung 20 px wie die Farbfelder im CI. Kein Schatten, kein Muster. <code>radius-lg</code></span></div>
</div>
</section>

<section class="sec" id="vorlagen">
<div class="hd"><h2>Vorlagen</h2><p class="sub">Die vier Medientypen, die Philipp mit megasoft abgestimmt hat, in voller Grösse gebaut und hier verkleinert. Inhalte sind echte megasoft-Themen von megasoft.de.</p></div>
<div class="chs" role="group" aria-label="Vorlage wählen">{chips}</div>
{panes}
</section>

<section class="sec" id="sprache">
<div class="hd"><h2>Sprache</h2><p class="sub">Aus dem CI: Persona, Stile und Zielgruppen.</p></div>
<div class="bento">
 <div class="tile s2"><div class="th"><span>So spricht megasoft</span></div>
  <div class="wrow"><span class="t"><b>Wie ein erfahrener Berater im persönlichen Gespräch</b><span>ruhig, konkret, zugewandt</span></span></div>
  <div class="wrow"><span class="t"><b>Klar</b><span>kurze Sätze, ein Gedanke pro Satz, Nutzen zuerst</span></span></div>
  <div class="wrow"><span class="t"><b>Zugewandt</b><span>Sie-Ansprache, «wir» für megasoft, Verständnis für den Alltag ohne eigene IT-Abteilung</span></span></div>
  <div class="wrow"><span class="t"><b>Belastbar</b><span>Fakten, Quellen, keine Übertreibung</span></span></div>
 </div>
 <div class="tile s2"><div class="th"><span>So schreibt megasoft</span></div>
  <div class="wrow"><span class="t"><b>Erst der Nutzen, dann der Fachbegriff</b><span>bei Erstnennung kurz erklärt oder verlinkt</span></span></div>
  <div class="wrow"><span class="t"><b>Deutsch statt Denglisch</b><span>Englisch nur, wenn die Zielgruppe es nutzt: Cloud, Backup, Phishing</span></span></div>
  <div class="wrow"><span class="t"><b>80 % · 08:00 Uhr · 6.000</b><span>Ziffern, Prozent mit Leerzeichen, Uhrzeit mit «Uhr»</span></span></div>
  <div class="wrow"><span class="t"><b>Keine Gedankenstriche</b><span>stattdessen Punkt oder Doppelpunkt. Neutral formulieren: «Mitarbeitende», «Team».</span></span></div>
 </div>
 <div class="tile anl s4"><div class="th"><span>Für wen</span></div><div class="bento" style="gap:8px">
  <div class="wrow s1"><span class="t"><b>megasoft procurement</b><span>KMU, Enterprise, IT-Leitung</span></span></div>
  <div class="wrow s1"><span class="t"><b>megasoft service</b><span>KMU, Enterprise, IT-Leitung, Geschäftsführung</span></span></div>
  <div class="wrow s2"><span class="t"><b>Hersteller und Marketing</b><span>KMU, Enterprise, IT-Leitung</span></span></div>
 </div></div>
 <div class="tile s4"><div class="th"><span>Belegt und gesperrt</span></div><div class="bento" style="gap:8px">
  <div class="wrow s1"><span class="t"><b>über 35 Jahre</b><span>am Markt</span></span></div>
  <div class="wrow s1"><span class="t"><b>über 6.000 Kunden</b><span>DACH, Großkunden und Mittelstand</span></span></div>
  <div class="wrow s1"><span class="t"><b>TISAX®</b><span>zertifiziert</span></span></div>
  <div class="wrow s1" style="background:var(--wait)"><span class="t"><b>Herstellerzahl gesperrt</b><span>900 oder 2.000? Erst nach Bestätigung</span></span></div>
 </div></div>
</div>
</section>

<section class="sec" id="bilder">
<div class="hd"><h2>Bilder</h2><p class="sub">Das CI will echte Menschen, echte Kunden, echte Ansprechpartner und KI-Bilder nur sparsam. Die Illustrationen sind deshalb die Ausnahme: höchstens eine pro Stück, ein echtes Foto hat immer Vorrang.</p></div>
<div class="tile"><div class="th"><span>Illustrationen</span><span class="lbl">Grund auf CI-Primär #0C1D6B gesetzt · von megasoft noch nicht freigegeben</span></div><div class="gal">{gal}</div></div>
</section>

<section class="sec" id="entwickler">
<div class="hd"><h2>Für den Entwickler</h2><p class="sub">Die Werte als Dateien. Das Design System mit allen Bausteinen liegt zusätzlich in Claude, das CI-PDF ist die Quelle.</p></div>
<div class="bento">
 <div class="tile s2"><div class="th"><span>Dateien</span></div>
  <div class="wrow" style="background:var(--wait)"><span class="t"><b>Alles als ZIP</b><span>Tokens (JSON und CSS), Bausteine, Logos, Illustrationen, CI-PDF</span></span><button class="bb sm" data-dl="zip">Herunterladen</button></div>
  <div class="wrow"><span class="t"><b>tokens.json</b><span>Farben, Schrift, Abstände, Rundungen, Formate</span></span><button class="bo" data-dl="dl/tokens.json">Laden</button></div>
  <div class="wrow"><span class="t"><b>megasoft_CI_2026.pdf</b><span>das Original von megasoft</span></span><button class="bo" data-dl="dl/megasoft_CI_2026.pdf">Laden</button></div>
  <div class="wrow"><span class="t"><b>Design System in Claude</b><span>alle Bausteine mit Vorschau</span></span><a class="bo" href="https://claude.ai/artifact/VJATGYRZTvT9RqzWG5XjeG" target="_blank" rel="noopener">Öffnen ↗</a></div>
 </div>
 <div class="tile s2"><div class="th"><span>So benutzen</span></div>
<pre>&lt;link rel="stylesheet" href="tokens.css"&gt;
&lt;link rel="stylesheet" href="megasoft-bausteine.css"&gt;

&lt;!-- hell ist Standard, Primär-Flächen so: --&gt;
&lt;div class="ms-schraege" data-theme="primaer"&gt;
  &lt;h2 class="t-h2" style="color:var(--ink)"&gt;…&lt;/h2&gt;
&lt;/div&gt;</pre>
  <span class="lbl">Jedes Format in voller Grösse rendern (Post 1080, Folie 1920, A4 794 × 1123, Mail 640) und mit Playwright als PNG oder PDF ausgeben.</span>
 </div>
</div>
</section>

<section class="sec" id="offen">
<div class="hd"><h2>Offen mit megasoft</h2><p class="sub">Am besten am Montag direkt ansprechen.</p></div>
<div class="tile wait"><div class="th"><span>Ihr seid dran</span><span>5</span></div><ol class="op">
 <li>Echte Fotos von Team, Ansprechpartnern und Kunden für Folien, Flyer und Posts.</li>
 <li>Freigabe der Illustrationen (mit KI erstellt).</li>
 <li>Herstellerzahl: über 900 oder mehr als 2.000?</li>
 <li>Unternehmenspräsentation 2025 als .pptx, damit die Folien auf ihren Master-Folien laufen.</li>
 <li>Welches Newsletter-Tool nutzt ihr?</li>
</ol></div>
</section>

</div></main>
</div>
<div class="flash" id="flash" role="status"></div>
<script>
{{

const ZIPFILES=[['dl/LIESMICH.md','LIESMICH.md'],['dl/tokens.json','tokens.json'],['dl/tokens.css','tokens.css'],['dl/megasoft-bausteine.css','megasoft-bausteine.css'],['dl/megasoft_CI_2026.pdf','megasoft_CI_2026.pdf'],
 ['img/megasoft-logo.svg','logos/megasoft-logo.svg'],['img/megasoft-logo.png','logos/megasoft-logo.png'],['img/megasoft-logo-weiss.svg','logos/megasoft-logo-weiss.svg'],['img/megasoft-logo-weiss.png','logos/megasoft-logo-weiss.png'],
 ...['beschaffen','verwalten','absichern','workshop','fragen','kontakt','safeguard','activeroles','route'].map(n=>['img/'+n+'.jpg','illustrationen/'+n+'.jpg'])];
const CRC=(()=>{{const t=new Uint32Array(256);for(let n=0;n<256;n++){{let c=n;for(let k=0;k<8;k++)c=c&1?0xEDB88320^(c>>>1):c>>>1;t[n]=c>>>0;}}return t;}})();
const crc32=u=>{{let c=0xFFFFFFFF;for(let i=0;i<u.length;i++)c=CRC[(c^u[i])&255]^(c>>>8);return (c^0xFFFFFFFF)>>>0;}};
async function makeZip(){{
  const enc=new TextEncoder(), parts=[], cen=[]; let off=0;
  for(const [src,name] of ZIPFILES){{
    const r=await fetch(src); if(!r.ok) throw 0; const data=new Uint8Array(await r.arrayBuffer());
    const nm=enc.encode('megasoft-stilset/'+name), crc=crc32(data);
    const h=new DataView(new ArrayBuffer(30)); h.setUint32(0,0x04034b50,true);h.setUint16(4,20,true);h.setUint16(6,0x0800,true);h.setUint32(14,crc,true);h.setUint32(18,data.length,true);h.setUint32(22,data.length,true);h.setUint16(26,nm.length,true);
    parts.push(new Uint8Array(h.buffer),nm,data);
    const c=new DataView(new ArrayBuffer(46)); c.setUint32(0,0x02014b50,true);c.setUint16(4,20,true);c.setUint16(6,20,true);c.setUint16(8,0x0800,true);c.setUint32(16,crc,true);c.setUint32(20,data.length,true);c.setUint32(24,data.length,true);c.setUint16(28,nm.length,true);c.setUint32(42,off,true);
    cen.push(new Uint8Array(c.buffer),nm); off+=30+nm.length+data.length;
  }}
  const csize=cen.reduce((s,x)=>s+x.length,0), e=new DataView(new ArrayBuffer(22));
  e.setUint32(0,0x06054b50,true);e.setUint16(8,ZIPFILES.length,true);e.setUint16(10,ZIPFILES.length,true);e.setUint32(12,csize,true);e.setUint32(16,off,true);
  return new Blob([...parts,...cen,new Uint8Array(e.buffer)]);
}}
let ft=0; const flash=m=>{{const t=document.getElementById('flash');t.textContent=m;t.classList.add('show');clearTimeout(ft);ft=setTimeout(()=>t.classList.remove('show'),2800);}};
const dlp=(window.claude&&claude.use)?claude.use('downloads').catch(()=>null):Promise.resolve(null);
document.addEventListener('click', async e => {{
  const b=e.target.closest('[data-dl]'); if(!b) return;
  const path=b.dataset.dl, name=path.split('/').pop();
  try {{
    const blobP=path===\'zip\'?makeZip():fetch(path).then(r=>{{if(!r.ok) throw 0; return r.blob();}});
    const d=await dlp; if(!d){{flash('Herunterladen geht in dieser Ansicht nicht. Öffne die Seite in Claude.');return;}}
    await d.save({{filename:name,data:await blobP}}); flash(name+' gespeichert.');
  }} catch(err) {{
    const c=err&&err.code; flash(c==='declined'?'Abgebrochen.':c==='rate_limited'?'Einen Moment, dann nochmals.':c==='host_unavailable'?'Diese App kann keine Dateien speichern. Öffne die Seite im Browser.':'Herunterladen hat nicht geklappt.');
  }}
}});
const fit = () => document.querySelectorAll('.stage').forEach(s => {{
  if (s.closest('[hidden]')) return;
  const w = +s.dataset.w, f = s.firstElementChild, h = f.offsetHeight || +s.dataset.h, k = s.clientWidth / w;
  f.style.transform = 'scale(' + k + ')'; s.style.height = Math.round(h * k) + 'px';
}});
document.addEventListener('click', e => {{
  const b = e.target.closest('[data-tab]'); if (!b) return;
  document.querySelectorAll('[data-tab]').forEach(x => x.setAttribute('aria-pressed', String(x === b)));
  document.querySelectorAll('[data-pane]').forEach(p => p.hidden = p.dataset.pane !== b.dataset.tab);
  fit();
}});
window.addEventListener('resize', fit);
if (window.ResizeObserver) new ResizeObserver(fit).observe(document.querySelector('.col'));
fit(); document.fonts && document.fonts.ready.then(fit);
const links = [...document.querySelectorAll('#nav a')];
const io = new IntersectionObserver(es => es.forEach(en => {{
  if (!en.isIntersecting) return;
  links.forEach(a => a.toggleAttribute('aria-current', a.getAttribute('href') === '#' + en.target.id));
  links.forEach(a => a.hasAttribute('aria-current') && a.setAttribute('aria-current', 'page'));
}}), {{ rootMargin: '-30% 0px -60% 0px' }});
document.querySelectorAll('section.sec').forEach(s => io.observe(s));
}}
</script>
</body>
</html>'''
open('index.html','w').write(page)
print(len(page))
