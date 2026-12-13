/**
 * POST /api/auth/verify  {token} (aus dem Link), {vorgang, code} oder {email, code}
 * Legt das Konto an, falls neu, protokolliert Einwilligungen, uebernimmt die
 * vorgemerkte Immobilie und setzt die Sitzung.
 */
import {
  json, fehler, leseJSON, normMail, mailPlausibel, sha256, gleich, jetzt, neueId, neueSitzung, sitzungsCookie, protokolliere,
  anzahlImmobilien, legeAn, MAX_FEHLVERSUCHE, MAX_IMMOBILIEN,
} from '../../../server/plattform.js';

export async function onRequestPost({ request, env }) {
  if (!env.PDB) return fehler('Das Konto ist noch nicht freigeschaltet.', 503);
  const d = await leseJSON(request);
  if (!d) return fehler('Ungültige Anfrage.');
  const db = env.PDB, n = jetzt();
  const abgelaufen = 'Der Code ist abgelaufen oder wurde schon benutzt. Bitte einen neuen anfordern.';

  let t = null;
  if (typeof d.token === 'string' && d.token.length >= 20 && d.token.length <= 100) {
    t = await db.prepare('SELECT * FROM login_tokens WHERE token_hash = ?').bind(await sha256(d.token)).first();
    if (!t || t.benutzt || t.laeuft_ab < n) return fehler(abgelaufen, 400);
  } else if (/^\d{6}$/.test(String(d.code || '')) && ((typeof d.vorgang === 'string' && /^[0-9a-f-]{36}$/.test(d.vorgang)) || typeof d.email === 'string')) {
    if (typeof d.vorgang === 'string' && /^[0-9a-f-]{36}$/.test(d.vorgang)) {
      t = await db.prepare('SELECT * FROM login_tokens WHERE id = ?').bind(d.vorgang).first();
    } else {
      // Code in einem anderen Browser als dem, in dem er angefordert wurde: Adresse + Code.
      const email = normMail(d.email);
      if (!mailPlausibel(email)) return fehler('Bitte deine E-Mail-Adresse eingeben.');
      t = await db.prepare('SELECT * FROM login_tokens WHERE email = ? AND benutzt IS NULL AND laeuft_ab >= ? ORDER BY erstellt DESC LIMIT 1').bind(email, n).first();
    }
    if (!t || t.benutzt || t.laeuft_ab < n) return fehler(abgelaufen, 400);
    if (t.fehlversuche >= MAX_FEHLVERSUCHE) return fehler('Zu viele Fehlversuche. Bitte einen neuen Code anfordern.', 429);
    if (!gleich(await sha256(String(d.code) + t.id), t.code_hash)) {
      await db.prepare('UPDATE login_tokens SET fehlversuche = fehlversuche + 1 WHERE id = ?').bind(t.id).run();
      const rest = MAX_FEHLVERSUCHE - t.fehlversuche - 1;
      return fehler(rest > 0 ? `Code stimmt nicht. Noch ${rest} ${rest === 1 ? 'Versuch' : 'Versuche'}.` : 'Zu viele Fehlversuche. Bitte einen neuen Code anfordern.', 400);
    }
  } else {
    return fehler('Bitte den 6-stelligen Code eingeben.');
  }

  /* Einmal nutzbar, auch bei zwei gleichzeitigen Klicks */
  const u = await db.prepare('UPDATE login_tokens SET benutzt = ? WHERE id = ? AND benutzt IS NULL').bind(n, t.id).run();
  if (!u.meta || u.meta.changes !== 1) return fehler(abgelaufen, 400);

  const einw = JSON.parse(t.einwilligung_json || '{}');
  let user = await db.prepare('SELECT id FROM users WHERE email = ?').bind(t.email).first();
  const neu = !user;
  if (neu) {
    user = { id: neueId() };
    await db.prepare('INSERT INTO users (id, email, erstellt, letzter_login, benachrichtigen) VALUES (?, ?, ?, ?, ?)')
      .bind(user.id, t.email, n, n, einw.benachrichtigung ? 1 : 0).run();
  } else {
    await db.prepare('UPDATE users SET letzter_login = ?, warnung_inaktiv = NULL' + (einw.benachrichtigung ? ', benachrichtigen = 1' : '') + ' WHERE id = ?')
      .bind(n, user.id).run();
  }
  const weg = 'registrierung';
  if (neu) await protokolliere(db, { userId: user.id, email: t.email, zweck: 'nutzung', erteilt: true, weg });
  if (einw.benachrichtigung) await protokolliere(db, { userId: user.id, email: t.email, zweck: 'benachrichtigung', erteilt: true, weg });
  if (einw.werbung) await protokolliere(db, { userId: user.id, email: t.email, zweck: 'werbung', erteilt: true, weg });

  let weiter = '/konto/';
  const vm0 = t.vormerkung_json ? JSON.parse(t.vormerkung_json) : null;
  if (vm0 && vm0.ziel === 'eingeben') {
    // Aus dem Schnell-Check: Adresse mitnehmen, Angaben gibt der Nutzer erst jetzt ein.
    weiter = '/konto/neu/' + (vm0.strasse && vm0.hausnr ? '#a=' + encodeURIComponent(vm0.strasse + ' ' + vm0.hausnr) + '&t=' + vm0.art : '#t=' + vm0.art);
  } else if (vm0 && (await anzahlImmobilien(db, user.id)) < MAX_IMMOBILIEN) {
    const vm = vm0;
    const id = await legeAn(db, user.id, vm);
    weiter = vm.ziel === 'bericht' ? '/konto/bericht/?id=' + id : '/konto/immobilie/?id=' + id + '&neu=1';
  }
  await db.prepare('UPDATE login_tokens SET vormerkung_json = NULL, einwilligung_json = NULL WHERE id = ?').bind(t.id).run();

  const sid = await neueSitzung(db, user.id);
  return json({ ok: true, weiter }, 200, { 'set-cookie': sitzungsCookie(sid) });
}

export const onRequest = () => fehler('Methode nicht erlaubt.', 405);
