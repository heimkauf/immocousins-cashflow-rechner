/**
 * GET  /api/immobilien  Liste mit letztem Schnappschuss und erstem (fuer die Veraenderung)
 * POST /api/immobilien  anlegen (mit erstem Schnappschuss, Server rechnet selbst)
 */
import {
  json, fehler, leseJSON, nutzer, pruefeImmobilie, anzahlImmobilien, legeAn, immobilieAus, MAX_IMMOBILIEN, DATENSTAND, vorhabenFolgen,
} from '../../../server/plattform.js';
import { mitOrt } from '../../../server/ort.js';

export async function onRequestGet({ request, env }) {
  const u = await nutzer(request, env);
  if (!u) return fehler('Nicht angemeldet.', 401);
  const r = await env.PDB.prepare(`
    SELECT p.*,
      (SELECT json_object('wert', v.wert, 'von', v.von, 'bis', v.bis, 'eur_m2', v.eur_m2, 'erstellt', v.erstellt, 'datenstand', v.datenstand)
         FROM valuations v WHERE v.property_id = p.id ORDER BY v.erstellt DESC, v.rowid DESC LIMIT 1) AS letzter,
      (SELECT json_object('wert', v.wert, 'erstellt', v.erstellt)
         FROM valuations v WHERE v.property_id = p.id ORDER BY v.erstellt ASC, v.rowid ASC LIMIT 1) AS erster
    FROM properties p WHERE p.user_id = ? ORDER BY p.erstellt`).bind(u.id).all();
  const liste = (r.results || []).map(p => ({ ...immobilieAus(p), letzter: JSON.parse(p.letzter), erster: JSON.parse(p.erster) }));
  return json({ ok: true, datenstand: DATENSTAND, immobilien: liste, max: MAX_IMMOBILIEN });
}

export async function onRequestPost({ request, env }) {
  const u = await nutzer(request, env);
  if (!u) return fehler('Nicht angemeldet.', 401);
  const d = await leseJSON(request);
  if (!d) return fehler('Ungültige Anfrage.');
  if ((await anzahlImmobilien(env.PDB, u.id)) >= MAX_IMMOBILIEN) return fehler(`Höchstens ${MAX_IMMOBILIEN} Immobilien je Konto.`, 409);
  const p0 = pruefeImmobilie(d);
  if (p0.fehler) return fehler(p0.fehler);
  const p = await mitOrt(env, request, p0.werte);
  if (p.fehler) return fehler(p.fehler);
  const id = await legeAn(env.PDB, u.id, p.werte);
  await vorhabenFolgen(env, request, u, { ...p.werte, id });
  return json({ ok: true, id }, 201);
}
