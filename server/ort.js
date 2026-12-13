/**
 * Ort einer Immobilie auf dem Server bestimmen, nie aus dem Browser
 * uebernehmen: Adresse gegen das amtliche Kölner Adressverzeichnis
 * (dieselben Dateien wie die Suche im Browser), Lage, Entfernung zur
 * Vergleichslage und Lagefaktor aus diesen Daten. Ohne Hausnummer
 * (Klick in die Karte) zaehlt der Punkt.
 */
import ZONEN from '../daten/koeln/2026.1/zonenwerte.json';
import GEO from '../daten/koeln/2026.1/zonen.json';
import { zoneFuerPunkt } from '../shared/wert.js';
import { norm, lonlat } from '../shared/suche.js';

const BASIS = '/daten/koeln/2026.1/';
let strassen = null;
const nummern = {};
let flaechen = null;

async function datei(env, request, pfad) {
  if (!env.ASSETS) return null;
  const r = await env.ASSETS.fetch(new URL(BASIS + pfad, request.url));
  return r.ok ? r.json() : null;
}

/**
 * @param v geprueft durch pruefeImmobilie (strasse, hausnr, lon, lat, art)
 * @returns {{ort: object}|{fehler: string}}
 */
export async function ortPruefen(env, request, v) {
  const art = v.art;
  const nr = String(v.hausnr || '').replace(/\s/g, '').toLowerCase();
  if (v.strasse && nr && v.strasse !== 'Ohne Adresse') {
    strassen = strassen || await datei(env, request, 'strassen.json');
    if (!strassen) return { fehler: 'Adressprüfung gerade nicht möglich. Bitte gleich noch einmal versuchen.' };
    const k = norm(v.strasse);
    const st = strassen.find(x => norm(x[0]) === k);
    if (!st) return { fehler: 'Adresse nicht gefunden. Bitte die Adresse aus der Liste wählen.' };
    if (!nummern[st[1]]) nummern[st[1]] = await datei(env, request, 'hausnr/' + st[1] + '.json');
    const a = ((nummern[st[1]] || {})[st[0]] || []).find(x => x[0].toLowerCase() === nr);
    if (!a) return { fehler: 'Hausnummer nicht gefunden. Bitte die Adresse aus der Liste wählen.' };
    const z = ZONEN[a[art + 2]];
    if (!z || z.t !== art) return { fehler: 'Lage nicht gefunden.' };
    const [lon, lat] = lonlat(a[1], a[2]);
    const entf = a[art + 4] || 0;
    return {
      ort: {
        strasse: st[0], hausnr: a[0], lon: Math.round(lon * 1e5) / 1e5, lat: Math.round(lat * 1e5) / 1e5,
        zone_id: String(z.id), zone_entf: entf, lage_faktor: entf ? Math.max(70, Math.min(130, a[art + 6] || 100)) : 100,
      },
    };
  }
  flaechen = flaechen || GEO.features.map(f => ({ ...f.properties, g: f.geometry }));
  const r = zoneFuerPunkt(v.lon, v.lat, art, flaechen);
  if (!r) return { fehler: 'Lage nicht gefunden.' };
  return { ort: { hausnr: null, zone_id: String(r.zone.id), zone_entf: Math.min(500, r.entf), lage_faktor: 100 } };
}

/** Uebernimmt den geprueften Ort in die Werte (ueberschreibt Angaben aus dem Browser). */
export async function mitOrt(env, request, werte) {
  const o = await ortPruefen(env, request, werte);
  if (o.fehler) return o;
  return { werte: { ...werte, ...o.ort } };
}
