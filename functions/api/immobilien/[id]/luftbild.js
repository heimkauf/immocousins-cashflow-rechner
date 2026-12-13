/**
 * GET /api/immobilien/:id/luftbild[?g=k|?g=kat]  Luftbild rund um die eigene Immobilie (JPEG),
 * mit g=kat stattdessen die Liegenschaftskarte (Flurstuecke + Gebaeude, PNG, 150 x 130 m).
 *
 * Quelle: Digitale Orthophotos NRW bzw. ALKIS-Liegenschaftskarte NRW (WMS, Datenlizenz Deutschland Zero 2.0,
 * jede Nutzung frei). Der Browser fragt nur unseren Server; der Kartendienst
 * bekommt allein die Koordinaten, nie Nutzer, IP oder Adresse.
 * Nur fuer angemeldete Eigentuemer der Immobilie. Ausschnitt 96 x 60 m,
 * Immobilie in der Mitte. g=k liefert eine kleinere Fassung fuer Listen.
 */
import { fehler, nutzer, zuViel, jetzt } from '../../../../server/plattform.js';

const WMS = 'https://www.wms.nrw.de/geobasis/wms_nw_dop';
const WMS_KAT = 'https://www.wms.nrw.de/geobasis/wms_nw_alkis';
const BREITE_M = 96, HOEHE_M = 60;

/** WGS84/ETRS89 -> UTM Zone 32N (EPSG:25832), GRS80. Genauigkeit < 1 m. */
export function utm32(lon, lat) {
  const a = 6378137, f = 1 / 298.257222101, k0 = 0.9996, e2 = f * (2 - f), ep2 = e2 / (1 - e2);
  const ph = lat * Math.PI / 180, dl = (lon - 9) * Math.PI / 180;
  const N = a / Math.sqrt(1 - e2 * Math.sin(ph) ** 2), T = Math.tan(ph) ** 2, C = ep2 * Math.cos(ph) ** 2, A = Math.cos(ph) * dl;
  const M = a * ((1 - e2 / 4 - 3 * e2 ** 2 / 64 - 5 * e2 ** 3 / 256) * ph - (3 * e2 / 8 + 3 * e2 ** 2 / 32 + 45 * e2 ** 3 / 1024) * Math.sin(2 * ph)
    + (15 * e2 ** 2 / 256 + 45 * e2 ** 3 / 1024) * Math.sin(4 * ph) - (35 * e2 ** 3 / 3072) * Math.sin(6 * ph));
  const x = 500000 + k0 * N * (A + (1 - T + C) * A ** 3 / 6 + (5 - 18 * T + T ** 2 + 72 * C - 58 * ep2) * A ** 5 / 120);
  const y = k0 * (M + N * Math.tan(ph) * (A ** 2 / 2 + (5 - T + 9 * C + 4 * C ** 2) * A ** 4 / 24 + (61 - 58 * T + T ** 2 + 600 * C - 330 * ep2) * A ** 6 / 720));
  return [x, y];
}

export function wmsUrl(lon, lat, klein) {
  const [x, y] = utm32(lon, lat).map(v => Math.round(v * 10) / 10);
  const bbox = [x - BREITE_M / 2, y - HOEHE_M / 2, x + BREITE_M / 2, y + HOEHE_M / 2].map(v => v.toFixed(1)).join(',');
  const [w, h] = klein ? [480, 300] : [960, 600];
  return `${WMS}?SERVICE=WMS&VERSION=1.3.0&REQUEST=GetMap&LAYERS=nw_dop_rgb&STYLES=&CRS=EPSG:25832&BBOX=${bbox}&WIDTH=${w}&HEIGHT=${h}&FORMAT=image/jpeg`;
}

export function katasterUrl(lon, lat) {
  const [x, y] = utm32(lon, lat).map(v => Math.round(v * 10) / 10);
  const bbox = [x - 75, y - 65, x + 75, y + 65].map(v => v.toFixed(1)).join(',');
  return `${WMS_KAT}?SERVICE=WMS&VERSION=1.3.0&REQUEST=GetMap&LAYERS=adv_alkis_flurstuecke,adv_alkis_gebaeude&STYLES=Grau,Grau&CRS=EPSG:25832&BBOX=${bbox}&WIDTH=1240&HEIGHT=1075&FORMAT=image/png&TRANSPARENT=FALSE&BGCOLOR=0xFFFFFF`;
}

export async function onRequestGet({ request, env, params }) {
  const u = await nutzer(request, env);
  if (!u) return fehler('Nicht angemeldet.', 401);
  const id = params.id;
  if (typeof id !== 'string' || !/^[0-9a-f-]{36}$/.test(id)) return fehler('Nicht gefunden.', 404);
  const p = await env.PDB.prepare('SELECT lon, lat FROM properties WHERE id = ? AND user_id = ?').bind(id, u.id).first();
  if (!p) return fehler('Nicht gefunden.', 404);
  if (await zuViel(env.PDB, 'luftbild:' + u.id, jetzt().slice(0, 13), 300)) return fehler('Zu viele Anfragen.', 429);
  const g = new URL(request.url).searchParams.get('g');
  const kat = g === 'kat', mime = kat ? 'image/png' : 'image/jpeg';
  let r;
  try {
    // Cloudflare haelt das Bild 30 Tage im Zwischenspeicher (gleiche Koordinaten = gleiche URL).
    r = await fetch(kat ? katasterUrl(p.lon, p.lat) : wmsUrl(p.lon, p.lat, g === 'k'), { cf: { cacheTtl: 2592000, cacheEverything: true }, signal: AbortSignal.timeout(9000) });
  } catch (e) {
    return fehler('Karte gerade nicht erreichbar.', 502);
  }
  const typ = r.headers.get('content-type') || '';
  if (!r.ok || !typ.startsWith(mime)) return fehler('Karte gerade nicht erreichbar.', 502);
  return new Response(r.body, {
    headers: {
      'content-type': mime,
      'cache-control': 'private, max-age=604800',
      'x-content-type-options': 'nosniff',
      'cross-origin-resource-policy': 'same-origin',
    },
  });
}
