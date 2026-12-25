/**
 * Investor-Brief: eintragen, bestaetigen, abmelden (Double-Opt-in).
 *
 * Wie bei lead.js: keine IP-Adresse, kein User-Agent, keine Cookies.
 * Als Nachweis der Einwilligung dienen Zeitpunkte, Seite und Textfassung.
 *
 * Tabelle: schema-brief.sql. Versand ueber Resend wie in lead.js (RESEND_API_KEY),
 * Absender BRIEF_VON, Standard "Immo Cousins <brief@immocousins.de>".
 */

const TEXTFASSUNG = '2026-12-25';
const MAX_ANFRAGE = 2000; // Zeichen, eine echte Eintragung braucht unter 300
const MINUTE = 60 * 1000;
const TAG = 24 * 60 * MINUTE;
const PAUSE = 10 * MINUTE; // Abstand zwischen zwei Mails an dieselbe Adresse
const MAILS_JE_ADRESSE = 3; // danach Ruhe, bis die offene Eintragung geloescht ist
const MAILS_JE_TAG = 200; // Schutz vor massenhaften Eintragungen
const LINK_GUELTIG = 7 * TAG;
const OFFEN_LOESCHEN = 30 * TAG;
const NACHWEIS_LOESCHEN = 3 * 365 * TAG;

const HERKUNFT = /^https:\/\/((www\.)?immocousins\.de|([a-z0-9-]+\.)?immocousins-rechner\.pages\.dev)$/;

function json(daten, status = 200) {
  return new Response(JSON.stringify(daten), {
    status,
    headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store' },
  });
}

const fehler = (text, status) => json({ ok: false, fehler: text }, status);
const vor = (ms) => new Date(Date.now() - ms).toISOString();

function schluessel() {
  return hex(crypto.getRandomValues(new Uint8Array(32)));
}

function hex(bytes) {
  return [...new Uint8Array(bytes)].map((b) => b.toString(16).padStart(2, '0')).join('');
}

async function sha256(text) {
  return hex(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(text)));
}

async function bestaetigungsmail(env, email, geheim) {
  const link = 'https://immocousins.de/aktuelles/eintragung/#ja=' + geheim;
  const text = [
    'Guten Tag,',
    '',
    'Sie möchten den Investor-Brief von Immo Cousins bekommen. Bitte bestätigen Sie Ihre Adresse mit diesem Link:',
    '',
    link,
    '',
    'Der Link gilt sieben Tage. Danach bekommen Sie alle 14 Tage Preise, Zinsen und neue Regeln für Mehrfamilienhäuser in Köln und NRW, auch mit Hinweisen auf unseren Ankauf. Abmelden geht in jeder Ausgabe mit einem Klick.',
    '',
    'Sie haben sich nicht eingetragen? Dann löschen Sie diese E-Mail einfach. Ohne Bestätigung schicken wir Ihnen nichts.',
    '',
    'Viele Grüße',
    'Navid und Nikan Chenari',
    'Immo Cousins',
    '',
    'Heimkauf CGN GmbH, c/o WeWork, Pilgrimstr. 6, 50674 Köln, HRB 122712 Amtsgericht Köln',
    'Geschäftsführer: Navid Chenari und Mir Nikan Chenari',
    'Impressum: https://immocousins.de/impressum/ · Datenschutz: https://immocousins.de/datenschutz/#newsletter',
  ];
  const html =
    '<div style="font-family:Arial,sans-serif;font-size:12pt;line-height:1.5;color:#1b1b1b">' +
    text
      .map((z) =>
        z === link
          ? '<a href="' + link + '" style="display:inline-block;padding:12px 22px;background:#12201C;color:#EEE8DC;text-decoration:none;border-radius:24px">Eintragung bestätigen</a>'
          : z.replace(/https:\/\/\S+/g, (u) => '<a href="' + u + '" style="color:#1b1b1b">' + u + '</a>')
      )
      .join('<br>') +
    '</div>';
  const antwort = await fetch('https://api.resend.com/emails', {
    method: 'POST',
    headers: { authorization: 'Bearer ' + env.RESEND_API_KEY, 'content-type': 'application/json' },
    body: JSON.stringify({
      from: env.BRIEF_VON || 'Immo Cousins <brief@immocousins.de>',
      to: [email],
      reply_to: 'navid@immocousins.de',
      subject: 'Bitte bestätigen: Investor-Brief von Immo Cousins',
      text: text.join('\n'),
      html,
    }),
  });
  return antwort.ok;
}

async function eintragen(env, daten) {
  const email = typeof daten.email === 'string' ? daten.email.trim().toLowerCase() : '';
  if (email.length > 254 || !/^[^\s@,;<>"]+@[^\s@,;<>"]+\.[^\s@,;<>"]{2,}$/.test(email)) {
    return fehler('Bitte geben Sie eine gültige E-Mail-Adresse ein.', 400);
  }
  const seite = typeof daten.seite === 'string' && /^\/[\w/-]{0,120}$/.test(daten.seite) ? daten.seite : null;
  const jetzt = new Date().toISOString();

  await env.DB.batch([
    env.DB.prepare("DELETE FROM brief WHERE status = 'offen' AND angemeldet < ?").bind(vor(OFFEN_LOESCHEN)),
    env.DB.prepare("DELETE FROM brief WHERE status = 'abgemeldet' AND abgemeldet < ?").bind(vor(NACHWEIS_LOESCHEN)),
  ]);

  /* Die Antwort verraet nie, ob eine Adresse schon eingetragen ist. */
  const da = await env.DB.prepare('SELECT status, letzte_mail, mails FROM brief WHERE email = ?').bind(email).first();
  if (da && da.status === 'aktiv') return json({ ok: true });
  if (da && da.letzte_mail > vor(PAUSE)) return json({ ok: true });
  if (da && da.status === 'offen' && da.mails >= MAILS_JE_ADRESSE) return json({ ok: true });

  const heute = await env.DB.prepare('SELECT COUNT(*) AS n FROM brief WHERE letzte_mail > ?').bind(vor(TAG)).first();
  if (heute.n >= MAILS_JE_TAG) return fehler('Gerade gibt es sehr viele Eintragungen. Bitte versuchen Sie es morgen noch einmal.', 429);

  const geheim = schluessel();
  await env.DB.prepare(
    `INSERT INTO brief (email, status, textfassung, seite, angemeldet, letzte_mail, mails, bestaetigung, abmeldung)
     VALUES (?1, 'offen', ?2, ?3, ?4, ?4, 1, ?5, ?6)
     ON CONFLICT(email) DO UPDATE SET
       mails = CASE WHEN status = 'offen' THEN mails + 1 ELSE 1 END,
       status = 'offen', textfassung = ?2, seite = ?3, angemeldet = ?4, letzte_mail = ?4,
       bestaetigt = NULL, abgemeldet = NULL, bestaetigung = ?5`
  )
    .bind(email, TEXTFASSUNG, seite, jetzt, await sha256(geheim), schluessel())
    .run();

  let versandt = false;
  try {
    versandt = await bestaetigungsmail(env, email, geheim);
  } catch (e) {
    /* Netzwerkfehler: unten als Fehler gemeldet */
  }
  if (!versandt) {
    await env.DB.prepare('UPDATE brief SET letzte_mail = NULL, mails = mails - 1 WHERE email = ?').bind(email).run();
    return fehler('Die Bestätigungsmail ließ sich nicht senden. Bitte prüfen Sie die Adresse oder versuchen Sie es später.', 502);
  }
  return json({ ok: true });
}

async function bestaetigen(env, geheim) {
  const summe = await sha256(geheim);
  const da = await env.DB.prepare('SELECT status, angemeldet FROM brief WHERE bestaetigung = ?').bind(summe).first();
  if (da && da.status === 'aktiv') return json({ ok: true });
  if (!da || da.status !== 'offen' || da.angemeldet < vor(LINK_GUELTIG)) {
    return fehler('Dieser Link ist abgelaufen. Bitte tragen Sie sich noch einmal ein.', 410);
  }
  await env.DB.prepare("UPDATE brief SET status = 'aktiv', bestaetigt = ? WHERE bestaetigung = ?")
    .bind(new Date().toISOString(), summe)
    .run();
  return json({ ok: true });
}

async function abmelden(env, geheim) {
  await env.DB.prepare("UPDATE brief SET status = 'abgemeldet', abgemeldet = ? WHERE abmeldung = ? AND status <> 'abgemeldet'")
    .bind(new Date().toISOString(), geheim)
    .run();
  return json({ ok: true });
}

export async function onRequestPost({ request, env }) {
  const herkunft = request.headers.get('origin') || '';
  if (herkunft && !HERKUNFT.test(herkunft)) return fehler('Ungültige Herkunft.', 403);

  /* Abmeldung mit einem Klick direkt aus dem Mailprogramm (RFC 8058): /api/brief?ab=... */
  const direkt = new URL(request.url).searchParams.get('ab');
  const gueltig = (s) => typeof s === 'string' && /^[0-9a-f]{64}$/.test(s);

  try {
    if (direkt !== null) return gueltig(direkt) ? await abmelden(env, direkt) : fehler('Ungültiger Link.', 400);

    let daten;
    try {
      const roh = await request.text();
      if (roh.length > MAX_ANFRAGE) return fehler('Ungültige Anfrage.', 413);
      daten = JSON.parse(roh);
    } catch (e) {
      return fehler('Ungültige Anfrage.', 400);
    }
    if (!daten || typeof daten !== 'object') return fehler('Ungültige Anfrage.', 400);
    if (daten.website) return json({ ok: true }); // Honeypot
    if (!env.DB || !env.RESEND_API_KEY) return fehler('Die Eintragung ist gerade nicht möglich.', 503);
    if (daten.aktion === 'eintragen') return await eintragen(env, daten);
    if (!gueltig(daten.schluessel)) return fehler('Ungültiger Link.', 400);
    if (daten.aktion === 'bestaetigen') return await bestaetigen(env, daten.schluessel);
    if (daten.aktion === 'abmelden') return await abmelden(env, daten.schluessel);
    return fehler('Ungültige Anfrage.', 400);
  } catch (e) {
    return fehler('Das hat nicht geklappt. Bitte versuchen Sie es später noch einmal.', 500);
  }
}

/* Alles ausser POST abweisen */
export async function onRequest(context) {
  if (context.request.method === 'POST') return onRequestPost(context);
  return fehler('Methode nicht erlaubt.', 405);
}
