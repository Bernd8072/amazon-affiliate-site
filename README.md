# Produktkompass – Amazon-Partner-Website (kostenlos hosten)

Fertige statische Website für die Bewerbung beim Amazon PartnerNet (Amazon Associates).
Kein eigenes Webhosting nötig – die Dateien können kostenlos bei einem statischen
Hoster hochgeladen werden.

> **Hinweis:** Diese Anleitung ist ein Ausgangspunkt und ersetzt keine Rechtsberatung.
> Die Vorlagen für Impressum und Datenschutz müssen von dir ausgefüllt und geprüft werden.

## Inhalt der Website

| Datei | Zweck |
|-------|-------|
| `index.html` | Startseite mit Überblick |
| `artikel/spielzeug-bestseller.html` | Spielzeug-Bestseller (Dezember 2026) |
| `artikel/elektronik-bestseller.html` | Elektronik-Bestseller (Dezember 2026) |
| `artikel/lego-speed-champions-77256.html` | Einzelprodukt-Artikel LEGO 77256 |
| `artikel/echo-dot-5-generation.html` | Einzelprodukt-Artikel Echo Dot (5. Gen.) |
| `impressum.html` | Impressum (Vorlage, ausfüllen!) |
| `datenschutz.html` | Datenschutzerklärung (Vorlage, ausfüllen!) |
| `css/style.css` | Layout |
| `img/*.jpg` | Produktfotos (LEGO/Amazon), Stand 18.12.2026 |
| `img/products/<ASIN>.jpg` | Zusätzliches Produktfoto pro Artikel (lizenziert) |

Preise und Bewertungen: Stand 18.12.2026, abgerufen aus öffentlichen Amazon-Listen.
Sie sollten regelmäßig aktualisiert werden (siehe unten „Inhalt pflegen“).

---

## Schritt 1: Ausfüllen (ca. 5 Minuten)

1. **`impressum.html`**: Alle Angaben in `[eckigen Klammern]` ersetzen
   (Name, Anschrift, E-Mail). Ein Impressum ist für deutschsprachige Webseiten Pflicht.
2. **`datenschutz.html`**: Name und Kontaktdaten eintragen; unter „Hosting“ den
   gewählten Anbieter eintragen.
3. **Name der Seite** (optional): Der Platzhaltername „Produktkompass“ steht in den
   `<title>`-Tags und im Seitenkopf. Er kann beliebig geändert werden.

Ohne ausgefülltes Impressum und ohne Datenschutzerklärung wird die Amazon-Bewerbung
üblicherweise abgelehnt.

---

## Schritt 2: Kostenlos hosten (ca. 5–10 Minuten)

Du brauchst nur **einen** der drei Anbieter. Am schnellsten geht Netlify Drop.

### Variante A – Netlify Drop (ohne Konto, sofort online)

1. Den Ordner `amazon-affiliate-site` als ZIP verpacken (Rechtsklick → „Komprimieren“):
   `zip -r amazon-affiliate-site.zip amazon-affiliate-site/`
2. https://app.netlify.com/drop öffnen.
3. ZIP-Datei per Drag & drop in das Feld ziehen.
4. Die angezeigte URL (z. B. `https://irgendwas.netlify.app`) ist deine Website.
   - Kostenlos, ohne Konto sofort online.
   - Nachteile: Die URL ist zufällig; ohne Konto verschwindet die Seite nach einem Tag
     Inaktivität. **Deshalb direkt danach ein kostenloses Konto anlegen** (gleiche
     Seite, dann bleibt die Site dauerhaft gespeichert).

### Variante B – GitHub Pages (mit Konto, dauerhaft, eigene Subdomain)

1. Kostenloses Konto bei https://github.com anlegen.
2. Neues Repository erstellen, z. B. `produktkompass` (öffentlich).
3. Dateien aus `amazon-affiliate-site/` hochladen (über die Weboberfläche:
   „Add file“ → „Upload files“).
4. In den Repository-Einstellungen unter „Pages“ als Source „Deploy from a branch“,
   Branch `main`, Ordner `/ (root)` wählen.
5. Nach 1–2 Minuten ist die Seite unter
   `https://DEIN-NAME.github.io/produktkompass/` erreichbar.

### Variante C – Neocities (ohne Konto aufwendig, mit Konto einfach)

1. Kostenloses Konto auf https://neocities.org anlegen.
2. Dateien über den Upload-Bereich hochladen.
3. URL: `https://DEIN-NAME.neocities.org/`

**Tipp:** Für die Amazon-Bewerbung reicht eine kostenlose Subdomain. Eine eigene
Domain (ca. 5–10 €/Jahr, z. B. `.de`) ist optional, wirkt aber seriöser.

---

## Schritt 3: Bei Amazon bewerben (ca. 10 Minuten)

1. Öffne https://partnernet.amazon.de/signup.
2. Melde dich mit deinem normalen Amazon-Kundenkonto an (oder lege eines an).
3. Gib bei „Website oder App“ die URL deiner Website ein.
4. Beschreibung: kurz erklären, was die Seite bietet (z. B. „Produktübersichten und
  Empfehlungen aus Spielzeug und Elektronik, mit Bewertungen und Preisen“).
5. Wähle das Zahlungsverfahren und bestätige die Teilnahmebedingungen.

### Was die Prüfer ansehen (Checkliste vor dem Absenden)

- [ ] Die Website ist öffentlich erreichbar (in einem privaten Browserfenster testen).
- [ ] Es sind **eigene Inhalte** sichtbar – nicht nur Links oder leere Seiten.
- [ ] **Impressum** ist ausgefüllt und über jede Seite erreichbar.
- [ ] **Datenschutzerklärung** ist vorhanden und erreichbar.
- [ ] Der **Partnerhinweis** („Als Amazon-Partner verdiene ich an qualifizierten
      Verkäufen“) steht auf den Seiten mit Affiliate-Links. (Ist in dieser Vorlage
      bereits im Footer und in jedem Artikel enthalten.)
- [ ] Keine Preise in Suchmaschinen-Titeln, die Amazon als „nicht aktuell“ einstufen
      könnte – die Artikel sind mit Datum versehen, das ist okay.
- [ ] Keine kopierten Produktbilder von Amazon ohne Berechtigung und keine kopierten
      Rezensionen.

### Wichtig nach der Zusage

Amazon verlangt, dass innerhalb von **180 Tagen drei qualifizierte Verkäufe** über deine
      Links zustande kommen. Sonst wird das Konto geschlossen (Neubewerbung ist möglich).

---

## Schritt 4: Nach der Zusage – Partner-Tag einsetzen

Nach der Bestätigung erhältst du im PartnerNet einen **Partner-Tag (Store-ID)**,
z. B. `meinname-21`.

In dieser Vorlage steht überall der Platzhalter `DEINTAG-21`. Er ist in allen
Affiliate-Links am Ende zu finden (`?tag=DEINTAG-21`).

Alle Links auf einmal ersetzen (im Ordner `amazon-affiliate-site` ausführen):

```bash
# macOS / Linux
find . -name "*.html" -exec sed -i 's/DEINTAG-21/dein-partner-tag-21/g' {} +

# Windows (PowerShell)
Get-ChildItem -Recurse -Filter *.html | ForEach-Object {
  (Get-Content $_.FullName -Raw) -replace 'DEINTAG-21','dein-partner-tag-21' |
    Set-Content $_.FullName -Encoding UTF8
}
```

Danach die geänderten Dateien erneut hochladen.

**Alternative:** Die Links im PartnerNet mit „SiteStripe“ direkt auf amazon.de
erzeugen – dann enthält jeder Link automatisch deinen Tag.

---

## Inhalt pflegen (wichtig für dauerhaften Erfolg)

Amazon erwartet, dass die Seite „Original-Inhalte“ hat und weiterentwickelt wird.

- **Preise/Bewertungen aktualisieren:** Die Daten sind Momentaufnahmen vom 18.12.2026.
  Ein Datum im Artikel und eine regelmäßige Aktualisierung (alle 4–8 Wochen) genügt.
- **Neue Artikel ergänzen:** Pro Monat 1–2 neue Produkte oder Themen.
- **Eigene Erfahrungen ergänzen:** Die aktuellen Artikel sind datenbasierte Übersichten.
  Eigene Fotos und Erfahrungen machen die Seite einzigartig und Ranken besser.

### Automatische Aktualisierung (optional)

Die Bestseller-Daten lassen sich mit dem Stealth-Scraper aus diesem Projekt
(`colibri/ui/stealth_browser.py`) bzw. den Firecrawl-Amazon-Providern abfragen und
in neue Artikel gießen. Dazu kann auf Wunsch ein Skript geschrieben werden, das die
Tabellen in den Artikeln automatisch neu befüllt.

---

## Produktfotos einsetzen

Die Bestseller-Tabellen haben ein Bildschema: `products.json` enthält alle
Produkte mit ASIN und Zieldatei. Das Skript `tools/build_images.py` prüft für
jedes Produkt eine lizenzierte Bilddatei und setzt eine kleine Vorschau in die
Tabelle ein.

- Bild ablegen: `img/products/<ASIN>.jpg` (oder `.jpeg`, `.png`, `.webp`)
- Ausführen: `python3 tools/build_images.py`
- Das Skript ist idempotent: schon eingesetzte Fotos werden nicht doppelt gesetzt.

Ohne Bilddatei bleibt die Zeile unverändert; das Skript listet die fehlenden
ASINs auf. Bitte nur Bilder verwenden, die du für die Website rechtlich darfst
(eigene Aufnahmen, freigegebene Herstellerfotos oder Bilder über die offiziellen
Amazon-PA-API-/SiteStripe-Wege). Direktes Herunterladen von amazon.de ist nicht
erlaubt.

## Rechtliche Hinweise (Kurzfassung)

- **Impressum** und **Datenschutzerklärung** sind Pflicht (§ 5 DDG bzw. DSGVO/TDDDG).
- **Kennzeichnung:** Amazon verlangt die klare Kennzeichnung von Affiliate-Links
  („Als Amazon-Partner verdiene ich an qualifizierten Verkäufen“). Diese Zeile steht
  bereits in jedem Artikel und im Footer.
- **Preisangaben:** Die genannten Preise sind Momentaufnahmen mit Datum. Bei
  regelmäßiger Aktualisierung ist das üblich und zulässig; für den sofortigen Verkauf
  gilt der auf der Produktseite angezeigte Preis.
- **Produktbilder:** Nur mit Erlaubnis oder über die offiziellen
  Amazon-PA-API-/SiteStripe-Wege verwenden. Direktes Herunterladen von amazon.de
  ist nicht erlaubt. Die vorhandenen LEGO-/Echo-Fotos sind als solche dokumentiert;
  weitere Produktfotos nur nach lizenzierter Bereitstellung.
- Diese Punkte sind allgemeine Hinweise und keine Rechtsberatung.

---

## Dateien für den Upload vorbereiten

```bash
cd /home/bernd/ki-test
zip -r produktkompass.zip amazon-affiliate-site/
```

Dann `produktkompass.zip` bei Netlify Drop hochladen oder die Dateien einzeln in das
GitHub-Repository übertragen.

## Ordnerstruktur

```
amazon-affiliate-site/
├── index.html
├── impressum.html
├── datenschutz.html
├── README.md
├── css/style.css
└── artikel/
    ├── spielzeug-bestseller.html
    ├── elektronik-bestseller.html
    ├── lego-speed-champions-77256.html
    └── echo-dot-5-generation.html
```
