"""Ratgeberseiten von immocousins.de: Fragen, die Eigentümer vor dem Verkauf stellen.

Gleiche Regeln wie in inhalte.py. Jede Seite bringt etwas mit, das andere nicht
haben (Rechner, Vorlage, Rechenweg). Rechenbeispiele sind immer als frei
gewählt gekennzeichnet. Gesetzesstand geprüft am 23.12.2026, § 13d ErbStG am 26.12.2026.
"""
from inhalte import BAUGB24, BGB566, BGBL226, BGB566A, ESTG23, GII, GMODG80

ERBSTG13D = f'<a href="{GII}/erbstg_1974/__13d.html" rel="noopener" target="_blank">§ 13d ErbStG</a>'
USTG1 = f'<a href="{GII}/ustg_1980/__1.html" rel="noopener" target="_blank">§ 1 Abs. 1a UStG</a>'
USTG15A = f'<a href="{GII}/ustg_1980/__15a.html" rel="noopener" target="_blank">§ 15a UStG</a>'
BAUGB172 = f'<a href="{GII}/bbaug/__172.html" rel="noopener" target="_blank">§ 172 BauGB</a>'
BGB311B = f'<a href="{GII}/bgb/__311b.html" rel="noopener" target="_blank">§ 311b BGB</a>'
BGB446 = f'<a href="{GII}/bgb/__446.html" rel="noopener" target="_blank">§ 446 BGB</a>'
BGB551 = f'<a href="{GII}/bgb/__551.html" rel="noopener" target="_blank">§ 551 BGB</a>'
BEURKG17 = f'<a href="{GII}/beurkg/__17.html" rel="noopener" target="_blank">§ 17 BeurkG</a>'
NRW_GRUNDBUCH = '<a href="https://www.justiz.nrw/sites/default/files/2026-04/GS%20107_gen.04.2026.pdf" rel="noopener" target="_blank">Antrag der Justiz NRW</a>'
STADT_BAULASTEN = '<a href="https://www.stadt-koeln.de/service/produkte/00978/index.html" rel="noopener" target="_blank">Baulasten</a>'
STADT_BAUAKTEN = '<a href="https://www.stadt-koeln.de/service/produkte/20145/index.html" rel="noopener" target="_blank">Bauakten</a>'
STADT_MILIEU = '<a href="https://www.stadt-koeln.de/service/produkte/20386/index.html" rel="noopener" target="_blank">Seite der Stadt Köln</a>'

RATGEBER = [
    # ------------------------------------------------------------------
    dict(
        slug="mehrfamilienhaus-verkaufen-oder-behalten",
        kurz="Mehrfamilienhaus verkaufen oder behalten?",
        suchwort="mehrfamilienhaus verkaufen oder behalten",
        title="Mehrfamilienhaus verkaufen oder behalten? | Immo Cousins",
        desc="Mehrfamilienhaus verkaufen oder behalten? Eine einfache Rechnung, sechs Fragen und ein ehrlicher Blick darauf, wann sich das Behalten lohnt.",
        kicker="Ratgeber für Eigentümer",
        h1="Mehrfamilienhaus verkaufen oder behalten?",
        lead="Behalten lohnt sich, wenn das Haus nach allen Kosten genug abwirft, in den nächsten Jahren keine große Sanierung ansteht und sich jemand gern darum kümmert. Verkaufen passt, wenn eines davon fehlt. Mit einer kurzen Rechnung sehen Sie, wo Ihr Haus steht.",
        fakten=[
            ("Behalten spricht", "guter Zustand, geringe Schulden, Freude am Vermieten"),
            ("Verkaufen spricht", "Sanierung steht an, mehrere Erben, keine Zeit"),
            ("Wichtigste Zahl", "Überschuss im Verhältnis zum möglichen Verkaufserlös"),
            ("Wichtigste Frist", "zehn Jahre seit dem Kauf"),
            ("Eilt es?", "selten, eine Entscheidung darf reifen"),
        ],
        teile=[
            ("Die Rechnung, die am meisten verrät", """
<p>Viele Eigentümer vergleichen die Miete mit dem alten Kaufpreis. Dann sieht fast jedes Haus gut aus. Ehrlicher ist der Vergleich mit dem Geld, das heute im Haus steckt, also mit dem, was nach einem Verkauf übrig bliebe.</p>
<div class="tab"><table>
<thead><tr><th>Rechenbeispiel, Zahlen frei gewählt</th><th>im Jahr</th></tr></thead>
<tbody>
<tr><td>Jahreskaltmiete</td><td>48.000 €</td></tr>
<tr><td>Verwaltung, Reparaturen, Ausfall, nicht umlegbare Kosten</td><td>12.000 €</td></tr>
<tr><td>Überschuss vor Kredit und Steuer</td><td>36.000 €</td></tr>
<tr><td>Möglicher Erlös nach Verkaufskosten</td><td>900.000 €</td></tr>
<tr><td><b>Ihr Haus verzinst Ihr Geld mit</b></td><td><b>4,0 % im Jahr</b></td></tr>
</tbody></table></div>
<p>Setzen Sie Ihre eigenen Zahlen ein. Zahlen Sie noch einen Kredit ab, ziehen Sie die Zinsen vom Überschuss und die Restschuld vom Erlös ab. Steht in den nächsten Jahren ein neues Dach oder eine neue Heizung an, verteilen Sie diese Kosten auf zehn Jahre. Dann wird aus vier Prozent schnell deutlich weniger. Den möglichen Erlös schätzen Sie mit unserem Rechner auf der Seite <a href="/mehrfamilienhaus-wert-berechnen/">Wert eines Mehrfamilienhauses berechnen</a>.</p>"""),
            ("Sechs Fragen, die mehr zählen als die Rendite", """
<ol class="schritte">
<li><b>Was kommt in den nächsten zehn Jahren?</b> Dach, Heizung, Leitungen und Fassade sind die vier großen Posten.</li>
<li><b>Wer kümmert sich?</b> Ein Haus braucht jemanden, der ans Telefon geht. Auch eine Hausverwaltung braucht Entscheidungen.</li>
<li><b>Wie viel Ihres Vermögens steckt in diesem einen Haus?</b> Wer alles in einem Gebäude hat, trägt jedes Risiko doppelt.</li>
<li><b>Will es die nächste Generation?</b> Fragen Sie Ihre Kinder direkt. Oft kommt eine andere Antwort als gedacht.</li>
<li><b>Wie steht es mit der Steuer?</b> Innerhalb von zehn Jahren nach dem Kauf kann der Gewinn steuerpflichtig sein.</li>
<li><b>Was machen Sie mit dem Geld?</b> Ohne Plan dafür ist ein Verkauf selten eilig.</li>
</ol>"""),
            ("Wann Sie Ihr Haus behalten sollten", """
<p>Wir kaufen Häuser, trotzdem raten wir nicht jedem zum Verkauf. Behalten ist meist die bessere Wahl, wenn das Haus in gutem Zustand ist, der Kredit fast abbezahlt ist und Sie mit den Mietern gut auskommen. Rechnen Sie zur Sicherheit auch ein schlechtes Jahr durch, zum Beispiel mit drei Monaten Leerstand. Bleibt dann noch etwas übrig, trägt sich das Haus. Auch kurz vor dem Ende der Zehnjahresfrist lohnt es sich oft zu warten. Wie die Frist gerechnet wird, steht unter <a href="/mehrfamilienhaus-verkaufen-steuer/">Steuern beim Verkauf</a>.</p>"""),
            ("Wann ein Verkauf Druck herausnimmt", """
<ul class="haken">
<li><b>Die Sanierung übersteigt Ihre Rücklage.</b> Wie wir solche Häuser rechnen, lesen Sie unter <a href="/mehrfamilienhaus-verkaufen-sanierungsbeduerftig/">Verkauf mit Sanierungsstau</a>.</li>
<li><b>Mehrere Erben, mehrere Meinungen.</b> Geld lässt sich teilen, ein Haus nicht. Mehr dazu unter <a href="/mehrfamilienhaus-verkaufen-erbengemeinschaft/">geerbtes Mehrfamilienhaus</a>.</li>
<li><b>Sie wohnen weit weg</b> oder möchten im Ruhestand keine Handwerker mehr koordinieren.</li>
<li><b>Die Zinsbindung läuft aus</b> und die neue Rate frisst den Überschuss.</li>
</ul>"""),
            ("Zwischenwege, die viele übersehen", """
<p>Sie müssen nicht zwischen ganz oder gar nicht wählen. Manche Eigentümer übertragen das Haus zu Lebzeiten an die Kinder und behalten sich die Mieten vor. Andere geben nur die Verwaltung ab. Und wer noch schwankt, kann sich unverbindlich eine Zahl geben lassen: Mit einem konkreten Angebot fällt die Entscheidung leichter, auch wenn sie am Ende „behalten“ heißt.</p>"""),
        ],
        faq=[
            ("Soll ich mein Mehrfamilienhaus verkaufen oder vermietet behalten?", "Rechnen Sie den jährlichen Überschuss nach allen Kosten und teilen Sie ihn durch den möglichen Verkaufserlös. Ist das Ergebnis für Sie zu niedrig oder steht eine große Sanierung an, spricht viel für den Verkauf. Ist das Haus in gutem Zustand und fast schuldenfrei, spricht viel für das Behalten."),
            ("Lohnt es sich, vor dem Verkauf noch zu sanieren?", "Bei Mehrfamilienhäusern selten. Käufer, die selbst sanieren, zahlen für neue Bäder oder frische Farbe kaum mehr."),
            ("Wann ist der beste Zeitpunkt für den Verkauf?", "Steuerlich oft nach Ablauf von zehn Jahren seit dem Kauf. Praktisch vor einer großen Reparatur und nicht erst danach."),
        ],
        verwandt=["mehrfamilienhaus-wert-berechnen", "mehrfamilienhaus-verkaufen-steuer", "mehrfamilienhaus-verkaufen-koeln"],
    ),
    # ------------------------------------------------------------------
    dict(
        slug="mehrfamilienhaus-verkaufen-steuer",
        kurz="Steuern beim Verkauf eines Mehrfamilienhauses",
        suchwort="mehrfamilienhaus verkaufen steuer",
        title="Mehrfamilienhaus verkaufen: Steuer und Fristen | Immo Cousins",
        desc="Welche Steuer fällt beim Verkauf eines Mehrfamilienhauses an? Zehnjahresfrist, Abschreibung, Erbe, Drei-Objekt-Grenze, mit Rechenbeispiel.",
        kicker="Ratgeber für Eigentümer",
        h1="Mehrfamilienhaus verkaufen: Welche Steuer fällt an?",
        lead="Wer ein vermietetes Mehrfamilienhaus aus dem Privatvermögen verkauft, zahlt auf den Gewinn in der Regel keine Einkommensteuer, wenn zwischen Kauf und Verkauf mehr als zehn Jahre liegen. Innerhalb der zehn Jahre ist der Gewinn meist mit dem persönlichen Steuersatz zu versteuern. Ausnahmen gibt es für selbst bewohnte Teile.",
        fakten=[
            ("Zehnjahresfrist", "zählt von Kaufvertrag zu Kaufvertrag"),
            ("Geerbt oder geschenkt", "es zählt der Kauf des Vorgängers"),
            ("Abschreibung", "erhöht den steuerpflichtigen Gewinn"),
            ("Mehrere Verkäufe", "Drei-Objekt-Grenze prüfen"),
            ("Wer hilft", "Ihr Steuerberater, vor dem Notartermin"),
        ],
        teile=[
            ("Vier Fälle auf einen Blick", """
<div class="tab"><table>
<thead><tr><th>Ihr Fall</th><th>Einkommensteuer auf den Gewinn</th></tr></thead>
<tbody>
<tr><td>Vor mehr als zehn Jahren gekauft, privat vermietet</td><td>in der Regel keine</td></tr>
<tr><td>Vor weniger als zehn Jahren gekauft</td><td>meist ja, mit dem persönlichen Steuersatz; selbst bewohnte Teile können frei bleiben</td></tr>
<tr><td>Geerbt oder geschenkt bekommen</td><td>es zählt, wann der Vorgänger gekauft hat</td></tr>
<tr><td>Haus gehört zu einem Betrieb oder einer GmbH</td><td>eigene Regeln, die Zehnjahresfrist hilft nicht</td></tr>
</tbody></table></div>"""),
            ("So wird die Zehnjahresfrist gezählt", f"""
<p>Das Gesetz spricht von privaten Veräußerungsgeschäften ({ESTG23}). Maßgeblich ist jeweils der Tag, an dem der Kaufvertrag beim Notar unterschrieben wurde. Die Eintragung im Grundbuch oder die Zahlung des Kaufpreises spielt dafür keine Rolle.</p>
<p>Ein Beispiel: Kaufvertrag am 15. März 2017. Wer am 10. März 2027 verkauft, liegt fünf Tage zu früh. Wer am 16. März 2027 unterschreibt, ist über die Frist hinaus. Wir richten uns mit dem Notartermin nach Ihrem Datum.</p>
<p>Für das Gespräch mit dem Steuerberater legen Sie den alten Kaufvertrag, den geplanten Verkaufstermin und eine kurze Liste bereit: Von wann bis wann war welche Wohnung vermietet, selbst bewohnt oder leer?</p>
<p>Haben Sie eine Wohnung im Haus selbst bewohnt, kann dieser Teil auch innerhalb der Frist steuerfrei bleiben. Das Gesetz verlangt dafür Eigennutzung von Anfang an oder im Verkaufsjahr und den beiden Jahren davor.</p>"""),
            ("Warum die Abschreibung den Gewinn erhöht", """
<p>Der Gewinn ist mehr als Verkaufspreis minus Kaufpreis. Die Abschreibung, die Sie über die Jahre geltend gemacht haben, wird wieder hinzugerechnet. Das überrascht viele.</p>
<div class="tab"><table>
<thead><tr><th>Rechenbeispiel, Zahlen frei gewählt</th><th>Betrag</th></tr></thead>
<tbody>
<tr><td>Verkaufspreis</td><td>900.000 €</td></tr>
<tr><td>minus Verkaufskosten</td><td>20.000 €</td></tr>
<tr><td>minus Kaufpreis mit Nebenkosten</td><td>600.000 €</td></tr>
<tr><td>plus bisherige Abschreibung</td><td>60.000 €</td></tr>
<tr><td><b>Steuerpflichtiger Gewinn innerhalb der Frist</b></td><td><b>340.000 €</b></td></tr>
</tbody></table></div>
<p>Liegt der gesamte Gewinn aus privaten Veräußerungen im Jahr unter 1.000 €, bleibt er steuerfrei. Bei Häusern hilft das praktisch nie.</p>"""),
            ("Geerbt: zwei Steuern auseinanderhalten", f"""
<p>Bei der Einkommensteuer treten Erben in die Frist des Verstorbenen ein. Hat er das Haus vor mehr als zehn Jahren gekauft, können Sie in der Regel sofort steuerfrei verkaufen.</p>
<p>Davon getrennt ist die Erbschaftsteuer. Zu Wohnzwecken vermietete Häuser werden dort in der Regel nur mit 90 Prozent ihres Werts angesetzt, wenn sie nicht zu einem begünstigten Betriebsvermögen gehören ({ERBSTG13D}). Ob ein baldiger Verkauf Folgen für die Bewertung hat, fragen Sie Ihren Steuerberater. Was Erben sonst klären müssen, steht unter <a href="/mehrfamilienhaus-verkaufen-erbengemeinschaft/">geerbtes Mehrfamilienhaus verkaufen</a>.</p>"""),
            ("Mehrere Häuser verkauft? Die Drei-Objekt-Grenze", """
<p>Wer innerhalb von etwa fünf Jahren mehr als drei Objekte verkauft, kann vom Finanzamt als gewerblicher Händler eingestuft werden. Dann fällt auch Gewerbesteuer an. Ein Mehrfamilienhaus zählt nach der Rechtsprechung als ein Objekt. Teilen Sie es vorher in Eigentumswohnungen auf und verkaufen diese einzeln, zählt jede Wohnung.</p>
<p>Die Grenze ist nur ein Anhaltspunkt. Entscheidend sind die Umstände, zum Beispiel ob der Verkauf von Anfang an geplant war.</p>"""),
            ("Haus mit Laden: an die Umsatzsteuer denken", f"""
<p>Der Verkauf eines Hauses ist normalerweise frei von Umsatzsteuer. Haben Sie den Laden aber mit Umsatzsteuer vermietet und beim Bau oder Umbau Vorsteuer gezogen, kann das Finanzamt sie bei einem Verkauf innerhalb von zehn Jahren anteilig zurückfordern ({USTG15A}). Führt der Käufer die Vermietung fort, lässt sich das oft vermeiden ({USTG1}). Mehr dazu unter <a href="/wohn-und-geschaeftshaus-verkaufen/">Wohn- und Geschäftshaus verkaufen</a>.</p>"""),
        ],
        faq=[
            ("Wie lange muss ich ein Mehrfamilienhaus halten, um es steuerfrei zu verkaufen?", "Zwischen dem Kaufvertrag und dem Verkaufsvertrag müssen mehr als zehn Jahre liegen. Dann ist der Gewinn aus dem Privatvermögen in der Regel frei von Einkommensteuer."),
            ("Zahlt der Verkäufer Grunderwerbsteuer?", "Üblich ist, dass der Käufer sie laut Kaufvertrag übernimmt. So halten wir es auch."),
            ("Gilt die Zehnjahresfrist auch bei einem geerbten Haus?", "Ja, sie beginnt aber nicht neu. Gerechnet wird ab dem Kauf durch den Verstorbenen."),
            ("Zählt ein Mehrfamilienhaus bei der Drei-Objekt-Grenze als ein Objekt?", "Nach der Rechtsprechung ja, solange es ungeteilt verkauft wird. Eigentumswohnungen zählen einzeln."),
        ],
        verwandt=["mehrfamilienhaus-verkaufen-oder-behalten", "mehrfamilienhaus-verkaufen-erbengemeinschaft", "wohn-und-geschaeftshaus-verkaufen"],
        recht=True,
    ),
    # ------------------------------------------------------------------
    dict(
        slug="mehrfamilienhaus-wert-berechnen",
        kurz="Wert eines Mehrfamilienhauses berechnen",
        suchwort="mehrfamilienhaus wert berechnen",
        title="Mehrfamilienhaus: Wert berechnen, mit Rechner | Immo Cousins",
        desc="Den Wert eines Mehrfamilienhauses selbst überschlagen: Rechner mit Jahreskaltmiete, Faktor und Sanierungskosten, dazu der Rechenweg eines Käufers.",
        kicker="Rechner für Eigentümer",
        h1="Wert eines Mehrfamilien&shy;hauses berechnen",
        lead="Käufer rechnen bei Mehrfamilienhäusern über die Miete: Jahreskaltmiete mal Faktor, minus Sanierungskosten. Der Faktor hängt von Lage, Zustand und Mietniveau ab. Mit dem Rechner überschlagen Sie Ihr Haus in einer Minute, ohne Anmeldung.",
        fakten=[
            ("Formel", "Jahreskaltmiete × Faktor − Sanierung"),
            ("Sie brauchen", "Mieten, geschätzte Kosten, einen Faktor"),
            ("Ergebnis", "ein Überschlag, kein Gutachten"),
            ("Ihre Eingaben", "bleiben in Ihrem Browser"),
        ],
        skript="wert.js",
        teile=[
            ("Der Rechner", """
<form class="rechner" id="wertRechner" novalidate>
<div class="felder">
<label>Jahreskaltmiete heute<span><input id="wMiete" inputmode="numeric" value="48000" autocomplete="off"><i>€</i></span></label>
<label>Jahreskaltmiete für leere Wohnungen<span><input id="wLeer" inputmode="numeric" value="0" autocomplete="off"><i>€</i></span></label>
<label>Faktor<span><input id="wFaktor" inputmode="decimal" value="20" autocomplete="off"><i>fach</i></span></label>
<label>Kosten der Sanierung<span><input id="wSan" inputmode="numeric" value="100000" autocomplete="off"><i>€</i></span></label>
<label>Kosten, die nicht umlegbar sind, im Jahr<span><input id="wKosten" inputmode="numeric" value="10000" autocomplete="off"><i>€</i></span></label>
<label>Wohnfläche gesamt<span><input id="wFlaeche" inputmode="numeric" value="480" autocomplete="off"><i>m²</i></span></label>
</div>
<output class="ergebnis" id="wErgebnis" for="wMiete wLeer wFaktor wSan wKosten wFlaeche" aria-live="polite">
<span class="gross"><small>Überschlägiger Wert</small><b id="wWert">860.000 €</b></span>
<span><small>je m² Wohnfläche</small><b id="wQm">1.792 €</b></span>
<span><small>Bruttorendite für den Käufer</small><b id="wBrutto">5,0 %</b></span>
<span><small>Nettorendite für den Käufer</small><b id="wNetto">4,0 %</b></span>
</output>
</form>
<p>Die Startwerte sind ein frei gewähltes Beispiel und keine Aussage über Preise in Köln. Die Renditen beziehen sich auf Kaufpreis und Sanierung zusammen, ohne Grunderwerbsteuer und Notar.</p>"""),
            ("Welcher Faktor passt zu Ihrem Haus?", """
<p>Eine Zahl, die für jedes Haus stimmt, gibt es nicht. Wer sie Ihnen ohne Rückfragen nennt, rät. Diese Punkte schieben den Faktor nach oben oder unten:</p>
<div class="tab"><table>
<thead><tr><th>Höherer Faktor</th><th>Niedrigerer Faktor</th></tr></thead>
<tbody>
<tr><td>gefragte Lage mit Bahnanschluss</td><td>Randlage, viel Verkehr</td></tr>
<tr><td>Mieten unter dem ortsüblichen Niveau</td><td>Mieten schon am oberen Rand</td></tr>
<tr><td>Dach, Heizung und Leitungen erneuert</td><td>alles aus dem Baujahr</td></tr>
<tr><td>Wohnungen genehmigt und vermessen</td><td>ungeklärte Dach- oder Kellerwohnung</td></tr>
<tr><td>nur Wohnen</td><td>Laden mit kurzem Mietvertrag</td></tr>
</tbody></table></div>
<p>Vorsicht bei Inseraten: Dort stehen Wunschpreise. Bezahlt wird oft weniger. Rechnen Sie deshalb mit zwei Faktoren, einem vorsichtigen und einem guten. Der Wert liegt meist dazwischen. Wie sich Preise, Mieten und Zinsen zuletzt entwickelt haben, zeigt der Marktbericht <a href="/aktuelles/mehrfamilienhaus-preise-zinsen-2026/">Preise und Zinsen Ende 2026</a>.</p>"""),
            ("Beispiel: sechs Wohnungen, eine steht leer", """
<p>Fünf Wohnungen bringen je 800 € Nettokaltmiete im Monat, die sechste ist leer. Das sind 4.000 € im Monat und 48.000 € im Jahr. Alle Zahlen sind frei gewählt und sagen nichts über Preise in Köln.</p>
<div class="tab"><table>
<thead><tr><th>Faktor</th><th>Rechnung</th><th>Preis vor Abzügen</th></tr></thead>
<tbody>
<tr><td>16</td><td>48.000 € × 16</td><td>768.000 €</td></tr>
<tr><td>17</td><td>48.000 € × 17</td><td>816.000 €</td></tr>
<tr><td>18</td><td>48.000 € × 18</td><td>864.000 €</td></tr>
</tbody></table></div>
<p>Ein einziger Punkt beim Faktor macht hier 48.000 € aus. Fragen Sie deshalb immer, worauf sich ein Faktor stützt: auf Häuser, die wirklich verkauft wurden, oder auf Inserate.</p>
<p>Die leere Wohnung zählt mit, aber getrennt. Käme sie für 800 € im Monat dazu, wären es 9.600 € mehr im Jahr, zusammen 57.600 €. Diese Miete ist eine Annahme. Bis sie fließt, kosten Renovierung und Vermietung Zeit und Geld.</p>"""),
            ("Zwei Angebote richtig vergleichen", """
<p>Der höhere Faktor ist nicht automatisch das bessere Angebot. Entscheidend ist, welche Miete zugrunde liegt und was abgezogen wird. Dasselbe Haus, zwei Käufer:</p>
<div class="tab"><table>
<thead><tr><th></th><th>Angebot A</th><th>Angebot B</th></tr></thead>
<tbody>
<tr><td>Miete in der Rechnung</td><td>48.000 €, nur gezahlte Miete</td><td>57.600 €, mit der leeren Wohnung</td></tr>
<tr><td>Faktor</td><td>18</td><td>17</td></tr>
<tr><td>Zwischensumme</td><td>864.000 €</td><td>979.200 €</td></tr>
<tr><td>Abzug für Arbeiten</td><td>keiner</td><td>120.000 €</td></tr>
<tr><td><b>Angebot</b></td><td><b>864.000 €</b></td><td><b>859.200 €</b></td></tr>
</tbody></table></div>
<p>Beide liegen nur 4.800 € auseinander, obwohl sie ganz verschieden aussehen. Stellen Sie jedem Käufer diese drei Fragen:</p>
<ul class="haken">
<li><b>Welche Miete haben Sie angesetzt?</b> Die gezahlte oder eine erhoffte?</li>
<li><b>Wofür ist der Abzug?</b> Lassen Sie sich Dach, Heizung und Leitungen einzeln nennen.</li>
<li><b>Gilt der Preis nach der Besichtigung noch?</b> Und wovon hängt er sonst ab, etwa von einer Bank?</li>
</ul>"""),
            ("Diese Angaben machen ein Angebot belastbar", """
<ul class="haken">
<li><b>Fläche und Nettokaltmiete</b> je Wohnung, so wie sie im Vertrag stehen. Vorauszahlungen für Nebenkosten gehören in eine eigene Spalte.</li>
<li><b>Was wirklich ankam:</b> die Zahlungen der letzten zwölf Monate. Gab es einen Mieterwechsel, notieren Sie den echten Betrag und den Betrag aufs Jahr gerechnet.</li>
<li><b>Garagen, Stellplätze und Läden</b> getrennt von den Wohnungen.</li>
<li><b>Das Jahr der letzten Arbeiten</b> an Dach, Fenstern, Leitungen und Heizung, wenn vorhanden mit Rechnung.</li>
</ul>
<p>Namen der Mieter brauchen Sie dafür nicht. Eine fertige Tabelle finden Sie unter <a href="/mieterliste-vorlage/">Mieterliste</a>.</p>"""),
            ("Drei Verfahren und wann sie passen", """
<ul class="haken">
<li><b>Ertragswert.</b> Rechnet mit Mieten, Kosten und Restnutzungsdauer. Das übliche Verfahren für vermietete Häuser. Unser Rechner ist die vereinfachte Fassung davon.</li>
<li><b>Vergleichswert.</b> Rechnet mit Preisen ähnlicher Häuser. Gut bei Eigentumswohnungen, bei Mehrfamilienhäusern fehlen oft echte Vergleiche.</li>
<li><b>Sachwert.</b> Rechnet mit Boden und Baukosten. Wichtig für Einfamilienhäuser, bei Mietshäusern nur eine Gegenprobe.</li>
</ul>"""),
            ("So rechnet ein Käufer wirklich", """
<ol class="schritte">
<li><b>Mieten prüfen.</b> Nicht das Soll zählt, sondern was laut Verträgen gezahlt wird. Dafür hilft eine saubere <a href="/mieterliste-vorlage/">Mieterliste</a>.</li>
<li><b>Bauteile durchgehen.</b> Dach, Heizung, Leitungen, Fassade, Keller. Jeder Punkt bekommt eine Zahl. Mehr dazu unter <a href="/mehrfamilienhaus-verkaufen-sanierungsbeduerftig/">Sanierungsstau</a>.</li>
<li><b>Reserven suchen.</b> Dachgeschoss, Leerstand, Hof. Sie zählen nur, wenn die Genehmigung realistisch ist.</li>
<li><b>Puffer lassen.</b> Je unklarer der Zustand, desto größer der Abschlag. Rechnungen und Fotos sind deshalb bares Geld wert.</li>
</ol>
<p>Diese Rechnung zeigen wir Ihnen offen, wenn Sie uns ein Haus anbieten. Welche Häuser infrage kommen, steht im <a href="/ankaufsprofil/">Ankaufsprofil</a>.</p>"""),
        ],
        faq=[
            ("Wie berechnet man den Wert eines Mehrfamilienhauses?", "Als Überschlag: Jahreskaltmiete mal Faktor, minus Sanierungskosten. Bei 48.000 € Jahreskaltmiete, Faktor 20 und 100.000 € Sanierung sind das 860.000 €. Die Zahlen sind ein frei gewähltes Beispiel."),
            ("Was ist der Vervielfältiger oder Kaufpreisfaktor?", "Der Kaufpreis geteilt durch die Jahreskaltmiete. Er sagt, wie viele Jahresmieten ein Käufer zahlt. Ein Faktor von 20 entspricht einer Bruttorendite von 5 Prozent."),
            ("Wie prüfe ich den Faktor in einem Angebot?", "Teilen Sie den gebotenen Preis durch die Jahreskaltmiete. 816.000 € geteilt durch 48.000 € ergibt 17. Fragen Sie dann, ob die gezahlte oder eine geschätzte Miete dahintersteht."),
            ("Was ist der Unterschied zwischen Faktor und Rendite?", "Beide beschreiben dasselbe Verhältnis, nur umgekehrt. Faktor 17 entspricht rund 5,9 Prozent Bruttorendite. Kaufnebenkosten, Verwaltung und Instandhaltung sind darin noch nicht enthalten."),
            ("Wie wirken sich Mietrückstände aus?", "Rechnen Sie mit der vereinbarten Miete und nennen Sie den Rückstand daneben. So sieht der Käufer beides und muss später nichts nachverhandeln."),
            ("Darf der Käufer jede Reparatur abziehen?", "Nur, wenn sie nicht schon im Faktor steckt. Ein niedriger Faktor wegen des alten Dachs und dazu die vollen Kosten für ein neues Dach wäre doppelt gerechnet. Fragen Sie nach, wenn Ihnen das auffällt."),
            ("Kann ich die Preise der einzelnen Wohnungen zusammenzählen?", "Als Preis für das ganze Haus passt das selten. Preise für Eigentumswohnungen setzen voraus, dass das Haus aufgeteilt ist und jede Wohnung einzeln verkauft wird. Das kostet Zeit und Geld, das in der Summe fehlt."),
            ("Brauche ich vor dem Verkauf ein Gutachten?", "Für den Verkauf an uns nicht. Sinnvoll ist es, wenn sich Erben nicht einig sind oder das Finanzamt einen Wert braucht. Klären Sie vorher, wofür es gebraucht wird und auf welchen Stichtag es sich beziehen soll."),
            ("Werden meine Eingaben gespeichert?", "Nein. Der Rechner läuft in Ihrem Browser, es wird nichts übertragen."),
        ],
        verwandt=["mieterliste-vorlage", "mehrfamilienhaus-verkaufen-oder-behalten", "mehrfamilienhaus-verkaufen-sanierungsbeduerftig"],
    ),
    # ------------------------------------------------------------------
    dict(
        slug="wohn-und-geschaeftshaus-verkaufen",
        kurz="Wohn- und Geschäftshaus verkaufen",
        suchwort="wohn und geschäftshaus verkaufen",
        title="Wohn- und Geschäftshaus verkaufen in Köln | Immo Cousins",
        desc="Wohn- und Geschäftshaus verkaufen: Immo Cousins kauft in Köln, Hürth und Frechen ab 3 Wohnungen, auch mit leerem Laden. Was beim Gewerbe zählt.",
        kicker="Laden unten, Wohnen oben",
        h1="Wohn- und Geschäftshaus verkaufen, auch mit leerem Laden",
        lead="Immo Cousins kauft Wohn- und Geschäftshäuser mit mindestens 3 Wohnungen in Köln, Hürth, Frechen und Umgebung, wenn das Wohnen überwiegt. Ein leeres Ladenlokal ist kein Ausschlussgrund. Eine Antwort bekommen Sie in 48 Stunden.",
        fakten=[
            ("Käufer", "Heimkauf CGN GmbH, Marke Immo Cousins"),
            ("Objekte", "Häuser mit Laden, Praxis, Büro oder Gastronomie"),
            ("Größe", "ab 3 Wohneinheiten, Wohnen überwiegt"),
            ("Kaufpreis", "bis etwa 4 Mio. €"),
            ("Lage", "Köln, Hürth, Frechen und 10 km Umland"),
            ("Antwort", "innerhalb von 48 Stunden, auch bei Absage"),
        ],
        teile=[
            ("Warum gemischte Häuser anders verkauft werden", """
<p>Bei einem reinen Wohnhaus schaut der Käufer auf Mieten und Zustand. Beim Wohn- und Geschäftshaus kommt eine dritte Frage dazu: Was passiert, wenn der Laden auszieht? Viele private Käufer und manche Banken schrecken davor zurück. Dadurch dauert die Vermarktung oft länger als bei einem reinen Wohnhaus.</p>
<p>Wir rechnen den Laden vorsichtig und die Wohnungen normal. So kippt der Preis nicht, wenn das Gewerbe leer steht.</p>"""),
            ("Diese Angaben zum Gewerbe helfen", """
<div class="tab"><table>
<thead><tr><th>Angabe</th><th>Warum sie zählt</th></tr></thead>
<tbody>
<tr><td>Laufzeit und Optionen</td><td>zeigt, wie sicher die Miete ist</td></tr>
<tr><td>Miete mit oder ohne Umsatzsteuer</td><td>entscheidet über die Behandlung im Kaufvertrag</td></tr>
<tr><td>Wertsicherung oder Staffel</td><td>zeigt, wie sich die Miete entwickelt</td></tr>
<tr><td>Wer zahlt welche Reparaturen</td><td>bei Gewerbe oft anders als bei Wohnungen</td></tr>
<tr><td>Genehmigte Nutzung</td><td>Laden, Büro und Gastronomie sind baurechtlich nicht dasselbe</td></tr>
<tr><td>Fettabscheider, Lüftung, Kühlung</td><td>wem gehört sie, wer baut sie zurück</td></tr>
</tbody></table></div>
<p>Hängen Laden und Wohnungen an einer Heizung, legen Sie die letzte Abrechnung dazu und schreiben Sie auf, welche Zähler es gibt. Alles zusammen passt auf ein Blatt. In unserer <a href="/mieterliste-vorlage/">Mieterliste</a> gibt es dafür eine eigene Zeile je Einheit.</p>"""),
            ("Umsatzsteuer: vor dem Notartermin klären", f"""
<p>Ist der Laden mit Umsatzsteuer vermietet und wurde beim Bau oder Umbau Vorsteuer gezogen, läuft eine Frist von zehn Jahren ({USTG15A}). Ein Verkauf kann eine anteilige Rückzahlung auslösen. Führt der Käufer die Vermietung fort, gilt der Verkauf oft als Geschäftsveräußerung, und die Frist läuft beim Käufer weiter ({USTG1}). Das muss im Vertrag sauber stehen. Sprechen Sie früh mit Ihrem Steuerberater. Weitere Punkte finden Sie unter <a href="/mehrfamilienhaus-verkaufen-steuer/">Steuern beim Verkauf</a>.</p>"""),
            ("Leerer Laden: vermieten oder so verkaufen?", """
<p>Ein schnell gefundener Mieter mit kurzem Vertrag und niedriger Miete hilft selten. Er legt den Käufer fest, ohne den Wert zu heben. Steht der Laden schon leer, lassen Sie ihn leer und heizen Sie ihn im Winter. Eine Umnutzung zur Wohnung kann möglich sein, braucht aber eine Genehmigung. Diese Prüfung können Sie dem Käufer überlassen.</p>"""),
            ("Wo wir solche Häuser suchen", """
<p>In Köln stehen sie an fast jeder Veedelsstraße, in Frechen rund um die Hauptstraße, in Hürth in den alten Ortskernen. Mehr zu den Orten lesen Sie unter <a href="/mehrfamilienhaus-verkaufen-koeln/">Köln</a>, <a href="/mehrfamilienhaus-verkaufen-frechen/">Frechen</a> und <a href="/mehrfamilienhaus-verkaufen-huerth/">Hürth</a>.</p>"""),
        ],
        faq=[
            ("Wer kauft Wohn- und Geschäftshäuser in Köln?", "Immo Cousins kauft Wohn- und Geschäftshäuser ab 3 Wohneinheiten in Köln, Hürth, Frechen und bis 10 km Umland, wenn das Wohnen überwiegt. Käufer ist die Heimkauf CGN GmbH."),
            ("Kann ich ein Haus mit leerem Ladenlokal verkaufen?", "Ja. Der Laden fließt mit einer vorsichtigen Miete in die Rechnung ein, die Wohnungen werden normal bewertet."),
            ("Haben Gewerbemieter ein Vorkaufsrecht?", "Kraft Gesetzes nicht. Es kann aber im Mietvertrag vereinbart oder im Grundbuch eingetragen sein. Schauen Sie dort nach."),
            ("Kaufen Sie auch Häuser mit Gastronomie?", "Wir schauen sie uns an, wenn darüber mindestens 3 Wohnungen liegen und das Wohnen überwiegt."),
        ],
        verwandt=["mehrfamilienhaus-verkaufen-koeln", "mehrfamilienhaus-verkaufen-frechen", "mehrfamilienhaus-verkaufen-steuer"],
        recht=True,
    ),
    # ------------------------------------------------------------------
    dict(
        slug="milieuschutz-koeln-hausverkauf",
        kurz="Milieuschutz in Köln",
        suchwort="milieuschutz köln",
        title="Milieuschutz Köln: Haus verkaufen, was gilt? | Immo Cousins",
        desc="Milieuschutz in Köln: Welche Gebiete betroffen sind, was Sie genehmigen lassen müssen und wie der Verkauf eines Mehrfamilienhauses dort abläuft.",
        kicker="Ratgeber Köln",
        h1="Milieuschutz in Köln: Was gilt, wenn Sie Ihr Haus verkaufen",
        lead="Auch im Milieuschutzgebiet dürfen Sie Ihr Mehrfamilienhaus verkaufen. Genehmigen lassen müssen Sie Umbau, Abriss und Nutzungsänderung, nicht den Verkauf selbst. Die Stadt kann aber ein Vorkaufsrecht haben. In Köln gilt eine Soziale Erhaltungssatzung in vier Gebieten.",
        fakten=[
            ("Gebiete", "Severinsviertel, Mülheim Süd-West, Ehrenfeld Ost, Kalk Mitte"),
            ("Fachwort", "Soziale Erhaltungssatzung"),
            ("Genehmigung nötig", "Umbau, Abriss, Nutzungsänderung"),
            ("Verkauf", "erlaubt, Vorkaufsrecht wird geprüft"),
            ("Reform beschlossen", "Vorkaufsrecht wird gestärkt, kann ab Januar 2027 gelten"),
        ],
        teile=[
            ("Diese vier Gebiete gibt es", """
<div class="tab"><table>
<thead><tr><th>Gebiet</th><th>Rheinseite</th><th>Hinweis</th></tr></thead>
<tbody>
<tr><td>Severinsviertel</td><td>links</td><td>Satzung in Kraft</td></tr>
<tr><td>Ehrenfeld Ost</td><td>links</td><td>Satzung in Kraft</td></tr>
<tr><td>Mülheim Süd-West</td><td>rechts</td><td>Satzung in Kraft</td></tr>
<tr><td>Kalk Mitte</td><td>rechts</td><td>vom Rat am 8. Oktober 2026 beschlossen</td></tr>
</tbody></table></div>
<p>Wie viele größere Wohnhäuser es in diesen Lagen gibt, zeigt die Übersicht der <a href="/mehrfamilienhaus-verkaufen-koeln-stadtteile/">Kölner Stadtteile</a>. Die Grenzen laufen teils mitten durch eine Straße. Ob Ihre Hausnummer dazugehört, sagt Ihnen die Stadt. Die Karten finden Sie auf der """ + STADT_MILIEU + """. Speichern Sie den Ausschnitt mit Datum, denn die Gebiete können sich ändern.</p>"""),
            ("Was Sie genehmigen lassen müssen", f"""
<p>Grundlage ist {BAUGB172}. In den Gebieten brauchen Rückbau, bauliche Änderung und Nutzungsänderung von Wohnraum eine Genehmigung der Stadt. Das gilt auch, wenn die Arbeit nach der Bauordnung sonst frei wäre, und auch bei leeren oder selbst genutzten Wohnungen.</p>
<ul class="haken">
<li><b>Meist genehmigt:</b> Arbeiten, die eine Wohnung auf den üblichen, zeitgemäßen Stand bringen oder die gesetzlichen Mindestanforderungen an die Energie erfüllen.</li>
<li><b>Genau geprüft:</b> alles, was darüber hinausgeht und die Miete stark erhöhen kann, etwa das Zusammenlegen von Wohnungen.</li>
<li><b>Ohne Genehmigung:</b> reine Instandhaltung, zum Beispiel eine Reparatur.</li>
<li><b>Vorher fragen:</b> wenn Sie das Haus in Eigentumswohnungen aufteilen möchten.</li>
</ul>"""),
            ("Vorkaufsrecht der Stadt: der aktuelle Stand", f"""
<p>Im Milieuschutzgebiet kann die Gemeinde ein Vorkaufsrecht haben ({BAUGB24}). Seit einem Urteil des Bundesverwaltungsgerichts von 2021 war es kaum noch nutzbar, wenn das Haus normal bewohnt und in Ordnung war.</p>
<p>Das ändert sich gerade. Bundestag und Bundesrat haben im Dezember 2026 eine Reform des Baugesetzbuchs beschlossen, die am 1. Januar 2027 in Kraft treten kann. Danach dürfen Gemeinden wieder eingreifen, wenn die Pläne des Käufers die Bewohner erkennbar verdrängen würden. Für Sie als Verkäufer heißt das: Es zählt stärker als bisher, wer kauft und was er vorhat. Fristen und Ablauf erklärt der Beitrag <a href="/aktuelles/vorkaufsrecht-milieuschutz-2027/">Vorkaufsrecht im Milieuschutz</a>.</p>"""),
            ("So läuft der Verkauf im Milieuschutzgebiet", """
<ol class="schritte">
<li><b>Vorab prüfen.</b> Liegt das Haus im Gebiet, und gab es Umbauten ohne Genehmigung?</li>
<li><b>Vertrag beurkunden.</b> Der Verkauf braucht keine Erlaubnis der Stadt.</li>
<li><b>Erklärung der Stadt.</b> Der Notar fragt an, ob sie ihr Vorkaufsrecht nutzt. Das ist bei jedem Hausverkauf üblich.</li>
<li><b>Kaufpreis und Übergabe.</b> Gezahlt wird, wenn die Erklärung vorliegt und die übrigen Bedingungen erfüllt sind.</li>
</ol>
<p>Nutzt die Stadt ihr Recht, verkaufen Sie an sie. In der Regel gilt der vereinbarte Preis. Liegt er deutlich über dem Verkehrswert, kann die Stadt weniger zahlen.</p>"""),
            ("Drückt Milieuschutz den Preis?", """
<p>Er verändert die Rechnung. Wer auf Luxussanierung setzt, zahlt weniger. Wer ein Haus instand hält und vermietet, den stört die Satzung kaum. Wir rechnen sie von Anfang an ein. Wie Käufer überhaupt auf ihren Preis kommen, zeigt die Seite <a href="/mehrfamilienhaus-wert-berechnen/">Wert berechnen</a>. Allgemeines zum Verkauf in der Stadt steht unter <a href="/mehrfamilienhaus-verkaufen-koeln/">Mehrfamilienhaus in Köln verkaufen</a>.</p>"""),
        ],
        faq=[
            ("Welche Milieuschutzgebiete gibt es in Köln?", "Severinsviertel, Mülheim Süd-West, Ehrenfeld Ost und Kalk Mitte. Kalk Mitte hat der Rat am 8. Oktober 2026 beschlossen."),
            ("Darf ich ein Haus im Milieuschutzgebiet verkaufen?", "Ja. Der Verkauf selbst braucht keine Genehmigung. Die Stadt kann aber ein Vorkaufsrecht haben, das der Notar abfragt."),
            ("Schützt der Milieuschutz einzelne Mieter?", "Nein. Er schützt die Zusammensetzung der Bewohner im Gebiet. Einzelne Mieter schützt das Mietrecht."),
            ("Kauft Immo Cousins im Milieuschutzgebiet?", "Ja, ab 3 Wohneinheiten. Die Auflagen rechnen wir vor dem Angebot ein."),
        ],
        verwandt=["mehrfamilienhaus-verkaufen-koeln", "mehrfamilienhaus-verkaufen-vermietet", "mehrfamilienhaus-wert-berechnen"],
        recht=True,
    ),
    # ------------------------------------------------------------------
    dict(
        slug="mieterliste-vorlage",
        kurz="Mieterliste als Vorlage",
        suchwort="mieterliste vorlage",
        title="Mieterliste Vorlage: Excel und PDF kostenlos | Immo Cousins",
        desc="Mieterliste als kostenlose Vorlage für Excel und als PDF: für Verkauf, Bank und Verwaltung. Rechnet Summen und Miete je m² automatisch aus.",
        kicker="Kostenlose Vorlage",
        h1="Mieterliste: Vorlage für Excel und als PDF",
        lead="Eine Mieterliste zeigt auf einem Blatt, welche Wohnung wie groß ist und was sie einbringt. Käufer und Banken fragen danach. Unsere Vorlage ist kostenlos, ohne Anmeldung und rechnet Summen, Miete je Quadratmeter und Leerstand selbst aus.",
        fakten=[
            ("Formate", "Excel und PDF"),
            ("Platz für", "30 Einheiten, Wohnen und Gewerbe"),
            ("Rechnet aus", "Summen, €/m², Jahreskaltmiete, Leerstand"),
            ("Kosten", "keine, ohne Anmeldung"),
            ("Datenschutz", "Spalte für Namen fehlt mit Absicht"),
        ],
        teile=[
            ("Vorlage herunterladen", """
<div class="tun laden">
<a class="btn btn-gold" href="/mieterliste-vorlage/mieterliste-vorlage.xlsx" download>Excel herunterladen</a>
<a class="btn btn-rand" href="/mieterliste-vorlage/mieterliste-vorlage.pdf" download>PDF zum Ausdrucken</a>
</div>
<p>Die Excel-Datei läuft auch in Numbers, LibreOffice und Google Tabellen. Makros sind keine enthalten.</p>"""),
            ("So sieht eine ausgefüllte Zeile aus", """
<div class="tab"><table>
<thead><tr><th>Einheit</th><th>Art</th><th>Fläche</th><th>Kaltmiete</th><th>€/m²</th><th>Mietbeginn</th><th>Mietart</th></tr></thead>
<tbody>
<tr><td>EG links</td><td>Wohnung</td><td>62 m²</td><td>527 €</td><td>8,50 €</td><td>04/2014</td><td>normal</td></tr>
<tr><td>EG rechts</td><td>Laden</td><td>75 m²</td><td>leer</td><td></td><td></td><td></td></tr>
<tr><td>1. OG links</td><td>Wohnung</td><td>62 m²</td><td>589 €</td><td>9,50 €</td><td>09/2019</td><td>Index</td></tr>
</tbody></table></div>
<p>Das ist ein erfundenes Beispiel, damit Sie den Aufbau sehen.</p>"""),
            ("Was in eine gute Mieterliste gehört", """
<ul class="haken">
<li><b>Jede Einheit</b>, auch die leere und die selbst genutzte. Dazu Garagen und Stellplätze.</li>
<li><b>Kaltmiete getrennt</b> von den Vorauszahlungen. Aus der Warmmiete kann niemand einen Wert ableiten.</li>
<li><b>Mietbeginn und letzte Erhöhung.</b> Daran sieht man, was sich noch ändern darf.</li>
<li><b>Mietart:</b> normal, Staffel oder Index.</li>
<li><b>Kaution</b> mit Betrag und Form, denn sie geht beim Verkauf auf den Käufer über. Wie Sie das abwickeln, steht unter <a href="/mehrfamilienhaus-verkaufen-kaution/">Kaution und Übergabe</a>.</li>
<li><b>Rückstände und Streit.</b> Offen genannt schaden sie weniger als später entdeckt.</li>
</ul>"""),
            ("Diese fünf Fehler kosten Zeit", """
<ol class="schritte">
<li><b>Soll statt Ist.</b> Tragen Sie ein, was gezahlt wird. Die mögliche Miete kommt in eine eigene Spalte.</li>
<li><b>Alte Flächen.</b> Stimmen Mietvertrag und Grundriss nicht überein, schreiben Sie es dazu.</li>
<li><b>Namen im ersten Versand.</b> Mieterdaten sind personenbezogene Daten. Solange nichts entschieden ist, reichen Lage und Nummer der Wohnung.</li>
<li><b>Kein Datum.</b> Ohne Stand weiß nach zwei Monaten niemand mehr, ob die Liste gilt.</li>
<li><b>Leerstand verschwiegen.</b> Bei der Besichtigung fällt er auf.</li>
</ol>"""),
            ("Wofür Sie die Liste brauchen", """
<p>Beim Verkauf ist sie das wichtigste Blatt nach dem Grundbuchauszug. Welche Rolle die Mietverträge spielen, lesen Sie unter <a href="/mehrfamilienhaus-verkaufen-vermietet/">vermietetes Mehrfamilienhaus verkaufen</a>. Mit der Summe aus der Liste können Sie den <a href="/mehrfamilienhaus-wert-berechnen/">Wert des Hauses überschlagen</a>. Wollen Sie wissen, ob Ihr Haus zu uns passt, schauen Sie in das <a href="/ankaufsprofil/">Ankaufsprofil</a>.</p>"""),
        ],
        faq=[
            ("Was ist eine Mieterliste?", "Eine Tabelle mit allen Einheiten eines Hauses, ihrer Fläche, der Kaltmiete, den Vorauszahlungen, dem Mietbeginn und der Kaution."),
            ("Welche Mieterliste verlangt die Bank?", "Banken wollen meist jede Einheit mit Fläche, Nettokaltmiete, Nebenkosten und Mietbeginn sehen, dazu Datum und Unterschrift. Die Vorlage hat dafür Felder. Fragen Sie nach, ob Ihre Bank ein eigenes Formular nutzt."),
            ("Darf ich Mieternamen an Kaufinteressenten geben?", "In der frühen Phase sind Namen nicht nötig, und unnötige personenbezogene Daten sollten Sie nicht weitergeben. Vollständige Mietverträge bekommt der Käufer, wenn der Kauf feststeht."),
            ("Kostet die Vorlage etwas?", "Nein. Sie dürfen sie frei nutzen und anpassen."),
        ],
        verwandt=["mehrfamilienhaus-verkaufen-vermietet", "mehrfamilienhaus-wert-berechnen", "wohn-und-geschaeftshaus-verkaufen"],
    ),
    # ------------------------------------------------------------------
    dict(
        slug="mehrfamilienhaus-verkaufen-ohne-makler",
        kurz="Mehrfamilienhaus ohne Makler verkaufen",
        suchwort="mehrfamilienhaus ohne makler verkaufen",
        title="Mehrfamilienhaus ohne Makler verkaufen | Immo Cousins",
        desc="Mehrfamilienhaus ohne Makler verkaufen: der Ablauf in sechs Schritten, neun Fragen an jeden Käufer und wann ein Makler die bessere Wahl ist.",
        kicker="Ratgeber für Eigentümer",
        h1="Mehrfamilienhaus ohne Makler verkaufen: So geht es sicher",
        lead="Sie dürfen Ihr Mehrfamilienhaus ohne Makler verkaufen. Den Kaufvertrag beurkundet ohnehin ein Notar. Ihre Arbeit liegt davor: Unterlagen sammeln, einen Käufer finden, der wirklich zahlen kann, und Angebote richtig vergleichen. Hier steht, wie das geht.",
        fakten=[
            ("Pflicht zum Makler", "gibt es nicht"),
            ("Pflicht zum Notar", "ja, bei jedem Hausverkauf"),
            ("Vertragsentwurf", "für private Verkäufer im Regelfall zwei Wochen vorher"),
            ("Notar und Grundbuch", "zahlt üblicherweise der Käufer"),
            ("Größtes Risiko", "ein Käufer ohne gesicherte Finanzierung"),
        ],
        teile=[
            ("Der Ablauf in sechs Schritten", f"""
<ol class="schritte">
<li><b>Zahlen zusammenstellen.</b> Mieten, Flächen, Baujahr, letzte große Arbeiten. Eine <a href="/mieterliste-vorlage/">Mieterliste</a> und die <a href="/mehrfamilienhaus-verkaufen-unterlagen/">Checkliste für die Unterlagen</a> können Sie herunterladen.</li>
<li><b>Preis einschätzen.</b> Rechnen Sie selbst nach, zum Beispiel mit unserem <a href="/mehrfamilienhaus-wert-berechnen/">Wertrechner</a>. Holen Sie dazu mindestens zwei Angebote ein.</li>
<li><b>Käufer ansprechen.</b> Öffentlich über ein Inserat oder still über einen direkten Ankäufer.</li>
<li><b>Besichtigen.</b> Erst den Käufer prüfen, dann die Mieter behelligen. Kündigen Sie Termine rechtzeitig an.</li>
<li><b>Vertragsentwurf lesen.</b> Verkaufen Sie als Privatperson an eine Firma, soll der Notar Ihnen den Entwurf im Regelfall zwei Wochen vor dem Termin schicken ({BEURKG17}). Nutzen Sie die Zeit für Fragen.</li>
<li><b>Beurkunden und übergeben.</b> Ohne Notar ist ein Hausverkauf nicht wirksam vereinbart ({BGB311B}). Schlüssel und Mieten wechseln üblicherweise erst, wenn der Kaufpreis bezahlt ist. Was Sie dann abrechnen, steht unter <a href="/mehrfamilienhaus-verkaufen-kaution/">Kaution und Übergabe</a>.</li>
</ol>"""),
            ("Neun Fragen, die Sie jedem Käufer stellen sollten", """
<p>Ein hoher Preis hilft nicht, wenn am Ende die Bank absagt. Stellen Sie allen Interessenten dieselben Fragen und schreiben Sie die Antworten auf. Auch uns dürfen Sie so prüfen.</p>
<div class="tab"><table>
<thead><tr><th>Frage</th><th>Woran Sie eine gute Antwort erkennen</th></tr></thead>
<tbody>
<tr><td>Wer unterschreibt den Kaufvertrag?</td><td>Name und Firma, nachprüfbar im Handelsregister</td></tr>
<tr><td>Kaufen Sie selbst oder vermitteln Sie?</td><td>Eine klare Antwort. Wer vermittelt, kann keine Zahlung zusagen.</td></tr>
<tr><td>Wer entscheidet noch mit?</td><td>Alle, die zustimmen müssen, sind genannt.</td></tr>
<tr><td>Wie bezahlen Sie Preis und Nebenkosten?</td><td>Eigenes Geld und Kredit sind getrennt genannt.</td></tr>
<tr><td>Hat die Bank genau dieses Haus geprüft?</td><td>Eine allgemeine Bestätigung reicht dafür nicht.</td></tr>
<tr><td>Müssen Sie vorher etwas anderes verkaufen?</td><td>Am besten nein, sonst mit Termin.</td></tr>
<tr><td>Welche Unterlagen fehlen Ihnen noch?</td><td>Eine kurze Liste statt immer neuer Wünsche</td></tr>
<tr><td>Wann passt ein Notartermin?</td><td>Ein konkreter Zeitraum</td></tr>
<tr><td>Bleibt der Preis nach der Besichtigung?</td><td>Er ändert sich nur, wenn etwas Neues auftaucht.</td></tr>
</tbody></table></div>
<p>Verlangen Sie keine Kontoauszüge und keine Ausweiskopien. Für den nächsten Schritt genügt eine Bestätigung der Bank, die sich auf Ihr Haus bezieht.</p>"""),
            ("Zwei Angebote nebeneinander legen", """
<p>Vergleichen Sie nicht nur den Preis. Diese vier Zeilen entscheiden oft mehr:</p>
<ul class="haken">
<li><b>Bedingungen.</b> Steht das Angebot unter dem Vorbehalt einer Finanzierung oder einer Genehmigung?</li>
<li><b>Tempo.</b> Wann wird beurkundet, wann gezahlt?</li>
<li><b>Zustand.</b> Wird das Haus gekauft, wie es steht, oder sollen Sie noch etwas erledigen?</li>
<li><b>Mieter.</b> Übernimmt der Käufer alle Verträge, oder verlangt er leere Wohnungen? Warum das zweite selten klug ist, steht unter <a href="/mehrfamilienhaus-verkaufen-vermietet/">vermietet verkaufen</a>.</li>
</ul>"""),
            ("Still verkaufen: so bleiben Sie Herr der Daten", """
<p>Möchten Sie nicht, dass Mieter oder Nachbarn vom Verkauf hören, legen Sie vorher zwei Dinge fest: Wer darf Unterlagen sehen, und ab wann nennen Sie die genaue Adresse? Für die erste Einschätzung reichen Stadtteil, Zahl der Wohnungen, Fläche und Jahreskaltmiete. Wohnungen bekommen Kürzel wie „1. OG links“, Namen bleiben weg.</p>"""),
            ("Wann ein Makler die bessere Wahl ist", """
<p>Ein guter Makler verdient sein Geld, wenn Sie den höchsten Preis im Wettbewerb suchen, wenn Sie weit weg wohnen oder wenn Sie keine Zeit für viele Besichtigungen haben. Fragen Sie dann nach Mehrfamilienhäusern, die er zuletzt verkauft hat. Wohnungen zu verkaufen ist ein anderes Geschäft.</p>
<p>Ein Direktverkauf passt, wenn Ihnen Ruhe, ein fester Ansprechpartner und ein schneller Abschluss wichtiger sind als ein Bieterverfahren. Wir kaufen selbst und zahlen selbst. Welche Häuser wir suchen, steht im <a href="/ankaufsprofil/">Ankaufsprofil</a>, wer dahintersteht unter <a href="/ueber-immo-cousins/">Über uns</a>.</p>"""),
        ],
        faq=[
            ("Kann ich ein Mehrfamilienhaus ohne Makler verkaufen?", "Ja. Ein Makler ist nicht vorgeschrieben. Vorgeschrieben ist nur der Notar, der den Kaufvertrag beurkundet und die Zahlung absichert."),
            ("Wer hilft mir beim Kaufvertrag, wenn kein Makler dabei ist?", "Der Notar entwirft den Vertrag und erklärt ihn beiden Seiten. Er ist neutral und vertritt keine Seite. Möchten Sie jemanden nur auf Ihrer Seite, lassen Sie den Entwurf von einem Anwalt lesen."),
            ("Wie erkenne ich einen Käufer, der wirklich zahlen kann?", "Er nennt die Firma oder Person, die unterschreibt, erklärt Eigenkapital und Kredit getrennt und legt eine Bestätigung der Bank vor, die sich auf Ihr Haus bezieht."),
            ("Was kostet mich der Verkauf ohne Makler?", "Notar, Grundbuch und Grunderwerbsteuer zahlt üblicherweise der Käufer. Bei Ihnen bleiben meist die Löschung alter Grundschulden, fehlende Unterlagen und eine mögliche Vorfälligkeitsentschädigung der Bank."),
            ("Kauft Immo Cousins direkt und ohne Provision?", "Ja. Käufer ist die Heimkauf CGN GmbH. Beim direkten Verkauf an uns zahlen Sie keine Provision."),
        ],
        verwandt=["mehrfamilienhaus-verkaufen-unterlagen", "mehrfamilienhaus-wert-berechnen", "ankaufsprofil"],
        recht=True,
    ),
    # ------------------------------------------------------------------
    dict(
        slug="mehrfamilienhaus-verkaufen-unterlagen",
        kurz="Unterlagen für den Verkauf",
        suchwort="unterlagen mehrfamilienhaus verkaufen",
        title="Mehrfamilienhaus verkaufen: Unterlagen und Checkliste",
        desc="Welche Unterlagen Sie brauchen, wenn Sie ein Mehrfamilienhaus verkaufen: Checkliste als Excel und PDF, mit zuständiger Stelle und Gebühren in Köln.",
        kicker="Kostenlose Checkliste",
        h1="Mehrfamilienhaus verkaufen: Diese Unterlagen brauchen Sie",
        lead="Für ein erstes Gespräch reichen Adresse, Zahl der Wohnungen und Jahreskaltmiete. Bis zum Notar kommen Grundbuchauszug, Pläne, Mietverträge und Energieausweis dazu. Unsere Checkliste zeigt, was wann gebraucht wird und wo Sie es bekommen.",
        fakten=[
            ("Für den Anfang", "Adresse, Wohnungen, Jahreskaltmiete"),
            ("Zur Besichtigung", "Energieausweis, Mieterliste, Grundrisse"),
            ("Für den Notar", "Grundbuch, Verträge, Kautionen"),
            ("Checkliste", "Excel und PDF, ohne Anmeldung"),
        ],
        teile=[
            ("Checkliste herunterladen", """
<div class="tun laden">
<a class="btn btn-gold" href="/mehrfamilienhaus-verkaufen-unterlagen/unterlagen-hausverkauf.xlsx" download>Excel herunterladen</a>
<a class="btn btn-rand" href="/mehrfamilienhaus-verkaufen-unterlagen/unterlagen-hausverkauf.pdf" download>PDF zum Ausdrucken</a>
</div>
<p>Die Liste hat 16 Zeilen und Platz für eigene Punkte. Für jede Unterlage gibt es ein Feld für den Stand, damit Sie sehen, was noch fehlt.</p>"""),
            ("Was wann gebraucht wird", """
<div class="tab"><table>
<thead><tr><th>Unterlage</th><th>Wo Sie sie bekommen</th><th>Wann</th></tr></thead>
<tbody>
<tr><td>Mieterliste</td><td>eigene Unterlagen oder Verwaltung</td><td>erste Prüfung</td></tr>
<tr><td>Grundrisse und Wohnflächen</td><td>Bauakte, frühere Kaufunterlagen</td><td>erste Prüfung</td></tr>
<tr><td>Energieausweis</td><td>Aussteller, Energieberatung</td><td>spätestens zur Besichtigung</td></tr>
<tr><td>Grundbuchauszug</td><td>Amtsgericht</td><td>vor dem Angebot</td></tr>
<tr><td>Flurkarte</td><td>Katasteramt</td><td>vor dem Angebot</td></tr>
<tr><td>Auskunft zu Baulasten</td><td>Bauaufsicht der Stadt oder des Kreises</td><td>vor dem Angebot</td></tr>
<tr><td>Baugenehmigungen und Pläne</td><td>Bauakte</td><td>vor dem Angebot</td></tr>
<tr><td>Rechnungen großer Arbeiten</td><td>eigene Unterlagen</td><td>vor dem Angebot</td></tr>
<tr><td>Letzte Betriebskostenabrechnung</td><td>Verwaltung</td><td>vor dem Notar</td></tr>
<tr><td>Mietverträge mit Nachträgen</td><td>eigene Unterlagen oder Verwaltung</td><td>vor dem Notar</td></tr>
<tr><td>Liste der Kautionen</td><td>Bank, Verwaltung</td><td>vor dem Notar</td></tr>
<tr><td>Restschuld und Ablösung</td><td>Ihre Bank</td><td>vor dem Notar</td></tr>
</tbody></table></div>"""),
            ("Was die Behörden in Köln verlangen", f"""
<div class="tab"><table>
<thead><tr><th>Unterlage</th><th>Gebühr</th></tr></thead>
<tbody>
<tr><td>Grundbuchauszug, einfach</td><td>10 €</td></tr>
<tr><td>Grundbuchauszug, beglaubigt</td><td>20 €</td></tr>
<tr><td>Bescheinigung: keine Baulast</td><td>30 €, online 15 €</td></tr>
<tr><td>Bescheinigung: Baulast vorhanden</td><td>50 bis 150 €</td></tr>
<tr><td>Einsicht in die Bauakte</td><td>33 € für einen Ordner, bis 100 € ab 31 Ordnern</td></tr>
</tbody></table></div>
<p>Quellen: {NRW_GRUNDBUCH} und die Seiten der Stadt Köln zu {STADT_BAULASTEN} und {STADT_BAUAKTEN}, abgerufen am 27. Dezember 2026. In anderen Städten gelten eigene Gebühren. Bestellen Sie den Grundbuchauszug direkt beim Amtsgericht. Private Portale verlangen oft deutlich mehr.</p>
<p>Fangen Sie mit der Bauakte an. Sie dauert am längsten, und mit ihr lassen sich viele andere Fragen klären.</p>"""),
            ("Energieausweis nicht vergessen", f"""
<p>Der Energieausweis muss von Gesetzes wegen spätestens bei der Besichtigung vorliegen ({GMODG80}). Ab dem 1. Januar 2027 gilt das nach dem neuen Gesetz auch für Baudenkmäler. Was sich noch ändert, steht unter <a href="/mehrfamilienhaus-verkaufen-sanierungsbeduerftig/">Verkauf mit Sanierungsstau</a>.</p>
<p>Inserieren Sie das Haus, gehören Angaben aus dem Ausweis in die Anzeige. Bei Ausweisen, die ab 2027 ausgestellt werden, sind das die Art des Ausweises, das Ausstellungsdatum, der Jahres-Primärenergiebedarf, die Energieklasse, das Baujahr und der Energieträger der Heizung. Für ältere Ausweise bleibt es bei den bisherigen Angaben, also Endenergie statt Primärenergie und ohne Datum ({BGBL226}, §§ 87 und 112). Verkaufen Sie direkt an uns, brauchen Sie keine Anzeige.</p>"""),
            ("Ordner und Dateinamen, die jeder versteht", """
<p>Legen Sie zwei Ordner an: einen mit den Originalen und einen mit den Kopien, die Sie weitergeben. In den zweiten gehören keine Namen, Telefonnummern oder Kontodaten von Mietern.</p>
<div class="tab"><table>
<thead><tr><th>Ordner</th><th>Inhalt</th></tr></thead>
<tbody>
<tr><td>01 Haus</td><td>Flurkarte, Pläne, Genehmigungen, Energieausweis</td></tr>
<tr><td>02 Grundbuch</td><td>Auszug, Baulasten, Wegerechte</td></tr>
<tr><td>03 Mieten</td><td>Mieterliste, geschwärzte Verträge, Kautionsliste</td></tr>
<tr><td>04 Kosten</td><td>Abrechnungen, Versicherung, Wartung</td></tr>
<tr><td>05 Arbeiten</td><td>Rechnungen und Fotos, nach Jahr sortiert</td></tr>
</tbody></table></div>
<p>Beim Schwärzen reicht ein schwarzer Balken in Word oder im PDF oft nicht. Der Text darunter lässt sich manchmal markieren und kopieren. Probieren Sie es aus. Am sichersten ist: ausdrucken, schwärzen, neu einscannen.</p>"""),
            ("Wenn etwas fehlt", """
<p>Alte Häuser haben selten vollständige Akten. Schreiben Sie „fehlt“ in die Liste und nicht „folgt“. Ein Käufer kann mit einer ehrlichen Lücke rechnen, mit einer Überraschung beim Notar nicht. Bei uns können Sie auch ohne vollständige Unterlagen anfragen. Was wir für die erste Antwort brauchen, steht im <a href="/ankaufsprofil/">Ankaufsprofil</a>. Wie es danach weitergeht, lesen Sie unter <a href="/mehrfamilienhaus-verkaufen-ohne-makler/">ohne Makler verkaufen</a>.</p>"""),
        ],
        faq=[
            ("Welche Unterlagen brauche ich, um ein Mehrfamilienhaus zu verkaufen?", "Grundbuchauszug, Flurkarte, Grundrisse mit Wohnflächen, Baugenehmigungen, Energieausweis, Mieterliste, Mietverträge, Kautionsliste, die letzte Betriebskostenabrechnung und Rechnungen großer Arbeiten. Für ein erstes Gespräch reichen Adresse, Zahl der Wohnungen und Jahreskaltmiete."),
            ("Was kostet ein Grundbuchauszug?", "Der einfache Auszug kostet beim Amtsgericht 10 €, der beglaubigte 20 €."),
            ("Muss ich dem Käufer die Mietverträge zeigen?", "Für die erste Prüfung reicht eine Mieterliste ohne Namen. Die Verträge selbst braucht der Käufer vor dem Notartermin, am besten geschwärzt, soweit Angaben für den Kauf nicht nötig sind."),
            ("Kann ich ohne Baugenehmigung verkaufen?", "Fehlt nur das Papier, hilft oft die Bauakte. Wurde eine Wohnung nie genehmigt, müssen Sie das dem Käufer sagen. Verkaufen können Sie trotzdem, der Preis berücksichtigt dann das Risiko."),
        ],
        verwandt=["mieterliste-vorlage", "mehrfamilienhaus-verkaufen-ohne-makler", "mehrfamilienhaus-verkaufen-kaution"],
        recht=True,
    ),
    # ------------------------------------------------------------------
    dict(
        slug="mehrfamilienhaus-verkaufen-kaution",
        kurz="Kaution und Übergabe beim Verkauf",
        suchwort="mietkaution eigentümerwechsel",
        title="Mietkaution beim Eigentümerwechsel, mit Rechner | Immo Cousins",
        desc="Mietkaution beim Eigentümerwechsel: wer haftet, wie Sie die Beträge übergeben und wie Sie Miete und Nebenkosten im Verkaufsmonat aufteilen. Mit Rechner.",
        kicker="Ratgeber mit Rechner",
        h1="Mietkaution beim Eigentümer&shy;wechsel: So übergeben Sie ein vermietetes Haus",
        lead="Verkaufen Sie ein vermietetes Haus, gehen die Kautionen auf den Käufer über. Bekommt ein Mieter sein Geld vom Käufer später nicht zurück, haften Sie als früherer Vermieter weiter. Eine saubere Übergabe hält dieses Risiko klein. Der Rechner teilt Miete und Nebenkosten im Monat des Verkaufs auf.",
        fakten=[
            ("Kaution", "geht auf den Käufer über"),
            ("Ihre Haftung", "bleibt, wenn der Käufer nicht zurückzahlt"),
            ("Zinsen", "gehören dem Mieter"),
            ("Miete im Verkaufsmonat", "wird ab dem Stichtag geteilt"),
            ("Mieter", "müssen keine neue Kaution zahlen"),
        ],
        skript="uebergabe.js",
        teile=[
            ("Rechner: Wer zahlt wem was im Verkaufsmonat?", """
<form class="rechner" id="uebergabeRechner" novalidate>
<div class="felder">
<label>Erster Tag des Käufers<span><input id="uTag" type="date" value="2027-04-16" autocomplete="off"></span></label>
<label>Kaltmieten des Monats, an Sie gezahlt<span><input id="uMiete" inputmode="decimal" value="4.000" autocomplete="off"><i>€</i></span></label>
<label>Vorauszahlungen für Nebenkosten, an Sie gezahlt<span><input id="uVoraus" inputmode="decimal" value="1.000" autocomplete="off"><i>€</i></span></label>
<label>Hauskosten für den Monat, von Ihnen bezahlt<span><input id="uKosten" inputmode="decimal" value="600" autocomplete="off"><i>€</i></span></label>
</div>
<output class="ergebnis" id="uErgebnis" for="uTag uMiete uVoraus uKosten" aria-live="polite">
<span class="gross"><small id="uWer">Sie zahlen an den Käufer</small><b id="uSumme">2.200,00 €</b></span>
<span><small>Tage des Käufers</small><b id="uTage">15 von 30</b></span>
<span><small>Anteil an Mieten und Vorauszahlungen</small><b id="uEin">2.500,00 €</b></span>
<span><small>Anteil an den Kosten</small><b id="uAus">300,00 €</b></span>
</output>
</form>
<p>Die Startwerte sind frei gewählt. Der Rechner teilt nach Tagen und gilt nur, wenn Ihr Kaufvertrag das auch so vorsieht. Viele Verträge nehmen den Monatsersten als Stichtag, dann entfällt das Teilen. Kautionen werden immer getrennt übergeben. Ihre Eingaben bleiben im Browser.</p>"""),
            ("Wer haftet für die Kaution nach dem Verkauf?", f"""
<p>Mit dem Eigentum gehen auch die Rechte und Pflichten aus der Kaution auf den Käufer über ({BGB566A}). Der Mieter muss nicht noch einmal zahlen. Endet das Mietverhältnis Jahre später und kann der Käufer die Kaution nicht zurückgeben, darf der Mieter sich an Sie wenden.</p>
<p>Deshalb lohnt sich Sorgfalt an zwei Stellen: Übergeben Sie jeden Betrag nachweisbar, und achten Sie darauf, wer Ihr Käufer ist. Welche Fragen Sie ihm stellen sollten, steht unter <a href="/mehrfamilienhaus-verkaufen-ohne-makler/">ohne Makler verkaufen</a>.</p>"""),
            ("Vereinbart ist nicht gleich gezahlt", f"""
<p>In den Kaufvertrag gehört der Betrag, der wirklich da ist, nicht der aus dem Mietvertrag. Ein Mieter darf die Kaution in drei Raten zahlen, und die Zinsen stehen ihm zu und erhöhen die Sicherheit ({BGB551}). Ein erfundenes Beispiel:</p>
<div class="tab"><table>
<thead><tr><th>Wohnung</th><th>Vereinbart</th><th>Gezahlt</th><th>Mit Zinsen</th></tr></thead>
<tbody>
<tr><td>1. OG links</td><td>2.400 €</td><td>2.400 €</td><td>2.436 €</td></tr>
<tr><td>2. OG rechts</td><td>1.800 €</td><td>1.200 €</td><td>1.200 €</td></tr>
<tr><td><b>Summe</b></td><td>4.200 €</td><td>3.600 €</td><td><b>3.636 €</b></td></tr>
</tbody></table></div>
<p>Zu übergeben sind 3.636 €. Die zweite Wohnung ist neu vermietet, dort steht die letzte Rate noch aus. Sie geht später direkt an den Käufer. Wer nur die Mietverträge abschreibt, überweist hier 564 € zu viel.</p>
<p>Bürgschaften und Sparbücher führen Sie getrennt auf. Hier wechselt kein Geld, sondern eine Urkunde.</p>"""),
            ("Zwei Daten, die oft verwechselt werden", f"""
<ul class="haken">
<li><b>Der Stichtag im Kaufvertrag.</b> Ab der Übergabe stehen dem Käufer die Mieten zu, und er trägt die laufenden Kosten ({BGB446}). Meist ist das der Tag der Kaufpreiszahlung oder der nächste Monatserste.</li>
<li><b>Die Umschreibung im Grundbuch.</b> Erst dann wird der Käufer rechtlich Vermieter ({BGB566}). Das dauert oft einige Wochen länger.</li>
</ul>
<p>Für die Zeit dazwischen bekommt der Käufer meist eine Vollmacht von Ihnen, damit er mit den Mietern sprechen kann. Das regelt der Kaufvertrag. Mehr zu den Mietverträgen steht unter <a href="/mehrfamilienhaus-verkaufen-vermietet/">vermietetes Mehrfamilienhaus verkaufen</a>.</p>"""),
            ("Brief an die Mieter: Vorlage", """
<p>Schreiben Sie gemeinsam mit dem Käufer. So wissen die Mieter, dass die neue Kontonummer echt ist. Verschicken Sie den Brief erst, wenn der Termin feststeht.</p>
<div class="mail"><p>Guten Tag [Name],</p><p>das Haus [Adresse] ist verkauft. Ab dem [Datum] erhält [Name und Anschrift des Käufers] die Miete. Ihr Mietvertrag läuft unverändert weiter, Ihre Kaution über [Betrag] haben wir übergeben.</p><p>Bitte überweisen Sie die Miete ab [Monat] auf dieses Konto: [Kontoinhaber, IBAN].</p><p>Sind Sie unsicher, ob dieser Brief echt ist? Rufen Sie uns unter der Nummer an, die Sie schon kennen. Nutzen Sie keine neue Nummer aus einem Brief oder einer E-Mail.</p><p>Freundliche Grüße<br>[Unterschrift bisheriger Eigentümer] [Unterschrift Käufer]</p></div>"""),
            ("Das gehört ins Übergabeprotokoll", """
<ul class="haken">
<li><b>Schlüssel</b> für Haustür, Keller, Heizung, Dach und leere Wohnungen, mit Anzahl.</li>
<li><b>Zählerstände</b> von Strom, Gas und Wasser mit Zählernummer, dazu der Ölstand.</li>
<li><b>Kautionen</b> je Wohnung mit Betrag, Form und Datum der Übergabe.</li>
<li><b>Verträge</b> für Versicherung, Wartung, Reinigung und Hausverwaltung.</li>
<li><b>Mietrückstände</b> mit der Regelung, wer sie bekommt.</li>
<li><b>Unterlagen</b>, die noch fehlen, mit einem Termin. Dabei hilft unsere <a href="/mehrfamilienhaus-verkaufen-unterlagen/">Checkliste</a>.</li>
</ul>
<p>Die Betriebskosten rechnet am Jahresende einer für alle ab. Legen Sie im Vertrag fest, wer das ist und wie Sie untereinander ausgleichen.</p>"""),
        ],
        faq=[
            ("Was passiert mit der Mietkaution beim Eigentümerwechsel?", "Sie geht mit allen Rechten und Pflichten auf den Käufer über. Der Mieter zahlt keine zweite Kaution."),
            ("Haftet der alte Vermieter noch für die Kaution?", "Ja, wenn der Mieter sie am Ende des Mietverhältnisses vom Käufer nicht zurückbekommt."),
            ("Wem steht die Miete im Monat des Verkaufs zu?", "Das bestimmt der Stichtag im Kaufvertrag. Ab diesem Tag gehört die Miete dem Käufer. Liegt er mitten im Monat, wird meist nach Tagen geteilt."),
            ("Muss der Verkäufer die Kaution auszahlen oder überweisen?", "Üblich ist, dass die Beträge samt Zinsen an den Käufer überwiesen oder mit dem Kaufpreis verrechnet werden. Wichtig ist der Nachweis für jede Wohnung."),
        ],
        verwandt=["mehrfamilienhaus-verkaufen-vermietet", "mehrfamilienhaus-verkaufen-unterlagen", "mieterliste-vorlage"],
        recht=True,
    ),
]
