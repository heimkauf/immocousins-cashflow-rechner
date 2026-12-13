/**
 * POST /api/auth/start  {email, einwilligungen, vormerkung?, website}
 * Schickt Link und Code. Antwort ist fuer bekannte und unbekannte Adressen
 * gleich, damit niemand Adressen abfragen kann.
 */
import {
  json, fehler, leseJSON, normMail, mailPlausibel, sha256, zufallsText, code6, jetzt, spaeter, neueId,
  zuViel, fensterViertelstunde, ipKennung, aufraeumen, sendeMail, EINWILLIGUNG, TOKEN_MINUTEN, pruefeImmobilie,
} from '../../../server/plattform.js';

export async function onRequestPost({ request, env }) {
  if (!env.PDB) return fehler('Das Konto ist noch nicht freigeschaltet.', 503);
  if (!env.RESEND_API_KEY && env.ENTWICKLUNG !== '1') return fehler('Anmeldung gerade nicht möglich.', 503);
  const d = await leseJSON(request);
  if (!d) return fehler('Ungültige Anfrage.');
  const vorgangAttrappe = neueId();
  if (typeof d.website === 'string' && d.website.trim()) return json({ ok: true, vorgang: vorgangAttrappe });

  const email = normMail(d.email);
  if (!mailPlausibel(email)) return fehler('Bitte eine gültige E-Mail-Adresse eingeben.');
  const e = d.einwilligungen || {};
  if (e.nutzung !== EINWILLIGUNG.nutzung.version) return fehler('Bitte die Nutzungsbedingungen akzeptieren.');

  const db = env.PDB;
  await aufraeumen(db);
  const mh = await sha256(email);
  const ip = await ipKennung(request, env);
  const stunde = jetzt().slice(0, 13), tag = jetzt().slice(0, 10);
  if (await zuViel(db, 'ip:' + ip, stunde, 10)) return fehler('Zu viele Anfragen. Bitte in einer Stunde erneut versuchen.', 429);
  if (await zuViel(db, 'mail15:' + mh, fensterViertelstunde(), 3) || await zuViel(db, 'mailtag:' + mh, tag, 10)) {
    return fehler('Für diese Adresse wurden gerade schon Codes verschickt. Bitte kurz warten und ins Postfach schauen.', 429);
  }

  let vormerkung = null;
  if (d.vormerkung && typeof d.vormerkung === 'object') {
    const p = pruefeImmobilie(d.vormerkung);
    if (p.werte) vormerkung = p.werte;
  }
  const einw = {
    nutzung: EINWILLIGUNG.nutzung.version,
    benachrichtigung: e.benachrichtigung === EINWILLIGUNG.benachrichtigung.version,
    werbung: e.werbung === EINWILLIGUNG.werbung.version,
  };

  const id = neueId(), token = zufallsText(32), code = code6();
  await db.prepare('INSERT INTO login_tokens (id, email, token_hash, code_hash, einwilligung_json, vormerkung_json, erstellt, laeuft_ab) VALUES (?, ?, ?, ?, ?, ?, ?, ?)')
    .bind(id, email, await sha256(token), await sha256(code + id), JSON.stringify(einw), vormerkung ? JSON.stringify(vormerkung) : null, jetzt(), spaeter(TOKEN_MINUTEN * 60e3))
    .run();

  const basis = new URL(request.url).origin;
  const link = `${basis}/konto/bestaetigen/#t=${token}`;
  const text = [
    'Hallo,',
    '',
    'hier ist dein Anmeldecode für immocousins.de:',
    '',
    '    ' + code,
    '',
    'Oder melde dich direkt über diesen Link an:',
    link,
    '',
    `Code und Link gelten ${TOKEN_MINUTEN} Minuten und nur einmal.`,
    'Du hast das nicht angefordert? Dann ignoriere diese Mail einfach. Ohne Bestätigung passiert nichts.',
    '',
    'immo.cousins',
    basis + '/impressum/',
  ].join('\n');

  if (env.ENTWICKLUNG === '1' && !env.RESEND_API_KEY) {
    return json({ ok: true, vorgang: id, entwicklung: { code, token } });
  }
  const m = await sendeMail(env, { an: email, betreff: `Dein Anmeldecode: ${code}`, text });
  if (!m.ok) return fehler('Die Mail konnte gerade nicht verschickt werden. Bitte gleich noch einmal versuchen.', 502);
  return json({ ok: true, vorgang: id });
}

export const onRequest = () => fehler('Methode nicht erlaubt.', 405);
