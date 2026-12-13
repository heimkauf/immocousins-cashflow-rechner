/**
 * GET /api/intern/leads  Interne Lead-Liste (Verkaufsabsichten und Kaufsuchen).
 * Nur mit "Authorization: Bearer <ADMIN_TOKEN>". ADMIN_TOKEN ist ein Pages-Secret
 * (lang, zufaellig), steht nie im Repo. Ohne gesetztes Secret: 404.
 * Kontaktdaten nur bei erteilter Kontakt-Einwilligung. Alle anderen Eintraege
 * erscheinen nur als anonyme Marktinfo (Lage, Art, Groesse, Schaetzwert).
 */
import {
  json, fehler, gleich, ipKennung, zuViel, jetzt, zone, K, lageAus,
} from '../../../server/plattform.js';
import { bewerte, runde } from '../../../shared/wert.js';

export async function onRequestGet({ request, env }) {
  if (!env.ADMIN_TOKEN || env.ADMIN_TOKEN.length < 32) return fehler('Nicht gefunden.', 404);
  const kopf = request.headers.get('authorization') || '';
  const token = kopf.startsWith('Bearer ') ? kopf.slice(7) : '';
  const db = env.PDB;
  if (!gleich(token, env.ADMIN_TOKEN)) {
    const ip = await ipKennung(request, env);
    if (await zuViel(db, 'admin:' + ip, jetzt().slice(0, 13), 10)) return fehler('Zu viele Versuche.', 429);
    return fehler('Nicht berechtigt.', 401);
  }

  const alle = async (sql, ...p) => (await db.prepare(sql).bind(...p).all()).results || [];
  const verkauf = (await alle(`
    SELECT p.id, p.strasse, p.hausnr, p.art, p.zone_id, p.zone_entf, p.lage_faktor, p.angaben_json, p.kaufjahr, p.kaufpreis, p.kaltmiete,
           p.vorhaben, p.verkauf_zeitraum, p.kontakt, p.vorhaben_geaendert, p.erstellt, u.email, u.telefon
      FROM properties p JOIN users u ON u.id = p.user_id
     WHERE p.vorhaben <> 'beobachten'
     ORDER BY p.kontakt DESC, p.vorhaben_geaendert DESC LIMIT 2000`)).map(p => {
    const a = JSON.parse(p.angaben_json), z = zone(p.zone_id, p.art);
    const b = z ? bewerte(z, a, K, lageAus(p)) : null, w = b ? runde(b) : null;
    const basis = {
      lage: z ? z.n : '', art: p.art === 1 ? 'Wohnung' : 'Haus', wf: a.wf, bj: a.bj, zustand: a.zu, vermietet: !!a.verm,
      genauigkeit: b ? b.konfidenz : null, wert: w ? w.wert : null, von: w ? w.von : null, bis: w ? w.bis : null,
      vorhaben: p.vorhaben, zeitraum: p.verkauf_zeitraum, kontakt: !!p.kontakt, seit: p.vorhaben_geaendert || p.erstellt,
    };
    if (!p.kontakt) return basis;
    return {
      ...basis, adresse: [p.strasse, p.hausnr].filter(Boolean).join(' '), email: p.email, telefon: p.telefon || '',
      grundstueck: p.art === 2 ? a.fl : null, kaufjahr: p.kaufjahr, kaufpreis: p.kaufpreis, kaltmiete: p.kaltmiete,
    };
  });

  const kauf = (await alle(`SELECT email, telefon, kaufsuche_json, kaufsuche_geaendert FROM users WHERE kaufsuche_json IS NOT NULL ORDER BY kaufsuche_geaendert DESC LIMIT 2000`))
    .map(r => ({ ...JSON.parse(r.kaufsuche_json), seit: r.kaufsuche_geaendert, email: r.email, telefon: r.telefon || '' }))
    .filter(k => k.aktiv)
    .map(k => (k.kontakt ? k : { ...k, email: undefined, telefon: undefined }));

  const zahl = async sql => ((await db.prepare(sql).first()) || {}).n || 0;
  return json({
    ok: true, stand: jetzt(), verkauf, kauf,
    zahlen: {
      konten: await zahl('SELECT COUNT(*) AS n FROM users'),
      immobilien: await zahl('SELECT COUNT(*) AS n FROM properties'),
      verkauf_kontakt: verkauf.filter(v => v.kontakt).length,
      verkauf_anonym: verkauf.filter(v => !v.kontakt).length,
      kauf_kontakt: kauf.filter(k => k.kontakt).length,
      kauf_anonym: kauf.filter(k => !k.kontakt).length,
    },
  });
}
