/**
 * GET /api/intern/leads  Interne Lead-Liste (Verkaufsabsichten und Kaufsuchen).
 * Nur mit "Authorization: Bearer <ADMIN_TOKEN>". ADMIN_TOKEN ist ein Pages-Secret
 * (lang, zufaellig), steht nie im Repo. Ohne gesetztes Secret: 404.
 * Kontaktdaten nur bei erteilter Kontakt-Einwilligung. Alle anderen Eintraege
 * erscheinen nur als anonyme Marktinfo (Lage, Art, Groesse, Schaetzwert).
 * marktdaten: Kaufpreise und Mieten aller Konten ohne Widerspruch, ohne Name,
 * E-Mail und Hausnummer, mit Plausibilitaets-Hinweisen (server/pruefung.js).
 */
import {
  json, fehler, gleich, ipKennung, zuViel, jetzt, zone, K, lageAus,
} from '../../../server/plattform.js';
import { bewerte, runde } from '../../../shared/wert.js';
import ZONEN from '../../../daten/koeln/2026.1/zonenwerte.json';
import IDX from '../../../daten/koeln/2026.1/index.json';
import { pruefeImmobilie, median, MIN_FAELLE, MAX_IMMOBILIEN } from '../../../server/pruefung.js';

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

  /* Marktdaten: alle Kaufpreise/Mieten ohne Widerspruch, anonym */
  const roh = await alle(`
    SELECT p.user_id, p.strasse, p.art, p.zone_id, p.zone_entf, p.lage_faktor, p.angaben_json, p.kaufjahr, p.kaufpreis, p.kaltmiete, p.erstellt,
           (SELECT c.erteilt FROM consents c WHERE c.user_id = p.user_id AND c.zweck = 'kaufpreisdaten' ORDER BY c.zeitpunkt DESC, c.rowid DESC LIMIT 1) AS md
      FROM properties p WHERE p.kaufpreis IS NOT NULL OR p.kaltmiete IS NOT NULL ORDER BY p.erstellt DESC LIMIT 5000`);
  const jeKonto = {};
  for (const r of await alle('SELECT user_id, COUNT(*) AS n FROM properties GROUP BY user_id')) jeKonto[r.user_id] = r.n;
  let widerspruch = 0;
  const marktdaten = [];
  for (const p of roh) {
    if (p.md === 0) { widerspruch++; continue; }
    const a = JSON.parse(p.angaben_json), z = zone(p.zone_id, p.art);
    if (!z) continue;
    const w = runde(bewerte(z, a, K, lageAus(p)));
    const pr = pruefeImmobilie(p, a, z, w.wert, { IDX, ZONEN, K });
    if (jeKonto[p.user_id] > MAX_IMMOBILIEN) pr.hinweise.push(`Konto mit ${jeKonto[p.user_id]} Immobilien`);
    marktdaten.push({
      lage: z.n, strasse: p.strasse, art: p.art === 1 ? 'Wohnung' : 'Haus', wf: a.wf, bj: a.bj, zustand: a.zu, vermietet: !!a.verm,
      kaufjahr: p.kaufjahr, kaufpreis: p.kaufpreis, kaufpreis_m2: p.kaufpreis ? Math.round(p.kaufpreis / a.wf) : null,
      modell_kaufjahr: pr.modell ? Math.round(pr.modell / 1000) * 1000 : null, abweichung: pr.abweichung == null ? null : Math.round(pr.abweichung * 1000) / 10,
      kaltmiete: p.kaltmiete, miete_m2: p.kaltmiete ? Math.round(p.kaltmiete / a.wf * 10) / 10 : null,
      wert: w.wert, hinweise: pr.hinweise, auffaellig: pr.hinweise.length > 0, erstellt: p.erstellt,
    });
  }
  /* Je Lage nur unauffaellige Faelle; veroeffentlichbar erst ab MIN_FAELLE */
  const lagen = {};
  for (const m of marktdaten) {
    if (m.auffaellig || !m.kaufpreis_m2) continue;
    const l = lagen[m.lage + '|' + m.art] ||= { lage: m.lage, art: m.art, m2: [], abw: [] };
    l.m2.push(m.kaufpreis_m2); if (m.abweichung != null) l.abw.push(m.abweichung);
  }
  const lagenListe = Object.values(lagen).map(l => ({ lage: l.lage, art: l.art, faelle: l.m2.length, median_m2: Math.round(median(l.m2)), median_abweichung: l.abw.length ? Math.round(median(l.abw) * 10) / 10 : null, oeffentlich: l.m2.length >= MIN_FAELLE }))
    .sort((x, y) => y.faelle - x.faelle);

  const zahl = async sql => ((await db.prepare(sql).first()) || {}).n || 0;
  return json({
    ok: true, stand: jetzt(), verkauf, kauf, marktdaten, lagen: lagenListe,
    zahlen: {
      konten: await zahl('SELECT COUNT(*) AS n FROM users'),
      immobilien: await zahl('SELECT COUNT(*) AS n FROM properties'),
      verkauf_kontakt: verkauf.filter(v => v.kontakt).length,
      verkauf_anonym: verkauf.filter(v => !v.kontakt).length,
      kauf_kontakt: kauf.filter(k => k.kontakt).length,
      kauf_anonym: kauf.filter(k => !k.kontakt).length,
      kaufpreise: marktdaten.filter(m => m.kaufpreis).length,
      mieten: marktdaten.filter(m => m.kaltmiete).length,
      auffaellig: marktdaten.filter(m => m.auffaellig).length,
      widerspruch,
    },
  });
}
