/**
 * Gemeinsame Bausteine der Konto-Functions (Pages Functions, Cloudflare).
 * Datenbank-Binding: PDB = D1 "immocousins-plattform" (Jurisdiktion EU).
 * Geheimnisse (Pages-Projekt, verschluesselt): RESEND_API_KEY, HMAC_SCHLUESSEL.
 * Nur in lokaler Entwicklung: ENTWICKLUNG=1 (Code steht dann in der Antwort,
 * es wird keine Mail verschickt).
 */
import { ENGINE, bewerte, runde, pruefe, lageVonImmobilie } from '../shared/wert.js';
import { EINWILLIGUNG, VORHABEN, ZEITRAUM, KAUF_ART, KAUF_ZWECK, DETAILS, MODERNISIERT } from '../shared/texte.js';
import ZONEN from '../daten/koeln/2026.1/zonenwerte.json';
import K from '../daten/koeln/2026.1/koeff.json';

export { EINWILLIGUNG, ENGINE, K };
export const DATENSTAND = 'koeln-2026.1';
export const COOKIE = '__Host-ic_sitzung';
export const SITZUNG_TAGE = 30;
export const TOKEN_MINUTEN = 15;
export const MAX_FEHLVERSUCHE = 5;
export const MAX_IMMOBILIEN = 20;

const ERLAUBTE_HERKUNFT = ['https://immocousins.de', 'https://www.immocousins.de'];

/* ---------- Antworten ---------- */
export function json(daten, status = 200, kopf = {}) {
  return new Response(JSON.stringify(daten), {
    status,
    headers: {
      'content-type': 'application/json; charset=utf-8',
      'cache-control': 'no-store',
      'x-content-type-options': 'nosniff',
      ...kopf,
    },
  });
}
export const fehler = (text, status = 400) => json({ ok: false, fehler: text }, status);

export function herkunftOk(request, env) {
  const h = request.headers.get('origin');
  if (!h) return false;
  if (ERLAUBTE_HERKUNFT.includes(h) || /^https:\/\/[a-z0-9-]+\.immocousins-rechner\.pages\.dev$/.test(h)) return true;
  if (env && env.ENTWICKLUNG === '1' && /^http:\/\/(localhost|127\.0\.0\.1)(:\d+)?$/.test(h)) return true;
  return false;
}

export async function leseJSON(request, grenze = 20000) {
  const ct = request.headers.get('content-type') || '';
  if (!ct.startsWith('application/json')) return null;
  const text = await request.text();
  if (text.length > grenze) return null;
  try { const d = JSON.parse(text); return d && typeof d === 'object' ? d : null; } catch (e) { return null; }
}

/* Steuerzeichen entfernen und kuerzen (wie in lead.js) */
export function saubern(wert, grenze) {
  if (typeof wert !== 'string') return '';
  let raus = '';
  for (const z of wert) {
    const c = z.codePointAt(0);
    if ((c < 32 && z !== '\n' && z !== '\t') || c === 127) continue;
    raus += z;
  }
  return raus.trim().slice(0, grenze);
}
export const mailPlausibel = w => typeof w === 'string' && w.length <= 254 && /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(w);
export const normMail = w => saubern(w, 254).toLowerCase();

/* ---------- Krypto ---------- */
const hex = buf => [...new Uint8Array(buf)].map(b => b.toString(16).padStart(2, '0')).join('');
export async function sha256(text) {
  return hex(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(text)));
}
export async function hmac(schluessel, text) {
  const k = await crypto.subtle.importKey('raw', new TextEncoder().encode(schluessel), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']);
  return hex(await crypto.subtle.sign('HMAC', k, new TextEncoder().encode(text)));
}
export function zufallsText(bytes = 32) {
  const b = crypto.getRandomValues(new Uint8Array(bytes));
  return btoa(String.fromCharCode(...b)).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
}
export function code6() {
  const b = crypto.getRandomValues(new Uint32Array(1))[0];
  return String(b % 1000000).padStart(6, '0');
}
export function gleich(a, b) {
  if (typeof a !== 'string' || typeof b !== 'string' || a.length !== b.length) return false;
  let d = 0;
  for (let i = 0; i < a.length; i++) d |= a.charCodeAt(i) ^ b.charCodeAt(i);
  return d === 0;
}
export const jetzt = () => new Date().toISOString();
export const spaeter = ms => new Date(Date.now() + ms).toISOString();
export const neueId = () => crypto.randomUUID();

/* ---------- Sitzung ---------- */
export function cookieWert(request, name) {
  const c = request.headers.get('cookie') || '';
  for (const teil of c.split(';')) {
    const [k, ...v] = teil.trim().split('=');
    if (k === name) return v.join('=');
  }
  return null;
}
export const sitzungsCookie = id => `${COOKIE}=${id}; Path=/; HttpOnly; Secure; SameSite=Lax; Max-Age=${SITZUNG_TAGE * 86400}`;
export const cookieLoeschen = () => `${COOKIE}=; Path=/; HttpOnly; Secure; SameSite=Lax; Max-Age=0`;

export async function neueSitzung(db, userId) {
  const id = zufallsText(32);
  await db.prepare('INSERT INTO sessions (id_hash, user_id, erstellt, zuletzt, laeuft_ab) VALUES (?, ?, ?, ?, ?)')
    .bind(await sha256(id), userId, jetzt(), jetzt(), spaeter(SITZUNG_TAGE * 86400e3)).run();
  return id;
}

/** Nutzer zur Sitzung oder null. Verlaengert die Sitzung hoechstens einmal pro Stunde. */
export async function nutzer(request, env) {
  const id = cookieWert(request, COOKIE);
  if (!id || id.length > 100 || !env.PDB) return null;
  const h = await sha256(id);
  const r = await env.PDB.prepare(
    'SELECT s.id_hash, s.zuletzt, u.id, u.email, u.erstellt, u.benachrichtigen FROM sessions s JOIN users u ON u.id = s.user_id WHERE s.id_hash = ? AND s.laeuft_ab > ?'
  ).bind(h, jetzt()).first();
  if (!r) return null;
  if (Date.now() - Date.parse(r.zuletzt) > 3600e3) {
    await env.PDB.prepare('UPDATE sessions SET zuletzt = ?, laeuft_ab = ? WHERE id_hash = ?')
      .bind(jetzt(), spaeter(SITZUNG_TAGE * 86400e3), h).run();
  }
  return { id: r.id, email: r.email, erstellt: r.erstellt, benachrichtigen: !!r.benachrichtigen, sitzung: h };
}

/* ---------- Rate-Limit ---------- */
/** Zaehlt hoch und meldet, ob die Grenze ueberschritten ist. fenster z. B. '2026-12-13T10' */
export async function zuViel(db, schluessel, fenster, max) {
  await db.prepare('INSERT INTO rate_limits (schluessel, fenster, anzahl) VALUES (?, ?, 1) ON CONFLICT(schluessel, fenster) DO UPDATE SET anzahl = anzahl + 1')
    .bind(schluessel, fenster).run();
  const r = await db.prepare('SELECT anzahl FROM rate_limits WHERE schluessel = ? AND fenster = ?').bind(schluessel, fenster).first();
  return r && r.anzahl > max;
}
export function fensterViertelstunde(d = new Date()) {
  const iso = d.toISOString();
  return iso.slice(0, 14) + String(Math.floor(d.getUTCMinutes() / 15) * 15).padStart(2, '0');
}
/** IP nur als HMAC mit taeglich wechselndem Schluessel; nach 24 h geloescht. */
export async function ipKennung(request, env) {
  const ip = request.headers.get('cf-connecting-ip') || 'unbekannt';
  const tag = jetzt().slice(0, 10);
  return hmac((env.HMAC_SCHLUESSEL || 'nur-entwicklung') + ':' + tag, ip);
}

export async function aufraeumen(db) {
  const n = jetzt(), gestern = spaeter(-86400e3);
  await db.batch([
    db.prepare('DELETE FROM login_tokens WHERE laeuft_ab < ?').bind(spaeter(-3600e3)),
    db.prepare('DELETE FROM sessions WHERE laeuft_ab < ?').bind(n),
    db.prepare('DELETE FROM rate_limits WHERE fenster < ?').bind(gestern.slice(0, 13)),
  ]);
}

/* ---------- Mail (Resend) ---------- */
export async function sendeMail(env, { an, betreff, text, html, antwortAn }) {
  if (!env.RESEND_API_KEY) return { ok: false, grund: 'kein Schluessel' };
  const von = env.MAIL_VON_KONTO || env.MAIL_VON || 'immo.cousins <konto@immocousins.de>';
  const mail = { from: von, to: [an], subject: betreff, text };
  if (html) mail.html = html;
  if (antwortAn) mail.reply_to = antwortAn;
  try {
    const r = await fetch('https://api.resend.com/emails', {
      method: 'POST',
      headers: { authorization: 'Bearer ' + env.RESEND_API_KEY, 'content-type': 'application/json' },
      body: JSON.stringify(mail),
    });
    return { ok: r.ok, grund: r.ok ? '' : 'HTTP ' + r.status };
  } catch (e) {
    return { ok: false, grund: 'Netzwerk' };
  }
}

/* ---------- Einwilligungen ---------- */
export async function protokolliere(db, { userId, email, zweck, erteilt, weg }) {
  const e = EINWILLIGUNG[zweck];
  await db.prepare('INSERT INTO consents (id, user_id, email_hash, zweck, erteilt, textversion, wortlaut, weg, zeitpunkt) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)')
    .bind(neueId(), userId, await sha256(email), zweck, erteilt ? 1 : 0, e.version, e.text, weg, jetzt()).run();
}
/** Marktdaten-Nutzung erlaubt, solange kein Widerspruch protokolliert ist. */
export async function marktdatenErlaubt(db, userId) {
  const r = await db.prepare("SELECT erteilt FROM consents WHERE user_id = ? AND zweck = 'kaufpreisdaten' ORDER BY zeitpunkt DESC, rowid DESC LIMIT 1").bind(userId).first();
  return !r || !!r.erteilt;
}
export async function werbungAktiv(db, userId) {
  const r = await db.prepare("SELECT erteilt FROM consents WHERE user_id = ? AND zweck = 'werbung' ORDER BY zeitpunkt DESC, rowid DESC LIMIT 1").bind(userId).first();
  return !!(r && r.erteilt);
}

/* ---------- Immobilien und Schnappschuesse ---------- */
export function zone(id, art) {
  return ZONEN.find(z => String(z.id) === String(id) && z.t === art) || null;
}

/**
 * Prueft eine Immobilie aus dem Browser. Rechnet nichts vom Client nach,
 * uebernimmt nur Ort und Angaben. Liefert {fehler} oder {werte}.
 */
export function pruefeImmobilie(d, teilweise = null) {
  const v = teilweise ? { ...teilweise } : {};
  const art = d.art === 2 || d.art === '2' ? 2 : d.art === 1 || d.art === '1' ? 1 : v.art;
  if (!art) return { fehler: 'Bitte Wohnung oder Haus wählen.' };
  v.art = art;
  if (d.zone_id !== undefined || !teilweise) {
    // Lage, Entfernung und Lagefaktor setzt danach server/ort.js aus der Adresse;
    // die Angaben aus dem Browser sind nur ein Vorschlag.
    const z = zone(saubern(String(d.zone_id ?? ''), 12), art);
    v.zone_id = z ? String(z.id) : null;
    v.zone_entf = Math.max(0, Math.min(500, parseInt(d.zone_entf, 10) || 0));
    v.lage_faktor = v.zone_entf ? Math.max(70, Math.min(130, parseInt(d.lage_faktor, 10) || 100)) : 100;
  }
  if (d.lon !== undefined || !teilweise) {
    const lon = +d.lon, lat = +d.lat;
    if (!(lon > 6.7 && lon < 7.25 && lat > 50.8 && lat < 51.1)) return { fehler: 'Die Adresse liegt nicht in Köln.' };
    v.lon = Math.round(lon * 1e5) / 1e5; v.lat = Math.round(lat * 1e5) / 1e5;
    v.strasse = saubern(d.strasse, 120);
    v.hausnr = saubern(d.hausnr, 12) || null;
    if (!v.strasse) v.strasse = saubern(d.lage, 120) || 'Ohne Adresse';
  }
  if (d.angaben !== undefined || !teilweise) v.angaben = pruefe(d.angaben, art, K);
  if (d.bezeichnung !== undefined) v.bezeichnung = saubern(d.bezeichnung, 80) || null;
  const zahl = (x, min, max) => (x === null || x === '' || x === undefined ? null : Number.isFinite(+x) ? Math.max(min, Math.min(max, Math.round(+x))) : null);
  if (d.kaufjahr !== undefined) v.kaufjahr = zahl(d.kaufjahr, 1900, new Date().getUTCFullYear());
  if (d.kaufpreis !== undefined) v.kaufpreis = zahl(d.kaufpreis, 1000, 100000000);
  if (d.kaltmiete !== undefined) v.kaltmiete = zahl(d.kaltmiete, 0, 1000000);
  if (d.details !== undefined) v.details = pruefeDetails(d.details, art);
  else if (v.details && art !== teilweise?.art) v.details = pruefeDetails(v.details, art);
  if (!teilweise && (d.ziel === 'bericht' || d.ziel === 'eingeben')) v.ziel = d.ziel;
  if (d.vorhaben !== undefined) {
    if (!Object.hasOwn(VORHABEN, d.vorhaben)) return { fehler: 'Bitte auswählen, was du vorhast.' };
    v.vorhaben = d.vorhaben;
  }
  if (d.verkauf_zeitraum !== undefined) v.verkauf_zeitraum = Object.hasOwn(ZEITRAUM, d.verkauf_zeitraum) ? d.verkauf_zeitraum : null;
  if (d.kontakt !== undefined) v.kontakt = d.kontakt === true;
  if (!v.vorhaben || v.vorhaben === 'beobachten') { v.vorhaben = 'beobachten'; v.verkauf_zeitraum = null; v.kontakt = false; }
  return { werte: v };
}

/**
 * Freiwillige Detailangaben: nur bekannte Schluessel und Werte, Jahre
 * plausibel. Liefert null, wenn nichts angegeben ist.
 */
export function pruefeDetails(d, art) {
  if (!d || typeof d !== 'object' || Array.isArray(d)) return null;
  const o = {};
  for (const [k, def] of Object.entries(DETAILS)) {
    if (def.art && def.art !== art) continue;
    const x = d[k];
    if (def.mehrfach) {
      const l = Array.isArray(x) ? [...new Set(x.filter(w => Object.hasOwn(def.werte, w)))] : [];
      if (l.length) o[k] = Object.keys(def.werte).filter(w => l.includes(w));
    } else if (typeof x === 'string' && Object.hasOwn(def.werte, x)) o[k] = x;
  }
  const jahrBis = new Date().getUTCFullYear();
  const m = {};
  if (d.mod && typeof d.mod === 'object') {
    for (const k of Object.keys(MODERNISIERT)) {
      const j = parseInt(d.mod[k], 10);
      if (j >= 1950 && j <= jahrBis) m[k] = j;
    }
  }
  if (Object.keys(m).length) o.mod = m;
  return Object.keys(o).length ? o : null;
}

/** Detailangaben als lesbare Zeile, z. B. fuer die Lead-Mail */
export function detailsText(det) {
  if (!det) return '';
  const teile = [];
  for (const [k, def] of Object.entries(DETAILS)) {
    const x = det[k]; if (!x) continue;
    teile.push(def.titel + ': ' + (Array.isArray(x) ? x.map(w => def.werte[w]).join(', ') : def.werte[x]));
  }
  if (det.mod) teile.push('Modernisiert: ' + Object.entries(det.mod).map(([k, j]) => MODERNISIERT[k] + ' ' + j).join(', '));
  return teile.join(' · ');
}

/* ---------- Vorhaben, Kaufsuche, Leads ---------- */
/** Telefonnummer: nur Ziffern, Leerzeichen, + ( ) / -; leer = null */
export function telefon(x) {
  const t = saubern(String(x ?? ''), 30);
  if (!t) return { wert: null };
  if (!/^[0-9+()\/\- ]{6,30}$/.test(t) || (t.match(/\d/g) || []).length < 6) return { fehler: 'Bitte eine gültige Telefonnummer eingeben oder das Feld leer lassen.' };
  return { wert: t };
}

/** Kaufsuche aus dem Browser pruefen. null = keine Suche. */
export function pruefeKaufsuche(k) {
  if (k === null) return { werte: null };
  if (!k || typeof k !== 'object') return { fehler: 'Ungültige Kaufsuche.' };
  const art = Array.isArray(k.art) ? [...new Set(k.art.filter(a => Object.hasOwn(KAUF_ART, a)))] : [];
  if (k.aktiv !== false && !art.length) return { fehler: 'Bitte wählen, was du suchst.' };
  const budget = Number.isFinite(+k.budget) && +k.budget > 0 ? Math.max(10000, Math.min(100000000, Math.round(+k.budget))) : null;
  const aktiv = k.aktiv !== false;
  return {
    werte: {
      aktiv, art,
      zweck: Object.hasOwn(KAUF_ZWECK, k.zweck) ? k.zweck : null,
      budget, wo: saubern(k.wo, 120) || null,
      zeitraum: Object.hasOwn(ZEITRAUM, k.zeitraum) ? k.zeitraum : null,
      kontakt: aktiv && k.kontakt === true,
    },
  };
}

export const verkaufText = p => VORHABEN[p.vorhaben] + (p.verkauf_zeitraum ? ', ' + ZEITRAUM[p.verkauf_zeitraum].toLowerCase() : '');
export function kaufText(k) {
  return [
    'Sucht: ' + k.art.map(a => KAUF_ART[a]).join(', '),
    k.zweck ? 'Zweck: ' + KAUF_ZWECK[k.zweck] : '',
    k.budget ? 'Budget bis: ' + k.budget.toLocaleString('de-DE') + ' €' : '',
    k.wo ? 'Wo: ' + k.wo : '',
    k.zeitraum ? 'Wann: ' + ZEITRAUM[k.zeitraum] : '',
  ].filter(Boolean).join('\n');
}

const vorschau = request => { try { return /\.pages\.dev$|^(localhost|127\.0\.0\.1)$/.test(new URL(request.url).hostname); } catch (e) { return false; } };

/** Benachrichtigt intern ueber einen neuen oder geaenderten Lead. Hoechstens 6 Mails je Konto und Tag. */
export async function meldeLead(env, request, u, { art, text }) {
  if (await zuViel(env.PDB, 'leadmail:' + u.id, jetzt().slice(0, 10), 6)) return { ok: false, grund: 'limit' };
  const tel = await env.PDB.prepare('SELECT telefon FROM users WHERE id = ?').bind(u.id).first();
  const basis = new URL(request.url).origin;
  return sendeMail(env, {
    an: env.MAIL_AN || 'verwaltung@heimkauf.de',
    antwortAn: u.email,
    betreff: (vorschau(request) ? '[Vorschau] ' : '') + (art === 'kauf' ? 'Kaufsuche aus dem Preisatlas' : 'Verkaufsabsicht aus dem Preisatlas'),
    text: `${art === 'kauf' ? 'Jemand sucht eine Immobilie und möchte Angebote bekommen.' : 'Ein Eigentümer möchte ein Angebot für seine Immobilie.'}\n\n${text}\n\nE-Mail: ${u.email}\nTelefon: ${(tel && tel.telefon) || 'nicht angegeben'}\n\nAlle Leads: ${basis}/intern/leads/\n\nDer Kontakt hat ausdrücklich eingewilligt (Protokoll im Konto). Bitte nur zu diesem Anlass melden.`,
  });
}

/** Text einer Immobilie fuer die Lead-Mail */
export function immobilieText(p) {
  const a = p.angaben, z = zone(p.zone_id, p.art);
  const w = z ? runde(bewerte(z, a, K, lageAus(p))) : null;
  return [
    'Vorhaben: ' + verkaufText(p),
    'Adresse: ' + [p.strasse, p.hausnr].filter(Boolean).join(' ') + ', Köln (' + (z ? z.n : 'Lage ' + p.zone_id) + ')',
    (p.art === 1 ? 'Wohnung' : 'Haus') + ', ' + a.wf + ' m², Baujahr ' + a.bj + (p.art === 2 && a.fl ? ', Grundstück ' + a.fl + ' m²' : '') + ', ' + (a.verm ? 'vermietet' : 'frei') + ', Zustand ' + ({ u: 'unrenoviert', n: 'normal', m: 'modernisiert' }[a.zu] || '-'),
    w ? 'Schätzwert: ' + w.wert.toLocaleString('de-DE') + ' € (' + w.von.toLocaleString('de-DE') + ' bis ' + w.bis.toLocaleString('de-DE') + ' €)' : '',
    p.kaufpreis ? 'Kaufpreis laut Eigentümer: ' + p.kaufpreis.toLocaleString('de-DE') + ' €' + (p.kaufjahr ? ' (' + p.kaufjahr + ')' : '') : '',
    p.kaltmiete ? 'Kaltmiete laut Eigentümer: ' + p.kaltmiete.toLocaleString('de-DE') + ' €/Monat' : '',
    p.details ? 'Details: ' + detailsText(p.details) : '',
  ].filter(Boolean).join('\n');
}

/**
 * Nach dem Speichern einer Immobilie: Einwilligung protokollieren und bei
 * neuer oder geaenderter Verkaufsabsicht mit Kontaktwunsch intern melden.
 */
export async function vorhabenFolgen(env, request, u, nachher, vorher = null) {
  const war = vorher ? !!vorher.kontakt : false;
  if (war !== !!nachher.kontakt) {
    await protokolliere(env.PDB, { userId: u.id, email: u.email, zweck: 'kontakt', erteilt: !!nachher.kontakt, weg: 'immobilie:' + nachher.id });
  }
  const neuOderAnders = !vorher || !war || vorher.vorhaben !== nachher.vorhaben || vorher.verkauf_zeitraum !== nachher.verkauf_zeitraum;
  if (nachher.kontakt && nachher.vorhaben !== 'beobachten' && neuOderAnders) {
    return meldeLead(env, request, u, { art: 'verkauf', text: immobilieText(nachher) });
  }
  return null;
}

/** Rechnet mit dem eigenen Modul und schreibt einen Schnappschuss. */
export const lageAus = w => lageVonImmobilie(w, zone(w.zone_id, w.art), ZONEN, K);

export function schnappschuss(db, propertyId, art, zoneId, angaben, anlass, lage) {
  const z = zone(zoneId, art);
  const r = runde(bewerte(z, angaben, K, lage));
  const stmt = db.prepare('INSERT INTO valuations (id, property_id, erstellt, anlass, datenstand, engine, angaben_json, zone_id, eur_m2, wert, von, bis) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)')
    .bind(neueId(), propertyId, jetzt(), anlass, DATENSTAND, ENGINE, JSON.stringify(angaben), String(zoneId), r.eurM2, r.wert, r.von, r.bis);
  return { stmt, ergebnis: r };
}

export async function anzahlImmobilien(db, userId) {
  const r = await db.prepare('SELECT COUNT(*) AS n FROM properties WHERE user_id = ?').bind(userId).first();
  return r ? r.n : 0;
}

/** Legt eine geprüfte Immobilie samt erstem Schnappschuss an. */
export async function legeAn(db, userId, w) {
  const id = neueId(), t = jetzt();
  const ins = db.prepare('INSERT INTO properties (id, user_id, bezeichnung, region, strasse, hausnr, plz, ort, lon, lat, art, zone_id, zone_entf, angaben_json, kaufjahr, kaufpreis, kaltmiete, erstellt, geaendert, vorhaben, verkauf_zeitraum, kontakt, vorhaben_geaendert, lage_faktor, details_json) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)')
    .bind(id, userId, w.bezeichnung ?? null, 'koeln', w.strasse, w.hausnr ?? null, null, 'Köln', w.lon, w.lat, w.art, w.zone_id, w.zone_entf || 0, JSON.stringify(w.angaben), w.kaufjahr ?? null, w.kaufpreis ?? null, w.kaltmiete ?? null, t, t,
      w.vorhaben || 'beobachten', w.verkauf_zeitraum ?? null, w.kontakt ? 1 : 0, w.vorhaben && w.vorhaben !== 'beobachten' ? t : null, w.lage_faktor || 100, w.details ? JSON.stringify(w.details) : null);
  const s = schnappschuss(db, id, w.art, w.zone_id, w.angaben, 'anlage', lageAus(w));
  await db.batch([ins, s.stmt]);
  return id;
}

/** Immobilie fuer die Ausgabe (JSON-Felder entpackt). */
export function immobilieAus(r) {
  return {
    id: r.id, bezeichnung: r.bezeichnung, strasse: r.strasse, hausnr: r.hausnr, ort: r.ort,
    lon: r.lon, lat: r.lat, art: r.art, zone_id: r.zone_id, zone_entf: r.zone_entf, lage_faktor: r.lage_faktor ?? 100,
    lage: (zone(r.zone_id, r.art) || {}).n || '', angaben: JSON.parse(r.angaben_json),
    kaufjahr: r.kaufjahr, kaufpreis: r.kaufpreis, kaltmiete: r.kaltmiete, erstellt: r.erstellt, geaendert: r.geaendert,
    vorhaben: r.vorhaben || 'beobachten', verkauf_zeitraum: r.verkauf_zeitraum ?? null, kontakt: !!r.kontakt, vorhaben_geaendert: r.vorhaben_geaendert ?? null,
    details: r.details_json ? JSON.parse(r.details_json) : null,
  };
}
