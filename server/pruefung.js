/**
 * Plausibilitaet von Nutzerangaben fuer den internen Bereich.
 * Ergebnis ist ein Hinweis ("auffaellig"), kein Urteil: Wer nach dem Kauf
 * saniert hat, liegt heute zu Recht weit ueber dem Kaufpreis. Auffaellige
 * Kaufpreise fliessen nicht in Auswertungen ein.
 */
import { rueckrechnung, marktmieteM2 } from '../shared/wert.js';

export const GRENZE_KAUFPREIS = 0.4;   // Abweichung zum Modellwert im Kaufjahr
export const MIN_FAELLE = 5;           // Auswertung je Lage erst ab 5 Faellen
export const MAX_IMMOBILIEN = 10;      // mehr je Konto: Sammelkonto oder Test

/** Modellwert im Kaufjahr ueber den Marktindex (nur ab Indexbeginn). */
export function modellImKaufjahr(wertHeute, z, IDX, kaufjahr) {
  if (!kaufjahr || !z) return null;
  const reihe = rueckrechnung(wertHeute, z, IDX, null);
  const t = kaufjahr + 0.5;
  if (t < reihe[0].t - 0.25) return null;
  let best = reihe[0];
  for (const r of reihe) if (Math.abs(r.t - t) < Math.abs(best.t - t)) best = r;
  return best.wert;
}

/**
 * Hinweise zu einer Immobilie. p: Zeile aus properties (angaben bereits geparst als a),
 * z: Lage, wert: heutiger Schaetzwert, IDX/ZONEN/K: Daten.
 */
export function pruefeImmobilie(p, a, z, wert, { IDX, ZONEN, K }) {
  const h = [];
  let abweichung = null, modell = null;
  if (p.kaufpreis) {
    const m2 = p.kaufpreis / a.wf;
    if (m2 < 800 || m2 > 15000) h.push(`Kaufpreis ${Math.round(m2)} €/m² unrealistisch`);
    modell = modellImKaufjahr(wert, z, IDX, p.kaufjahr);
    if (modell) {
      abweichung = p.kaufpreis / modell - 1;
      if (Math.abs(abweichung) > GRENZE_KAUFPREIS) h.push(`Kaufpreis ${abweichung > 0 ? '+' : '−'}${Math.round(Math.abs(abweichung) * 100)} % zum Modell ${p.kaufjahr}`);
    }
    if (p.kaufjahr && p.kaufjahr < a.bj) h.push('Kaufjahr vor Baujahr');
  }
  if (p.kaltmiete) {
    const mm2 = p.kaltmiete / a.wf;
    if (mm2 < 3 || mm2 > 40) h.push(`Miete ${mm2.toFixed(1).replace('.', ',')} €/m² unrealistisch`);
    const markt = z && z.t === 1 ? marktmieteM2(z, ZONEN, K) : null;
    if (markt && (mm2 < markt * 0.4 || mm2 > markt * 2)) h.push('Miete weit weg vom Markt');
    if (!a.verm) h.push('Miete eingetragen, aber „frei“');
  }
  return { hinweise: h, abweichung, modell, auffaellig: h.length > 0 };
}

/** Median */
export const median = l => { if (!l.length) return null; const s = [...l].sort((x, y) => x - y), m = s.length >> 1; return s.length % 2 ? s[m] : (s[m - 1] + s[m]) / 2; };
