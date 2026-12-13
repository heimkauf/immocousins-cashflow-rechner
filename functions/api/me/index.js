/**
 * GET    /api/me   Konto, Einwilligungen, Zahl der Immobilien
 * PATCH  /api/me   {benachrichtigen?, werbung?}  (jede Aenderung wird protokolliert)
 * DELETE /api/me   {email} zur Bestaetigung. Loescht sofort und endgueltig.
 */
import {
  json, fehler, leseJSON, nutzer, normMail, protokolliere, werbungAktiv, anzahlImmobilien, cookieLoeschen, sendeMail,
} from '../../../server/plattform.js';

export async function onRequestGet({ request, env }) {
  const u = await nutzer(request, env);
  if (!u) return fehler('Nicht angemeldet.', 401);
  return json({
    ok: true, email: u.email, erstellt: u.erstellt, benachrichtigen: u.benachrichtigen,
    werbung: await werbungAktiv(env.PDB, u.id), immobilien: await anzahlImmobilien(env.PDB, u.id),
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
