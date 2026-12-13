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
};

export const HAFTUNG = 'Schätzung auf Basis von Marktdaten, Stand 01.01.2026. Kein Gutachten, keine Anlage-, Steuer- oder Rechtsberatung. Der tatsächliche Wert kann deutlich abweichen.';
export const INTERESSENKONFLIKT = 'Wir kaufen selbst Immobilien an. Die Schätzung wird unabhängig davon berechnet. Ein Ankaufsangebot kann vom Schätzwert abweichen.';
export const MIETHINWEIS = 'Grobe Orientierung, keine Mietspiegel-Auskunft.';
export const RUECKRECHNUNG = 'Rückrechnung über den Marktindex. Zeigt die Marktbewegung, nicht deinen individuellen Verlauf.';
