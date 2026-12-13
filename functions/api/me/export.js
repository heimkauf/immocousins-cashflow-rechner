/** GET /api/me/export - alle Daten des Kontos als JSON-Datei (Art. 15/20 DSGVO) */
import { json, fehler, nutzer } from '../../../server/plattform.js';

export async function onRequestGet({ request, env }) {
  const u = await nutzer(request, env);
  if (!u) return fehler('Nicht angemeldet.', 401);
  const db = env.PDB;
  const alle = async (sql, ...p) => (await db.prepare(sql).bind(...p).all()).results || [];
  const konto = await db.prepare('SELECT email, erstellt, letzter_login, benachrichtigen, telefon, kaufsuche_json, kaufsuche_geaendert FROM users WHERE id = ?').bind(u.id).first();
  const immobilien = await alle('SELECT * FROM properties WHERE user_id = ? ORDER BY erstellt', u.id);
  const ids = immobilien.map(p => p.id);
  const proImmo = async tabelle => (ids.length ? alle(`SELECT * FROM ${tabelle} WHERE property_id IN (${ids.map(() => '?').join(',')}) ORDER BY erstellt`, ...ids) : []);
  const daten = {
    exportiert: new Date().toISOString(),
    konto,
    immobilien: immobilien.map(({ user_id, ...p }) => ({ ...p, angaben: JSON.parse(p.angaben_json) })),
    schnappschuesse: await proImmo('valuations'),
    ereignisse: await proImmo('property_events'),
    einwilligungen: await alle('SELECT zweck, erteilt, textversion, wortlaut, weg, zeitpunkt FROM consents WHERE user_id = ? ORDER BY zeitpunkt', u.id),
  };
  return json(daten, 200, { 'content-disposition': 'attachment; filename="immocousins-konto.json"' });
}
