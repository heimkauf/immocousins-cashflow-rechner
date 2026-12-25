"""Ratgeberseiten von immocousins.de: Fragen, die Eigentümer vor dem Verkauf stellen.

Gleiche Regeln wie in inhalte.py. Jede Seite bringt etwas mit, das andere nicht
haben (Rechner, Vorlage, Rechenweg). Rechenbeispiele sind immer als frei
gewählt gekennzeichnet. Gesetzesstand geprüft am 23.12.2026.
"""
from inhalte import BAUGB24, ESTG23, GII

ERBSTG13D = f'<a href="{GII}/erbstg_1974/__13d.html" rel="noopener" target="_blank">§ 13d ErbStG</a>'
USTG1 = f'<a href="{GII}/ustg_1980/__1.html" rel="noopener" target="_blank">§ 1 Abs. 1a UStG</a>'
USTG15A = f'<a href="{GII}/ustg_1980/__15a.html" rel="noopener" target="_blank">§ 15a UStG</a>'
BAUGB172 = f'<a href="{GII}/bbaug/__172.html" rel="noopener" target="_blank">§ 172 BauGB</a>'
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
<p>Wir kaufen Häuser, trotzdem raten wir nicht jedem zum Verkauf. Behalten ist meist die bessere Wahl, wenn das Haus in gutem Zustand ist, der Kredit fast abbezahlt ist und Sie mit den Mietern gut auskommen. Auch kurz vor dem Ende der Zehnjahresfrist lohnt es sich oft zu warten. Wie die Frist gerechnet wird, steht unter <a href="/mehrfamilienhaus-verkaufen-steuer/">Steuern beim Verkauf</a>.</p>"""),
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
        lead="Wer ein vermietetes Mehrfamilienhaus aus dem Privatvermögen verkauft, zahlt auf den Gewinn in der Regel keine Einkommensteuer, wenn zwischen Kauf und Verkauf mehr als zehn Jahre liegen. Innerhalb der zehn Jahre wird der Gewinn mit dem persönlichen Steuersatz besteuert.",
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
<tr><td>Vor weniger als zehn Jahren gekauft</td><td>ja, mit dem persönlichen Steuersatz</td></tr>
<tr><td>Geerbt oder geschenkt bekommen</td><td>es zählt, wann der Vorgänger gekauft hat</td></tr>
<tr><td>Haus gehört zu einem Betrieb oder einer GmbH</td><td>eigene Regeln, die Zehnjahresfrist hilft nicht</td></tr>
</tbody></table></div>"""),
            ("So wird die Zehnjahresfrist gezählt", f"""
<p>Das Gesetz spricht von privaten Veräußerungsgeschäften ({ESTG23}). Maßgeblich ist jeweils der Tag, an dem der Kaufvertrag beim Notar unterschrieben wurde. Die Eintragung im Grundbuch oder die Zahlung des Kaufpreises spielt dafür keine Rolle.</p>
<p>Ein Beispiel: Kaufvertrag am 15. März 2017. Wer am 10. März 2027 verkauft, liegt fünf Tage zu früh. Wer am 16. März 2027 unterschreibt, ist über die Frist hinaus. Wir richten uns mit dem Notartermin nach Ihrem Datum.</p>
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
<p>Davon getrennt ist die Erbschaftsteuer. Vermietete Wohngrundstücke werden dort nur mit 90 Prozent ihres Werts angesetzt ({ERBSTG13D}). Ob ein baldiger Verkauf Folgen für die Bewertung hat, fragen Sie Ihren Steuerberater. Was Erben sonst klären müssen, steht unter <a href="/mehrfamilienhaus-verkaufen-erbengemeinschaft/">geerbtes Mehrfamilienhaus verkaufen</a>.</p>"""),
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
            ("Brauche ich vor dem Verkauf ein Gutachten?", "Für den Verkauf an uns nicht. Sinnvoll ist ein Gutachten, wenn sich Erben nicht einig sind oder das Finanzamt einen Wert braucht."),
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
<p>Alles zusammen passt auf ein Blatt. In unserer <a href="/mieterliste-vorlage/">Mieterliste</a> gibt es dafür eine eigene Zeile je Einheit.</p>"""),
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
            ("Neu ab 2027", "Vorkaufsrecht der Gemeinden wird gestärkt"),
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
<p>Wie viele größere Wohnhäuser es in diesen Lagen gibt, zeigt die Übersicht der <a href="/mehrfamilienhaus-verkaufen-koeln-stadtteile/">Kölner Stadtteile</a>. Die Grenzen laufen teils mitten durch eine Straße. Ob Ihre Hausnummer dazugehört, sagt Ihnen die Stadt. Die Karten finden Sie auf der """ + STADT_MILIEU + """.</p>"""),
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
        lead="Eine Mieterliste zeigt auf einem Blatt, welche Wohnung wie groß ist und was sie einbringt. Käufer und Banken fragen immer danach. Unsere Vorlage ist kostenlos, ohne Anmeldung und rechnet Summen, Miete je Quadratmeter und Leerstand selbst aus.",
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
<li><b>Kaution</b> mit Betrag und Form, denn sie geht beim Verkauf auf den Käufer über.</li>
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
]
