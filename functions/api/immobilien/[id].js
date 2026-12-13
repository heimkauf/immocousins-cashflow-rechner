/**
 * GET    /api/immobilien/:id  Detail mit allen Schnappschuessen
 * PUT    /api/immobilien/:id  aendern; aendert sich die Bewertung, entsteht ein neuer Schnappschuss
 * DELETE /api/immobilien/:id  loeschen (Schnappschuesse fallen mit)
 * Jede Abfrage enthaelt user_id: fremde Immobilien sind fuer alle anderen "nicht gefunden".
 */
import {
  json, fehler, leseJSON, nutzer, pruefeImmobilie, immobilieAus, schnappschuss, jetzt, DATENSTAND,
} from '../../../server/plattform.js';

async function lade(env, u, id) {
  if (typeof id !== 'string' || !/^[0-9a-f-]{36}$/.test(id)) return null;
  return env.PDB.prepare('SELECT * FROM properties WHERE id = ? AND user_id = ?').bind(id, u.id).first();
}

export async function onRequestGet({ request, env, params }) {
  const u = await nutzer(request, env);
  if (!u) return fehler('Nicht angemeldet.', 401);
  const p = await lade(env, u, params.id);
  if (!p) return fehler('Nicht gefunden.', 404);
  const v = await env.PDB.prepare('SELECT erstellt, anlass, datenstand, engine, angaben_json, zone_id, eur_m2, wert, von, bis FROM valuations WHERE property_id = ? ORDER BY erstellt, rowid').bind(p.id).all();
  return json({
    ok: true, datenstand: DATENSTAND, immobilie: immobilieAus(p),
    schnappschuesse: (v.results || []).map(({ angaben_json, ...s }) => ({ ...s, angaben: JSON.parse(angaben_json) })),
  });
}

export async function onRequestPut({ request, env, params }) {
  const u = await nutzer(request, env);
  if (!u) return fehler('Nicht angemeldet.', 401);
  const alt = await lade(env, u, params.id);
  if (!alt) return fehler('Nicht gefunden.', 404);
  const d = await leseJSON(request);
  if (!d) return fehler('Ungültige Anfrage.');
  const vorher = immobilieAus(alt);
  const pr = pruefeImmobilie(d, vorher);
  if (pr.fehler) return fehler(pr.fehler);
  const w = pr.werte;
  const db = env.PDB, n = jetzt();
  const stmts = [db.prepare('UPDATE properties SET bezeichnung = ?, strasse = ?, hausnr = ?, lon = ?, lat = ?, art = ?, zone_id = ?, zone_entf = ?, angaben_json = ?, kaufjahr = ?, kaufpreis = ?, kaltmiete = ?, geaendert = ? WHERE id = ? AND user_id = ?')
    .bind(w.bezeichnung ?? null, w.strasse, w.hausnr ?? null, w.lon, w.lat, w.art, w.zone_id, w.zone_entf || 0, JSON.stringify(w.angaben), w.kaufjahr ?? null, w.kaufpreis ?? null, w.kaltmiete ?? null, n, alt.id, u.id)];
  const bewertungGeaendert = w.art !== vorher.art || w.zone_id !== vorher.zone_id || JSON.stringify(w.angaben) !== JSON.stringify(vorher.angaben);
  if (bewertungGeaendert) stmts.push(schnappschuss(db, alt.id, w.art, w.zone_id, w.angaben, 'angaben').stmt);
  await db.batch(stmts);
  return onRequestGet({ request, env, params });
}

export async function onRequestDelete({ request, env, params }) {
  const u = await nutzer(request, env);
  if (!u) return fehler('Nicht angemeldet.', 401);
  const r = await env.PDB.prepare('DELETE FROM properties WHERE id = ? AND user_id = ?').bind(String(params.id), u.id).run();
  if (!r.meta || !(r.meta.changes > 0)) return fehler('Nicht gefunden.', 404);
  return json({ ok: true });
}
