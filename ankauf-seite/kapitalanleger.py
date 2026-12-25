"""Seite /kapitalanleger/: was Immo Cousins für Kapitalanleger anbietet.

Leitplanken: Wir kaufen selbst und vermitteln nichts. Finanzierer und Gutachter
nennen wir nur als Kontakt (keine Kreditvermittlung, § 34i GewO). Steuerfragen
beantwortet die Steuerberatung (StBerG). Der Schnell-Check rechnet nur im Browser,
Skript: site/start/anleger.js.
"""

TERMIN = "https://calendly.com/nikan-heimkauf/45min"
RECHNER = "/cashflowrechner/?start=1"  # Startet mit dem Kontaktformular des Rechners
SANIERUNG = "https://sanierung.immocousins.de/"


def zeichen(pfade):
    return f'<svg class="an-ic" viewBox="0 0 48 48" aria-hidden="true">{pfade}</svg>'


THEMEN = [
    ("Das Objekt", '<path d="M8 42h32M12 42V18l12-9 12 9v24"/><path d="M20 42V31h8v11"/>',
     "Lage, Zustand und Kaufpreis müssen zusammenpassen. Wir sehen uns an, was Sie gefunden haben, und sagen offen, was uns daran auffällt."),
    ("Die Finanzierung", '<path d="M8 38h32M12 38V22M20 38V22M28 38V22M36 38V22M7 18 24 9l17 9z"/>',
     "Zins und Tilgung bestimmen, was im Monat übrig bleibt. Wir rechnen die Varianten mit Ihnen durch. Auf Wunsch nennen wir Ihnen Finanzierer aus unserem Netzwerk."),
    ("Die Steuer", '<path d="M13 7h22v34l-5-3-6 3-6-3-5 3z"/><path d="M19 17h10M19 25h10"/>',
     "Abschreibung und Zinsen verändern das Ergebnis deutlich. Der Rechner macht es sichtbar. Für ein Gutachten zur Restnutzungsdauer kennen wir Fachleute, alles Weitere klärt Ihre Steuerberatung."),
]

WERKZEUGE = [
    ("Cashflow-Rechner", "Was nach Zins, Kosten und Steuern im Monat übrig bleibt.", RECHNER),
    ("Sanierungsrechner", "20 Gewerke einzeln, angepasst an Größe und Region.", SANIERUNG),
    ("Wert berechnen", "Vom Mietertrag zum Preis eines Mehrfamilienhauses.", "/mehrfamilienhaus-wert-berechnen/"),
]

SCHRITTE = [
    ("Termin aussuchen.", "45 Minuten mit uns, kostenfrei."),
    ("Zahlen durchgehen.", "Kaufpreis, Miete, Zustand, Finanzierung. Bringen Sie das Exposé mit, wenn Sie eins haben."),
    ("Selbst entscheiden.", "Sie kennen danach die Schwachstellen in der Rechnung und die offenen Fragen."),
]

ANLEGER = dict(
    slug="kapitalanleger", kurz="Für Kapitalanleger",
    suchwort="immobilien als kapitalanlage köln",
    title="Immobilien als Kapitalanlage in Köln | Immo Cousins",
    desc="Immobilien als Kapitalanlage: kostenfreies Erstgespräch mit zwei Käufern aus Köln, Schnell-Check für Rendite und Faktor, Cashflow- und Sanierungsrechner.",
    h1="Immobilien als Kapitalanlage. Erst rechnen, dann kaufen.",
    og_typ="website",
    faq=[
        ("Was kostet das Erstgespräch?", "Nichts. Es dauert 45 Minuten und verpflichtet Sie zu nichts."),
        ("Verkauft oder vermittelt Immo Cousins Immobilien an Anleger?", "Nein. Unter dem Namen Immo Cousins kaufen wir Mehrfamilienhäuser selbst. Mit Anlegern sprechen wir über Objekte, die sie selbst gefunden haben."),
        ("Bekomme ich eine Steuer- oder Finanzierungsberatung?", "Nein. Wir zeigen, wie wir rechnen und worauf wir achten. Verbindliche Auskünfte geben Ihre Steuerberatung und Ihre Bank. Kredite vermitteln wir nicht."),
        ("Für welche Objekte lohnt sich das Gespräch?", "Am meisten für Mehrfamilienhäuser in Köln und Umgebung, weil wir dort selbst kaufen. Die Rechner funktionieren auch für eine einzelne Wohnung."),
    ],
)


def inhalt(brief):
    themen = "\n".join(f'      <li>{zeichen(svg)}<h3>{t}</h3><p>{x}</p></li>' for t, svg, x in THEMEN)
    werkzeuge = "\n".join(f'      <li><a href="{ziel}"><b>{t}</b><span>{x}</span><i aria-hidden="true">Öffnen ›</i></a></li>' for t, x, ziel in WERKZEUGE)
    schritte = "\n".join(f"      <li><h3>{t}</h3><p>{x}</p></li>" for t, x in SCHRITTE)
    fragen = "\n".join(f"    <details{' open' if i == 0 else ''}><summary>{f}</summary><p>{a}</p></details>" for i, (f, a) in enumerate(ANLEGER["faq"]))
    return f"""<main id="inhalt" class="an">
<section class="an-hero">
  <div class="wide">
    <img class="an-duo" src="/start/immo-cousins.webp" alt="Navid und Nikan Chenari" width="360" height="360">
    <span class="kicker">Für Kapitalanleger</span>
    <h1>Immobilien als Kapitalanlage. <span class="an-gold">Erst rechnen, dann kaufen.</span></h1>
    <p class="lead">Wir sind Navid und Nikan, zwei Cousins aus Köln. Wir kaufen selbst Mehrfamilienhäuser und schauen mit Ihnen auf Ihr Objekt, bevor Sie unterschreiben.</p>
    <div class="tun">
      <a class="btn btn-gold btn-big" href="{TERMIN}" target="_blank" rel="noopener">Kostenfreies Erstgespräch</a>
      <a class="btn btn-rand btn-big" href="{RECHNER}">Cashflow-Rechner öffnen</a>
    </div>
  </div>
</section>

<section class="an-check" aria-labelledby="hCheck">
  <div class="wide">
    <div class="an-kopf">
      <span class="kicker">Schnell-Check</span>
      <h2 id="hCheck">Wie teuer ist das Haus?</h2>
      <p>Drei Zahlen aus dem Exposé reichen für den ersten Eindruck.</p>
    </div>
    <form class="rechner" id="anlegerCheck" novalidate>
      <div class="felder">
        <label for="aPreis">Kaufpreis<span><input id="aPreis" inputmode="numeric" autocomplete="off" value="950000"><i>€</i></span></label>
        <label for="aMiete">Kaltmiete im Monat<span><input id="aMiete" inputmode="numeric" autocomplete="off" value="4200"><i>€</i></span></label>
        <label for="aNeben">Kaufnebenkosten<span><input id="aNeben" inputmode="decimal" autocomplete="off" value="8,5"><i>%</i></span></label>
      </div>
      <div class="ergebnis" aria-live="polite">
        <span class="gross"><small>Kaufpreisfaktor</small><b id="aFaktor">18,8</b><small>Jahreskaltmieten, bis der Kaufpreis verdient ist</small></span>
        <span><small>Bruttorendite</small><b id="aRendite">5,3 %</b></span>
        <span><small>Nebenkosten</small><b id="aNk">80.750 €</b></span>
        <span><small>Preis mit Nebenkosten</small><b id="aGesamt">1.030.750 €</b></span>
      </div>
      <p class="an-klein">Beispielwerte, bitte überschreiben. 8,5 % sind 6,5 % Grunderwerbsteuer in NRW und rund 2 % für Notar und Grundbuch, ohne Maklerprovision. Die Rechnung bleibt in Ihrem Browser.</p>
    </form>
    <p class="an-weiter">Zinsen, Kosten und Steuern fehlen hier noch. <a href="{RECHNER}">Damit rechnet der Cashflow-Rechner</a>.</p>
  </div>
</section>

<section class="an-themen" aria-labelledby="hThemen">
  <div class="wide">
    <div class="an-kopf">
      <span class="kicker">Im Gespräch</span>
      <h2 id="hThemen">Drei Fragen entscheiden.</h2>
    </div>
    <ul>
{themen}
    </ul>
  </div>
</section>

<section class="an-ablauf" aria-labelledby="hAblauf">
  <div class="wide">
    <div class="an-kopf">
      <span class="kicker">Ablauf</span>
      <h2 id="hAblauf">In 45 Minuten wissen Sie mehr.</h2>
    </div>
    <ol>
{schritte}
    </ol>
    <p class="an-mitte"><a class="btn btn-gold" href="{TERMIN}" target="_blank" rel="noopener">Termin aussuchen</a></p>
    <p class="an-klein an-mitte">Der Terminkalender kommt von Calendly und öffnet sich in einem neuen Fenster.</p>
  </div>
</section>

<section class="an-werkzeuge weiter" aria-labelledby="hWerk">
  <div class="wide">
    <div class="an-kopf">
      <span class="kicker">Werkzeuge</span>
      <h2 id="hWerk">Rechnen Sie selbst.</h2>
      <p>Alle Rechner sind kostenlos. Vor dem Cashflow-Rechner fragen wir kurz nach Ihren Kontaktdaten.</p>
    </div>
    <ul>
{werkzeuge}
    </ul>
  </div>
</section>

<div class="brief-band"><div class="wide">{brief}</div></div>

<section class="an-kontakt" aria-labelledby="hKontakt">
  <div class="wide">
    <div>
      <span class="kicker">Kontakt</span>
      <h2 id="hKontakt">Lieber erst schreiben?</h2>
      <p>Schicken Sie uns kurz, worum es geht. Oder melden Sie sich direkt:</p>
      <ul class="an-wege">
        <li><a href="tel:+4922129294420">+49 221 29294420</a></li>
        <li><a href="mailto:navid@immocousins.de">navid@immocousins.de</a></li>
        <li><a href="https://instagram.com/immo.cousins" target="_blank" rel="noopener">@immo.cousins auf Instagram</a></li>
      </ul>
    </div>
    <form class="an-form" id="anlegerForm" novalidate>
      <div class="row">
        <div class="fl"><input id="nVorname" placeholder=" " autocomplete="given-name" maxlength="100" required><label for="nVorname">Vorname</label></div>
        <div class="fl"><input id="nNachname" placeholder=" " autocomplete="family-name" maxlength="100" required><label for="nNachname">Nachname</label></div>
      </div>
      <div class="fl"><input type="email" id="nMail" placeholder=" " autocomplete="email" inputmode="email" maxlength="254" required><label for="nMail">E-Mail</label></div>
      <div class="fl"><input type="tel" id="nTel" placeholder=" " autocomplete="tel" inputmode="tel" maxlength="40"><label for="nTel">Telefon (optional)</label></div>
      <div class="fl"><textarea id="nText" placeholder=" " maxlength="3900"></textarea><label for="nText">Worum geht es? (optional)</label></div>
      <div class="honig" aria-hidden="true"><input id="nWebsite" tabindex="-1" autocomplete="off"></div>
      <div class="ok"><input type="checkbox" id="nDsgvo" required><label for="nDsgvo">Ich habe die <a href="/datenschutz/" target="_blank" rel="noopener">Datenschutzerklärung</a> gelesen.</label></div>
      <button type="submit" class="btn btn-gold" id="nSenden">Nachricht senden</button>
      <p class="fehler" id="nFehler" role="status"></p>
    </form>
  </div>
</section>

<div class="fragen">
  <div class="wide">
    <h2>Häufige Fragen</h2>
{fragen}
  </div>
</div>

<div class="schluss">
  <div class="wide">
    <h2>Sie möchten verkaufen statt kaufen?</h2>
    <p>Dann sind wir der Käufer. Wir suchen Mehrfamilienhäuser ab 3 Einheiten in Köln und bis 10 km rund um die Stadt. Was genau passt, steht im <a href="/ankaufsprofil/">Ankaufsprofil</a>.</p>
    <div class="tun"><a class="btn btn-gold" href="/#anbieten" data-open-funnel>Objekt anbieten</a></div>
  </div>
</div>
<p class="recht wide">Das Gespräch und die Rechner dienen der ersten Orientierung. Sie ersetzen keine Steuer-, Rechts- oder Anlageberatung. Alle Ergebnisse sind Näherungen.</p>
</main>

"""
