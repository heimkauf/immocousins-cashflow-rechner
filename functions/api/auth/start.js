/**
 * POST /api/auth/start  {email, einwilligungen, vormerkung?, website}
 * Schickt Link und Code. Antwort ist fuer bekannte und unbekannte Adressen
 * gleich, damit niemand Adressen abfragen kann.
 */
import {
  json, fehler, leseJSON, normMail, mailPlausibel, sha256, zufallsText, code6, jetzt, spaeter, neueId,
  zuViel, fensterViertelstunde, ipKennung, aufraeumen, sendeMail, EINWILLIGUNG, TOKEN_MINUTEN, pruefeImmobilie,
} from '../../../server/plattform.js';
import { mitOrt } from '../../../server/ort.js';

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
    if (p.werte) {
      const o = await mitOrt(env, request, p.werte);
      if (o.werte) vormerkung = o.werte;
    }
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

  const url = new URL(request.url);
  // Links nur auf die eigene Domain: Ein Link auf eine fremde Adresse (z. B. die
  // Vorschau unter pages.dev) in einer Code-Mail wirkt auf Spamfilter wie Phishing.
  // Ausserhalb von immocousins.de geht die Mail deshalb nur mit Code raus.
  const eigeneDomain = /(^|\.)immocousins\.de$/.test(url.hostname);
  const basis = eigeneDomain ? url.origin : 'https://immocousins.de';
  const link = eigeneDomain ? `${basis}/konto/bestaetigen/#t=${token}` : null;
  const text = [
    'Hallo,',
    '',
    'hier ist dein Anmeldecode für immocousins.de:',
    '',
    '    ' + code,
    '',
    ...(link ? ['Oder melde dich direkt über diesen Link an:', link, ''] : []),
    `${link ? 'Code und Link gelten' : 'Der Code gilt'} ${TOKEN_MINUTEN} Minuten und nur einmal.`,
    'Du hast das nicht angefordert? Dann ignoriere diese Mail einfach. Ohne Bestätigung passiert nichts.',
    '',
    'immo.cousins',
    basis + '/impressum/',
  ].join('\n');

  const html = anmeldeHTML({ code, link, basis });

  if (env.ENTWICKLUNG === '1' && !env.RESEND_API_KEY) {
    return json({ ok: true, vorgang: id, entwicklung: { code, token } });
  }
  const m = await sendeMail(env, { an: email, betreff: `Dein Anmeldecode: ${code}`, text, html });
  if (!m.ok) return fehler('Die Mail konnte gerade nicht verschickt werden. Bitte gleich noch einmal versuchen.', 502);
  return json({ ok: true, vorgang: id });
}

/* Schlichte HTML-Mail: grosser Code + echter Knopf. Nur Tabellen und
 * Inline-Styles, damit Outlook, Gmail und Apple Mail sie gleich zeigen. */
function anmeldeHTML({ code, link, basis }) {
  const f = "font-family:Arial,Helvetica,sans-serif";
  return `<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width"></head>
<body style="margin:0;padding:0;background:#f4f1ea">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#f4f1ea"><tr><td align="center" style="padding:32px 16px">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="max-width:480px;background:#ffffff;border-radius:14px">
<tr><td style="padding:28px 28px 0;${f};font-size:15px;font-weight:bold;color:#12161b">immo.cousins</td></tr>
<tr><td style="padding:18px 28px 0;${f};font-size:15px;line-height:22px;color:#333">Hier ist dein Anmeldecode:</td></tr>
<tr><td style="padding:14px 28px 0"><div style="${f};font-size:34px;letter-spacing:8px;font-weight:bold;color:#12161b;background:#f4f1ea;border-radius:10px;padding:14px 0;text-align:center">${code}</div></td></tr>
${link ? `<tr><td style="padding:22px 28px 0;${f};font-size:15px;line-height:22px;color:#333">Oder melde dich direkt mit einem Tipp an:</td></tr>
<tr><td style="padding:14px 28px 0"><a href="${link}" style="display:block;${f};font-size:16px;font-weight:bold;color:#ffffff;background:#12161b;border-radius:10px;padding:14px 0;text-align:center;text-decoration:none">Jetzt anmelden</a></td></tr>` : ''}
<tr><td style="padding:22px 28px 28px;${f};font-size:13px;line-height:19px;color:#777">${link ? 'Code und Knopf gelten' : 'Der Code gilt'} ${TOKEN_MINUTEN} Minuten und nur einmal. Du hast das nicht angefordert? Dann ignoriere diese Mail einfach. Ohne Bestätigung passiert nichts.</td></tr>
</table>
<p style="${f};font-size:12px;color:#999;margin:16px 0 0"><a href="${basis}/impressum/" style="color:#999">Impressum</a></p>
</td></tr></table></body></html>`;
}

export const onRequest = () => fehler('Methode nicht erlaubt.', 405);
