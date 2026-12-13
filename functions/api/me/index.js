/**
 * GET    /api/me   Konto, Einwilligungen, Zahl der Immobilien, Telefon, Kaufsuche
 * PATCH  /api/me   {benachrichtigen?, werbung?, marktdaten?, telefon?, kaufsuche?}  (jede Aenderung einer Einwilligung wird protokolliert)
 * DELETE /api/me   {email} zur Bestaetigung. Loescht sofort und endgueltig.
 */
import {
  json, fehler, leseJSON, nutzer, normMail, protokolliere, werbungAktiv, marktdatenErlaubt, anzahlImmobilien, cookieLoeschen, sendeMail,
  telefon, pruefeKaufsuche, meldeLead, kaufText, jetzt,
} from '../../../server/plattform.js';

export async function onRequestGet({ request, env }) {
  const u = await nutzer(request, env);
  if (!u) return fehler('Nicht angemeldet.', 401);
  const x = await env.PDB.prepare('SELECT telefon, kaufsuche_json FROM users WHERE id = ?').bind(u.id).first();
  return json({
    ok: true, email: u.email, erstellt: u.erstellt, benachrichtigen: u.benachrichtigen,
    werbung: await werbungAktiv(env.PDB, u.id), marktdaten: await marktdatenErlaubt(env.PDB, u.id), immobilien: await anzahlImmobilien(env.PDB, u.id),
    telefon: (x && x.telefon) || '', kaufsuche: x && x.kaufsuche_json ? JSON.parse(x.kaufsuche_json) : null,
  });
}

export async function onRequestPatch({ request, env }) {
  const u = await nutzer(request, env);
  if (!u) return fehler('Nicht angemeldet.', 401);
  const d = await leseJSON(request);
  if (!d) return fehler('Ungültige Anfrage.');
  const db = env.PDB;
  if (typeof d.benachrichtigen === 'boolean' && d.benachrichtigen !== u.benachrichtigen) {
    await db.prepare('UPDATE users SET benachrichtigen = ? WHERE id = ?').bind(d.benachrichtigen ? 1 : 0, u.id).run();
    await protokolliere(db, { userId: u.id, email: u.email, zweck: 'benachrichtigung', erteilt: d.benachrichtigen, weg: 'einstellungen' });
  }
  if (typeof d.werbung === 'boolean' && d.werbung !== (await werbungAktiv(db, u.id))) {
    await protokolliere(db, { userId: u.id, email: u.email, zweck: 'werbung', erteilt: d.werbung, weg: 'einstellungen' });
  }
  if (typeof d.marktdaten === 'boolean' && d.marktdaten !== (await marktdatenErlaubt(db, u.id))) {
    await protokolliere(db, { userId: u.id, email: u.email, zweck: 'kaufpreisdaten', erteilt: d.marktdaten, weg: 'einstellungen' });
  }
  if (d.telefon !== undefined) {
    const t = telefon(d.telefon);
    if (t.fehler) return fehler(t.fehler);
    await db.prepare('UPDATE users SET telefon = ? WHERE id = ?').bind(t.wert, u.id).run();
  }
  if (d.kaufsuche !== undefined) {
    const k = pruefeKaufsuche(d.kaufsuche);
    if (k.fehler) return fehler(k.fehler);
    const altRow = await db.prepare('SELECT kaufsuche_json FROM users WHERE id = ?').bind(u.id).first();
    const alt = altRow && altRow.kaufsuche_json ? JSON.parse(altRow.kaufsuche_json) : null;
    const neu = k.werte;
    await db.prepare('UPDATE users SET kaufsuche_json = ?, kaufsuche_geaendert = ? WHERE id = ?').bind(neu ? JSON.stringify(neu) : null, jetzt(), u.id).run();
    const warKontakt = !!(alt && alt.kontakt), istKontakt = !!(neu && neu.kontakt);
    if (warKontakt !== istKontakt) await protokolliere(db, { userId: u.id, email: u.email, zweck: 'kaufsuche', erteilt: istKontakt, weg: 'kaufsuche' });
    if (istKontakt && JSON.stringify(alt) !== JSON.stringify(neu)) await meldeLead(env, request, u, { art: 'kauf', text: kaufText(neu) });
  }
  return onRequestGet({ request, env });
}

export async function onRequestDelete({ request, env }) {
  const u = await nutzer(request, env);
  if (!u) return fehler('Nicht angemeldet.', 401);
  const d = await leseJSON(request);
  if (!d || normMail(d.email) !== u.email) return fehler('Bitte zur Bestätigung deine E-Mail-Adresse eintippen.');
  /* Sitzungen, Immobilien, Schnappschuesse, Ereignisse, Warteschlange fallen per ON DELETE CASCADE.
     Einwilligungs-Protokoll bleibt nur mit E-Mail-Hash (user_id wird NULL). */
  await env.PDB.prepare('DELETE FROM users WHERE id = ?').bind(u.id).run();
  await sendeMail(env, {
    an: u.email,
    betreff: 'Dein Konto bei immocousins.de ist gelöscht',
    text: 'Hallo,\n\ndein Konto und alle gespeicherten Immobilien sind gelöscht. Du musst nichts weiter tun.\n\nimmo.cousins',
  });
  return json({ ok: true }, 200, { 'set-cookie': cookieLoeschen() });
}
