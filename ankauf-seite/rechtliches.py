"""Impressum und Datenschutzerklärung von immocousins.de.

Einzige Quelle für beide Texte. bauen.py erzeugt daraus /impressum/ und /datenschutz/,
deploy.sh legt dieselben Seiten zusätzlich ins Pages-Projekt.
Ändert sich ein Dienst, ein Formular oder eine Speicherdauer, zuerst hier anpassen
und DATENSCHUTZ_STAND hochsetzen.
"""

DATENSCHUTZ_STAND = "2026-12-25"
IMPRESSUM_STAND = "2026-12-25"

ANSCHRIFT = "Heimkauf CGN GmbH<br>c/o WeWork<br>Pilgrimstraße 6<br>50674 Köln"
KONTAKT = 'Telefon: <a href="tel:+4922129294420">+49 221 29294420</a><br>E-Mail: <a href="mailto:navid@immocousins.de">navid@immocousins.de</a>'

IMPRESSUM = [
    ("Anbieter", f"""
<p>{ANSCHRIFT}</p>
<p>Immo Cousins ist eine Marke der Heimkauf CGN GmbH. Dieses Impressum gilt für immocousins.de, sanierung.immocousins.de und das Instagram-Profil @immo.cousins.</p>"""),
    ("Vertreten durch", "\n<p>Navid Chenari und Mir Nikan Chenari, Geschäftsführer</p>"),
    ("Kontakt", f"\n<p>{KONTAKT}</p>"),
    ("Handelsregister", "\n<p>Amtsgericht Köln, HRB 122712</p>"),
    ("Umsatzsteuer-Identifikationsnummer", "\n<p>DE454564838</p>"),
    ("Verantwortlich für den Inhalt nach § 18 Abs. 2 MStV", "\n<p>Navid Chenari, Anschrift wie oben</p>"),
    ("Erlaubnis und Aufsicht", """
<p>Die Heimkauf CGN GmbH hat eine Erlaubnis als Immobilienmakler nach § 34c Abs. 1 Satz 1 Nr. 1 GewO, erteilt am 21. Mai 2026 von der Stadt Köln. Unter dem Namen Immo Cousins kaufen wir Häuser selbst und vermitteln sie nicht.</p>
<p>Aufsichtsbehörde: Stadt Köln, Amt für öffentliche Ordnung, Spezielle Gewerbeangelegenheiten, Willy-Brandt-Platz 3, 50679 Köln, <a href="https://www.stadt-koeln.de/" target="_blank" rel="noopener">www.stadt-koeln.de</a></p>"""),
    ("Streitbeilegung", "\n<p>Wir sind nicht bereit und nicht verpflichtet, an Streitbeilegungsverfahren vor einer Verbraucherschlichtungsstelle teilzunehmen.</p>"),
    ("Bilder und Daten", """
<ul class="punkte">
<li>Das Straßenbild mit den Altbauten ist ein Symbolbild. Es zeigt kein bestimmtes Haus und kein Objekt von uns.</li>
<li>Severinsviertel: © <a href="https://commons.wikimedia.org/wiki/User:Raymond" target="_blank" rel="noopener">Raimond Spekking</a>, <a href="https://creativecommons.org/licenses/by-sa/4.0/deed.de" target="_blank" rel="noopener">CC BY-SA 4.0</a>, via Wikimedia Commons, zugeschnitten.</li>
<li>Bestandszahlen: <a href="https://www.zensus2022.de/" target="_blank" rel="noopener">Zensus 2022</a> der Statistischen Ämter des Bundes und der Länder, <a href="https://www.govdata.de/dl-de/by-2-0" target="_blank" rel="noopener">Datenlizenz Deutschland Namensnennung 2.0</a>. Stadtteile: Stadt Köln. Eigene Berechnung und Rundung.</li>
<li>Schrift: Instrument Sans, SIL Open Font License.</li>
</ul>"""),
]

DATENSCHUTZ = [
    ("Das Wichtigste zuerst", """
<ul class="haken">
<li>Wir setzen keine Cookies und nutzen keine Analyse- oder Werbedienste.</li>
<li>Schriften, Bilder und Skripte kommen von unserer eigenen Adresse, nicht von fremden Servern.</li>
<li>Namen und Kontaktdaten bekommen wir nur, wenn Sie uns schreiben, anrufen oder ein Formular absenden.</li>
</ul>
<p>Diese Erklärung gilt für immocousins.de mit dem Cashflow-Rechner und für sanierung.immocousins.de mit dem Sanierungsrechner.</p>"""),
    ("1. Verantwortlicher", f"""
<p>{ANSCHRIFT}</p>
<p>{KONTAKT}</p>
<p>Vertreten durch die Geschäftsführer Navid Chenari und Mir Nikan Chenari. Mehr im <a href="/impressum/">Impressum</a>.</p>"""),
    ("2. Aufruf der Webseite", """
<p>Unsere Seiten liegen bei Cloudflare (Cloudflare, Inc., 101 Townsend St., San Francisco, CA 94107, USA). Beim Aufruf verarbeitet Cloudflare technisch nötige Daten: IP-Adresse, Zeitpunkt, aufgerufene Adresse, Datenmenge, die zuvor besuchte Seite und die Kennung Ihres Browsers. Scheitert eine Verbindung, kann Ihr Browser eine technische Fehlermeldung an Cloudflare schicken. Das alles ist nötig, um die Seite auszuliefern und Angriffe abzuwehren.</p>
<p>Rechtsgrundlage ist Art. 6 Abs. 1 lit. f DSGVO. Unser berechtigtes Interesse ist ein sicherer und stabiler Betrieb. Wir selbst speichern keine Protokolle mit Ihrer IP-Adresse.</p>"""),
    ("3. Anfragen über unsere Formulare", """
<p>Sie können uns auf mehreren Wegen schreiben: über „Objekt anbieten“ und das Kontaktformular auf immocousins.de, über das Formular vor dem Cashflow-Rechner, falls es erscheint, sowie über die Formulare auf sanierung.immocousins.de.</p>
<div class="tab"><table>
<thead><tr><th>Angabe</th><th>Pflicht</th><th>Wofür</th></tr></thead>
<tbody>
<tr><td>Vor- und Nachname</td><td>ja</td><td>Anrede und Zuordnung</td></tr>
<tr><td>E-Mail-Adresse</td><td>ja</td><td>Antwort auf Ihre Anfrage</td></tr>
<tr><td>Telefonnummer</td><td>nur beim Sanierungs&shy;rechner</td><td>Rückruf zu Ihrer Anfrage</td></tr>
<tr><td>Angaben zum Objekt: Art, Lage, Einheiten, Preis, Zustand, Ihre Rolle</td><td>nein</td><td>Prüfung, ob das Haus zu uns passt</td></tr>
<tr><td>Postleitzahl, Nachricht</td><td>nein</td><td>Bearbeitung Ihres Anliegens</td></tr>
</tbody></table></div>
<p>Dazu speichern wir den Zeitpunkt und das benutzte Formular. Ihre IP-Adresse speichern wir nicht.</p>
<p>Rechtsgrundlage ist Art. 6 Abs. 1 lit. b DSGVO, weil es um einen möglichen Vertrag mit Ihnen geht. Bei allgemeinen Fragen ist es Art. 6 Abs. 1 lit. f DSGVO, unser Interesse, Ihnen zu antworten. Ohne die Pflichtangaben können wir Ihre Anfrage nicht bearbeiten. Das Häkchen im Formular bestätigt nur, dass Sie diese Hinweise gesehen haben.</p>
<h3>Wo die Angaben liegen</h3>
<p>@@SPEICHERORT@@ Über neue Anfragen informiert uns in der Regel eine E-Mail, die Ihre Angaben enthält.</p>
<h3>Wie lange wir sie behalten</h3>
<p>Kommt kein Geschäft zustande, löschen wir Ihre Anfrage spätestens drei Jahre nach dem letzten Kontakt. Wird daraus ein Vertrag, gelten die gesetzlichen Aufbewahrungsfristen von sechs, acht oder zehn Jahren. Auf Wunsch löschen wir früher, soweit das Gesetz es erlaubt.</p>"""),
    ("4. E-Mail und Telefon", """
<p>Schreiben Sie uns eine E-Mail oder rufen Sie an, verarbeiten wir Ihre Angaben, um Ihr Anliegen zu bearbeiten. Rechtsgrundlage und Speicherdauer sind dieselben wie bei den Formularen.</p>"""),
    ("5. Investor-Brief (Newsletter)", """
<p id="newsletter">Wenn Sie sich eintragen, schicken wir Ihnen etwa alle 14 Tage eine E-Mail zu Preisen, Zinsen und Regeln rund um Mehrfamilienhäuser, auch mit Hinweisen auf unseren Ankauf.</p>
<ul class="punkte">
<li><b>Bestätigung:</b> Nach der Eintragung bekommen Sie eine E-Mail mit einem Link. Erst nach Ihrer Bestätigung schicken wir den Brief.</li>
<li><b>Gespeichert werden:</b> E-Mail-Adresse, die Seite der Eintragung, die Fassung des Einwilligungstextes und die Zeitpunkte von Eintragung, Bestätigung und Abmeldung. Wir messen nicht, ob Sie den Brief öffnen oder was Sie anklicken.</li>
<li><b>Rechtsgrundlage:</b> Ihre Einwilligung nach Art. 6 Abs. 1 lit. a DSGVO und § 7 Abs. 2 UWG. Sie können sie jederzeit widerrufen, über den Abmeldelink in jeder Ausgabe oder mit einer kurzen Nachricht.</li>
<li><b>Dauer:</b> Unbestätigte Eintragungen löschen wir, wenn sie älter als 30 Tage sind. Nach einer Abmeldung heben wir den Nachweis Ihrer Einwilligung bis zu drei Jahre auf, um uns gegen Ansprüche verteidigen zu können (Art. 6 Abs. 1 lit. f DSGVO).</li>
</ul>"""),
    ("6. Wer Daten für uns verarbeitet", """
<p>Wir verkaufen keine Daten und geben sie nicht für Werbung weiter. Diese Dienstleister arbeiten in unserem Auftrag, jeweils mit einem Vertrag nach Art. 28 DSGVO:</p>
<div class="tab"><table>
<thead><tr><th>Dienstleister</th><th>Aufgabe</th></tr></thead>
<tbody>
<tr><td>Cloudflare, Inc., USA</td><td>Auslieferung der Webseite, Schutz vor Angriffen, Datenbank</td></tr>
<tr><td>Resend, Inc., 2261 Market Street, San Francisco, CA 94114, USA</td><td>Versand der Benachrichtigung über Ihre Anfrage und des Investor-Briefs. Resend speichert Inhalt und Versanddaten dieser E-Mails auch in den USA.</td></tr>
<tr><td>Microsoft Ireland Operations Ltd., Irland, und Google Cloud EMEA Ltd., Irland</td><td>Unsere E-Mail-Postfächer</td></tr>
</tbody></table></div>
<p>Dabei können Daten in die USA gelangen. Cloudflare, Resend, Microsoft und Google sind nach dem EU-US Data Privacy Framework zertifiziert, für das die EU-Kommission ein angemessenes Schutzniveau festgestellt hat (Art. 45 DSGVO). Zusätzlich gelten die Standardvertragsklauseln der EU-Kommission (Art. 46 DSGVO).</p>
<p>Kommt ein Kauf in Betracht, geben wir nötige Angaben an Notar, Bank, Steuerberater oder Gutachter weiter (Art. 6 Abs. 1 lit. b DSGVO).</p>"""),
    ("7. Speicher in Ihrem Browser", """
<ul class="punkte">
<li><b>Eingaben im Cashflow-Rechner merken:</b> nur, wenn Sie die Option einschalten. Dann liegen die Werte im Speicher Ihres Browsers (localStorage), bis Sie die Option abschalten. Wir bekommen sie nicht. Rechtsgrundlage: Ihre Einwilligung, § 25 Abs. 1 TDDDG.</li>
<li><b>Freischaltung der Rechner:</b> Haben Sie das Formular vor einem Rechner ausgefüllt, merkt sich der Browser das bis zum Schließen des Tabs (sessionStorage). Das ist für die Funktion nötig, § 25 Abs. 2 Nr. 2 TDDDG.</li>
</ul>"""),
    ("8. Links zu Instagram und Calendly", """
<p>Wir verlinken auf Instagram und auf Calendly zur Terminbuchung. Das sind einfache Links. Erst wenn Sie darauf klicken, bekommt der Anbieter Daten von Ihnen. Dann gelten dessen Hinweise zum Datenschutz.</p>"""),
    ("9. Ihre Rechte", """
<p>Sie können von uns verlangen:</p>
<ul class="punkte">
<li>Auskunft über Ihre Daten (Art. 15 DSGVO)</li>
<li>Berichtigung falscher Daten (Art. 16 DSGVO)</li>
<li>Löschung (Art. 17 DSGVO)</li>
<li>Einschränkung der Verarbeitung (Art. 18 DSGVO)</li>
<li>Herausgabe Ihrer Daten in einem gängigen Format (Art. 20 DSGVO)</li>
</ul>
<p>Eine Einwilligung können Sie jederzeit für die Zukunft widerrufen (Art. 7 Abs. 3 DSGVO). Eine formlose Nachricht an <a href="mailto:navid@immocousins.de">navid@immocousins.de</a> genügt.</p>
<div class="hervor"><h3>Widerspruchsrecht nach Art. 21 DSGVO</h3>
<p><b>Verarbeiten wir Daten auf Grundlage unseres berechtigten Interesses (Art. 6 Abs. 1 lit. f DSGVO), können Sie aus Gründen Ihrer besonderen Situation jederzeit widersprechen. Gegen Werbung können Sie immer und ohne Begründung widersprechen.</b></p></div>
<p>Sie können sich auch bei einer Aufsichtsbehörde beschweren. Für uns zuständig ist die Landesbeauftragte für Datenschutz und Informationsfreiheit Nordrhein-Westfalen, Kavalleriestr. 2-4, 40213 Düsseldorf, <a href="https://www.ldi.nrw.de/" target="_blank" rel="noopener">www.ldi.nrw.de</a>.</p>"""),
    ("10. Weitere Hinweise", """
<p>Wir treffen keine automatisierten Entscheidungen und erstellen keine Profile. Alle Seiten und Formulare werden verschlüsselt über HTTPS übertragen. Ändert sich etwas an der Verarbeitung, passen wir diese Erklärung an.</p>"""),
]

SPEICHERORT = "Ihre Angaben stehen in einer Datenbank bei Cloudflare (D1), die auf Speicherung in der Europäischen Union festgelegt ist."
DATENSCHUTZ = [(t, x.replace("@@SPEICHERORT@@", SPEICHERORT)) for t, x in DATENSCHUTZ]
