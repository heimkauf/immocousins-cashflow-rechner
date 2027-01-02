"""Ortsseiten: neun Städte rund um Köln, das Umland und die Kölner Stadtteile.

Jede Seite braucht etwas, das nur für diesen Ort gilt. Austauschbare Ortsseiten
wertet Google als Spam, deshalb gibt es keine Einzelseiten je Stadtteil.
Zahlen: daten/orte.json (Zensus 2022, Gemeinden) und daten/stadtteile.json
(Stadt Köln, 31.12.2025). Sie werden hier nur gerundet, nie von Hand eingetragen.
"""
import json
from pathlib import Path

from inhalte import ESTG23, GII, eck
from zahlen import ORTE, QUELLE, anteil, bestand, leer, miete, punkt, rund

STADT = json.loads((Path(__file__).resolve().parent / "daten" / "stadtteile.json").read_text(encoding="utf-8"))

MIETSCHVO = '<a href="https://recht.nrw.de/lrgv/rechtsverordnung/07112025-mieterschutzverordnung-nrw-mietschvo-nrw/" rel="noopener" target="_blank">Mieterschutzverordnung NRW</a>'
BGB558 = f'<a href="{GII}/bgb/__558.html" rel="noopener" target="_blank">§ 558 BGB</a>'

ORTSSEITEN = [
    # ------------------------------------------------------------------
    dict(
        slug="mehrfamilienhaus-verkaufen-leverkusen",
        suchwort="mehrfamilienhaus verkaufen leverkusen",
        kurz="Mehrfamilienhaus in Leverkusen verkaufen",
        title="Mehrfamilienhaus in Leverkusen verkaufen | Immo Cousins",
        desc="Mehrfamilienhaus in Leverkusen direkt verkaufen: Immo Cousins kauft ab 3 Einheiten in Opladen, Wiesdorf, Schlebusch und Rheindorf. Antwort in 48 Stunden.",
        kicker="Verkaufen in Leverkusen",
        h1="Mehrfamilienhaus in Leverkusen verkaufen",
        lead="Immo Cousins kauft Mehrfamilienhäuser in Leverkusen ab 3 Wohneinheiten, vom Dreiparteienhaus in Schlebusch bis zum größeren Mietshaus in Wiesdorf. Sie verkaufen direkt an die Heimkauf CGN GmbH aus Köln und haben in 48 Stunden eine Antwort.",
        fakten=eck(Lage="Leverkusen, alle Stadtteile"),
        teile=[
            ("Leverkusen ist eine Stadt der Mehrfamilienhäuser", f"""
<p>Rund {rund("Leverkusen")} Häuser in Leverkusen haben drei oder mehr Wohnungen. Unter den 22 Städten und Gemeinden, die wir rund um Köln ausgewertet haben, sind es nirgends mehr. {anteil("Leverkusen", "whg_mfh", "whg")} aller Wohnungen der Stadt liegen in solchen Häusern.</p>
{bestand("Leverkusen")}"""),
            ("Niedrige Mieten: was das für den Preis heißt", f"""
<p>Die Mieten in Leverkusen lagen beim Zensus im Schnitt bei {miete("Leverkusen")} je m², in Köln bei {miete("Köln")}. Wer lange vermietet hat, liegt oft noch darunter. Ein Käufer rechnet mit dem, was heute auf dem Konto ankommt, und mit dem, was rechtlich möglich ist.</p>
<p>In Leverkusen darf die Miete nur bis zur ortsüblichen Miete und in drei Jahren um höchstens 15 % steigen. Das regeln {BGB558} und die {MIETSCHVO}, für Modernisierungen und Betriebskosten gelten eigene Regeln. Eine niedrige Miete lässt sich also nicht mit dem Verkauf aufholen. Wir sagen Ihnen offen, welche Miete wir ansetzen. Selbst nachrechnen können Sie mit dem <a href="/mehrfamilienhaus-wert-berechnen/">Rechner für Mehrfamilienhäuser</a>.</p>"""),
            ("Opladen, Schlebusch, Wiesdorf: worauf wir schauen", """
<ul class="haken">
<li><b>Wiesdorf, Manfort und Küppersteg.</b> Kurze Wege zu Bahn, Innenstadt und Chempark. Steht Ihr Haus in einer Reihe, hängen Dach, Leitungen oder Hof manchmal mit dem Nachbarhaus zusammen. Das klären wir früh.</li>
<li><b>Opladen und Quettingen.</b> Ältere Häuser mit Laden im Erdgeschoss sind hier keine Seltenheit. Notieren Sie, wie lange der Ladenvertrag läuft und wer ihn verlängern darf. Mehr dazu unter <a href="/wohn-und-geschaeftshaus-verkaufen/">Wohn- und Geschäftshaus verkaufen</a>.</li>
<li><b>Schlebusch, Steinbüchel und Lützenkirchen.</b> Kleinere Häuser mit Garten und Garagen. Garagen und Stellplätze bringen eigene Mieten, bitte in der Liste extra aufführen.</li>
<li><b>Rheindorf und Hitdorf.</b> Nah am Rhein fragen wir nach Wasser im Keller. Ein alter Schaden ist kein Ausschluss.</li>
</ul>"""),
            ("Unterlagen: alles in einer Stadt", """
<p>Leverkusen ist kreisfrei. Das Grundbuch führt das Amtsgericht Leverkusen, die Bauakte liegt bei der Bauaufsicht der Stadt. Beides brauchen wir erst, wenn Sie ernsthaft verkaufen möchten. Für den Anfang genügen Straße, Zahl der Wohnungen und die Jahreskaltmiete.</p>"""),
        ],
        faq=[
            ("Wer kauft Mehrfamilienhäuser in Leverkusen direkt an?", "Immo Cousins kauft Mehrfamilienhäuser in Leverkusen ab 3 Wohneinheiten. Käufer ist die Heimkauf CGN GmbH aus Köln."),
            ("Kaufen Sie auch Häuser mit mehr als zehn Wohnungen?", "Ja, solange der Kaufpreis bei etwa 4 Mio. € oder darunter liegt."),
            ("Muss ich die Mieten vor dem Verkauf erhöhen?", "Nein. Eine schnelle Erhöhung kurz vor dem Verkauf bringt oft Streit und selten einen besseren Preis. Zeigen Sie uns die Mieten, wie sie sind."),
        ],
        verwandt=["mehrfamilienhaus-verkaufen-vermietet", "mehrfamilienhaus-verkaufen-bergisch-gladbach", "mehrfamilienhaus-verkaufen-koeln-umland"],
    ),
    # ------------------------------------------------------------------
    dict(
        slug="mehrfamilienhaus-verkaufen-bergisch-gladbach",
        suchwort="mehrfamilienhaus verkaufen bergisch gladbach",
        kurz="Mehrfamilienhaus in Bergisch Gladbach verkaufen",
        title="Mehrfamilienhaus verkaufen Bergisch Gladbach | Immo Cousins",
        desc="Mehrfamilienhaus in Bergisch Gladbach verkaufen: Immo Cousins kauft ab 3 Einheiten, von Refrath über Bensberg bis zur Stadtmitte. Antwort in 48 Stunden.",
        kicker="Verkaufen in Bergisch Gladbach",
        h1="Mehrfamilienhaus in Bergisch Gladbach verkaufen",
        lead="In Bergisch Gladbach kaufen wir Mehrfamilienhäuser ab 3 Wohneinheiten, auch am Hang, auch mit Modernisierungsbedarf. Käufer ist die Heimkauf CGN GmbH aus Köln, bekannt als Immo Cousins. In 48 Stunden wissen Sie, ob Ihr Haus zu uns passt.",
        fakten=eck(Lage="Bergisch Gladbach mit Bensberg und Refrath"),
        teile=[
            ("Drei von vier haben höchstens sechs Wohnungen", f"""
<p>In Bergisch Gladbach gibt es rund {rund("Bergisch Gladbach")} Häuser mit drei oder mehr Wohnungen. Die meisten davon sind klein und lassen sich noch nebenbei verwalten, bis eine große Reparatur ansteht oder die Erben kein Interesse haben. Genau diese Größe suchen wir.</p>
{bestand("Bergisch Gladbach")}"""),
            ("Bauen am Hang: diese Punkte prüfen wir", """
<p>Ein Teil der Stadt liegt am Rand des Bergischen Landes. Bei Häusern am Hang schauen wir auf andere Dinge als in der Ebene.</p>
<ul class="haken">
<li><b>Stützmauern.</b> Wem gehören sie, und wer hat sie zuletzt instand gesetzt?</li>
<li><b>Feuchte an der Bergseite.</b> Wohnungen im Untergeschoss sind schön hell zur Talseite und manchmal feucht dahinter. Fotografieren Sie deshalb beide Seiten des Hauses.</li>
<li><b>Zufahrt und Leitungen.</b> Führen sie über das Nachbargrundstück, sollte ein Wegerecht im Grundbuch stehen.</li>
<li><b>Genehmigung.</b> Ist die Wohnung im Untergeschoss als Wohnung genehmigt? Falls nicht, sagen Sie es uns. Wir rechnen dann damit.</li>
</ul>"""),
            ("Bensberg, Refrath, Stadtmitte: Lage und Bahn", """
<p>Ab der Stadtmitte und Duckterath fährt die S-Bahn nach Köln, ab Refrath und Bensberg die Stadtbahnlinie 1. Häuser in Laufweite vermieten sich leichter. Weiter draußen, etwa in Herkenrath oder Schildgen, zählen Stellplätze und Gärten mehr. Wir kaufen in beiden Lagen.</p>"""),
            ("Wenn eine Hausverwaltung im Spiel ist", """
<p>Viele Eigentümer lassen ihr Haus verwalten. Vor dem Verkauf lohnt ein Blick in den Verwaltervertrag: Wie lange läuft er, und wer kann kündigen? Bitten Sie die Verwaltung um eine aktuelle <a href="/mieterliste-vorlage/">Mieterliste</a>, die Betriebskostenabrechnung und den Stand der Kautionen. Dass Sie verkaufen möchten, müssen Sie dafür nicht sagen.</p>
<p>Das Grundbuch führt das Amtsgericht Bergisch Gladbach mit Sitz in Bensberg. Die Bauakte liegt bei der Stadt.</p>"""),
        ],
        faq=[
            ("Wer kauft ein Mehrfamilienhaus in Bergisch Gladbach?", "Immo Cousins, die Ankaufsmarke der Heimkauf CGN GmbH aus Köln, kauft in Bergisch Gladbach Mehrfamilienhäuser ab 3 Wohneinheiten."),
            ("Kaufen Sie auch in Bensberg und Refrath?", "Ja, wir kaufen in allen Stadtteilen, auch in Paffrath, Schildgen und Herkenrath."),
            ("Übernehmen Sie den Vertrag mit der Hausverwaltung?", "Das hängt vom Vertrag ab. Oft endet er mit dem Verkauf nicht von selbst. Zeigen Sie ihn uns, dann regeln wir das im Kaufvertrag."),
        ],
        verwandt=["mehrfamilienhaus-verkaufen-leverkusen", "mehrfamilienhaus-verkaufen-oder-behalten", "mehrfamilienhaus-verkaufen-koeln-umland"],
    ),
    # ------------------------------------------------------------------
    dict(
        slug="mehrfamilienhaus-verkaufen-bruehl",
        suchwort="mehrfamilienhaus verkaufen brühl",
        kurz="Mehrfamilienhaus in Brühl verkaufen",
        title="Mehrfamilienhaus in Brühl verkaufen | Immo Cousins",
        desc="Mehrfamilienhaus in Brühl im Rheinland direkt verkaufen: Immo Cousins kauft ab 3 Einheiten, vom Altbau in der Innenstadt bis Vochem und Badorf.",
        kicker="Verkaufen in Brühl",
        h1="Mehrfamilienhaus in Brühl verkaufen",
        lead="Wir kaufen Mehrfamilienhäuser in Brühl ab 3 Wohneinheiten: Altbauten in der Innenstadt genauso wie Häuser in Vochem, Kierberg, Pingsdorf oder Badorf. Ohne Inserat, ohne Provision für Sie, mit einer Antwort in 48 Stunden.",
        fakten=eck(Lage="Brühl im Rhein-Erft-Kreis"),
        teile=[
            ("Gefragt zwischen Köln und Bonn", f"""
<p>Brühl liegt genau zwischen zwei großen Städten. Die Stadtbahnlinie 18 fährt nach Köln und nach Bonn, dazu halten Regionalzüge. Das hält die Nachfrage hoch: {miete("Brühl")} je m² Kaltmiete im Schnitt sind für das Umland viel.</p>
{bestand("Brühl")}"""),
            ("Altbau in der Innenstadt: Denkmal oder nicht?", """
<p>Rund um Markt und Schloss stehen viele alte Häuser. Ob Ihres in der Denkmalliste steht, sagt Ihnen die Untere Denkmalbehörde der Stadt Brühl. Für uns ist ein Denkmal kein Ausschluss. Es ändert aber die Rechnung: Fenster, Fassade und Dach brauchen eine Erlaubnis, dafür kann ein Käufer die Sanierung steuerlich anders absetzen.</p>
<p>Wichtig ist nur, dass es vor dem Angebot auf dem Tisch liegt. Dasselbe gilt für Baulasten zugunsten der Nachbarn, die es in engen Straßen öfter gibt.</p>"""),
            ("Bergbau unter der Stadt", """
<p>Ab 1876 wurde in Brühl Braunkohle abgebaut und zu Briketts gepresst. In manchen Grundbüchern im Revier steht bis heute ein Bergschadenverzicht. Gibt es alte Risse, Gutachten oder Briefwechsel dazu, legen Sie sie zu den Unterlagen. Dann muss niemand später raten.</p>"""),
            ("Grundbuch und Bauakte vor Ort", """
<p>Das Grundbuch führt das Amtsgericht Brühl. Es ist auch für <a href="/mehrfamilienhaus-verkaufen-huerth/">Hürth</a>, <a href="/mehrfamilienhaus-verkaufen-wesseling/">Wesseling</a> und Erftstadt zuständig. Die Bauakte bekommen Sie bei der Stadt Brühl. Fehlen dort Pläne, ist das bei Altbauten nichts Besonderes. Uns genügen dann Fotos und ein Aufmaß beim Termin. Gibt es mehrere Pläne aus verschiedenen Jahren, sortieren Sie sie nach Datum. So sieht man, was wann umgebaut wurde.</p>"""),
        ],
        faq=[
            ("Wer kauft Mehrfamilienhäuser in Brühl im Rheinland?", "Immo Cousins kauft in Brühl Mehrfamilienhäuser ab 3 Wohneinheiten direkt vom Eigentümer. Käufer ist die Heimkauf CGN GmbH aus Köln."),
            ("Kaufen Sie auch ein denkmalgeschütztes Haus?", "Ja. Bringen Sie den Bescheid oder den Eintrag aus der Denkmalliste mit, wenn Sie ihn haben."),
            ("Mein Haus ist an Studierende vermietet. Ist das ein Problem?", "Nein. Wir brauchen nur eine klare Liste, welches Zimmer oder welche Wohnung zu welchem Mietvertrag gehört."),
        ],
        verwandt=["mehrfamilienhaus-verkaufen-wesseling", "mehrfamilienhaus-verkaufen-huerth", "mehrfamilienhaus-verkaufen-sanierungsbeduerftig"],
    ),
    # ------------------------------------------------------------------
    dict(
        slug="mehrfamilienhaus-verkaufen-pulheim",
        suchwort="mehrfamilienhaus verkaufen pulheim",
        kurz="Mehrfamilienhaus in Pulheim verkaufen",
        title="Mehrfamilienhaus in Pulheim verkaufen | Immo Cousins",
        desc="Mehrfamilienhaus in Pulheim verkaufen: Immo Cousins kauft ab 3 Einheiten in Pulheim, Brauweiler, Stommeln und Sinnersdorf. Direkt, mit Antwort in 48 Stunden.",
        kicker="Verkaufen in Pulheim",
        h1="Mehrfamilienhaus in Pulheim verkaufen",
        lead="Mehrfamilienhäuser sind in Pulheim selten, und wir suchen sie. Immo Cousins kauft ab 3 Wohneinheiten in Pulheim, Brauweiler, Stommeln, Sinnersdorf und den kleineren Orten. Sie bekommen in 48 Stunden eine klare Antwort.",
        fakten=eck(Lage="Pulheim mit allen Stadtteilen"),
        teile=[
            ("Nur jedes zehnte Haus", f"""
<p>In Pulheim stehen vor allem Einfamilienhäuser. Nur rund {rund("Pulheim")} von {rund("Pulheim", "geb")} Wohnhäusern haben drei oder mehr Wohnungen, das ist etwa jedes zehnte. Leer steht wenig, und die Mieten sind im Vergleich zum übrigen Umland hoch.</p>
{bestand("Pulheim")}
<p>Weil so wenige Häuser verkauft werden, fehlen oft Vergleichspreise. Verlassen Sie sich nicht auf eine Zahl, auch nicht auf unsere. Fragen Sie nach, wie sie zustande kommt.</p>"""),
            ("Sie wohnen selbst im Haus?", f"""
<p>In kleinen Mehrfamilienhäusern ist das üblich: unten die Eigentümer, darüber zwei oder drei Mietwohnungen. Zwei Dinge sollten Sie dann wissen.</p>
<ul class="haken">
<li><b>Auszug.</b> Den Termin legen wir im Kaufvertrag fest. Sie müssen nicht am Tag der Zahlung draußen sein. Möchten Sie als Mieter bleiben, sprechen Sie es gleich an.</li>
<li><b>Steuer.</b> Für die selbst bewohnte Wohnung gilt eine Ausnahme von der Zehnjahresfrist ({ESTG23}), für die vermieteten nicht. Der Gewinn wird aufgeteilt. Mehr dazu unter <a href="/mehrfamilienhaus-verkaufen-steuer/">Steuern beim Verkauf</a>.</li>
</ul>"""),
            ("Brauweiler, Stommeln, Sinnersdorf: was zählt", """
<p>Pulheim und Stommeln haben einen Bahnhof. In Brauweiler, Sinnersdorf, Geyen, Sinthern und Dansweiler fährt der Bus, da zählt der Stellplatz. Garagen oder eine Werkstatt im Hof gehören mit eigener Miete in die Liste. Große Grundstücke sind ein Plus. Ob hinten noch gebaut werden darf, steht im Bebauungsplan oder ergibt sich aus der Nachbarschaft. Eine Bauvoranfrage müssen Sie dafür nicht stellen, das Risiko nehmen wir in unsere Rechnung.</p>"""),
            ("Das Grundbuch liegt in Bergheim", """
<p>Pulheim grenzt an Köln, das Grundbuch führt aber das Amtsgericht Bergheim. Den Auszug können Sie dort als Eigentümer anfordern, oder der Notar ruft ihn später ab. Die Bauakte liegt bei der Stadt Pulheim.</p>"""),
        ],
        faq=[
            ("Wer kauft Mehrfamilienhäuser in Pulheim?", "Immo Cousins kauft Mehrfamilienhäuser in Pulheim ab 3 Wohneinheiten, auch in Brauweiler, Stommeln und Sinnersdorf. Käufer ist die Heimkauf CGN GmbH aus Köln."),
            ("Kaufen Sie auch ein Zweifamilienhaus mit Einliegerwohnung?", "Wenn drei abgeschlossene Wohnungen genehmigt sind, ja. Bei zwei Wohnungen passt es meist nicht zu uns."),
            ("Kann ich nach dem Verkauf im Haus wohnen bleiben?", "Darüber lässt sich reden. Am einfachsten ist es, wenn wir den Mietvertrag gleich mit dem Kaufvertrag besprechen."),
        ],
        verwandt=["mehrfamilienhaus-verkaufen-steuer", "mehrfamilienhaus-verkaufen-frechen", "mehrfamilienhaus-verkaufen-koeln-umland"],
    ),
    # ------------------------------------------------------------------
    dict(
        slug="mehrfamilienhaus-verkaufen-wesseling",
        suchwort="mehrfamilienhaus verkaufen wesseling",
        kurz="Mehrfamilienhaus in Wesseling verkaufen",
        title="Mehrfamilienhaus in Wesseling verkaufen | Immo Cousins",
        desc="Mehrfamilienhaus in Wesseling verkaufen: Immo Cousins kauft ab 3 Einheiten in Wesseling-Mitte, Keldenich, Berzdorf und Urfeld. Antwort in 48 Stunden.",
        kicker="Verkaufen in Wesseling",
        h1="Mehrfamilienhaus in Wesseling verkaufen",
        lead="Sie besitzen ein Mehrfamilienhaus in Wesseling und möchten es ohne Aufsehen verkaufen? Immo Cousins kauft ab 3 Wohneinheiten in Wesseling-Mitte, Keldenich, Berzdorf und Urfeld, auch größere Häuser und auch bei Leerstand.",
        fakten=eck(Lage="Wesseling, direkt südlich von Köln"),
        teile=[
            ("Auch größere Mietshäuser", f"""
<p>In Wesseling stehen neben kleinen Mehrfamilienhäusern auch rund {rund("Wesseling", "k13")} Häuser mit 13 und mehr Wohnungen. Für private Käufer sind sie oft zu groß, für große Fonds zu klein. Wir schauen sie uns an, wenn der Kaufpreis bei etwa 4 Mio. € oder darunter liegt.</p>
{bestand("Wesseling")}"""),
            ("Rhein, Bahn und Industrie: die Lage ehrlich gelesen", """
<ul class="haken">
<li><b>Bahn.</b> Die Stadtbahnlinie 16 verbindet Wesseling mit Köln und Bonn. Sie hält auch in Urfeld.</li>
<li><b>Rhein.</b> In Ufernähe prüfen wir die Hochwassergefahrenkarten des Landes. Schreiben Sie dazu, ob der Keller schon einmal voll war und was die Versicherung abdeckt.</li>
<li><b>Chemie.</b> Die großen Werke bringen Mieter mit sicherem Einkommen, aber auch Verkehr und Lärm. Beides fließt in den Preis ein, das eine nach oben, das andere nach unten.</li>
</ul>"""),
            ("Leere Wohnungen vor dem Verkauf: vermieten oder nicht?", """
<p>Steht eine Wohnung leer, fragen viele Eigentümer, ob sie noch schnell vermieten sollen. Für uns müssen Sie das nicht. Eine leere Wohnung können wir gleich sanieren, das ist oft einfacher als mit neuem Mietvertrag. Wenn sich Ihr Verkauf noch länger hinzieht, kann vermieten trotzdem richtig sein.</p>
<p>Was bei bestehenden Mietverträgen gilt, lesen Sie unter <a href="/mehrfamilienhaus-verkaufen-vermietet/">vermietet verkaufen</a>.</p>"""),
            ("Zuständige Stellen", """
<p>Das Grundbuch für Wesseling führt das Amtsgericht <a href="/mehrfamilienhaus-verkaufen-bruehl/">Brühl</a>. Bauakte und Baulasten liegen bei der Stadt Wesseling. Bei größeren Häusern hilft uns außerdem der letzte Prüfbericht für Aufzug, Heizung und Brandschutz, wenn es ihn gibt.</p>"""),
        ],
        faq=[
            ("Wer kauft Mehrfamilienhäuser in Wesseling?", "Immo Cousins kauft Mehrfamilienhäuser in Wesseling ab 3 Wohneinheiten bis etwa 4 Mio. € Kaufpreis. Käufer ist die Heimkauf CGN GmbH aus Köln."),
            ("Stört ein Haus in der Nähe der Werke?", "Nein, solange dort normal gewohnt werden darf. Lärm und Verkehr berücksichtigen wir beim Preis."),
            ("Kaufen Sie ein Haus, das zur Hälfte leer steht?", "Ja. Teilweiser oder kompletter Leerstand ist für uns kein Hindernis."),
        ],
        verwandt=["mehrfamilienhaus-verkaufen-bruehl", "mehrfamilienhaus-verkaufen-vermietet", "mehrfamilienhaus-verkaufen-koeln-umland"],
    ),
    # ------------------------------------------------------------------
    dict(
        slug="mehrfamilienhaus-verkaufen-kerpen",
        suchwort="mehrfamilienhaus verkaufen kerpen",
        kurz="Mehrfamilienhaus in Kerpen verkaufen",
        title="Mehrfamilienhaus in Kerpen verkaufen | Immo Cousins",
        desc="Mehrfamilienhaus in Kerpen verkaufen: Immo Cousins kauft ab 3 Einheiten in Horrem, Sindorf, Türnich und Kerpen selbst. Direkt, Antwort in 48 Stunden.",
        kicker="Verkaufen in Kerpen",
        h1="Mehrfamilienhaus in Kerpen verkaufen",
        lead="Immo Cousins kauft Mehrfamilienhäuser in Kerpen ab 3 Wohneinheiten, in Horrem und Sindorf ebenso wie in Kerpen, Türnich, Brüggen oder Buir. Sie sprechen direkt mit den Käufern und nicht mit einem Callcenter.",
        fakten=eck(Lage="Kerpen mit Horrem und Sindorf"),
        teile=[
            ("Kerpen ist nicht eine Lage, sondern viele", f"""
<p>Die Stadtteile von Kerpen liegen weit auseinander und haben ihren eigenen Charakter. Horrem, Sindorf und Buir liegen an der Bahn nach Köln, in Horrem halten auch Regionalzüge. In anderen Orten braucht man das Auto, dort zählt der Stellplatz mehr. Ein Durchschnittspreis für Kerpen sagt deshalb wenig über Ihr Haus.</p>
{bestand("Kerpen")}"""),
            ("Tagebau und Grundwasser", """
<p>Im rheinischen Revier wird seit Jahrzehnten Grundwasser abgepumpt. Endet der Tagebau, steigt es über einen langen Zeitraum wieder an. Bei Häusern mit tiefem Keller schauen wir deshalb auf die Abdichtung. Auskunft zu Grundwasserständen gibt der Erftverband in Bergheim.</p>
<p>Prüfen Sie im Grundbuch außerdem, ob ein Bergschadenverzicht eingetragen ist. Er ist im Revier verbreitet und macht einen Verkauf nicht unmöglich.</p>"""),
            ("Kleine Häuser, große Reparaturen", f"""
<p>{anteil("Kerpen", "k36", "mfh")} der Mehrfamilienhäuser in Kerpen haben nur drei bis sechs Wohnungen. In so einem Haus verteilt sich jede große Reparatur auf wenige Mieten. Ein neues Dach kann mehrere Jahresmieten kosten. Wurden Fenster oder Bäder nur in einzelnen Wohnungen erneuert, notieren Sie das Jahr je Wohnung.</p>
<p>Wenn Sie vor dieser Entscheidung stehen, rechnen Sie beides durch. Die Seite <a href="/mehrfamilienhaus-verkaufen-oder-behalten/">verkaufen oder behalten</a> hilft dabei. Für den Verkauf an uns müssen Sie vorher <a href="/mehrfamilienhaus-verkaufen-sanierungsbeduerftig/">nichts sanieren</a>.</p>"""),
            ("Amtsgericht am Ort", """
<p>Das Grundbuch führt das Amtsgericht Kerpen, zuständig auch für <a href="/mehrfamilienhaus-verkaufen-frechen/">Frechen</a>. Die Bauakte liegt bei der Stadt Kerpen. Für Häuser aus der Zeit vor 1975 kann es sein, dass Unterlagen noch unter dem Namen der alten Gemeinde geführt werden. Fragen Sie im Zweifel danach.</p>"""),
        ],
        faq=[
            ("Wer kauft Mehrfamilienhäuser in Kerpen?", "Immo Cousins kauft in Kerpen Mehrfamilienhäuser ab 3 Wohneinheiten, zum Beispiel in Horrem, Sindorf und Türnich. Käufer ist die Heimkauf CGN GmbH aus Köln."),
            ("Kaufen Sie auch in Buir oder Blatzheim?", "Ja, wenn das Haus mindestens 3 Wohnungen hat und der Preis zur Lage passt."),
            ("Muss ich einen Bergschaden melden, bevor ich verkaufe?", "Bekannte Schäden müssen Sie dem Käufer nennen. Ob Sie vorher Ansprüche beim Bergbauunternehmen anmelden, besprechen Sie am besten mit einem Anwalt."),
        ],
        verwandt=["mehrfamilienhaus-verkaufen-bergheim", "mehrfamilienhaus-verkaufen-frechen", "mehrfamilienhaus-verkaufen-oder-behalten"],
    ),
    # ------------------------------------------------------------------
    dict(
        slug="mehrfamilienhaus-verkaufen-bergheim",
        suchwort="mehrfamilienhaus verkaufen bergheim",
        kurz="Mehrfamilienhaus in Bergheim verkaufen",
        title="Mehrfamilienhaus in Bergheim verkaufen | Immo Cousins",
        desc="Mehrfamilienhaus in Bergheim an der Erft verkaufen: Immo Cousins kauft ab 3 Einheiten, auch in Quadrath-Ichendorf, Kenten und Niederaußem.",
        kicker="Verkaufen in Bergheim",
        h1="Mehrfamilienhaus in Bergheim an der Erft verkaufen",
        lead="Immo Cousins kauft Mehrfamilienhäuser in Bergheim ab 3 Wohneinheiten, auch in Quadrath-Ichendorf, Kenten, Zieverich, Niederaußem und Glessen. Schicken Sie uns die Eckdaten, wir antworten in 48 Stunden, auch wenn es nicht passt.",
        fakten=eck(Lage="Bergheim, Rhein-Erft-Kreis"),
        teile=[
            ("Günstige Mieten, anderer Preis", f"""
<p>{miete("Bergheim")} je m² Kaltmiete im Schnitt: Das ist der niedrigste Wert aller 23 Städte und Gemeinden, die wir ausgewertet haben. Ein Haus in Bergheim bringt bei gleicher Fläche weniger Miete als eines in Köln, die Reparaturen kosten aber genauso viel. Deshalb liegt der Kaufpreis niedriger, auch wenn das Haus gut in Schuss ist.</p>
{bestand("Bergheim")}"""),
            ("Ein Beispiel mit runden Zahlen", """
<div class="tab"><table>
<thead><tr><th>Haus mit 400 m² Wohnfläche</th><th>Miete 6,50 €</th><th>Miete 9,50 €</th></tr></thead>
<tbody>
<tr><td>Jahreskaltmiete</td><td>31.200 €</td><td>45.600 €</td></tr>
<tr><td>neues Dach für 80.000 €</td><td>2,6 Jahresmieten</td><td>1,8 Jahresmieten</td></tr>
</tbody></table></div>
<p>Die Zahlen sind ein Rechenbeispiel, kein Angebot. Mit Ihren eigenen Werten rechnen Sie im <a href="/mehrfamilienhaus-wert-berechnen/">Wertrechner</a>.</p>"""),
            ("Innenstadt, Quadrath-Ichendorf, Niederaußem", """
<p>Die Erftbahn hält in Bergheim, Zieverich und Quadrath-Ichendorf und bringt Pendler nach Horrem, wo die Züge nach Köln fahren. Der Ausbau zur S-Bahn ist geplant. Wir zahlen dafür heute keinen Aufschlag, aber wir sehen die Richtung.</p>
<p>Im Norden der Stadt haben Kraftwerk und Tagebau das Leben geprägt. Dort fragen wir nach Bergschäden, nach dem Keller und danach, wie leicht sich Wohnungen zuletzt vermieten ließen.</p>"""),
            ("Kurze Wege in der Kreisstadt", """
<p>In Bergheim sitzt das Amtsgericht, das Ihr Grundbuch führt. Es ist auch für <a href="/mehrfamilienhaus-verkaufen-pulheim/">Pulheim</a>, Bedburg und Elsdorf zuständig. Die Bauakte liegt bei der Stadt. Auch der Erftverband, der Auskunft zum Grundwasser gibt, hat hier seinen Sitz.</p>"""),
        ],
        faq=[
            ("Wer kauft Mehrfamilienhäuser in Bergheim?", "Immo Cousins kauft in Bergheim Mehrfamilienhäuser ab 3 Wohneinheiten direkt vom Eigentümer. Käufer ist die Heimkauf CGN GmbH aus Köln."),
            ("Ist mit Bergheim die Stadt an der Erft gemeint?", "Ja, die Kreisstadt im Rhein-Erft-Kreis westlich von Köln. Auch Troisdorf hat einen Stadtteil Bergheim. Dort kaufen wir ebenfalls."),
            ("Kaufen Sie auch bei Mietrückständen?", "Ja. Nennen Sie die Rückstände in der Mieterliste. Wer das Geld bekommt, wird im Kaufvertrag geregelt."),
        ],
        verwandt=["mehrfamilienhaus-verkaufen-kerpen", "mehrfamilienhaus-wert-berechnen", "mehrfamilienhaus-verkaufen-koeln-umland"],
    ),
    # ------------------------------------------------------------------
    dict(
        slug="mehrfamilienhaus-verkaufen-dormagen",
        suchwort="mehrfamilienhaus verkaufen dormagen",
        kurz="Mehrfamilienhaus in Dormagen verkaufen",
        title="Mehrfamilienhaus in Dormagen verkaufen | Immo Cousins",
        desc="Mehrfamilienhaus in Dormagen verkaufen: Immo Cousins kauft ab 3 Einheiten in Horrem, Hackenbroich, Nievenheim und Zons. Direkt, Antwort in 48 Stunden.",
        kicker="Verkaufen in Dormagen",
        h1="Mehrfamilienhaus in Dormagen verkaufen",
        lead="Dormagen liegt zwischen Köln und Düsseldorf und grenzt direkt an den Kölner Norden. Immo Cousins kauft hier Mehrfamilienhäuser ab 3 Wohneinheiten, direkt vom Eigentümer.",
        fakten=eck(Lage="Dormagen, nördlich von Köln"),
        teile=[
            (f"Rund {rund('Dormagen')} Häuser ab drei Wohnungen", f"""
<p>Etwa jedes fünfte Wohnhaus in Dormagen ist ein Mehrfamilienhaus. Mehr als die Hälfte aller Wohnungen liegt darin. Die Mieten liegen mit {miete("Dormagen")} je m² im Schnitt deutlich unter Köln, obwohl S-Bahn und Regionalzüge in beide Großstädte fahren.</p>
{bestand("Dormagen")}"""),
            ("Zwischen Chempark und Zons", """
<ul class="haken">
<li><b>Mitte, Horrem und Rheinfeld.</b> Nah am Bahnhof und am Chempark. Hier lassen sich Wohnungen auch an Beschäftigte der Werke vermieten.</li>
<li><b>Hackenbroich und Delhoven.</b> Hier gibt es auch größere Wohnanlagen. Gehört Ihr Haus zu einer Anlage, brauchen wir die Regelung für Wege, Heizung und Stellplätze.</li>
<li><b>Nievenheim und Delrath.</b> Mit eigener S-Bahn-Station, dazu ruhige Straßen mit kleineren Häusern.</li>
<li><b>Zons und Stürzelberg.</b> In der alten Zollstadt spielt der Denkmalschutz mit, am Rhein der Hochwasserschutz.</li>
</ul>"""),
            ("Andere Ämter als in Köln", """
<p>Dormagen gehört zum Rhein-Kreis Neuss. Das Grundbuch führt das Amtsgericht Neuss, die Bauakte liegt bei der Stadt Dormagen. Für Sie ändert das wenig: Sie dürfen den Notar frei wählen, auch einen in Köln. Üblich ist, dass der Käufer ihn vorschlägt und bezahlt. Sind Sie mit unserem Vorschlag nicht einverstanden, nehmen wir einen anderen.</p>"""),
            ("Was wir zuerst fragen", """
<p>Wie viele Wohnungen, wie viel Kaltmiete im Jahr, welche Heizung, was steht leer? Mehr braucht es nicht. Haben Sie das Haus geerbt, hilft Ihnen zusätzlich unsere Seite für <a href="/mehrfamilienhaus-verkaufen-erbengemeinschaft/">Erbengemeinschaften</a>. Alle Kriterien stehen im <a href="/ankaufsprofil/">Ankaufsprofil</a>.</p>"""),
        ],
        faq=[
            ("Wer kauft Mehrfamilienhäuser in Dormagen?", "Immo Cousins kauft in Dormagen Mehrfamilienhäuser ab 3 Wohneinheiten. Käufer ist die Heimkauf CGN GmbH aus Köln."),
            ("Kaufen Sie auch weiter nördlich, in Neuss oder Düsseldorf?", "Nein. Unser Gebiet ist Köln mit dem Umland. Dormagen gehört dazu, Neuss und Düsseldorf nicht."),
            ("Muss ich zum Notar nach Neuss?", "Nein. Der Kaufvertrag kann bei jedem Notar in Deutschland beurkundet werden."),
        ],
        verwandt=["mehrfamilienhaus-verkaufen-erbengemeinschaft", "mehrfamilienhaus-verkaufen-koeln", "mehrfamilienhaus-verkaufen-koeln-umland"],
    ),
    # ------------------------------------------------------------------
    dict(
        slug="mehrfamilienhaus-verkaufen-troisdorf",
        suchwort="mehrfamilienhaus verkaufen troisdorf",
        kurz="Mehrfamilienhaus in Troisdorf verkaufen",
        title="Mehrfamilienhaus in Troisdorf verkaufen | Immo Cousins",
        desc="Mehrfamilienhaus in Troisdorf verkaufen: Immo Cousins kauft ab 3 Einheiten in Troisdorf-Mitte, Spich, Sieglar und Oberlar. Antwort in 48 Stunden.",
        kicker="Verkaufen in Troisdorf",
        h1="Mehrfamilienhaus in Troisdorf verkaufen",
        lead="Immo Cousins kauft Mehrfamilienhäuser in Troisdorf ab 3 Wohneinheiten: in der Innenstadt, in Spich, Sieglar, Oberlar und Friedrich-Wilhelms-Hütte. Vermietet oder leer, mit neuer oder alter Heizung.",
        fakten=eck(Lage="Troisdorf, südöstlich von Köln"),
        teile=[
            ("Wenig Leerstand, viele kleine Mietshäuser", f"""
<p>Rund {rund("Troisdorf")} Häuser in Troisdorf haben drei oder mehr Wohnungen, das ist fast jedes vierte Wohnhaus. Nur {leer("Troisdorf")} der Wohnungen standen beim Zensus leer, weniger als in Köln. Eine freie Wohnung ist hier also schnell wieder vermietet, wenn sie in Ordnung ist.</p>
{bestand("Troisdorf")}"""),
            ("Gute Bahn, naher Flughafen", """
<p>Am Bahnhof Troisdorf und in Spich hält die S-Bahn nach Köln, dazu kommen Regionalzüge. Der Flughafen Köln/Bonn liegt nebenan. Er bringt Arbeitsplätze und je nach Straße auch Fluglärm. Schreiben Sie uns, ob im Haus schon Schallschutzfenster eingebaut wurden. Gab es dafür einen Zuschuss, legen Sie den Bescheid dazu.</p>"""),
            ("Alte Industriestadt: auf den Boden achten", """
<p>Troisdorf ist mit Eisen, Sprengstoff und Kunststoff gewachsen. Bei Häusern auf oder neben früheren Werksflächen fragen wir nach Altlasten. Auskunft gibt das Altlastenkataster des Rhein-Sieg-Kreises. Eine Eintragung heißt nicht, dass etwas im Boden ist. Sie heißt, dass man genauer hinschauen sollte.</p>
<p>Uns ist lieber, Sie nennen den Punkt am Anfang, als dass er beim Notar auftaucht.</p>"""),
            ("Wo die Akten liegen", """
<p>Das Grundbuch führt das Amtsgericht Siegburg, die Bauakte die Stadt Troisdorf. Für kleine Häuser reicht uns am Anfang eine <a href="/mieterliste-vorlage/">Mieterliste</a> und ein Foto vom Heizungsraum. Steht eine Wohnung leer, schreiben Sie dazu, seit wann, warum und was sie zuletzt an Miete brachte. Welche Häuser wir insgesamt suchen, steht im <a href="/ankaufsprofil/">Ankaufsprofil</a>.</p>"""),
        ],
        faq=[
            ("Wer kauft Mehrfamilienhäuser in Troisdorf?", "Immo Cousins kauft in Troisdorf Mehrfamilienhäuser ab 3 Wohneinheiten, auch in Spich, Sieglar und Oberlar. Käufer ist die Heimkauf CGN GmbH aus Köln."),
            ("Ist Fluglärm ein Grund für eine Absage?", "Nein. Er wirkt sich auf Miete und Preis aus, mehr nicht."),
            ("Kaufen Sie auch in Siegburg oder Sankt Augustin?", "Unser Gebiet reicht bis etwa 10 km hinter die Kölner Stadtgrenze. Bei Siegburg und Sankt Augustin entscheidet deshalb die genaue Lage. Fragen Sie kurz nach."),
        ],
        verwandt=["mehrfamilienhaus-verkaufen-vermietet", "mehrfamilienhaus-verkaufen-koeln", "mehrfamilienhaus-verkaufen-koeln-umland"],
    ),
]


# ----------------------------------------------------------------------
# Umland: eine Tabelle für alle Orte und Kurztexte für Orte ohne eigene Seite
EIGENE = {s["kurz"].removeprefix("Mehrfamilienhaus in ").removesuffix(" verkaufen"): s["slug"] for s in ORTSSEITEN}
EIGENE |= {"Hürth": "mehrfamilienhaus-verkaufen-huerth", "Frechen": "mehrfamilienhaus-verkaufen-frechen"}

KLEINERE = {
    "Langenfeld": ("Amtsgericht Langenfeld", "Langenfeld liegt zwischen Köln und Düsseldorf und hat gleich zwei S-Bahn-Stationen. Fast jedes fünfte Wohnhaus hat hier drei oder mehr Wohnungen. Weil beide Großstädte nah sind, lohnt es sich, Angebote aus beiden Richtungen zu vergleichen."),
    "Bornheim": ("Amtsgericht Bonn", "Bornheim zieht sich am Vorgebirge entlang bis zum Rhein. Die Stadtbahnlinien 16 und 18 fahren nach Köln und Bonn. Zu manchem Haus gehört Gartenland, das getrennt im Grundbuch steht. Nennen Sie uns bitte alle Flurstücke."),
    "Monheim am Rhein": ("Amtsgericht Langenfeld", "In Monheim sind Mehrfamilienhäuser größer als sonst im Umland: Mehr als die Hälfte hat sieben oder mehr Wohnungen. Bei solchen Häusern fragen wir früh nach Aufzug, Tiefgarage und Heizzentrale."),
    "Niederkassel": ("Amtsgericht Siegburg", "Lülsdorf, Ranzel, Rheidt und Mondorf liegen am Rhein gegenüber von Wesseling und Bonn. Personenzüge gibt es nicht, dafür kurze Wege nach Porz. Hier überwiegen Häuser mit drei bis sechs Wohnungen, oft mit eigenem Hof."),
    "Erftstadt": ("Amtsgericht Brühl", "In Liblar und Lechenich gibt es kleinere Mietshäuser, sonst prägen Einfamilienhäuser die Stadt. Seit dem Hochwasser im Juli 2021 ist die wichtigste Frage: War das Haus betroffen, und was wurde danach erneuert? Rechnungen und Trocknungsprotokolle helfen sehr."),
    "Leichlingen": ("Amtsgericht Leverkusen", "Leichlingen hat einen Bahnhof an der Strecke zwischen Köln und Wuppertal. Im Tal der Wupper fragen wir nach Hochwasser, oben in Witzhelden eher nach Stellplätzen."),
    "Rösrath": ("Amtsgericht Bergisch Gladbach", "Rösrath und Hoffnungsthal haben Bahnanschluss nach Köln und viel Wald ringsum. Mietshäuser sind hier knapp. Umso wichtiger ist ein realistischer Vergleich, denn passende Verkäufe in der Nachbarschaft gibt es selten."),
    "Overath": ("Amtsgericht Bergisch Gladbach", "Overath liegt an Agger, Bahn und Autobahn. Leer stehen hier vergleichsweise viele Wohnungen. Nennen Sie uns bei Leerstand den Grund: Sanierung, Zuschnitt oder schlicht keine Zeit zum Vermieten."),
    "Burscheid": ("Amtsgericht Leverkusen", "Burscheid hat keinen Personenbahnhof, aber eine schnelle Autobahn. Anders als in den meisten Nachbarstädten gilt hier keine Mietpreisbremse. Bei leeren Wohnungen spielt das für Käufer eine Rolle, und damit auch für den Preis."),
    "Odenthal": ("Amtsgericht Bergisch Gladbach", "In Odenthal ist weniger als jedes zehnte Wohnhaus ein Mehrfamilienhaus. Auch hier gilt keine Mietpreisbremse. Achten Sie bei Häusern am Ortsrand auf Kläranlage, Zufahrt und Landschaftsschutz."),
    "Rommerskirchen": ("Amtsgericht Grevenbroich", "Rommerskirchen ist der kleinste Markt in unserer Übersicht. Der Bahnhof liegt an der Strecke zwischen Köln und Mönchengladbach. Bei umgebauten Höfen brauchen wir die Baugenehmigung für jede Wohnung."),
}


def anker(ort):
    t = ort.lower().replace("ä", "ae").replace("ö", "oe").replace("ü", "ue").replace("ß", "ss")
    return "".join(z if z.isalnum() else "-" for z in t)


def umland_tabelle():
    zeilen = []
    for ort, x in sorted(((o, x) for o, x in ORTE.items() if o != "Köln"), key=lambda p: -p[1]["mfh"]):
        ziel = f"/{EIGENE[ort]}/" if ort in EIGENE else f"#{anker(ort)}"
        zeilen.append(f'<tr><td><a href="{ziel}">{ort}</a></td><td>{rund(ort)}</td><td>{anteil(ort)}</td><td>{miete(ort)}</td><td>{leer(ort)}</td></tr>')
    return ('<div class="tab"><table>\n<thead><tr><th>Ort</th><th>Häuser ab 3 Wohnungen</th><th>Anteil</th><th>Kaltmiete je m²</th><th>Leerstand</th></tr></thead>\n<tbody>\n'
            + "\n".join(zeilen) + f"\n</tbody></table></div>\n{QUELLE}")


assert set(EIGENE) | set(KLEINERE) == set(ORTE) - {"Köln"}, "Ort ohne Seite und ohne Kurztext"
umland = [x for o, x in ORTE.items() if o != "Köln"]

ORTSSEITEN.append(dict(
    slug="mehrfamilienhaus-verkaufen-koeln-umland",
    suchwort="mehrfamilienhaus verkaufen kölner umland",
    kurz="Mehrfamilienhaus im Kölner Umland verkaufen",
    title="Mehrfamilienhaus verkaufen im Kölner Umland | Immo Cousins",
    desc="Mehrfamilienhaus im Kölner Umland verkaufen: 22 Städte und Gemeinden im Vergleich, mit Mieten, Leerstand und Zahl der Häuser. Immo Cousins kauft direkt.",
    kicker="Verkaufen im Umland",
    h1="Mehrfamilienhaus im Kölner Umland verkaufen",
    lead="Immo Cousins kauft Mehrfamilienhäuser ab 3 Wohneinheiten nicht nur in Köln, sondern auch in den Städten und Gemeinden ringsum. Hier sehen Sie, wie sich 22 Orte unterscheiden und was das für einen Verkauf bedeutet.",
    fakten=eck(Lage="Kölner Umland, bis etwa 10 km ab der Stadtgrenze"),
    teile=[
        ("22 Orte im Vergleich", f"""
<p>Rund um Köln gibt es etwa {punkt(round(sum(x["mfh"] for x in umland), -2))} Häuser mit drei oder mehr Wohnungen. In der Stadt selbst sind es rund {punkt(round(ORTE["Köln"]["mfh"], -2))}. Ein Klick auf den Ort führt zu den Einzelheiten.</p>
{umland_tabelle()}"""),
        ("Was die Zahlen für Verkäufer bedeuten", f"""
<ul class="haken">
<li><b>Miete.</b> Zwischen {miete("Bergheim")} in Bergheim und {miete("Hürth")} in Hürth liegen fast 30 %. Bei gleichem Haus macht das einen großen Teil des Preisunterschieds aus.</li>
<li><b>Leerstand.</b> In keinem Ort stehen viele Wohnungen leer. Ist eine Wohnung in Ordnung, findet sich meist ein Mieter. Leerstand vor dem Verkauf muss Sie also nicht nervös machen.</li>
<li><b>Größe.</b> Im Umland überwiegen Häuser mit drei bis sechs Wohnungen. Dafür interessieren sich eher private Käufer und kleine Firmen wie wir als große Gesellschaften.</li>
</ul>
<p>Die Mieten sind Durchschnitte über alte und neue Verträge aus dem Jahr 2022. Neue Verträge liegen heute meist darüber.</p>"""),
        ("Mietpreisbremse: fast überall, aber nicht überall", f"""
<p>In Köln und in 20 der 22 Orte gilt die Mietpreisbremse. Ausnahmen sind Odenthal und Burscheid. Festgelegt ist das in der {MIETSCHVO}. In denselben Orten darf eine Anpassung an die ortsübliche Miete in drei Jahren höchstens 15 % betragen. Wird ein vermietetes Haus in Eigentumswohnungen aufgeteilt und verkauft, sind die Mieter dort acht Jahre lang vor einer Kündigung wegen Eigenbedarfs geschützt.</p>
<p>Ein Käufer, der verspricht, die Mieten schnell zu verdoppeln, rechnet also falsch. Fragen Sie nach, wenn ein Angebot auffällig hoch ist. Was für Mieter beim Verkauf gilt, steht unter <a href="/mehrfamilienhaus-verkaufen-vermietet/">vermietet verkaufen</a>.</p>"""),
        ("Die kleineren Orte von Bornheim bis Rösrath", "\n" + "\n".join(
            f'<h3 id="{anker(ort)}">{ort}</h3>\n<p>{text} Das Grundbuch führt das {gericht}.</p>' for ort, (gericht, text) in KLEINERE.items())),
        ("Zwei Fragen, bevor Sie uns schreiben", """
<p>Hat das Haus mindestens drei abgeschlossene Wohnungen? Und liegt es höchstens etwa 10 km hinter der Kölner Stadtgrenze? Dann lohnt sich eine Anfrage. Alle Kriterien stehen im <a href="/ankaufsprofil/">Ankaufsprofil</a>. Für Häuser in der Stadt lesen Sie unter <a href="/mehrfamilienhaus-verkaufen-koeln/">Mehrfamilienhaus in Köln verkaufen</a> weiter.</p>"""),
    ],
    faq=[
        ("Wie weit um Köln kauft Immo Cousins Mehrfamilienhäuser?", "Bis etwa 10 km ab der Stadtgrenze. Dazu gehören zum Beispiel Leverkusen, Bergisch Gladbach, Troisdorf, Wesseling, Brühl, Hürth, Frechen, Kerpen, Bergheim, Pulheim und Dormagen."),
        ("In welcher Stadt im Umland gibt es die meisten Mehrfamilienhäuser?", f"In Leverkusen. Beim Zensus 2022 waren es rund {rund('Leverkusen')} Häuser mit drei oder mehr Wohnungen, gefolgt von Bergisch Gladbach mit rund {rund('Bergisch Gladbach')}."),
        ("Gilt im Kölner Umland die Mietpreisbremse?", "In fast allen Orten, zum Beispiel in Hürth, Frechen, Pulheim, Brühl, Leverkusen und Bergisch Gladbach. In Odenthal und Burscheid gilt sie nicht."),
    ],
    verwandt=["mehrfamilienhaus-verkaufen-koeln-stadtteile", "ankaufsprofil", "mehrfamilienhaus-verkaufen-leverkusen"],
    recht=True,
))


# ----------------------------------------------------------------------
# Kölner Stadtteile: eine Seite, neun Bezirke, 86 Zeilen
QUELLE_STADT = """<p class="quelle">Quelle: Stadt Köln, Amt für Stadtentwicklung und Statistik, Statistischer Datenkatalog (<a href="https://www.govdata.de/dl-de/by-2-0" rel="noopener" target="_blank">Datenlizenz Deutschland, Namensnennung 2.0</a>) und Kölner Stadtteilinformationen, Zahlen 2025. Stand 31. Dezember 2025, eigene Berechnung. „Ab 3 Wohnungen“ sind alle Wohngebäude außer Ein- und Zweifamilienhäusern, darin stecken auch einige Wohnheime.</p>"""

VEEDEL = {n.replace("Altstadt/", "Altstadt-").replace("Neustadt/", "Neustadt-"): v for n, v in STADT["stadtteile"].items()}


def gross(v):
    """Wohngebäude, die keine Ein- oder Zweifamilienhäuser sind."""
    return v["wohngebaeude"] * (1 - v["anteil_ein_zweifamilienhaeuser_prozent"] / 100)


def kaufmaennisch(x):
    """Rundet ,5 immer auf. round() rundet zur geraden Zahl und macht aus 84,5 eine 84."""
    return int(x + 0.5)


def quote(v):
    return f"{kaufmaennisch(100 - v['anteil_ein_zweifamilienhaeuser_prozent'])} %"


def zehner(name):
    return punkt(round(gross(VEEDEL[name]), -1))


def flaeche(v):
    return f"{kaufmaennisch(v['wohnflaeche_je_wohnung_m2'])}\u00a0m²"


def bezirk(name, text):
    zeilen = sorted(((n, v) for n, v in VEEDEL.items() if v["bezirk"] == name), key=lambda p: -gross(p[1]))
    return (f"Stadtbezirk {name}", f"\n{text.strip()}\n"
            '<div class="tab"><table>\n<thead><tr><th>Stadtteil</th><th>Häuser ab 3 Wohnungen</th><th>Anteil</th><th>Wohnungen</th><th>Fläche je Wohnung</th></tr></thead>\n<tbody>\n'
            + "\n".join(f'<tr id="{anker(n)}"><td>{n}</td><td>{punkt(max(10, round(gross(v), -1)))}</td><td>{quote(v)}</td><td>{punkt(v["wohnungen"])}</td><td>{flaeche(v)}</td></tr>' for n, v in zeilen)
            + "\n</tbody></table></div>")


BEZIRKE = [
    bezirk("Innenstadt", f"""
<p>In der Neustadt-Süd sind {quote(VEEDEL["Neustadt-Süd"])} der Wohnhäuser größer als ein Zweifamilienhaus. Das ist der höchste Anteil in ganz Köln. Verkauft werden hier Altbauten und Nachkriegshäuser, oft mit Laden oder Büro im Erdgeschoss. Klären Sie früh, welche Fläche als Gewerbe genehmigt ist und ob das Haus unter Denkmalschutz steht. Im Severinsviertel in der Altstadt-Süd gilt zusätzlich <a href="/milieuschutz-koeln-hausverkauf/">Milieuschutz</a>. Deutz gehört ebenfalls zum Bezirk, liegt aber auf der rechten Rheinseite.</p>"""),
    bezirk("Lindenthal", f"""
<p>Sülz und Lindenthal haben zusammen rund {punkt(round(gross(VEEDEL["Sülz"]) + gross(VEEDEL["Lindenthal"]), -2))} größere Wohnhäuser. Die Universität und die Kliniken sorgen für Nachfrage nach kleinen Wohnungen. Leben im Haus Wohngemeinschaften, schreiben Sie dazu, ob es einen gemeinsamen Vertrag gibt oder einen je Zimmer. Weiter draußen, in Weiden, Lövenich und Widdersdorf, sind Mehrfamilienhäuser die Ausnahme. Westlich davon schließt <a href="/mehrfamilienhaus-verkaufen-frechen/">Frechen</a> an.</p>"""),
    bezirk("Ehrenfeld", f"""
<p>Der Stadtteil Ehrenfeld hat mit rund {zehner("Ehrenfeld")} die meisten größeren Wohnhäuser aller Kölner Stadtteile. Typisch sind schmale Grundstücke, Hinterhäuser und frühere Werkstätten im Hof. Beim Hinterhaus zählt, ob es als Wohnung genehmigt ist. Für Ehrenfeld Ost gilt Milieuschutz. In Bickendorf und Ossendorf ist jede vierte bis fünfte Wohnung öffentlich gefördert. Läuft bei Ihrem Haus noch eine Bindung, legen Sie den Förderbescheid dazu.</p>"""),
    bezirk("Nippes", f"""
<p>Drei von vier Wohnhäusern in Nippes und Riehl haben mehr als zwei Wohnungen, in Longerich ist es nicht einmal jedes vierte. Der Bezirk wechselt also schnell von dichten Straßen zu Gärten. Bei Häusern aus den Fünfziger- und Sechzigerjahren, etwa in Niehl oder Bilderstöckchen, lohnt der Blick auf Dämmung und Heizung, bevor über den Preis gesprochen wird. Wie wir damit umgehen, steht unter <a href="/mehrfamilienhaus-verkaufen-sanierungsbeduerftig/">sanierungsbedürftig verkaufen</a>.</p>"""),
    bezirk("Rodenkirchen", f"""
<p>Zollstock, Raderberg und Bayenthal sind städtisch, Rondorf, Weiß und Immendorf eher dörflich. Allein in Zollstock stehen rund {zehner("Zollstock")} Häuser ab drei Wohnungen, mit im Schnitt {flaeche(VEEDEL["Zollstock"])} je Wohnung. In Marienburg sind die Wohnungen mit {flaeche(VEEDEL["Marienburg"])} deutlich größer, einige davon in geteilten Villen. Ist Ihr Haus schon in Eigentumswohnungen aufgeteilt, schicken Sie die Teilungserklärung mit. Am südlichen Rand beginnt <a href="/mehrfamilienhaus-verkaufen-wesseling/">Wesseling</a>.</p>"""),
    bezirk("Mülheim", f"""
<p>Im Stadtteil Mülheim gibt es rund {zehner("Mülheim")} größere Wohnhäuser, das ist der höchste Wert auf der rechten Rheinseite. Im Gebiet Mülheim Süd-West gilt Milieuschutz. Dellbrück und Holweide haben ebenfalls viele Mietshäuser, meist kleiner und mit Garten. Dort fragen wir nach Anbauten und Garagen, weil sie nicht immer in der Bauakte stehen. Nördlich liegt <a href="/mehrfamilienhaus-verkaufen-leverkusen/">Leverkusen</a>, östlich <a href="/mehrfamilienhaus-verkaufen-bergisch-gladbach/">Bergisch Gladbach</a>.</p>"""),
    bezirk("Kalk", f"""
<p>In Kalk sind {quote(VEEDEL["Kalk"])} der Wohnhäuser größer als ein Zweifamilienhaus. Das ist mehr als in der Altstadt. Die Wohnungen sind mit im Schnitt {flaeche(VEEDEL["Kalk"])} klein und gut vermietbar. Für Kalk Mitte hat der Rat im Oktober 2026 eine Erhaltungssatzung beschlossen, das sollten Käufer von Anfang an einrechnen. In Brück und Rath/Heumar ist das Bild umgekehrt: viele Einfamilienhäuser, wenige Mietshäuser.</p>"""),
    bezirk("Porz", f"""
<p>Porz besteht aus 16 Stadtteilen, vom dichten Zentrum bis zum Dorf am Rhein. Im Stadtteil Porz selbst hat fast jedes zweite Wohnhaus drei oder mehr Wohnungen, in Langel und Libur kaum eines. Rund um Wahnheide, Grengel und Lind spielt der Flughafen eine Rolle. Schallschutzfenster und alte Zuschussbescheide gehören hier zu den Unterlagen. Poll liegt am nächsten an der Innenstadt. Hinter Lind und Libur geht es nach <a href="/mehrfamilienhaus-verkaufen-troisdorf/">Troisdorf</a>.</p>"""),
    bezirk("Chorweiler", f"""
<p>Im Kölner Norden prägen Einfamilienhäuser das Bild. Die meisten größeren Wohnhäuser stehen in Worringen. In Orten wie Pesch oder Esch/Auweiler gibt es nur wenige, dort fehlen oft Vergleichspreise. Umso wichtiger ist die Miete. Westlich liegt <a href="/mehrfamilienhaus-verkaufen-pulheim/">Pulheim</a>, nördlich <a href="/mehrfamilienhaus-verkaufen-dormagen/">Dormagen</a>.</p>"""),
]
assert len(VEEDEL) == 86 and len(BEZIRKE) == len(STADT["stadtbezirke"]) == 9

SPITZE = sorted(VEEDEL.items(), key=lambda p: -gross(p[1]))[:8]

ORTSSEITEN.append(dict(
    slug="mehrfamilienhaus-verkaufen-koeln-stadtteile",
    suchwort="mehrfamilienhäuser köln stadtteile",
    kurz="Mehrfamilienhäuser in den Kölner Stadtteilen",
    title="Mehrfamilienhäuser in allen Kölner Stadtteilen | Immo Cousins",
    desc="Mehrfamilienhaus verkaufen in Ehrenfeld, Nippes, Sülz oder Mülheim: Zahlen zu Mietshäusern in allen 86 Kölner Stadtteilen und was beim Verkauf zählt.",
    kicker="Köln nach Stadtteilen",
    h1="Mehrfamilienhäuser in Köln: alle 86 Stadtteile",
    lead="Ein Haus in Ehrenfeld verkauft sich anders als eines in Porz. Diese Übersicht zeigt für jeden Kölner Stadtteil, wie viele größere Wohnhäuser es gibt und worauf wir beim Ankauf achten. Immo Cousins kauft ab 3 Wohneinheiten, links und rechts des Rheins.",
    fakten=eck(Lage="Köln, links- und rechtsrheinisch"),
    teile=[
        ("Wo die meisten Mehrfamilienhäuser stehen", f"""
<p>In Köln haben rund {punkt(round(gross(STADT["stadt"]["Köln"]), -2))} Wohngebäude mehr als zwei Wohnungen. Sie verteilen sich sehr ungleich. In diesen acht Stadtteilen stehen die meisten:</p>
<ol class="schritte">
""" + "\n".join(f'<li><b><a href="#{anker(n)}">{n}</a></b>, Bezirk {v["bezirk"]}: rund {punkt(round(gross(v), -1))} Häuser, {quote(v)} aller Wohngebäude</li>' for n, v in SPITZE) + f"""
</ol>
{QUELLE_STADT}"""),
        *BEZIRKE,
        ("Vom Stadtteil zum einzelnen Haus", """
<p>Eine Statistik ersetzt keinen Blick auf das Haus. Zwei Straßen weiter kann die Lage schon eine andere sein. Für eine erste Einschätzung brauchen wir Straße, Zahl der Wohnungen und Jahreskaltmiete. Wie ein direkter Verkauf abläuft und welche Kosten anfallen, steht auf der Seite <a href="/mehrfamilienhaus-verkaufen-koeln/">Mehrfamilienhaus in Köln verkaufen</a>. Liegt Ihr Haus knapp hinter der Stadtgrenze, hilft die Übersicht zum <a href="/mehrfamilienhaus-verkaufen-koeln-umland/">Kölner Umland</a>.</p>"""),
    ],
    faq=[
        ("In welchem Kölner Stadtteil gibt es die meisten Mehrfamilienhäuser?", f"In {SPITZE[0][0]}. Dort standen Ende 2025 rund {punkt(round(gross(SPITZE[0][1]), -1))} Wohngebäude mit mehr als zwei Wohnungen, gefolgt von {SPITZE[1][0]} und {SPITZE[2][0]}."),
        ("Kauft Immo Cousins Mehrfamilienhäuser in Ehrenfeld, Nippes und Sülz?", "Ja, ab 3 Wohneinheiten und bis etwa 4 Mio. € Kaufpreis. Ob ein Haus passt, entscheiden Lage, Zustand, Mieten und Preis zusammen."),
        ("Kaufen Sie auch in Mülheim, Kalk oder Porz?", "Ja, wir kaufen auch rechtsrheinisch. Schicken Sie uns die Eckdaten, dann bekommen Sie in 48 Stunden eine Antwort, auch wenn es eine Absage ist."),
    ],
    verwandt=["mehrfamilienhaus-verkaufen-koeln", "milieuschutz-koeln-hausverkauf", "mehrfamilienhaus-verkaufen-koeln-umland"],
))
