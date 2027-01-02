"""Beiträge unter /aktuelles/ (Nachrichten für Eigentümer und Käufer von Mehrfamilienhäusern).

Regeln: jede Zahl mit Quelle und Stand, Rechtsaussagen am Gesetzestext geprüft,
Rechenbeispiele als frei gewählt gekennzeichnet, Fotos mit Urheber und Lizenz.
Neueste Beiträge stehen oben. "stand" ändern, sobald ein Text überarbeitet wird.
"""

SPEKKING = ('Foto: © <a href="https://commons.wikimedia.org/wiki/File:Ballonfahrt_%C3%BCber_K%C3%B6ln_-_Severinstra%C3%9Fe,_St_Severin-RS-4035.jpg" rel="noopener" target="_blank">Raimond Spekking</a> / '
            '<a href="https://creativecommons.org/licenses/by-sa/4.0/deed.de" rel="noopener" target="_blank">CC BY-SA 4.0</a> (via Wikimedia Commons), zugeschnitten')

FRANKENBEER = ('Foto: © <a href="https://commons.wikimedia.org/wiki/File:Radiator_with_thermostat_and_heat_cost_allocator.jpg" rel="noopener" target="_blank">FrankenBeer</a> / '
               '<a href="https://creativecommons.org/licenses/by-sa/4.0/deed.de" rel="noopener" target="_blank">CC BY-SA 4.0</a> (via Wikimedia Commons), zugeschnitten')


def q(adresse, name):
    return f'<a href="{adresse}" rel="noopener" target="_blank">{name}</a>'


def balken(titel, zeilen, fuss, groesste):
    """Waagerechte Balken, jeder Wert steht als Text daneben."""
    reihen = "".join(f'<div><dt>{name}</dt><dd><i style="width:{wert / groesste * 100:.1f}%"></i><b>{text}</b></dd></div>' for name, wert, text in zeilen)
    return f'\n<figure class="grafik"><figcaption>{titel}</figcaption><dl class="balken">{reihen}</dl><p class="quelle">{fuss}</p></figure>'


def saeulen(titel, zeilen, fuss, groesste):
    reihen = "".join(f'<div{" class=jetzt" if i == len(zeilen) - 1 else ""}><dd><b>{text}</b><i style="height:{wert / groesste * 150:.0f}px"></i></dd><dt>{name}</dt></div>' for i, (name, wert, text) in enumerate(zeilen))
    return f'\n<figure class="grafik"><figcaption>{titel}</figcaption><dl class="saeulen">{reihen}</dl><p class="quelle">{fuss}</p></figure>'


BEITRAEGE = [
    dict(
        slug="aktuelles/fernablesung-heizung-mehrfamilienhaus-2026",
        kurz="Fernablesung im Mehrfamilienhaus: Was nach dem Stichtag gilt",
        suchwort="fernablesung heizung mehrfamilienhaus",
        title="Fernablesung der Heizung: Was ab 2027 gilt | Immo Cousins",
        desc="Fernablesung der Heizung im Mehrfamilienhaus: Stichtag 31. Dezember 2026, Ausnahmen, 3 % Kürzung durch Mieter und was beim Verkauf zählt.",
        teaser="Alte Zähler müssen ersetzt oder nachgerüstet sein. Wer das versäumt, bekommt weniger Heizkosten erstattet. So prüfen Sie Ihr Haus.",
        rubrik="Vermieten", datum="2026-12-31", stand="2026-12-31", minuten=3,
        h1="Fernablesung im Mehrfamilienhaus: Was nach dem 31. Dezember 2026 gilt",
        lead="Zähler für Heizung und Warmwasser müssen sich ablesen lassen, ohne dass jemand die Wohnung betritt. Für ältere Geräte ist der 31. Dezember 2026 der Stichtag. Fehlt die Technik danach noch, dürfen Mieter ihren Anteil an den Heizkosten kürzen.",
        bild=("/aktuelles/bilder/heizkostenverteiler", (1600, 900), "Weißer Heizkörper mit Thermostat und einem kleinen Heizkostenverteiler", "Symbolbild: Heizkörper mit Thermostat und Heizkostenverteiler. " + FRANKENBEER),
        og="/aktuelles/bilder/fernablesung-og.jpg",
        kern=[
            "Stichtag für alte Geräte ist der 31. Dezember 2026.",
            "Ohne fernablesbare Geräte darf der Mieter seinen Anteil um 3 % kürzen.",
            "Mit fernablesbaren Geräten schulden Sie den Mietern jeden Monat eine Verbrauchsinformation.",
            "Beim Verkauf zählt die Geräteliste des Messdienstes, nicht der Funkempfänger im Flur.",
        ],
        teile=[
            ("Welche Geräte betroffen sind", """
<p>Es geht um Heizkostenverteiler am Heizkörper, Wärmezähler und Warmwasserzähler. Waren sie bis zum 1. Dezember 2021 eingebaut und müssen noch in der Wohnung abgelesen werden, sind sie bis zum Stichtag nachzurüsten oder auszutauschen. Das gilt auch, wenn später nur ein einzelnes altes Gerät ersetzt wurde.</p>
<p>Die Verordnung kennt Ausnahmen: Die Umrüstung ist im Einzelfall technisch nicht möglich, der Aufwand ist unangemessen oder sie wäre aus anderen Gründen eine unbillige Härte. Halten Sie die Begründung für Ihr Haus schriftlich fest. In einem Haus mit höchstens zwei Wohnungen, von denen Sie eine selbst bewohnen, können Sie mit dem Mieter etwas anderes vereinbaren.</p>"""),
            ("Darf der Mieter die Heizkosten kürzen?", """
<p>Ja, um 3 %, wenn die fernablesbaren Geräte entgegen der Pflicht fehlen. Dasselbe gilt, wenn die Verbrauchsinformation fehlt oder unvollständig ist. Gekürzt wird der Anteil des Mieters an den Kosten für Heizung und Warmwasser. Die Differenz bleibt bei Ihnen.</p>
<div class="tab"><table>
<thead><tr><th>Rechenbeispiel, Zahlen frei gewählt</th><th>Im&nbsp;Jahr</th></tr></thead>
<tbody>
<tr><td>Anteil einer Wohnung an den Heizkosten</td><td>1.200&nbsp;€</td></tr>
<tr><td>Kürzung um 3 %</td><td>36&nbsp;€</td></tr>
<tr><td><b>Haus mit acht solchen Wohnungen</b></td><td><b>288&nbsp;€</b></td></tr>
</tbody></table></div>
<p>Wird gar nicht nach Verbrauch abgerechnet, obwohl das Pflicht ist, sind es 15 %. Zwischen einem einzelnen Wohnungseigentümer und seiner Gemeinschaft gelten diese Kürzungen nicht.</p>"""),
            ("Was Sie jeden Monat mitteilen", """
<p>Sind die Geräte fernablesbar, bekommt jeder Mieter monatlich diese Angaben:</p>
<ul class="haken">
<li>seinen Verbrauch im letzten Monat in Kilowattstunden,</li>
<li>den Vergleich mit dem Vormonat und dem gleichen Monat des Vorjahres, soweit es die Daten gibt,</li>
<li>den Vergleich mit einem Durchschnittsnutzer.</li>
</ul>
<p>Oft übernimmt das der Messdienst. Fragen Sie nach, ob die Leistung im Vertrag steht und ob sie wirklich läuft.</p>"""),
            ("So prüfen Sie Ihr Haus", """
<ol class="schritte">
<li><b>Geräteliste anfordern.</b> Je Wohnung sollten Geräteart, Einbaujahr und Fernablesung darinstehen. Mieternamen braucht die Liste nicht.</li>
<li><b>Heizung und Warmwasser getrennt ansehen.</b> Die Heizkörper können umgerüstet sein, während im Bad noch ein alter Zähler hängt.</li>
<li><b>Offene Wohnungen klären.</b> „Austausch beauftragt“ heißt nicht erledigt. Im Montagebericht steht, wo niemand geöffnet hat.</li>
</ol>"""),
            ("Was beim Verkauf zählt", """
<p>Drei Unterlagen beantworten die meisten Fragen: die Geräteliste, der Vertrag mit dem Messdienst und die letzte Abrechnung. Klären Sie mit dem Käufer, wer ab der Übergabe die monatliche Information verschickt. Ein fehlendes Gerät verhindert keinen Verkauf. Es gehört aber offen auf den Tisch, damit beide mit denselben Kosten rechnen. Was sonst in die Mappe gehört, steht unter <a href="/mehrfamilienhaus-verkaufen-unterlagen/">Unterlagen für den Verkauf</a>.</p>"""),
        ],
        quellen=[
            q("https://www.gesetze-im-internet.de/heizkostenv/__5.html", "Heizkostenverordnung, § 5") + " (Geräte, Stichtag, Ausnahmen)",
            q("https://www.gesetze-im-internet.de/heizkostenv/__6a.html", "Heizkostenverordnung, § 6a") + " (monatliche Verbrauchsinformation)",
            q("https://www.gesetze-im-internet.de/heizkostenv/__12.html", "Heizkostenverordnung, § 12") + " (Kürzung um 3 % und 15 %)",
            q("https://www.gesetze-im-internet.de/heizkostenv/__2.html", "Heizkostenverordnung, § 2") + " (Haus mit zwei Wohnungen), alle abgerufen am 30. Dezember 2026",
        ],
        recht=True,
        link_folgt=True,  # Link aus dem Unterlagen-Ratgeber kommt mit dem nächsten freigegebenen Stand
        verwandt=["mehrfamilienhaus-verkaufen-unterlagen", "mehrfamilienhaus-verkaufen-vermietet", "mieterliste-vorlage"],
    ),
    dict(
        slug="aktuelles/vorkaufsrecht-milieuschutz-2027",
        kurz="Vorkaufsrecht im Milieuschutz: Was sich 2027 ändert",
        suchwort="vorkaufsrecht milieuschutz 2027",
        title="Vorkaufsrecht im Milieuschutz: Neu ab 2027 | Immo Cousins",
        desc="Vorkaufsrecht im Milieuschutz 2027: Was die Reform des Baugesetzbuchs für Eigentümer von Mehrfamilienhäusern in Köln bedeutet, mit Ablauf und Fristen.",
        teaser="Städte dürfen im Milieuschutzgebiet bald wieder häufiger zugreifen. Was das beim Verkauf in Köln bedeutet.",
        rubrik="Recht", datum="2026-12-25", stand="2026-12-25", minuten=3,
        h1="Vorkaufsrecht im Milieuschutz: Was sich 2027 für Eigentümer ändert",
        lead="Bundestag und Bundesrat haben das Baugesetzbuch reformiert. Städte können damit in Milieuschutzgebieten ihr Vorkaufsrecht wieder häufiger nutzen. Wer dort ein Mehrfamilienhaus verkauft, sollte den Ablauf kennen.",
        bild=("/aktuelles/bilder/severinsviertel", (1600, 900), "Blick über das Kölner Severinsviertel mit St. Severin, im Hintergrund der Dom", "Severinsviertel in Köln, eines der vier Milieuschutzgebiete. " + SPEKKING),
        og="/aktuelles/bilder/vorkaufsrecht-og.jpg",
        kern=[
            "Sie dürfen Ihr Haus weiter verkaufen, eine Genehmigung brauchen Sie dafür nicht.",
            "Die Stadt darf eher eingreifen, wenn der Käufer die Bewohner zu verdrängen droht.",
            "In Köln betrifft das vier Gebiete.",
            "Welche Fassung für Ihren Vertrag gilt, klärt der Notar.",
        ],
        teile=[
            ("Was beschlossen ist", f"""
<p>Der Bundestag hat die Reform am 10. Dezember 2026 beschlossen, der Bundesrat hat ihr am 18. Dezember zugestimmt. In Kraft tritt sie am Tag nach der Verkündung im Bundesgesetzblatt. Bis zur Ausgabe Nr. 426 vom 23. Dezember stand sie dort noch nicht. Zum 1. Januar 2027 kann sie also schon gelten.</p>"""),
            ("Bisher und neu im Vergleich", """
<div class="tab"><table>
<thead><tr><th>Frage</th><th>Bisher</th><th>Nach der Reform</th></tr></thead>
<tbody>
<tr><td>Wann darf die Stadt zugreifen?</td><td>Seit einem Urteil von 2021 kaum noch, wenn das Haus normal bewohnt und ohne Mängel war</td><td>Wenn Umstände des Kaufs oder erkennbare Pläne des Käufers die Bewohner im Gebiet gefährden</td></tr>
<tr><td>Kann der Käufer das abwenden?</td><td>Ja, mit einer Verpflichtung</td><td>Ja, die Stadt darf ihn höchstens 20 Jahre binden</td></tr>
<tr><td>Verkauf in der Familie?</td><td>Kein Vorkaufsrecht</td><td>Bleibt so, bei Ehegatten und nahen Verwandten</td></tr>
<tr><td>Verkauf über Firmenanteile?</td><td>Im Gesetz nicht ausdrücklich geregelt</td><td>Bis Ende 2031 möglich, wenn der Vertrag einem Hauskauf nahezu gleichkommt</td></tr>
</tbody></table></div>"""),
            ("So läuft der Verkauf ab", """
<figure class="grafik"><figcaption>Vom Notar bis zur Antwort der Stadt</figcaption>
<ol class="weg">
<li><b>Kaufvertrag</b><span>Sie und der Käufer unterschreiben beim Notar.</span></li>
<li><b>Mitteilung</b><span>Die Stadt erfährt vom Vertrag, meist über den Notar.</span></li>
<li><b>Höchstens 3 Monate</b><span>So lange darf die Stadt prüfen. Will der Käufer das Vorkaufsrecht abwenden, kann er zwei Monate mehr bekommen.</span></li>
</ol>
<ul class="ausgang">
<li><b>Stadt verzichtet</b><span>Der Verkauf läuft weiter.</span></li>
<li><b>Käufer verpflichtet sich</b><span>Er hält die Ziele der Satzung ein. Der Verkauf läuft weiter.</span></li>
<li><b>Stadt kauft</b><span>In der Regel zum vereinbarten Preis.</span></li>
</ul></figure>
<p>Liegt der vereinbarte Preis deutlich über dem Verkehrswert, kann die Stadt weniger zahlen. Sie dürfen dann vom Vertrag zurücktreten.</p>"""),
            ("Was das in Köln bedeutet", """
<p>Milieuschutz gilt im Severinsviertel, in Ehrenfeld Ost, in Mülheim Süd-West und nach dem Ratsbeschluss vom Oktober 2026 in Kalk Mitte. Ob und wie oft Köln das neue Recht nutzt, ist offen. Sicher ist: Der Käufer und seine Pläne zählen künftig mehr. Wer Luxussanierung ankündigt, macht den Verkauf unsicherer. Die Grenzen der Gebiete und die Regeln für Umbauten finden Sie unter <a href="/milieuschutz-koeln-hausverkauf/">Milieuschutz in Köln</a>.</p>"""),
            ("Drei Schritte vor dem Verkauf", """
<ol class="schritte">
<li><b>Lage prüfen.</b> Fragen Sie die Stadt, ob Ihre Hausnummer im Gebiet liegt.</li>
<li><b>Käufer fragen.</b> Was hat er mit dem Haus vor, und würde er sich gegenüber der Stadt verpflichten?</li>
<li><b>Zeit einplanen.</b> Rechnen Sie bis zur Zahlung des Kaufpreises mit bis zu drei Monaten mehr.</li>
</ol>
<p>Welche Unterlagen Käufer bei vermieteten Häusern sehen möchten, steht unter <a href="/mehrfamilienhaus-verkaufen-vermietet/">vermietetes Mehrfamilienhaus verkaufen</a>.</p>"""),
        ],
        quellen=[
            q("https://dserver.bundestag.de/btd/21/096/2109695.pdf", "Bundestag, Drucksache 21/9695") + " (§§ 24, 26, 27, 28 und 233 BauGB, Artikel 15)",
            q("https://www.haufe.de/immobilien/wirtschaft-politik/bundestag-beschliesst-novelle-des-baugesetzbuchs_84342_175786.html", "Haufe zur Zustimmung des Bundesrats"),
            q("https://www.recht.bund.de/de/bundesgesetzblatt/bgbl-1/bgbl-1_node.html", "Bundesgesetzblatt Teil I") + ", abgerufen am 25. Dezember 2026",
            q("https://www.stadt-koeln.de/service/produkte/20386/index.html", "Stadt Köln, Soziale Erhaltungssatzung"),
        ],
        recht=True,
        verwandt=["milieuschutz-koeln-hausverkauf", "mehrfamilienhaus-verkaufen-koeln", "mehrfamilienhaus-verkaufen-vermietet"],
    ),
    dict(
        slug="aktuelles/mehrfamilienhaus-preise-zinsen-2026",
        kurz="Preise und Zinsen für Mehrfamilienhäuser Ende 2026",
        suchwort="mehrfamilienhäuser preise 2026",
        title="Mehrfamilienhäuser: Preise und Zinsen Ende 2026 | Immo Cousins",
        desc="Mehrfamilienhäuser: Preise 2026 fast stabil, Mieten steigen, die EZB erhöht die Zinsen zum dritten Mal. Was das für Verkäufer und Käufer in Köln heißt.",
        teaser="Die Mieten steigen schneller als die Preise, und Kredite kosten mehr. Die Zahlen für Köln auf einen Blick.",
        rubrik="Markt", datum="2026-12-25", stand="2026-12-25", minuten=3,
        h1="Preise und Zinsen für Mehrfamilienhäuser: So steht der Markt Ende 2026",
        lead="Die Preise für Mehrfamilienhäuser bewegen sich kaum, die Mieten steigen weiter. Gleichzeitig hat die Europäische Zentralbank die Zinsen zum dritten Mal in diesem Jahr erhöht. Das verändert, wie Käufer rechnen.",
        bild=("/start/hero-koeln", (1600, 893), "Straße mit mehrstöckigen Altbauten im Abendlicht", "Symbolbild: Mietshäuser im Stil der Gründerzeit."),
        og="/aktuelles/bilder/preise-zinsen-og.png",
        kern=[
            "Mehrfamilienhäuser kosten bundesweit 0,5 % mehr als vor einem Jahr.",
            "Neue Mietverträge in Köln kosten 3,6 % mehr als vor einem Jahr.",
            "Zehnjährige Baukredite liegen bei rund 4,1 %.",
            "Ein Viertelprozent mehr Zins kostet bei 800.000 € Kredit 2.000 € im Jahr.",
        ],
        teile=[
            ("Köln: Mieten steigen schneller als Preise", balken(
                "Köln, drittes Quartal 2026 gegenüber dem Vorjahr",
                [("Neue Mietverträge", 3.6, "+3,6 %"), ("Rendite (Liegenschaftszins)", 2.2, "+2,2 %"), ("Preise für Wohnimmobilien", 1.4, "+1,4 %")],
                "Quelle: Verband deutscher Pfandbriefbanken, Stand 10. November 2026. Preise für alle Wohnimmobilien, nicht nur Mehrfamilienhäuser. Die Rendite ist die Veränderung des Index, kein Zinssatz.", 3.6) + """
<p>Gegenüber dem Vorquartal gaben die Preise in Köln sogar um 0,5 % nach. Bundesweit wurden Mehrfamilienhäuser 0,5 % teurer als vor einem Jahr, die neuen Mieten legten um 3,5 % zu. Wenn die Miete schneller wächst als der Preis, steigt die Rendite. Für Käufer ist das gut. Für Verkäufer heißt es: Ein hoher Preis muss sich aus der Miete erklären lassen.</p>"""),
            ("Die EZB hat dreimal erhöht", saeulen(
                "Einlagensatz der EZB in Prozent, gültig ab",
                [("Juni 2025", 2.0, "2,00"), ("17. Juni 2026", 2.25, "2,25"), ("16. Sept. 2026", 2.5, "2,50"), ("23. Dez. 2026", 2.75, "2,75")],
                "Quelle: Europäische Zentralbank, Beschluss vom 17. Dezember 2026.", 2.75) + """
<p>Der Leitzins ist nicht der Bauzins. Baukredite folgen eher den langfristigen Zinsen am Kapitalmarkt. Für zehn Jahre Zinsbindung nennt der Vermittler Interhyp am 25. Dezember 4,08 %. Anfang Dezember waren es noch 4,22 %.</p>"""),
            ("Was ein Viertelprozent ausmacht", """
<div class="tab"><table>
<thead><tr><th>Rechenbeispiel, Zahlen frei gewählt</th><th>Zinsen im Jahr</th></tr></thead>
<tbody>
<tr><td>Kredit 800.000 € zu 3,85 %</td><td>30.800 €</td></tr>
<tr><td>Kredit 800.000 € zu 4,10 %</td><td>32.800 €</td></tr>
<tr><td><b>Unterschied</b></td><td><b>2.000 €</b></td></tr>
</tbody></table></div>
<p>Dieses Geld fehlt dem Käufer jedes Jahr. Er gleicht es über den Preis aus oder braucht mehr Eigenkapital. Wie sich das auf Ihr Haus auswirkt, zeigt der Rechner auf der Seite <a href="/mehrfamilienhaus-wert-berechnen/">Wert berechnen</a>. Mit dem <a href="/cashflowrechner/">Cashflow-Rechner</a> sehen Käufer, was nach Kredit und Kosten übrig bleibt.</p>"""),
            ("Was Verkäufer jetzt tun können", """
<ul class="haken">
<li><b>Mieten belegen.</b> Eine saubere <a href="/mieterliste-vorlage/">Mieterliste</a> zeigt auf einen Blick, was das Haus einbringt.</li>
<li><b>Finanzierung klären.</b> Fragen Sie früh, wie der Käufer bezahlt und ob die Bank schon zugesagt hat.</li>
<li><b>Nicht auf Vermutungen warten.</b> Wohin die Zinsen gehen, weiß niemand sicher. Ob sich Behalten lohnt, klärt eine einfache <a href="/mehrfamilienhaus-verkaufen-oder-behalten/">Rechnung</a>.</li>
</ul>"""),
        ],
        quellen=[
            q("https://www.pfandbrief.de/wohnimmobilienpreis-anstieg-verliert-an-dynamik/", "Verband deutscher Pfandbriefbanken, 10. November 2026"),
            q("https://www.pfandbrief.de/wp-content/uploads/2026/11/Index-Veraenderungen_DE_Q3_2026-1.pdf", "Tabelle zum dritten Quartal 2026"),
            q("https://www.ecb.europa.eu/stats/policy_and_exchange_rates/key_ecb_interest_rates/html/index.en.html", "Europäische Zentralbank, Leitzinsen"),
            q("https://www.interhyp.de/zinsen/", "Interhyp, Bauzinsen") + ", abgerufen am 25. Dezember 2026",
        ],
        verwandt=["mehrfamilienhaus-wert-berechnen", "mehrfamilienhaus-verkaufen-oder-behalten", "ankaufsprofil"],
    ),
]
