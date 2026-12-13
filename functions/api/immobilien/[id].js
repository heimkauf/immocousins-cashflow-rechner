/**
 * GET    /api/immobilien/:id  Detail mit allen Schnappschuessen
 * PUT    /api/immobilien/:id  aendern; aendert sich die Bewertung, entsteht ein neuer Schnappschuss
 * DELETE /api/immobilien/:id  loeschen (Schnappschuesse fallen mit)
 * Jede Abfrage enthaelt user_id: fremde Immobilien sind fuer alle anderen "nicht gefunden".
 */
import {
  json, fehler, leseJSON, nutzer, pruefeImmobilie, immobilieAus, schnappschuss, jetzt, DATENSTAND, telefon, vorhabenFolgen, lageAus, protokolliere,
} from '../../../server/plattform.js';
import { mitOrt } from '../../../server/ort.js';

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
  let pr = pruefeImmobilie(d, vorher);
  if (pr.fehler) return fehler(pr.fehler);
  if (d.art !== undefined || d.lon !== undefined || d.strasse !== undefined || d.hausnr !== undefined || d.zone_id !== undefined) {
    pr = await mitOrt(env, request, pr.werte);
    if (pr.fehler) return fehler(pr.fehler);
  }
  const w = pr.werte;
  const tel = d.telefon !== undefined ? telefon(d.telefon) : null;
  if (tel && tel.fehler) return fehler(tel.fehler);
  const db = env.PDB, n = jetzt();
  const vorhabenGeaendert = w.vorhaben !== vorher.vorhaben || w.verkauf_zeitraum !== vorher.verkauf_zeitraum || w.kontakt !== vorher.kontakt;
  const stmts = [db.prepare('UPDATE properties SET bezeichnung = ?, strasse = ?, hausnr = ?, lon = ?, lat = ?, art = ?, zone_id = ?, zone_entf = ?, lage_faktor = ?, angaben_json = ?, kaufjahr = ?, kaufpreis = ?, kaltmiete = ?, geaendert = ?, vorhaben = ?, verkauf_zeitraum = ?, kontakt = ?, vorhaben_geaendert = ?, details_json = ? WHERE id = ? AND user_id = ?')
    .bind(w.bezeichnung ?? null, w.strasse, w.hausnr ?? null, w.lon, w.lat, w.art, w.zone_id, w.zone_entf || 0, w.lage_faktor || 100, JSON.stringify(w.angaben), w.kaufjahr ?? null, w.kaufpreis ?? null, w.kaltmiete ?? null, n,
      w.vorhaben, w.verkauf_zeitraum, w.kontakt ? 1 : 0, vorhabenGeaendert ? n : vorher.vorhaben_geaendert, w.details ? JSON.stringify(w.details) : null, alt.id, u.id)];
  const bewertungGeaendert = (w.kaltmiete ?? null) !== (vorher.kaltmiete ?? null) || w.art !== vorher.art || w.zone_id !== vorher.zone_id || w.zone_entf !== vorher.zone_entf || w.lage_faktor !== vorher.lage_faktor || JSON.stringify(w.angaben) !== JSON.stringify(vorher.angaben);
  if (bewertungGeaendert) stmts.push(schnappschuss(db, alt.id, w.art, w.zone_id, w.angaben, 'angaben', lageAus(w)).stmt);
  if (tel) stmts.push(db.prepare('UPDATE users SET telefon = ? WHERE id = ?').bind(tel.wert, u.id));
  const freigabe = !!w.kaufpreis_freigabe;
  if (freigabe !== !!vorher.kaufpreis_freigabe) stmts.push(db.prepare('UPDATE properties SET kaufpreis_freigabe = ? WHERE id = ? AND user_id = ?').bind(freigabe ? 1 : 0, alt.id, u.id));
  await db.batch(stmts);
  if (freigabe !== !!vorher.kaufpreis_freigabe) await protokolliere(db, { userId: u.id, email: u.email, zweck: 'kaufpreisdaten', erteilt: freigabe, weg: 'immobilie:' + alt.id });
  await vorhabenFolgen(env, request, u, { ...w, id: alt.id }, vorher);
  return onRequestGet({ request, env, params });
}

export async function onRequestDelete({ request, env, params }) {
  const u = await nutzer(request, env);
  if (!u) return fehler('Nicht angemeldet.', 401);
  const r = await env.PDB.prepare('DELETE FROM properties WHERE id = ? AND user_id = ?').bind(String(params.id), u.id).run();
  if (!r.meta || !(r.meta.changes > 0)) return fehler('Nicht gefunden.', 404);
  return json({ ok: true });
}
