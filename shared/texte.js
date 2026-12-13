/**
 * Einwilligungstexte. Browser zeigt sie an, der Server protokolliert genau
 * diesen Wortlaut mit Version. Jede Textaenderung bekommt eine neue Version.
 * ENTWURF - Wortlaut vor Go-live vom Anwalt pruefen lassen.
 */
export const EINWILLIGUNG = {
  nutzung: {
    // Seit 13.12.: Zustimmung per Klick auf "Code schicken" statt Pflicht-Haekchen.
    version: 'nutzung-2026-12-entwurf-2',
    text: 'Mit dem Klick auf „Code schicken“ akzeptiere ich die Nutzungsbedingungen und habe den Datenschutzhinweis gelesen.',
  },
  benachrichtigung: {
    version: 'benachrichtigung-2026-12-entwurf',
    text: 'Schreibt mir eine E-Mail, wenn es neue Marktdaten für meine Immobilien gibt (höchstens zweimal im Jahr). Jederzeit abbestellbar.',
  },
  werbung: {
    version: 'werbung-2026-12-entwurf',
    text: 'Ich möchte Angebote, Tipps und Ankauf-Hinweise von immo.cousins per E-Mail bekommen. Jederzeit abbestellbar.',
  },
  kontakt: {
    version: 'kontakt-2026-12-entwurf',
    text: 'Ja, meldet euch mit einem Angebot für diese Immobilie. Ihr dürft mich dazu per E-Mail und, falls angegeben, telefonisch kontaktieren. Jederzeit widerrufbar.',
  },
  kaufpreisdaten: {
    // Keine Einwilligung, sondern berechtigtes Interesse mit Widerspruch: erteilt = 0 heisst Widerspruch.
    version: 'kaufpreisdaten-2026-12-entwurf-widerspruch',
    text: 'Kaufpreise, Mieten und Angaben zu meinen Immobilien fließen ohne Namen, E-Mail-Adresse und Hausnummer in die Marktdaten ein (Bewertungen verbessern, Statistiken nur zusammengefasst ab 5 Fällen je Gebiet).',
  },
  kaufsuche: {
    version: 'kaufsuche-2026-12-entwurf',
    text: 'Ja, schickt mir passende Immobilien und meldet euch dazu per E-Mail und, falls angegeben, telefonisch. Jederzeit widerrufbar.',
  },
};

/* Auswahl fuer "Was hast du vor?" und die Kaufsuche (Server und Browser) */
export const VORHABEN = { beobachten: 'Nur Wert beobachten', verkauf_ueberlegt: 'Verkauf überlegen', verkauf_geplant: 'Verkaufen' };
export const ZEITRAUM = { '0-6': 'In den nächsten 6 Monaten', '6-12': 'In 6 bis 12 Monaten', spaeter: 'Später' };
export const KAUF_ART = { wohnung: 'Wohnung', haus: 'Haus', mfh: 'Mehrfamilienhaus' };
export const KAUF_ZWECK = { selbst: 'Selbst nutzen', anlage: 'Kapitalanlage' };

export const HAFTUNG = 'Schätzung auf Basis von Marktdaten, Stand 01.01.2026. Kein Gutachten, keine Anlage-, Steuer- oder Rechtsberatung. Der tatsächliche Wert kann deutlich abweichen.';
export const INTERESSENKONFLIKT = 'Wir kaufen selbst Immobilien an. Die Schätzung wird unabhängig davon berechnet. Ein Ankaufsangebot kann vom Schätzwert abweichen.';
export const MIETHINWEIS = 'Grobe Orientierung, keine Mietspiegel-Auskunft.';
export const RUECKRECHNUNG = 'Rückrechnung über den Marktindex. Zeigt die Marktbewegung, nicht deinen individuellen Verlauf.';

/*
 * Freiwillige Detailangaben zur Immobilie (Server und Browser). Fliessen nicht
 * in die Schaetzung ein, nur in Bericht und Ankaufsanfrage. art: nur fuer 1 Wohnung / 2 Haus.
 */
export const DETAILS = {
  aussen: { titel: 'Außenbereich', mehrfach: true, werte: { balkon: 'Balkon', loggia: 'Loggia', terrasse: 'Terrasse', garten: 'Garten' } },
  aufzug: { titel: 'Aufzug', art: 1, werte: { ja: 'Ja', nein: 'Nein' } },
  keller: { titel: 'Kellerraum', art: 1, werte: { ja: 'Ja', nein: 'Nein' } },
  stellplatz: { titel: 'Stellplatz', werte: { keiner: 'Keiner', aussen: 'Außenstellplatz', garage: 'Garage', tief: 'Tiefgarage' } },
  heizung: { titel: 'Heizung', werte: { gas: 'Gas', oel: 'Öl', fern: 'Fernwärme', wp: 'Wärmepumpe', holz: 'Pellets/Holz', strom: 'Strom', andere: 'Andere' } },
  energie: { titel: 'Energieklasse', auswahl: true, werte: { 'A+': 'A+', A: 'A', B: 'B', C: 'C', D: 'D', E: 'E', F: 'F', G: 'G', H: 'H', unbekannt: 'Weiß ich nicht' } },
};
/* Jahr der letzten Modernisierung */
export const MODERNISIERT = { dach: 'Dach', fenster: 'Fenster', heizung: 'Heizung', bad: 'Bad', elektrik: 'Elektrik' };

export const MARKTDATEN_HINWEIS = 'Fließt anonym in unsere Marktdaten ein. Widerspruch jederzeit in den Einstellungen.';

/**
 * Kommentar zur eigenen Kaltmiete im Vergleich zur geschaetzten Marktmiete der Lage.
 * Nie eine konkrete Erhoehungsempfehlung, nur Einordnung und Potenzial.
 * @returns {{stufe: 'hoch'|'markt'|'luft'|'tief', text: string}}
 */
export function mietKommentar(ist, markt) {
  const abw = (ist / markt - 1) * 100, p = Math.round(Math.abs(abw));
  const e = n => Math.round(n / 10) * 10 + ' €';
  if (abw > 5) return { stufe: 'hoch', text: `Glückwunsch, deine Wohnung ist stark vermietet: rund ${p} % über dem Schnitt der Lage (laut unserer Schätzung). Das stützt den Wert für Anleger.` };
  if (abw >= -10) return { stufe: 'markt', text: 'Sauber vermietet. Deine Miete liegt im üblichen Rahmen für die Lage (laut unserer Schätzung).' };
  if (abw >= -25) return { stufe: 'luft', text: `Da ist Luft nach oben: rund ${e(markt - ist)} im Monat unter dem Schnitt der Lage (laut unserer Schätzung). Mieterhöhungen sind gesetzlich begrenzt, bei einer Neuvermietung zeigt sich das Potenzial.` };
  return { stufe: 'tief', text: `Deine Miete liegt deutlich unter dem Schnitt der Lage, rund ${p} % (laut unserer Schätzung). Für Anleger drückt das den Wert, das Potenzial ist aber groß. Übrigens: Wir kaufen auch vermietete Wohnungen.` };
}
