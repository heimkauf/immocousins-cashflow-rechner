/**
 * Wertverlauf einer Immobilie als SVG. Drei klar getrennte Ebenen:
 *   gestrichelt   Rueckrechnung ueber den Marktindex (kein individueller Verlauf)
 *   Punkte        gespeicherte Schaetzwerte (Schnappschuesse), dazwischen flach
 *   duenne Linie  eigener Kaufpreis (optional)
 * Keine Prognose, kein Glaetten, nichts in die Zukunft.
 */
import { rueckrechnung } from './wert.js';
import { RUECKRECHNUNG } from './texte.js';

const fmt = n => Math.round(n).toLocaleString('de-DE');
const tsk = n => (n >= 1e6 ? (n / 1e6).toFixed(2).replace('.', ',') + ' Mio.' : fmt(Math.round(n / 1000)) + ' T€');
const jahrAus = iso => { const d = new Date(iso); return d.getUTCFullYear() + (d.getUTCMonth() + d.getUTCDate() / 31) / 12; };
const datum = iso => new Date(iso).toLocaleDateString('de-DE');

/**
 * @param zone  Lage (fuer Seite links/rechts und Art)
 * @param schnapp  [{erstellt, wert, anlass}] aufsteigend
 * @param kauf  {jahr, preis} oder null
 */
export function verlaufSVG(zone, schnapp, IDX, kauf) {
  const heute = schnapp.length ? schnapp[schnapp.length - 1].wert : 0;
  const erster = schnapp.length ? schnapp[0].wert : heute;
  const ab = kauf && kauf.jahr ? Math.max(IDX.start, kauf.jahr) : IDX.start;
  const rueck = rueckrechnung(erster, zone, IDX, ab);
  const punkte = schnapp.map(s => ({ t: jahrAus(s.erstellt), wert: s.wert, s }));
  const xs = [...rueck.map(p => p.t), ...punkte.map(p => p.t)];
  const ys = [...rueck.map(p => p.wert), ...punkte.map(p => p.wert)];
  if (kauf && kauf.preis) ys.push(kauf.preis);
  const x0 = Math.floor(Math.min(...xs) * 2) / 2, x1 = Math.max(...xs) + 0.25;
  const pad = (Math.max(...ys) - Math.min(...ys)) * 0.12 || heute * 0.05;
  const y0 = Math.min(...ys) - pad, y1 = Math.max(...ys) + pad;
  const W = 640, H = 260, L = 104, R = 16, T = 14, B = 36;
  const X = t => L + (t - x0) / (x1 - x0) * (W - L - R);
  const Y = v => T + (1 - (v - y0) / (y1 - y0)) * (H - T - B);

  const gitter = [];
  for (let j = Math.ceil(x0); j <= x1; j++) gitter.push(`<line x1="${X(j)}" x2="${X(j)}" y1="${T}" y2="${H - B}" stroke="#eceef0"/><text x="${X(j)}" y="${H - 10}" text-anchor="middle" font-size="17" fill="#5d6672">${j}</text>`);
  for (let k = 0; k <= 3; k++) { const v = y0 + (y1 - y0) * k / 3; gitter.push(`<text x="${L - 8}" y="${Y(v) + 4}" text-anchor="end" font-size="17" fill="#5d6672">${tsk(v)}</text>`); }

  const rueckPfad = rueck.map((p, i) => `${i ? 'L' : 'M'}${X(p.t).toFixed(1)},${Y(p.wert).toFixed(1)}`).join('');
  let stufen = '';
  if (punkte.length) {
    const start = rueck.length ? rueck[rueck.length - 1] : punkte[0];
    stufen = `M${X(start.t).toFixed(1)},${Y(start.wert).toFixed(1)}`;
    for (const p of punkte) stufen += `H${X(p.t).toFixed(1)}V${Y(p.wert).toFixed(1)}`;
  }
  const kaufLinie = kauf && kauf.preis ? `<line x1="${L}" x2="${W - R}" y1="${Y(kauf.preis)}" y2="${Y(kauf.preis)}" stroke="#b03a63" stroke-width="1.2"/><text x="${W - R}" y="${Y(kauf.preis) - 6}" text-anchor="end" font-size="17" fill="#b03a63">Dein Kaufpreis${kauf.jahr ? ' ' + kauf.jahr : ''}</text>` : '';
  const dots = punkte.map(p => `<circle cx="${X(p.t)}" cy="${Y(p.wert)}" r="6" fill="#0c5c56" stroke="#fff" stroke-width="2"><title>Dein Schätzwert am ${datum(p.s.erstellt)}: ${fmt(p.wert)} €</title></circle>`).join('');

  const svg = `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="Wertverlauf: Rückrechnung über den Marktindex und gespeicherte Schätzwerte">${gitter.join('')}
    <path d="${rueckPfad}" fill="none" stroke="#0c5c56" stroke-width="2" stroke-dasharray="6 5" opacity=".7"/>
    <path d="${stufen}" fill="none" stroke="#0c5c56" stroke-width="2"/>${kaufLinie}${dots}</svg>`;
  const legende = `<div class="legende"><span><svg width="26" height="8" aria-hidden="true"><line x1="0" x2="26" y1="4" y2="4" stroke="#0c5c56" stroke-width="2" stroke-dasharray="6 5"/></svg>Rückrechnung Marktindex</span><span><svg width="12" height="12" aria-hidden="true"><circle cx="6" cy="6" r="5" fill="#0c5c56"/></svg>Dein Schätzwert</span>${kauf && kauf.preis ? '<span><svg width="26" height="8" aria-hidden="true"><line x1="0" x2="26" y1="4" y2="4" stroke="#b03a63" stroke-width="1.5"/></svg>Kaufpreis</span>' : ''}</div>`;
  const tabelle = `<details><summary>Werte als Tabelle</summary><table><tr><th>Datum</th><th>Schätzwert</th><th>Anlass</th></tr>${schnapp.map(s => `<tr><td>${datum(s.erstellt)}</td><td>${fmt(s.wert)} €</td><td>${{ anlage: 'Angelegt', daten: 'Neue Marktdaten', angaben: 'Angaben geändert', ereignis: 'Ereignis', methodik: 'Methodik' }[s.anlass] || s.anlass}</td></tr>`).join('')}</table></details>`;
  return `<div class="diagramm">${svg}${legende}<p class="hinweis">${RUECKRECHNUNG} Datenstand 01.01.2026. Nächste Aktualisierung, sobald neue Stichtagswerte vorliegen.</p>${tabelle}</div>`;
}
