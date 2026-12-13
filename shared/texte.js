/**
 * Einwilligungstexte. Browser zeigt sie an, der Server protokolliert genau
 * diesen Wortlaut mit Version. Jede Textaenderung bekommt eine neue Version.
 * ENTWURF - Wortlaut vor Go-live vom Anwalt pruefen lassen.
 */
export const EINWILLIGUNG = {
  nutzung: {
    version: 'nutzung-2026-12-entwurf',
    text: 'Ich akzeptiere die Nutzungsbedingungen und habe den Datenschutzhinweis gelesen.',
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
