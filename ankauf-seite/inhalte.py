"""Texte der Ankaufsseiten von immocousins.de.

Jede Seite steht für eine Suchabsicht und hat eigene Inhalte. Keine Texte von
anderen Webseiten übernehmen. Zahlen und Kriterien müssen zur Startseite passen
(ab 3 Einheiten, bis etwa 4 Mio. €, Köln + 10 km, Antwort in 48 Stunden).
Rechtsaussagen nur mit Quelle, geprüft am 23.12.2026.
"""

from zahlen import anteil, bestand, miete, rund

GII = "https://www.gesetze-im-internet.de"
ESTG23 = f'<a href="{GII}/estg/__23.html" rel="noopener" target="_blank">§ 23 EStG</a>'
BGB566 = f'<a href="{GII}/bgb/__566.html" rel="noopener" target="_blank">§ 566 BGB</a>'
BGB566A = f'<a href="{GII}/bgb/__566a.html" rel="noopener" target="_blank">§ 566a BGB</a>'
BGB573 = f'<a href="{GII}/bgb/__573.html" rel="noopener" target="_blank">§ 573 BGB</a>'
BGB577A = f'<a href="{GII}/bgb/__577a.html" rel="noopener" target="_blank">§ 577a BGB</a>'
BGB577 = f'<a href="{GII}/bgb/__577.html" rel="noopener" target="_blank">§ 577 BGB</a>'
BGB2042 = f'<a href="{GII}/bgb/__2042.html" rel="noopener" target="_blank">§ 2042 BGB</a>'
GMODG69 = f'<a href="{GII}/geg/__69.html" rel="noopener" target="_blank">§ 69 GModG</a>'
GMODG80 = f'<a href="{GII}/geg/__80.html" rel="noopener" target="_blank">§ 80 GModG</a>'
BGBL226 = '<a href="https://www.recht.bund.de/bgbl/1/2026/226/VO.html" rel="noopener" target="_blank">Bundesgesetzblatt 2026 I Nr. 226</a>'
BGB2040 = f'<a href="{GII}/bgb/__2040.html" rel="noopener" target="_blank">§ 2040 BGB</a>'
BAUGB24 = f'<a href="{GII}/bbaug/__24.html" rel="noopener" target="_blank">§ 24 BauGB</a>'

ECKDATEN = [
    ("Käufer", "Heimkauf CGN GmbH, Marke Immo Cousins"),
    ("Objekte", "Mehrfamilienhäuser, Wohn- und Geschäftshäuser"),
    ("Größe", "ab 3 Wohneinheiten"),
    ("Kaufpreis", "bis etwa 4 Mio. €"),
    ("Lage", "Köln, Hürth, Frechen und 10 km Umland"),
    ("Zustand", "jeder, auch mit Sanierungsstau oder Leerstand"),
    ("Antwort", "innerhalb von 48 Stunden, auch bei Absage"),
]


def eck(**neu):
    """Eckdaten mit einzelnen, seitenspezifischen Werten."""
    return [(k, neu.get(k, v)) for k, v in ECKDATEN]


SEITEN = [
    # ------------------------------------------------------------------
    dict(
        slug="ankaufsprofil",
        suchwort="ankaufsprofil mehrfamilienhäuser",
        kurz="Ankaufsprofil",
        title="Ankaufsprofil Mehrfamilienhäuser Köln | Immo Cousins",
        desc="Ankaufsprofil von Immo Cousins: Mehrfamilienhäuser und Wohn- und Geschäftshäuser ab 3 Einheiten in Köln, Hürth, Frechen und 10 km Umland, bis 4 Mio. €.",
        kicker="Ankaufsprofil",
        h1="Ankaufsprofil: Mehrfamilien&shy;häuser in Köln und Umgebung",
        lead="Immo Cousins kauft Mehrfamilienhäuser sowie Wohn- und Geschäftshäuser ab 3 Wohneinheiten in Köln, Hürth, Frechen und bis 10 km rund um Köln. Der Kaufpreis darf bis etwa 4 Mio. € gehen, der Zustand ist egal. Käufer ist die Heimkauf CGN GmbH aus Köln.",
        fakten=eck(),
        teile=[
            ("Was wir kaufen", """
<ul class="haken">
<li><b>Mehrfamilienhäuser</b> ab 3 Wohneinheiten, vermietet, teilweise leer oder komplett leer.</li>
<li><b><a href="/wohn-und-geschaeftshaus-verkaufen/">Wohn- und Geschäftshäuser</a></b>, wenn das Wohnen überwiegt. Ein Ladenlokal im Erdgeschoss ist kein Problem.</li>
<li><b>Grundstücke</b>, auf denen ein Mehrfamilienhaus steht oder gebaut werden kann.</li>
<li><b>Häuser mit Arbeit</b>: Sanierungsstau, alte Heizung, offene Feuchteschäden, ungenutztes Dachgeschoss.</li>
</ul>"""),
            ("Was nicht zu uns passt", """
<p>Einzelne Eigentumswohnungen, Einfamilienhäuser und reine Gewerbeobjekte gehören nicht in dieses Profil. Auch Häuser weit außerhalb des Kölner Umlands lehnen wir ab. Wenn Sie unsicher sind, fragen Sie kurz. Eine Absage bekommen Sie genauso schnell wie eine Zusage.</p>"""),
            ("Wo wir kaufen", """
<p>Unser Gebiet ist Köln, links- und rechtsrheinisch, dazu das Umland bis etwa 10 km. Schwerpunkte im Umland sind <a href="/mehrfamilienhaus-verkaufen-huerth/">Hürth</a> und <a href="/mehrfamilienhaus-verkaufen-frechen/">Frechen</a>. Wir kaufen auch in <a href="/mehrfamilienhaus-verkaufen-leverkusen/">Leverkusen</a>, <a href="/mehrfamilienhaus-verkaufen-bergisch-gladbach/">Bergisch Gladbach</a>, <a href="/mehrfamilienhaus-verkaufen-bruehl/">Brühl</a>, <a href="/mehrfamilienhaus-verkaufen-pulheim/">Pulheim</a>, <a href="/mehrfamilienhaus-verkaufen-kerpen/">Kerpen</a>, <a href="/mehrfamilienhaus-verkaufen-bergheim/">Bergheim</a>, <a href="/mehrfamilienhaus-verkaufen-dormagen/">Dormagen</a> und <a href="/mehrfamilienhaus-verkaufen-troisdorf/">Troisdorf</a>. Alle Orte im Vergleich stehen unter <a href="/mehrfamilienhaus-verkaufen-koeln-umland/">Kölner Umland</a>. Wir kennen die Stadt und fahren selbst zur Besichtigung.</p>"""),
            ("Welche Angaben wir für die erste Antwort brauchen", """
<div class="tab"><table>
<thead><tr><th>Angabe</th><th>Für die erste Antwort</th><th>Später zur Prüfung</th></tr></thead>
<tbody>
<tr><td>Adresse oder Lage</td><td>ja</td><td></td></tr>
<tr><td>Zahl der Wohn- und Gewerbeeinheiten</td><td>ja</td><td></td></tr>
<tr><td>Preisvorstellung</td><td>wenn vorhanden</td><td></td></tr>
<tr><td>Wohnfläche und Jahreskaltmiete</td><td>hilft</td><td>Mieterliste, Flächenberechnung</td></tr>
<tr><td>Zustand, Heizung, Leerstand</td><td>in einem Satz</td><td>Fotos, Energieausweis, Rechnungen</td></tr>
<tr><td>Grundbuchauszug, Flurkarte, Grundrisse</td><td>nein</td><td>ja</td></tr>
</tbody></table></div>
<p>Ein Exposé ist nicht nötig. Schwärzen Sie in Mieterlisten bitte die Namen, solange nichts entschieden ist. Für unsere Prüfung reichen Wohnung, Fläche, Miete und Mietbeginn. Eine fertige <a href="/mieterliste-vorlage/">Mieterliste zum Ausfüllen</a> können Sie kostenlos herunterladen. Mieten für Garagen, Stellplätze und Läden tragen Sie dort getrennt von den Wohnungen ein.</p>
<p>Verkaufen Sie zum ersten Mal selbst? Dann helfen die Seiten <a href="/mehrfamilienhaus-verkaufen-ohne-makler/">ohne Makler verkaufen</a> und <a href="/mehrfamilienhaus-verkaufen-unterlagen/">Unterlagen für den Verkauf</a>.</p>"""),
            ("Ankaufsprofil zum Kopieren", """
<div class="mail"><p><b>Käufer:</b> Heimkauf CGN GmbH, Köln (Marke Immo Cousins)<br><b>Gesucht:</b> Mehrfamilienhäuser, Wohn- und Geschäftshäuser<br><b>Größe:</b> ab 3 Wohneinheiten, Wohnen überwiegt<br><b>Kaufpreis:</b> bis etwa 4 Mio. €<br><b>Lage:</b> Köln, Hürth, Frechen, 10 km Umland<br><b>Zustand:</b> jeder, auch Sanierungsstau und Leerstand<br><b>Vermarktung:</b> Off-Market gern<br><b>Kontakt:</b> navid@immocousins.de, +49 221 29294420</p></div>
<p>Diese Zeilen dürfen Sie weiterleiten oder in Ihre Kundendatei übernehmen.</p>"""),
            ("So läuft der Ankauf", """
<ol class="schritte">
<li><b>Objekt schicken.</b> Per Formular, Mail oder Anruf.</li>
<li><b>Antwort in 48 Stunden.</b> Mit einer klaren Einschätzung und, wenn es passt, einem Besichtigungstermin.</li>
<li><b>Notar.</b> Sind wir uns einig, wird der Kaufvertrag beurkundet. Was wir zusagen, gilt.</li>
</ol>
<p>Sie vermitteln für jemanden? Alles für Makler steht auf der Seite <a href="/fuer-makler/">Off-Market-Objekte anbieten</a>.</p>"""),
        ],
        faq=[
            ("Wer kauft Mehrfamilienhäuser in Köln direkt an?", "Immo Cousins kauft Mehrfamilienhäuser in Köln direkt vom Eigentümer oder über Makler. Käufer ist die Heimkauf CGN GmbH, Pilgrimstr. 6 in 50674 Köln. Gesucht werden Häuser ab 3 Wohneinheiten bis etwa 4 Mio. € Kaufpreis."),
            ("Ab wie vielen Wohnungen kauft Immo Cousins ein Haus?", "Ab 3 Wohneinheiten. Eine Höchstzahl gibt es nicht, entscheidend sind Lage und Kaufpreis."),
            ("Kauft Immo Cousins auch Häuser mit Gewerbe?", "Ja, wenn das Wohnen überwiegt. Typisch sind ein Laden oder ein Büro im Erdgeschoss und Wohnungen darüber."),
            ("Wie schnell kommt eine Antwort?", "Innerhalb von 48 Stunden, auch wenn das Objekt nicht passt."),
        ],
        verwandt=["fuer-makler", "mehrfamilienhaus-verkaufen-koeln", "ueber-immo-cousins"],
    ),
    # ------------------------------------------------------------------
    dict(
        slug="mehrfamilienhaus-verkaufen-koeln",
        suchwort="mehrfamilienhaus verkaufen köln",
        kurz="Mehrfamilienhaus in Köln verkaufen",
        title="Mehrfamilienhaus in Köln verkaufen | Immo Cousins",
        desc="Mehrfamilienhaus oder Zinshaus in Köln direkt verkaufen: Immo Cousins kauft ab 3 Einheiten, auch vermietet oder sanierungsbedürftig. Antwort in 48 Stunden.",
        kicker="Verkaufen in Köln",
        h1="Mehrfamilienhaus in Köln verkaufen, direkt an den Käufer",
        lead="Sie können Ihr Mehrfamilienhaus in Köln direkt an uns verkaufen, ohne Inserat und ohne Besichtigungstourismus. Wir sind Navid und Nikan Chenari, bekannt als Immo Cousins, und kaufen Häuser ab 3 Einheiten links und rechts des Rheins. Eine Antwort haben Sie in 48 Stunden.",
        fakten=eck(Lage="Köln, links- und rechtsrheinisch"),
        teile=[
            ("Direkt verkaufen oder offen vermarkten?", """
<p>Beides hat seinen Platz. Wer den letzten Euro sucht und Zeit hat, ist mit einer offenen Vermarktung oft besser beraten. Wer Ruhe, Tempo und einen einzigen Ansprechpartner will, verkauft direkt.</p>
<div class="tab"><table>
<thead><tr><th></th><th>Direkt an Immo Cousins</th><th>Offene Vermarktung</th></tr></thead>
<tbody>
<tr><td>Interessenten</td><td>ein Käufer</td><td>viele, mehrere Besichtigungen</td></tr>
<tr><td>Höchstpreis</td><td>kein Bieterverfahren</td><td>Wettbewerb kann den Preis treiben</td></tr>
<tr><td>Diskretion</td><td>kein Inserat, Mieter und Nachbarn erfahren nichts aus dem Internet</td><td>Objekt ist öffentlich sichtbar</td></tr>
<tr><td>Vorbereitung</td><td>Eckdaten reichen für den Start</td><td>Exposé, Fotos, vollständige Unterlagen</td></tr>
<tr><td>Zustand</td><td>wird gekauft, wie er ist</td><td>Mängel kosten Interessenten</td></tr>
</tbody></table></div>
<p>Unser Rat: Holen Sie ruhig ein zweites Angebot ein. Ein fairer Direktkäufer hält das aus. Welche neun Fragen Sie jedem Käufer stellen sollten, auch uns, steht unter <a href="/mehrfamilienhaus-verkaufen-ohne-makler/">ohne Makler verkaufen</a>.</p>"""),
            ("Was den Wert eines Kölner Mehrfamilienhauses bestimmt", """
<ul class="haken">
<li><b>Lage im Veedel.</b> Straße, Bahnanschluss und Nachfrage nach Wohnungen wiegen am schwersten. Zahlen für alle 86 Stadtteile haben wir unter <a href="/mehrfamilienhaus-verkaufen-koeln-stadtteile/">Mehrfamilienhäuser in den Kölner Stadtteilen</a> zusammengestellt.</li>
<li><b>Mieten.</b> Entscheidend ist die Jahreskaltmiete und wie weit sie von der ortsüblichen Miete entfernt ist. Mehr dazu unter <a href="/mehrfamilienhaus-verkaufen-vermietet/">vermietet verkaufen</a>.</li>
<li><b>Zustand.</b> Dach, Fassade, Leitungen, Heizung und Fenster bestimmen, was nach dem Kauf investiert werden muss.</li>
<li><b>Reserven.</b> Leerstand, Dachgeschoss oder ein unbebauter Hof können den Preis heben, wenn sie genehmigungsfähig sind.</li>
<li><b>Rechtliches.</b> Baulasten, Wegerechte, Denkmalschutz und Genehmigungen für jede Wohnung.</li>
</ul>
<p>Eine erste Zahl bekommen Sie mit unserem <a href="/mehrfamilienhaus-wert-berechnen/">Rechner für Mehrfamilienhäuser</a>. Sind Sie noch unschlüssig, hilft die Seite <a href="/mehrfamilienhaus-verkaufen-oder-behalten/">verkaufen oder behalten</a>.</p>"""),
            ("Köln hat eine Besonderheit: Milieuschutz", f"""
<p>In Gebieten mit sozialer Erhaltungssatzung brauchen Umbau, Abriss und Nutzungsänderung eine Genehmigung der Stadt. Solche Satzungen gibt es zum Beispiel im Severinsviertel, in Mülheim Süd-West und in Ehrenfeld Ost. Für Kalk-Mitte hat der Rat im Oktober 2026 eine Satzung beschlossen. In diesen Gebieten kann die Stadt nach {BAUGB24} grundsätzlich auch ein Vorkaufsrecht haben.</p>
<p>Verkaufen dürfen Sie dort trotzdem. Der Notar holt die nötige Erklärung der Stadt ein, das gehört zum normalen Ablauf. Wir rechnen den Milieuschutz von Anfang an ein, damit der Preis nicht kurz vor dem Notartermin kippt. Welche Gebiete betroffen sind und was sich 2027 ändert, steht unter <a href="/milieuschutz-koeln-hausverkauf/">Milieuschutz in Köln</a>.</p>"""),
            ("Welche Kosten auf Verkäufer zukommen", f"""
<p>Beim direkten Verkauf an uns fällt für Sie keine Maklerprovision an. Notar, Grundbuch und Grunderwerbsteuer zahlt üblicherweise der Käufer. Bei Ihnen bleiben meist nur die Löschung alter Grundschulden und eine mögliche Vorfälligkeitsentschädigung der Bank.</p>
<p>Prüfen Sie auch die Steuer: Liegt der Kauf eines vermieteten Hauses weniger als zehn Jahre zurück, kann der Gewinn steuerpflichtig sein ({ESTG23}). Das klärt am besten Ihr Steuerberater, bevor Sie zum Notar gehen. Die Grundlagen haben wir unter <a href="/mehrfamilienhaus-verkaufen-steuer/">Steuern beim Verkauf</a> erklärt.</p>"""),
        ],
        faq=[
            ("Wie verkaufe ich mein Mehrfamilienhaus in Köln ohne Makler?", "Sie sprechen einen Direktkäufer an, zeigen das Haus, einigen sich auf den Preis und beurkunden beim Notar. Immo Cousins kauft in Köln direkt ab 3 Einheiten. Für die erste Antwort genügen Lage, Zahl der Einheiten und Ihre Preisvorstellung."),
            ("Was ist der Unterschied zwischen Mietshaus, Zinshaus und Mehrfamilienhaus?", "Für den Verkauf fast keiner. Mehrfamilienhaus beschreibt das Gebäude mit mehreren Wohnungen, Mietshaus und Zinshaus betonen, dass es vermietet ist und Einnahmen bringt. Wir kaufen alle drei, ab 3 Wohneinheiten."),
            ("Kauft Immo Cousins auch Zinshäuser und Altbauten in Köln?", "Ja. Gründerzeithäuser, Nachkriegsbauten und jüngere Zinshäuser kommen infrage, vermietet oder leer."),
            ("Kaufen Sie auch rechtsrheinisch?", "Ja, wir kaufen auf beiden Rheinseiten, zum Beispiel in Deutz oder Zündorf."),
            ("Erfahren meine Mieter vom Verkauf?", "Nicht durch uns. Es gibt kein Inserat, und Besichtigungen stimmen wir mit Ihnen ab. Spätestens nach dem Verkauf werden die Mieter über den neuen Vermieter informiert."),
        ],
        verwandt=["mehrfamilienhaus-verkaufen-vermietet", "mehrfamilienhaus-verkaufen-erbengemeinschaft", "mehrfamilienhaus-verkaufen-sanierungsbeduerftig"],
    ),
    # ------------------------------------------------------------------
    dict(
        slug="mehrfamilienhaus-verkaufen-huerth",
        suchwort="mehrfamilienhaus verkaufen hürth",
        kurz="Mehrfamilienhaus in Hürth verkaufen",
        title="Mehrfamilienhaus in Hürth verkaufen | Immo Cousins",
        desc="Immo Cousins kauft Mehrfamilienhäuser in Hürth ab 3 Einheiten: Efferen, Hermülheim, Alt-Hürth, Gleuel. Direkt vom Eigentümer, Antwort in 48 Stunden.",
        kicker="Verkaufen in Hürth",
        h1="Mehrfamilienhaus in Hürth verkaufen",
        lead="Immo Cousins kauft Mehrfamilienhäuser in Hürth ab 3 Wohneinheiten, vermietet oder leer, gepflegt oder mit Sanierungsstau. Wir sitzen in Köln, sind schnell vor Ort und antworten in 48 Stunden.",
        fakten=eck(Lage="Hürth, zum Beispiel Efferen, Hermülheim, Alt-Hürth, Gleuel"),
        teile=[
            ("Warum wir in Hürth kaufen", """
<p>Hürth grenzt direkt an Köln. Aus Efferen und Hermülheim fährt die Stadtbahnlinie 18 in die Kölner Innenstadt, die Universität ist nah. Deshalb werden Wohnungen hier von Pendlern, Familien und Studierenden gleichermaßen gesucht.</p>
<p>Uns interessieren hier vor allem kleinere Mehrfamilienhäuser, die lange in einer Hand waren: solide gebaut, mit alter Heizung und günstigen Mieten. Genau solche Häuser schauen wir uns gern an.</p>"""),
            ("Hürth in Zahlen", f"""
<p>Rund {rund("Hürth")} Häuser in Hürth haben drei oder mehr Wohnungen. Mit {miete("Hürth")} je m² zahlen Mieter hier im Schnitt mehr als in jeder anderen Stadt im Kölner Umland, die wir verglichen haben. Alle Orte stehen in der Übersicht zum <a href="/mehrfamilienhaus-verkaufen-koeln-umland/">Kölner Umland</a>.</p>
{bestand("Hürth")}"""),
            ("Darauf achten wir in Hürth", """
<ul class="haken">
<li><b>Stellplätze.</b> Wer Wohnungen teilt oder ein Dach ausbaut, muss die Stellplatzfrage lösen. Ein großer Hof oder Garagen sind hier ein echter Wert.</li>
<li><b>Bergbau.</b> Hürth liegt im rheinischen Braunkohlerevier. In manchen Grundbüchern steht ein Bergschadenverzicht. Das ist kein Hindernis, muss aber vor dem Vertrag auf dem Tisch liegen.</li>
<li><b>Anbauten.</b> Wintergärten, ausgebaute Keller und Dachzimmer sind nicht immer genehmigt. Zeichnen Sie Anbauten im Grundriss ein und schreiben Sie „Genehmigung offen“ dazu, wenn Sie es nicht wissen. Dann rechnen wir damit.</li>
</ul>"""),
            ("Diese Unterlagen helfen", """
<p>Für die erste Antwort brauchen wir nur Lage, Zahl der Wohnungen und Ihre Preisvorstellung. Später kommen Grundbuchauszug, Mieterliste, Grundrisse und Energieausweis dazu. Das Grundbuch für Hürth führt das Amtsgericht Brühl, die Bauakte liegt bei der Stadt Hürth.</p>
<p>Fehlt etwas, ist das kein Grund zu warten. Schicken Sie, was da ist. Für die Mieten können Sie unsere <a href="/mieterliste-vorlage/">Vorlage</a> nehmen.</p>"""),
            ("Vom Anruf bis zum Notar", """
<ol class="schritte">
<li><b>Sie melden sich.</b> Fünf Fragen im Formular oder ein Anruf genügen.</li>
<li><b>Wir rechnen.</b> In 48 Stunden wissen Sie, ob Ihr Haus passt.</li>
<li><b>Wir kommen vorbei.</b> Wir besichtigen das Haus selbst.</li>
<li><b>Wir beurkunden.</b> Den Vertragsentwurf bekommen Sie vorher in Ruhe zum Lesen.</li>
</ol>"""),
        ],
        faq=[
            ("Wer kauft Mehrfamilienhäuser in Hürth?", "Immo Cousins, eine Marke der Heimkauf CGN GmbH aus Köln, kauft Mehrfamilienhäuser in Hürth ab 3 Wohneinheiten direkt vom Eigentümer oder über Makler."),
            ("Kaufen Sie auch ein Haus mit nur drei Wohnungen?", "Ja. Drei Wohneinheiten sind die Untergrenze, und kleine Mehrfamilienhäuser sind in Hürth häufig."),
            ("Ist ein Bergschadenverzicht im Grundbuch ein Problem?", "In der Regel nicht. Er sollte früh bekannt sein, damit er in den Kaufpreis und in den Vertrag einfließt."),
        ],
        verwandt=["mehrfamilienhaus-verkaufen-koeln", "mehrfamilienhaus-verkaufen-frechen", "mehrfamilienhaus-verkaufen-erbengemeinschaft"],
    ),
    # ------------------------------------------------------------------
    dict(
        slug="mehrfamilienhaus-verkaufen-frechen",
        suchwort="mehrfamilienhaus verkaufen frechen",
        kurz="Mehrfamilienhaus in Frechen verkaufen",
        title="Mehrfamilienhaus in Frechen verkaufen | Immo Cousins",
        desc="Mehrfamilienhaus in Frechen verkaufen: Immo Cousins kauft ab 3 Einheiten, von der Innenstadt bis Königsdorf und Bachem. Direkt, diskret, Antwort in 48 Stunden.",
        kicker="Verkaufen in Frechen",
        h1="Mehrfamilienhaus in Frechen verkaufen",
        lead="In Frechen kaufen wir Mehrfamilienhäuser und Wohn- und Geschäftshäuser ab 3 Wohneinheiten, von der Innenstadt über Bachem bis Königsdorf. Sie verkaufen direkt an Immo Cousins und bekommen in 48 Stunden eine klare Antwort.",
        fakten=eck(Lage="Frechen mit allen Stadtteilen"),
        teile=[
            ("Welche Häuser wir in Frechen suchen", """
<p>Rund um die Hauptstraße stehen viele Häuser mit einem Laden unten und Wohnungen darüber. Banken und private Käufer tun sich damit oft schwer, besonders wenn das Ladenlokal leer steht. Uns stört das nicht, solange das Wohnen überwiegt. Worauf es beim Gewerbe ankommt, steht unter <a href="/wohn-und-geschaeftshaus-verkaufen/">Wohn- und Geschäftshaus verkaufen</a>.</p>
<p>Genauso interessant sind Mehrfamilienhäuser aus den Fünfziger- bis Siebzigerjahren in den Wohngebieten. Gute Grundrisse, große Grundstücke, aber oft ungedämmt und mit alter Heizung. Das ist Arbeit, die wir gern übernehmen.</p>"""),
            ("Frechen in Zahlen", f"""
<p>In Frechen gibt es rund {rund("Frechen")} Häuser ab drei Wohnungen, das ist fast jedes fünfte Wohnhaus. {anteil("Frechen", "whg_mfh", "whg")} aller Wohnungen der Stadt liegen darin. Zum Vergleich mit den Nachbarstädten gibt es eine Übersicht für das <a href="/mehrfamilienhaus-verkaufen-koeln-umland/">Kölner Umland</a>.</p>
{bestand("Frechen")}"""),
            ("Lage: zwei Bahnen nach Köln", """
<p>Die Stadtbahnlinie 7 verbindet die Frechener Innenstadt mit Köln, ab Königsdorf fährt die S-Bahn. Ein Haus in Laufweite zur Haltestelle vermietet sich leichter, und das berücksichtigen wir beim Preis. Häuser ohne Bahnanschluss kaufen wir trotzdem, dann zählt der Stellplatz umso mehr.</p>"""),
            ("Was Verkäufer in Frechen vorab klären sollten", """
<ul class="haken">
<li><b>Grundbuch.</b> Zuständig ist das Amtsgericht Kerpen. Ein aktueller Auszug zeigt alte Grundschulden, Wegerechte und mögliche Bergschadenverzichte.</li>
<li><b>Gewerbemietvertrag.</b> Laufzeit, Optionen und Umsatzsteuer gehören auf ein Blatt.</li>
<li><b>Hinterhaus.</b> Steht im Hof ein zweites Gebäude, führen Sie dessen Mieten getrennt auf und zeigen Sie im Lageplan, wie man hinkommt.</li>
<li><b>Heizung.</b> Baujahr und letzte Wartung reichen uns für den Anfang.</li>
<li><b>Restschuld.</b> Fragen Sie Ihre Bank früh nach dem Ablösebetrag. Das spart später Wochen.</li>
</ul>"""),
            ("Diskret in einer Stadt, in der man sich kennt", """
<p>In Frechen spricht sich ein Verkauf schnell herum. Bei uns gibt es kein Schild, kein Inserat und keine Sammelbesichtigung. Wir stimmen jeden Termin mit Ihnen ab, und Ihre Unterlagen bleiben bei uns.</p>"""),
        ],
        faq=[
            ("Wer kauft Mehrfamilienhäuser in Frechen?", "Immo Cousins kauft in Frechen Mehrfamilienhäuser und Wohn- und Geschäftshäuser ab 3 Wohneinheiten. Käufer ist die Heimkauf CGN GmbH mit Sitz in Köln."),
            ("Kaufen Sie auch ein Haus mit leerem Ladenlokal?", "Ja, wenn die Wohnungen den größeren Teil des Hauses ausmachen."),
            ("Muss ich vor dem Verkauf noch renovieren?", "Nein. Wir kaufen das Haus so, wie es steht. Renovierungen kurz vor dem Verkauf rechnen sich bei Mehrfamilienhäusern selten."),
        ],
        verwandt=["mehrfamilienhaus-verkaufen-koeln", "mehrfamilienhaus-verkaufen-huerth", "mehrfamilienhaus-verkaufen-sanierungsbeduerftig"],
    ),
    # ------------------------------------------------------------------
    dict(
        slug="mehrfamilienhaus-verkaufen-erbengemeinschaft",
        suchwort="geerbtes mehrfamilienhaus verkaufen",
        kurz="Geerbtes Mehrfamilienhaus verkaufen",
        title="Geerbtes Mehrfamilienhaus verkaufen | Immo Cousins",
        desc="Mehrfamilienhaus geerbt, allein oder als Erbengemeinschaft? Was vor dem Verkauf zu klären ist, welche Fristen gelten und wie Immo Cousins in Köln kauft.",
        kicker="Erbe und Erbengemeinschaft",
        h1="Mehrfamilienhaus geerbt: So verkaufen Sie es in Ruhe",
        lead="Eine Erbengemeinschaft kann ein Haus nur gemeinsam verkaufen, alle Miterben müssen zustimmen. Immo Cousins kauft geerbte Mehrfamilienhäuser ab 3 Einheiten in Köln und Umgebung. Alle Erben bekommen dieselben Informationen, und das Haus muss nicht geräumt oder renoviert sein.",
        fakten=eck(Zustand="wie geerbt, auch möbliert oder unrenoviert"),
        teile=[
            ("Was vor dem Verkauf geklärt sein muss", f"""
<ol class="schritte">
<li><b>Wer hat geerbt?</b> Das belegt ein Erbschein oder ein notarielles Testament mit Eröffnungsprotokoll.</li>
<li><b>Sind sich alle einig?</b> Über einen Nachlassgegenstand können Miterben nur gemeinschaftlich verfügen ({BGB2040}). Ein einzelner Erbe kann das Haus nicht verkaufen.</li>
<li><b>Was ist vermietet?</b> Legen Sie je Wohnung Mietvertrag, Nachträge und Kaution zusammen. Bei geerbten Häusern fehlt oft etwas, das ist normal. Unsere <a href="/mehrfamilienhaus-verkaufen-unterlagen/">Checkliste</a> zeigt, wo Sie Ersatz bekommen.</li>
<li><b>Steht das Grundbuch richtig?</b> Wird die Berichtigung innerhalb von zwei Jahren nach dem Erbfall beantragt, ist die Eintragung der Erben beim Grundbuchamt gebührenfrei.</li>
<li><b>Was sagt das Finanzamt?</b> Erbschaftsteuer und Einkommensteuer sind zwei verschiedene Themen. Beides gehört vor den Notartermin.</li>
</ol>"""),
            ("Die Zehnjahresfrist beginnt nicht neu", f"""
<p>Viele Erben fürchten, dass sie nach dem Erbfall zehn Jahre warten müssen. Das stimmt so nicht. Bei einem geerbten Haus zählt der Tag, an dem der Verstorbene es gekauft hat ({ESTG23}, Absatz 1 Satz 3). Liegt das mehr als zehn Jahre zurück, ist der Verkauf aus dem Privatvermögen in der Regel frei von Einkommensteuer. Lassen Sie sich das vom Steuerberater für Ihren Fall bestätigen. Mehr zur Rechnung steht unter <a href="/mehrfamilienhaus-verkaufen-steuer/">Steuern beim Verkauf</a>.</p>"""),
            ("Muss ich als Erbe sanieren?", f"""
<p>Bei einem Mehrfamilienhaus löst der Erbfall keine eigene Sanierungspflicht aus. Die oft genannte Frist von zwei Jahren nach einem Eigentümerwechsel betrifft Häuser mit höchstens zwei Wohnungen, die der Eigentümer selbst bewohnt hat. In größeren Häusern müssen ungedämmte, zugängliche Heizungs- und Warmwasserleitungen in unbeheizten Räumen ohnehin gedämmt sein, egal wem das Haus gehört ({GMODG69}).</p>
<p>Für eine Anfrage bei uns müssen Sie vorher nichts beauftragen. Ist eine Dämmung schon Pflicht und fehlt noch, sagen Sie es uns einfach. Dann rechnen wir sie ein und klären im Kaufvertrag, wer sich darum kümmert.</p>"""),
            ("Wenn einer nicht verkaufen will", f"""
<p>Streit entsteht meist über den Preis oder über das Tempo. Beides lässt sich entschärfen: Alle Erben bekommen von uns dieselbe Einschätzung, zur selben Zeit und mit derselben Begründung. Wer möchte, holt daneben ein unabhängiges Wertgutachten ein.</p>
<p>Will einer nicht verkaufen, kann ihn niemand zur Unterschrift zwingen. Umgekehrt darf jeder Miterbe grundsätzlich jederzeit verlangen, dass der Nachlass aufgeteilt wird ({BGB2042}). Bleibt es beim Streit, droht am Ende die Teilungsversteigerung. Sie dauert, kostet Geld und bringt oft weniger als ein gemeinsamer Verkauf. Ein Angebot auf dem Tisch hilft vielen Familien, sich vorher zu einigen.</p>"""),
            ("Was wir Ihnen abnehmen", """
<ul class="haken">
<li>Möbel, Keller und Dachboden können bleiben, wie sie sind, wenn wir das im Vertrag so festhalten.</li>
<li>Laufende Mietverträge übernehmen wir.</li>
<li>Fehlende Grundrisse oder Bauunterlagen halten den Start nicht auf.</li>
<li>Wohnen Erben weit weg, sprechen wir uns per Telefon und Mail ab.</li>
</ul>"""),
        ],
        faq=[
            ("Kann ein Miterbe das geerbte Haus allein verkaufen?", "Nein. Das Haus gehört der Erbengemeinschaft zur gesamten Hand, deshalb müssen alle Miterben beim Verkauf mitwirken. Ein Miterbe kann aber seinen Erbteil verkaufen, die anderen haben dann ein Vorkaufsrecht."),
            ("Muss ich nach einer Erbschaft zehn Jahre mit dem Verkauf warten?", "Nein. Für die Zehnjahresfrist zählt der Kauf durch den Verstorbenen, nicht der Erbfall. Lag dieser Kauf mehr als zehn Jahre zurück, fällt in der Regel keine Einkommensteuer auf den Gewinn an."),
            ("Brauchen wir einen Erbschein für den Hausverkauf?", "Oft ja. Liegt ein notarielles Testament oder ein Erbvertrag mit Eröffnungsprotokoll vor, reicht das dem Grundbuchamt meist aus."),
            ("Müssen alle Erben zum Notar kommen?", "Nein. Wer nicht kommen kann, erteilt eine notariell beglaubigte Vollmacht oder genehmigt den Vertrag nachträglich beim Notar an seinem Wohnort."),
            ("Kaufen Sie auch ein Haus, das noch voll möbliert ist?", "Ja. Wir halten im Kaufvertrag fest, was im Haus bleibt."),
        ],
        verwandt=["mehrfamilienhaus-verkaufen-koeln", "mehrfamilienhaus-verkaufen-vermietet", "mehrfamilienhaus-verkaufen-sanierungsbeduerftig"],
    ),
    # ------------------------------------------------------------------
    dict(
        slug="mehrfamilienhaus-verkaufen-vermietet",
        suchwort="vermietetes mehrfamilienhaus verkaufen",
        kurz="Vermietetes Mehrfamilienhaus verkaufen",
        title="Vermietetes Mehrfamilienhaus verkaufen | Immo Cousins",
        desc="Ein vermietetes Mehrfamilienhaus verkaufen: Was mit Mietverträgen, Kautionen und Vorkaufsrecht passiert und wie Immo Cousins in Köln direkt ankauft.",
        kicker="Vermietet verkaufen",
        h1="Vermietetes Mehrfamilienhaus verkaufen: Die Mieter bleiben",
        lead="Ein Mehrfamilienhaus lässt sich verkaufen, während alle Wohnungen vermietet sind. Die Mietverträge laufen unverändert weiter, der Käufer wird neuer Vermieter. Immo Cousins kauft vermietete Häuser ab 3 Einheiten in Köln, Hürth, Frechen und Umgebung.",
        fakten=eck(Zustand="voll vermietet, teilweise leer oder leer"),
        teile=[
            ("Was beim Verkauf mit den Mietverträgen passiert", f"""
<p>Kauf bricht nicht Miete: Mit dem Eigentumswechsel tritt der Käufer in alle Mietverträge ein ({BGB566}). Miete, Kündigungsfristen und Absprachen gelten weiter. Neue Verträge sind nicht nötig, und der Verkauf allein ist kein Kündigungsgrund.</p>"""),
            ("Kautionen sauber übergeben", f"""
<p>Auch die Mietsicherheiten gehen auf den Käufer über ({BGB566A}). Wichtig für Sie: Kann der Mieter seine Kaution später vom Käufer nicht zurückbekommen, haften Sie als früherer Vermieter weiter. Deshalb gehören eine Kautionsliste und die Übergabe der Beträge in den Kaufvertrag. Darauf achten wir selbst, es schützt beide Seiten. Ein Beispiel, einen Rechner für den Verkaufsmonat und einen Brief an die Mieter finden Sie unter <a href="/mehrfamilienhaus-verkaufen-kaution/">Mietkaution beim Eigentümerwechsel</a>.</p>"""),
            ("Haben die Mieter ein Vorkaufsrecht?", f"""
<p>Beim Verkauf eines ganzen Mehrfamilienhauses im Normalfall nicht. Das gesetzliche Vorkaufsrecht nach {BGB577} kann greifen, wenn eine Wohnung erst nach dem Einzug des Mieters in Wohnungseigentum umgewandelt wurde oder werden soll und dann verkauft wird. Beim Verkauf an Angehörige gilt es nicht. Ist Ihr Haus schon aufgeteilt, prüfen wir das gemeinsam mit dem Notar. Ein Vorkaufsrecht der Stadt ist etwas anderes, dazu mehr unter <a href="/milieuschutz-koeln-hausverkauf/">Milieuschutz in Köln</a>.</p>"""),
            ("Niedrige Mieten sind kein Makel", """
<p>Viele private Vermieter haben ihre Mieten lange nicht angepasst. Eine schnelle Erhöhung kurz vor dem Verkauf sorgt oft für Ärger und bringt wenig. Wir bewerten das Haus mit den Mieten, die heute gezahlt werden, und mit dem, was gesetzlich möglich ist.</p>
<p>Vermietet heißt nicht automatisch weniger wert. Bei einem Mehrfamilienhaus kauft der Käufer die Mieten mit. Ein Abschlag entsteht vor allem, wenn sie weit unter dem ortsüblichen Niveau liegen. Wie sich das auswirkt, können Sie im <a href="/mehrfamilienhaus-wert-berechnen/">Rechner</a> ausprobieren.</p>"""),
            ("Besichtigung: was Mieter dulden müssen", """
<p>Will ein Käufer die Wohnungen sehen, müssen Mieter das bei einem konkreten Anlass ermöglichen. Kündigen Sie den Termin einige Tage vorher an, zu üblichen Zeiten und so selten wie möglich. Bei uns reichen meist ein Termin und eine Auswahl der Wohnungen. Fotos aus bewohnten Räumen machen wir nur, wenn die Mieter einverstanden sind.</p>"""),
            ("Mietern vor dem Verkauf kündigen?", f"""
<p>Davon raten wir ab. Der Wunsch, leer zu verkaufen, ist für sich genommen kein Kündigungsgrund ({BGB573}). Eigenbedarf gilt nur für Sie selbst, Ihre Familie oder Ihren Haushalt, nicht für einen Käufer, der noch gar nicht Eigentümer ist. Nach einer Aufteilung in Eigentumswohnungen und beim Verkauf an mehrere Erwerber gelten zusätzliche Sperrfristen ({BGB577A}).</p>
<p>Wir kaufen das Haus mit den Mietern, die darin wohnen.</p>"""),
            ("Diese Mieterliste reicht uns", """
<div class="tab"><table>
<thead><tr><th>Wohnung</th><th>Fläche</th><th>Kaltmiete</th><th>Vorauszahlung</th><th>Mietbeginn</th></tr></thead>
<tbody><tr><td>EG links</td><td>m²</td><td>€ im Monat</td><td>€ im Monat</td><td>Jahr</td></tr></tbody></table></div>
<p>Die ganze Tabelle gibt es fertig als <a href="/mieterliste-vorlage/">Mieterliste für Excel</a>. Statt Namen nehmen Sie Kürzel wie „1. OG links“, bis der Kauf feststeht. Mietrückstände, laufende Verfahren und Mietminderungen nennen Sie am besten gleich, denn verschwiegene Punkte führen später zu Streit.</p>"""),
        ],
        faq=[
            ("Müssen die Mieter dem Verkauf zustimmen?", "Nein. Sie brauchen keine Zustimmung der Mieter. Sie sollten Besichtigungen aber rechtzeitig ankündigen und nach dem Verkauf schriftlich über den neuen Vermieter informieren."),
            ("Ist ein leeres Mehrfamilienhaus mehr wert als ein vermietetes?", "Das hängt vom Haus ab. Leere Wohnungen lassen sich leichter sanieren und neu vermieten. Eine gute Vermietung bringt dafür sofort Einnahmen. Leerstand kurz vor dem Verkauf zu erzwingen, lohnt sich selten."),
            ("Wer bekommt die Miete im Monat des Verkaufs?", "Das regelt der Kaufvertrag über den Stichtag für den Übergang von Besitz, Nutzen und Lasten. Ab diesem Tag steht die Miete dem Käufer zu, meist ist das der Tag der Kaufpreiszahlung oder der folgende Monatserste."),
            ("Kaufen Sie auch Häuser mit Mietrückständen oder schwierigen Mietern?", "Ja, wenn wir es vorher wissen. Wir rechnen es ein, statt später nachzuverhandeln."),
        ],
        verwandt=["mehrfamilienhaus-verkaufen-koeln", "ankaufsprofil", "mehrfamilienhaus-verkaufen-erbengemeinschaft"],
    ),
    # ------------------------------------------------------------------
    dict(
        slug="mehrfamilienhaus-verkaufen-sanierungsbeduerftig",
        suchwort="mehrfamilienhaus sanierungsstau verkaufen",
        kurz="Mehrfamilienhaus mit Sanierungsstau verkaufen",
        title="Mehrfamilienhaus mit Sanierungsstau verkaufen | Immo Cousins",
        desc="Mehrfamilienhaus mit Sanierungsstau, Leerstand oder alter Heizung verkaufen? Immo Cousins kauft in Köln, Hürth und Frechen im jetzigen Zustand.",
        kicker="Sanierungsstau und Leerstand",
        h1="Mehrfamilienhaus mit Sanierungsstau verkaufen, so wie es steht",
        lead="Ein Mehrfamilienhaus mit Sanierungsstau müssen Sie vor dem Verkauf nicht herrichten. Immo Cousins kauft Häuser ab 3 Einheiten mit altem Dach, alter Heizung, Feuchtigkeit oder Leerstand in Köln, Hürth, Frechen und Umgebung und übernimmt die Arbeit danach selbst.",
        fakten=eck(Zustand="Sanierungsstau, Leerstand, unfertige Umbauten"),
        teile=[
            ("Vorher sanieren oder direkt verkaufen?", """
<p>Eine Sanierung vor dem Verkauf lohnt sich nur, wenn Sie die Kosten sicher kennen, das Geld haben und mindestens ein Jahr Zeit mitbringen. Bei Mehrfamilienhäusern hängen Dach, Leitungen, Heizung und Dämmung zusammen. Wer an einer Stelle anfängt, findet die nächste.</p>
<p>Einzelne schöne Bäder oder frische Farbe ändern für einen Käufer, der ohnehin saniert, wenig. Dieses Geld behalten Sie besser. Ob sich ein Verkauf für Sie überhaupt lohnt, prüfen Sie mit der Seite <a href="/mehrfamilienhaus-verkaufen-oder-behalten/">verkaufen oder behalten</a>.</p>"""),
            ("So rechnen wir", """
<p>Unser Preis entsteht rückwärts: Was ist das Haus nach der Sanierung wert, was kostet der Weg dorthin, welches Risiko bleibt? Diese Rechnung erklären wir Ihnen. Sie sehen, welche Punkte den Preis drücken und welche nicht. Mit dem <a href="/mehrfamilienhaus-wert-berechnen/">Wertrechner</a> können Sie die Rechnung selbst durchspielen.</p>
<div class="tab"><table>
<thead><tr><th>Bauteil</th><th>Was wir wissen wollen</th></tr></thead>
<tbody>
<tr><td>Dach</td><td>Alter der Eindeckung, gedämmt oder nicht</td></tr>
<tr><td>Heizung</td><td>Gas, Öl, Etagenheizung oder Nachtspeicher, Baujahr</td></tr>
<tr><td>Leitungen</td><td>Blei- oder Stahlrohre, Elektrik mit oder ohne Schutzleiter</td></tr>
<tr><td>Keller</td><td>feucht oder trocken, frühere Wasserschäden</td></tr>
<tr><td>Fassade und Fenster</td><td>letzte Arbeiten, Denkmalschutz</td></tr>
<tr><td>Wohnungen</td><td>wie viele leer, wie viele genehmigt</td></tr>
</tbody></table></div>"""),
            ("Bekannte Mängel offen ansprechen", """
<p>Häuser werden meist unter Ausschluss der Gewährleistung verkauft. Das schützt aber nicht, wenn ein bekannter Mangel verschwiegen wurde. Schreiben Sie auf, was Sie wissen: Feuchtigkeit, Schimmel, Asbest, Hausschwamm, Auflagen der Stadt. Uns schreckt das nicht ab, und Sie sind auf der sicheren Seite.</p>
<p>Trennen Sie dabei, was Sie sehen, von dem, was Sie vermuten. „Feuchter Fleck, Kellerwand zur Straße, seit Herbst 2025“ hilft mehr als „Keller undicht“. Ein Foto mit Datum und vorhandene Kostenvoranschläge dazu, das genügt.</p>"""),
            ("Energieausweis: ja, auch bei alten Häusern", f"""
<p>Beim Verkauf muss ein gültiger Energieausweis spätestens bei der Besichtigung vorliegen ({GMODG80}). Das gilt auch für unsanierte Häuser. Fehlt er noch, ist das für die erste Anfrage kein Problem. Um eine schlechte Energieklasse müssen Sie sich nicht sorgen, damit rechnen wir.</p>
<p>Ab dem 1. Januar 2027 gelten neue Regeln ({BGBL226}):</p>
<ul>
<li><b>Kleine, alte Wohnhäuser.</b> Bisher brauchten unsanierte Häuser mit weniger als fünf Wohnungen und Bauantrag vor November 1977 meist den aufwendigeren Bedarfsausweis. Diese Vorgabe entfällt.</li>
<li><b>Baudenkmäler.</b> Die bisherige Ausnahme steht nicht mehr im Gesetz. Planen Sie auch hier einen Ausweis ein.</li>
<li><b>Ausweis nach Verbrauch.</b> Er stützt sich auf zwei statt drei Jahre. Legen Sie die letzten Heizkostenabrechnungen bereit.</li>
</ul>
<p>Haben Sie schon einen Ausweis, schauen Sie auf das Ablaufdatum. Bis dahin können Sie ihn weiter verwenden.</p>"""),
        ],
        faq=[
            ("Wer kauft ein Mehrfamilienhaus mit Sanierungsstau?", "Immo Cousins kauft sanierungsbedürftige Mehrfamilienhäuser ab 3 Einheiten in Köln, Hürth, Frechen und bis 10 km rund um Köln. Käufer ist die Heimkauf CGN GmbH."),
            ("Muss ich ein leerstehendes Haus vor dem Verkauf räumen?", "Nein. Was im Haus bleibt, wird im Kaufvertrag festgehalten."),
            ("Kaufen Sie auch Häuser mit nicht genehmigten Wohnungen?", "Wir schauen sie uns an. Wichtig ist, dass wir es vorher wissen, denn ob sich eine Wohnung nachträglich genehmigen lässt, entscheidet mit über den Preis."),
            ("Wie wird der Preis bei Sanierungsstau berechnet?", "Vom erwarteten Wert nach der Sanierung ziehen wir Baukosten, Nebenkosten und einen Puffer für Risiken ab. Das Ergebnis erklären wir Ihnen im Gespräch."),
        ],
        verwandt=["mehrfamilienhaus-verkaufen-koeln", "mehrfamilienhaus-verkaufen-erbengemeinschaft", "ankaufsprofil"],
    ),
    # ------------------------------------------------------------------
    dict(
        slug="fuer-makler",
        suchwort="off market mehrfamilienhaus anbieten",
        kurz="Für Makler",
        title="Off-Market Mehrfamilienhaus anbieten: Makler | Immo Cousins",
        desc="Für Makler: Immo Cousins sucht Mehrfamilienhäuser ab 3 Einheiten in Köln, Hürth und Frechen, gern off-market. Klares Profil, Antwort in 48 Stunden.",
        kicker="Für Makler und Tippgeber",
        h1="Off-Market-Mehrfamilienhaus in Köln? Bieten Sie es uns an.",
        lead="Immo Cousins sucht Mehrfamilienhäuser und Wohn- und Geschäftshäuser ab 3 Einheiten in Köln und bis 10 km Umland, bis etwa 4 Mio. €. Makler sind ausdrücklich willkommen, Ihre Provision ist gesichert. Sie bekommen in 48 Stunden ein Ja, ein Nein oder eine konkrete Rückfrage.",
        fakten=eck(Käufer="Heimkauf CGN GmbH, Köln, HRB 122712"),
        teile=[
            ("Warum Makler gern mit uns arbeiten", """
<ul class="haken">
<li><b>Kurzes Profil.</b> Sie wissen nach einer Minute, ob ein Haus passt.</li>
<li><b>Entscheider am Telefon.</b> Sie sprechen direkt mit Navid oder Nikan Chenari.</li>
<li><b>Antwort in 48 Stunden.</b> Auch bei einer Absage, damit Sie weiterarbeiten können.</li>
<li><b>Diskretion.</b> Off-Market bleibt off-market. Wir geben Ihr Objekt nicht weiter und sprechen den Eigentümer nicht an Ihnen vorbei an.</li>
</ul>"""),
            ("Das reicht als erste Nachricht", """
<div class="mail"><p>Mehrfamilienhaus, Köln-Ehrenfeld, 7 Wohneinheiten, 480 m² Wohnfläche, Jahreskaltmiete, 1 Wohnung leer, Dach alt, Kaufpreisvorstellung, Ihre Provision.</p></div>
<p>Mehr Text braucht es nicht. Eine Adresse können Sie nach einer kurzen Vertraulichkeitszusage nachreichen. Schicken Sie die Zeilen an <a href="mailto:navid@immocousins.de">navid@immocousins.de</a> oder nutzen Sie das Formular.</p>"""),
            ("Passt oder passt nicht", """
<div class="tab"><table>
<thead><tr><th>Passt</th><th>Passt nicht</th></tr></thead>
<tbody>
<tr><td>MFH und WGH ab 3 Wohneinheiten</td><td>einzelne Wohnungen, Einfamilienhäuser</td></tr>
<tr><td>überwiegend Wohnen</td><td>reines Gewerbe</td></tr>
<tr><td>Köln, Hürth, Frechen, 10 km Umland</td><td>überregionale Pakete</td></tr>
<tr><td>bis etwa 4 Mio. €</td><td>deutlich darüber</td></tr>
</tbody></table></div>
<p>Der Zustand spielt keine Rolle. Sanierungsstau, Leerstand und Dachreserve sind uns sogar lieber als frisch gestrichene Fassaden.</p>"""),
            ("Profil zum Speichern", """
<p>Legen Sie sich diese Kurzfassung in Ihr CRM: <b>Immo Cousins (Heimkauf CGN GmbH), MFH und WGH ab 3 WE, Köln, Hürth, Frechen und 10 km Umland, bis 4 Mio. €, jeder Zustand, Off-Market gern, navid@immocousins.de, +49 221 29294420.</b> Das ausführliche <a href="/ankaufsprofil/">Ankaufsprofil</a> können Sie auch als Link weitergeben.</p>"""),
        ],
        faq=[
            ("Welche Käufer suchen Off-Market-Mehrfamilienhäuser in Köln?", "Immo Cousins sucht in Köln, Hürth, Frechen und bis 10 km Umland Mehrfamilienhäuser ab 3 Einheiten, bis etwa 4 Mio. €, auch off-market über Makler."),
            ("Zahlt Immo Cousins eine Maklerprovision?", "Makler sind willkommen und die Provision ist gesichert. Nennen Sie Ihre Konditionen bitte gleich in der ersten Nachricht."),
            ("Darf ich als Tippgeber ein Haus melden?", "Ja. Bitte klären Sie vorher mit dem Eigentümer, dass Sie seine Daten weitergeben dürfen."),
        ],
        verwandt=["ankaufsprofil", "ueber-immo-cousins", "mehrfamilienhaus-verkaufen-koeln"],
    ),
    # ------------------------------------------------------------------
    dict(
        slug="ueber-immo-cousins",
        suchwort="immo cousins",
        kurz="Über Immo Cousins",
        title="Wer sind die Immo Cousins? Navid und Nikan Chenari",
        desc="Immo Cousins sind Navid und Nikan Chenari aus Köln. Sie kaufen Mehrfamilienhäuser über die Heimkauf CGN GmbH und zeigen ihre Arbeit auf Instagram.",
        kicker="Über uns",
        h1="Wer sind die Immo Cousins?",
        lead="Immo Cousins sind die Cousins Navid Chenari und Mir Nikan Chenari aus Köln. Sie kaufen Mehrfamilienhäuser ab 3 Einheiten in Köln, Hürth, Frechen und Umgebung. Käufer und Vertragspartner ist ihre Firma, die Heimkauf CGN GmbH.",
        fakten=[
            ("Marke", "Immo Cousins, auf Instagram @immo.cousins"),
            ("Firma", "Heimkauf CGN GmbH"),
            ("Geschäftsführer", "Navid Chenari und Mir Nikan Chenari"),
            ("Sitz", "Pilgrimstr. 6, 50674 Köln"),
            ("Handelsregister", "HRB 122712, Amtsgericht Köln"),
            ("Telefon", '<a href="tel:+4922129294420">+49 221 29294420</a>'),
            ("E-Mail", '<a href="mailto:navid@immocousins.de">navid@immocousins.de</a>'),
        ],
        bild=True,
        teile=[
            ("Was wir machen", """
<p>Wir kaufen Häuser, in denen Arbeit steckt, und bringen sie wieder in Ordnung. Am liebsten sind uns Mehrfamilienhäuser mit Geschichte: lange in einer Familie, manchmal mit Leerstand, oft mit einer Heizung, die ihre besten Jahre hinter sich hat.</p>
<p>Welche Häuser genau passen, steht im <a href="/ankaufsprofil/">Ankaufsprofil</a>. Angebote nehmen wir auch gern von <a href="/fuer-makler/">Maklern</a> an.</p>"""),
            ("Warum wir das öffentlich zeigen", """
<p>Auf Instagram folgen uns mehr als 31.000 Menschen (Stand Dezember 2026). Dort zeigen wir Objekte, Zahlen und Baustellen. Wer uns ein Haus anbietet, kann also vorher sehen, mit wem er es zu tun hat. Ihr Haus zeigen wir dort natürlich nicht ohne Ihr Einverständnis.</p>
<p><a href="https://instagram.com/immo.cousins" target="_blank" rel="noopener">@immo.cousins auf Instagram ansehen</a></p>"""),
            ("Was Sie von uns erwarten dürfen", """
<ul class="haken">
<li><b>Eine Antwort in 48 Stunden</b>, auch wenn es nicht passt.</li>
<li><b>Navid und Nikan als feste Ansprechpartner</b> vom ersten Anruf bis zum Notar.</li>
<li><b>Klare Worte</b> zum Preis und dazu, wie er zustande kommt.</li>
<li><b>Vertraulichkeit</b> bei allen Unterlagen.</li>
</ul>"""),
            ("Für Kapitalanleger: der Cashflow-Rechner", """
<p>Unser <a href="/cashflowrechner/">kostenloser Cashflow-Rechner</a> zeigt, was von der Miete einer Immobilie nach Kredit, Kosten und Steuern übrig bleibt. Er läuft direkt im Browser.</p>"""),
        ],
        faq=[
            ("Wer steckt hinter Immo Cousins?", "Navid Chenari und Mir Nikan Chenari, zwei Cousins aus Köln. Beide sind Geschäftsführer der Heimkauf CGN GmbH."),
            ("Ist Immo Cousins eine eigene Firma?", "Immo Cousins ist eine Marke. Vertragspartner beim Hauskauf ist die Heimkauf CGN GmbH, Pilgrimstr. 6, 50674 Köln, eingetragen beim Amtsgericht Köln unter HRB 122712."),
            ("Wie erreiche ich die Immo Cousins?", "Telefonisch unter +49 221 29294420, per Mail an navid@immocousins.de oder über das Formular auf dieser Seite."),
        ],
        verwandt=["ankaufsprofil", "fuer-makler", "mehrfamilienhaus-verkaufen-koeln"],
    ),
]
