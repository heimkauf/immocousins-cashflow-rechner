/**
 * API-Tests gegen einen laufenden lokalen Server mit eigener Test-Datenbank:
 *   npx wrangler d1 migrations apply immocousins-plattform --local
 *   npx wrangler pages dev dist --port 8788   (mit PDB-Binding und ENTWICKLUNG=1)
 *   API_BASIS=http://127.0.0.1:8788 node --test tests/api.test.mjs
 * Ohne API_BASIS werden die Tests uebersprungen. Nie gegen Produktion laufen lassen:
 * mit ENTWICKLUNG=1 steht der Code in der Antwort.
 */
import { test } from 'node:test';
import assert from 'node:assert/strict';

const BASIS = process.env.API_BASIS;
const opt = { skip: !BASIS && 'API_BASIS nicht gesetzt' };
const ORIGIN = BASIS;
let ipZaehler = 0;
const neueIp = () => `10.0.${Math.floor(++ipZaehler / 250)}.${ipZaehler % 250}`;
const mail = n => `test-${Date.now()}-${n}@beispiel.de`;
const VERSION = { nutzung: 'nutzung-2026-12-entwurf-2' };

async function rufe(pfad, { methode, daten, cookie, origin = ORIGIN, ip = neueIp() } = {}) {
  const h = { 'cf-connecting-ip': ip };
  if (daten !== undefined) h['content-type'] = 'application/json';
  if (origin) h.origin = origin;
  if (cookie) h.cookie = cookie;
  const r = await fetch(BASIS + pfad, { method: methode || (daten === undefined ? 'GET' : 'POST'), headers: h, body: daten === undefined ? undefined : JSON.stringify(daten), redirect: 'manual' });
  let j = null; try { j = await r.json(); } catch (e) { /* leer */ }
  return { status: r.status, j, setCookie: r.headers.get('set-cookie'), cc: r.headers.get('cache-control') };
}
const sitzung = sc => sc && sc.split(';')[0];

const VORMERKUNG = { art: 1, zone_id: null, zone_entf: 0, strasse: 'Aachener Str.', hausnr: '1', lon: 6.95, lat: 50.94, angaben: { wf: 70, bj: 1975, zu: 'n', verm: false, gl: 2, wa: 10, hoch: false, as: 'mit' } };

async function konto(email = mail('k'), extra = {}) {
  const s = await rufe('/api/auth/start', { daten: { email, einwilligungen: VERSION, ...extra } });
  assert.equal(s.status, 200, JSON.stringify(s.j));
  const v = await rufe('/api/auth/verify', { daten: { vorgang: s.j.vorgang, code: s.j.entwicklung.code } });
  assert.equal(v.status, 200, JSON.stringify(v.j));
  return { cookie: sitzung(v.setCookie), weiter: v.j.weiter, email, start: s.j };
}
/** Zwei echte Adressen (Wohnung) mit gleicher Vergleichslage: eine liegt darin, eine daneben mit Lagefaktor != 100. */
async function adressPaar() {
  const h = await (await fetch(BASIS + '/daten/koeln/2026.1/hausnr/a.json')).json();
  const alle = Object.entries(h).flatMap(([s, l]) => l.map(a => ({ s, a })));
  for (const x of alle) {
    if (!x.a[5] && x.a[7] === 100) {
      const y = alle.find(q => q.a[3] === x.a[3] && q.a[5] > 0 && q.a[7] !== 100 && q.a[7] >= 70 && q.a[7] <= 130);
      if (y) return { drin: { strasse: x.s, hausnr: x.a[0] }, nachbar: { strasse: y.s, hausnr: y.a[0], lf: y.a[7] } };
    }
  }
  throw new Error('kein Adresspaar gefunden');
}
let zoneWohnung = null;
async function zone() {
  if (!zoneWohnung) { const z = await (await fetch(BASIS + '/daten/koeln/2026.1/zonenwerte.json')).json(); zoneWohnung = String(z.find(x => x.t === 1).id); }
  return zoneWohnung;
}

test('schreibende Aufrufe ohne eigene Herkunft werden abgelehnt', opt, async () => {
  const r = await rufe('/api/auth/start', { daten: { email: mail('o'), einwilligungen: VERSION }, origin: 'https://boese.example' });
  assert.equal(r.status, 403);
  const r2 = await rufe('/api/auth/start', { daten: { email: mail('o'), einwilligungen: VERSION }, origin: null });
  assert.equal(r2.status, 403);
});

test('ohne Nutzungsbedingungen keine Anmeldung', opt, async () => {
  const r = await rufe('/api/auth/start', { daten: { email: mail('n'), einwilligungen: {} } });
  assert.equal(r.status, 400);
});

test('Anmeldung per Code, Antworten ohne Cache, Cookie sicher', opt, async () => {
  const k = await konto();
  assert.match(k.cookie, /^__Host-ic_sitzung=/);
  const me = await rufe('/api/me', { cookie: k.cookie });
  assert.equal(me.status, 200); assert.equal(me.j.email, k.email); assert.equal(me.cc, 'no-store');
  assert.equal(me.j.werbung, false); assert.equal(me.j.benachrichtigen, false);
});

test('Code nur einmal nutzbar; 5 Fehlversuche sperren', opt, async () => {
  const email = mail('f');
  const s = await rufe('/api/auth/start', { daten: { email, einwilligungen: VERSION } });
  const code = s.j.entwicklung.code, falsch = code === '000000' ? '111111' : '000000';
  for (let i = 0; i < 5; i++) assert.equal((await rufe('/api/auth/verify', { daten: { vorgang: s.j.vorgang, code: falsch } })).status, 400);
  const gesperrt = await rufe('/api/auth/verify', { daten: { vorgang: s.j.vorgang, code } });
  assert.equal(gesperrt.status, 429, 'richtiger Code nach 5 Fehlversuchen gesperrt');
  const s2 = await rufe('/api/auth/start', { daten: { email, einwilligungen: VERSION } });
  assert.equal((await rufe('/api/auth/verify', { daten: { vorgang: s2.j.vorgang, code: s2.j.entwicklung.code } })).status, 200);
  assert.equal((await rufe('/api/auth/verify', { daten: { vorgang: s2.j.vorgang, code: s2.j.entwicklung.code } })).status, 400, 'zweite Nutzung');
});

test('Anmeldung per Link-Token', opt, async () => {
  const s = await rufe('/api/auth/start', { daten: { email: mail('t'), einwilligungen: VERSION } });
  const v = await rufe('/api/auth/verify', { daten: { token: s.j.entwicklung.token } });
  assert.equal(v.status, 200); assert.ok(v.setCookie);
  assert.equal((await rufe('/api/auth/verify', { daten: { token: s.j.entwicklung.token } })).status, 400);
});

test('Anmeldung per Adresse + Code (anderer Browser), Fehlversuche zählen', opt, async () => {
  const email = mail('e');
  const s = await rufe('/api/auth/start', { daten: { email, einwilligungen: VERSION } });
  const code = s.j.entwicklung.code, falsch = code === '000000' ? '111111' : '000000';
  assert.equal((await rufe('/api/auth/verify', { daten: { email: mail('fremd'), code } })).status, 400, 'fremde Adresse');
  assert.equal((await rufe('/api/auth/verify', { daten: { email, code: falsch } })).status, 400);
  const v = await rufe('/api/auth/verify', { daten: { email: email.toUpperCase(), code } });
  assert.equal(v.status, 200, JSON.stringify(v.j)); assert.ok(v.setCookie);
  assert.equal((await rufe('/api/auth/verify', { daten: { email, code } })).status, 400, 'zweite Nutzung');
});

test('Honeypot: gleiche Antwort, aber kein echter Vorgang', opt, async () => {
  const r = await rufe('/api/auth/start', { daten: { email: mail('h'), einwilligungen: VERSION, website: 'spam' } });
  assert.equal(r.status, 200); assert.ok(r.j.vorgang); assert.equal(r.j.entwicklung, undefined);
});

test('Rate-Limit: höchstens 3 Mails je Adresse in 15 Minuten, 10 je IP und Stunde', opt, async () => {
  const email = mail('r');
  for (let i = 0; i < 3; i++) assert.equal((await rufe('/api/auth/start', { daten: { email, einwilligungen: VERSION } })).status, 200);
  assert.equal((await rufe('/api/auth/start', { daten: { email, einwilligungen: VERSION } })).status, 429);
  const ip = `10.${100 + Math.floor(Math.random() * 150)}.${Math.floor(Math.random() * 250)}.${Math.floor(Math.random() * 250)}`;
  for (let i = 0; i < 10; i++) assert.equal((await rufe('/api/auth/start', { daten: { email: mail('ip' + i), einwilligungen: VERSION }, ip })).status, 200);
  assert.equal((await rufe('/api/auth/start', { daten: { email: mail('ip-x'), einwilligungen: VERSION }, ip })).status, 429);
});

test('Vorgemerkte Immobilie wird bei der Anmeldung angelegt', opt, async () => {
  const k = await konto(mail('v'), { vormerkung: { ...VORMERKUNG, zone_id: await zone() } });
  assert.match(k.weiter, /^\/konto\/immobilie\/\?id=[0-9a-f-]{36}&neu=1$/);
  const l = await rufe('/api/immobilien', { cookie: k.cookie });
  assert.equal(l.j.immobilien.length, 1);
  assert.ok(l.j.immobilien[0].letzter.wert > 50000);
});

test('Immobilien anlegen, ändern (neuer Schnappschuss), fremde nicht sichtbar, löschen', opt, async () => {
  const a = await konto(mail('a')), b = await konto(mail('b'));
  const neu = await rufe('/api/immobilien', { cookie: a.cookie, daten: { ...VORMERKUNG, zone_id: await zone(), kaufpreis: 250000, kaufjahr: 2019 } });
  assert.equal(neu.status, 201);
  const id = neu.j.id;
  const d1 = await rufe('/api/immobilien/' + id, { cookie: a.cookie });
  assert.equal(d1.j.schnappschuesse.length, 1); assert.equal(d1.j.schnappschuesse[0].anlass, 'anlage');
  /* Server rechnet selbst: ein mitgeschickter Wert wird ignoriert */
  const ch = await rufe('/api/immobilien/' + id, { cookie: a.cookie, methode: 'PUT', daten: { angaben: { ...VORMERKUNG.angaben, zu: 'm' }, wert: 1 } });
  assert.equal(ch.status, 200); assert.equal(ch.j.schnappschuesse.length, 2);
  assert.ok(ch.j.schnappschuesse[1].wert > ch.j.schnappschuesse[0].wert);
  const nur = await rufe('/api/immobilien/' + id, { cookie: a.cookie, methode: 'PUT', daten: { bezeichnung: 'Meine Wohnung' } });
  assert.equal(nur.j.schnappschuesse.length, 2, 'Bezeichnung ändert die Bewertung nicht');
  assert.equal((await rufe('/api/immobilien/' + id, { cookie: b.cookie })).status, 404);
  assert.equal((await rufe('/api/immobilien/' + id, { cookie: b.cookie, methode: 'DELETE', daten: {} })).status, 404);
  assert.equal((await rufe('/api/immobilien', { cookie: b.cookie })).j.immobilien.length, 0);
  assert.equal((await rufe('/api/immobilien/' + id, { methode: 'GET' })).status, 401);
  assert.equal((await rufe('/api/immobilien', { cookie: a.cookie, daten: { ...VORMERKUNG, strasse: 'Erfundene Str.' } })).status, 400, 'unbekannte Straße');
  assert.equal((await rufe('/api/immobilien', { cookie: a.cookie, daten: { ...VORMERKUNG, hausnr: '9999' } })).status, 400, 'unbekannte Hausnummer');
  assert.equal((await rufe('/api/immobilien', { cookie: a.cookie, daten: { ...VORMERKUNG, zone_id: await zone(), lon: 13.4, lat: 52.5, strasse: '', hausnr: '' } })).status, 400);
  // Lage und Koordinaten kommen vom Server, nicht aus dem Browser
  const gef = await rufe('/api/immobilien', { cookie: a.cookie, daten: { ...VORMERKUNG, zone_id: '999999', zone_entf: 300, lage_faktor: 130, lon: 7.1, lat: 51.0 } });
  assert.equal(gef.status, 201);
  const gi = (await rufe('/api/immobilien/' + gef.j.id, { cookie: a.cookie })).j.immobilie;
  assert.notEqual(gi.zone_id, '999999'); assert.equal(gi.zone_entf, 0); assert.equal(gi.lage_faktor, 100);
  assert.ok(Math.abs(gi.lon - 6.9302) < 0.01 && Math.abs(gi.lat - 50.9362) < 0.01, gi.lon + ',' + gi.lat);
  await rufe('/api/immobilien/' + gef.j.id, { cookie: a.cookie, methode: 'DELETE', daten: {} });
  assert.equal((await rufe('/api/immobilien/' + id, { cookie: a.cookie, methode: 'DELETE', daten: {} })).status, 200);
  assert.equal((await rufe('/api/immobilien/' + id, { cookie: a.cookie })).status, 404);
});

test('Einwilligungen: Werbung nur mit Häkchen, Widerruf protokolliert', opt, async () => {
  const k = await konto(mail('w'), { einwilligungen: { ...VERSION, werbung: 'werbung-2026-12-entwurf' } });
  assert.equal((await rufe('/api/me', { cookie: k.cookie })).j.werbung, true);
  const p = await rufe('/api/me', { cookie: k.cookie, methode: 'PATCH', daten: { werbung: false, benachrichtigen: true } });
  assert.equal(p.j.werbung, false); assert.equal(p.j.benachrichtigen, true);
  const ex = await rufe('/api/me/export', { cookie: k.cookie });
  const zwecke = ex.j.einwilligungen.map(e => `${e.zweck}:${e.erteilt}`);
  assert.deepEqual(zwecke, ['nutzung:1', 'werbung:1', 'benachrichtigung:1', 'werbung:0']);
  assert.ok(ex.j.einwilligungen.every(e => e.wortlaut && e.textversion));
});

test('Export vollständig, Löschung entfernt alles und beendet die Sitzung', opt, async () => {
  const k = await konto(mail('d'), { vormerkung: { ...VORMERKUNG, zone_id: await zone() } });
  const ex = await rufe('/api/me/export', { cookie: k.cookie });
  assert.equal(ex.status, 200); assert.equal(ex.j.konto.email, k.email);
  assert.equal(ex.j.immobilien.length, 1); assert.equal(ex.j.schnappschuesse.length, 1);
  assert.equal(ex.j.immobilien[0].user_id, undefined);
  assert.equal((await rufe('/api/me', { cookie: k.cookie, methode: 'DELETE', daten: { email: 'falsch@beispiel.de' } })).status, 400);
  const del = await rufe('/api/me', { cookie: k.cookie, methode: 'DELETE', daten: { email: k.email.toUpperCase() } });
  assert.equal(del.status, 200); assert.match(del.setCookie, /Max-Age=0/);
  assert.equal((await rufe('/api/me', { cookie: k.cookie })).status, 401);
  /* Neu anmelden mit derselben Adresse = frisches, leeres Konto */
  const neu = await konto(k.email);
  assert.equal((await rufe('/api/immobilien', { cookie: neu.cookie })).j.immobilien.length, 0);
});

test('Abmelden löscht die Sitzung auf dem Server', opt, async () => {
  const k = await konto(mail('l'));
  assert.equal((await rufe('/api/auth/logout', { cookie: k.cookie, daten: {} })).status, 200);
  assert.equal((await rufe('/api/me', { cookie: k.cookie })).status, 401);
});

test('Ankauf-Anfrage mit Angaben aus dem Preisatlas', opt, async () => {
  const r = await rufe('/api/lead', { origin: null, daten: { quelle: 'ankauf', vorname: 'Test', nachname: 'Person', email: mail('lead'), einwilligung: true, objekt: { ...VORMERKUNG, zone_id: await zone(), lage: 'Testlage' } } });
  assert.equal(r.status, 200, JSON.stringify(r.j));
});

const ADMIN = process.env.ADMIN_TOKEN;
const admin = async (token = ADMIN) => {
  const r = await fetch(BASIS + '/api/intern/leads', { headers: { authorization: 'Bearer ' + token, 'cf-connecting-ip': neueIp() } });
  return { status: r.status, j: await r.json().catch(() => null) };
};

test('Vorhaben: Verkauf mit Kontakt wird Lead, ohne Kontakt nur anonym, Widerruf protokolliert', opt, async () => {
  const a = await konto(mail('vk'));
  const neu = await rufe('/api/immobilien', { cookie: a.cookie, daten: { ...VORMERKUNG, zone_id: await zone(), kaufpreis: 300000 } });
  const id = neu.j.id;
  assert.equal((await rufe('/api/immobilien/' + id, { cookie: a.cookie })).j.immobilie.vorhaben, 'beobachten');
  assert.equal((await rufe('/api/immobilien/' + id, { cookie: a.cookie, methode: 'PUT', daten: { vorhaben: 'verkaufen!!' } })).status, 400);
  assert.equal((await rufe('/api/immobilien/' + id, { cookie: a.cookie, methode: 'PUT', daten: { vorhaben: 'verkauf_geplant', kontakt: true, telefon: 'abc' } })).status, 400);
  const v = await rufe('/api/immobilien/' + id, { cookie: a.cookie, methode: 'PUT', daten: { vorhaben: 'verkauf_geplant', verkauf_zeitraum: '0-6', kontakt: true, telefon: '0221 123456' } });
  assert.equal(v.status, 200, JSON.stringify(v.j));
  assert.equal(v.j.immobilie.vorhaben, 'verkauf_geplant'); assert.equal(v.j.immobilie.kontakt, true); assert.ok(v.j.immobilie.vorhaben_geaendert);
  assert.equal(v.j.schnappschuesse.length, 1, 'Vorhaben aendert die Bewertung nicht');
  /* "Nur beobachten" setzt Kontakt und Zeitraum zurueck */
  const w = await rufe('/api/immobilien/' + id, { cookie: a.cookie, methode: 'PUT', daten: { vorhaben: 'beobachten', kontakt: true } });
  assert.equal(w.j.immobilie.kontakt, false); assert.equal(w.j.immobilie.verkauf_zeitraum, null);
  await rufe('/api/immobilien/' + id, { cookie: a.cookie, methode: 'PUT', daten: { vorhaben: 'verkauf_ueberlegt', verkauf_zeitraum: '6-12', kontakt: true } });
  const ex = await rufe('/api/me/export', { cookie: a.cookie });
  assert.deepEqual(ex.j.einwilligungen.filter(e => e.zweck === 'kontakt').map(e => e.erteilt), [1, 0, 1]);
  assert.equal(ex.j.konto.telefon, '0221 123456');
  /* zweites Konto: Verkauf ueberlegt ohne Kontakt */
  const b = await konto(mail('vk2'));
  const nb = await rufe('/api/immobilien', { cookie: b.cookie, daten: { ...VORMERKUNG, zone_id: await zone(), vorhaben: 'verkauf_geplant', verkauf_zeitraum: 'spaeter' } });
  assert.equal(nb.status, 201);
  if (!ADMIN) return;
  assert.equal((await admin('falsch-falsch-falsch-falsch-falsch-123')).status, 401);
  const l = await admin();
  assert.equal(l.status, 200);
  const meiner = l.j.verkauf.find(x => x.email === a.email);
  assert.ok(meiner && meiner.adresse && meiner.wert > 50000 && meiner.telefon === '0221 123456');
  const anonym = l.j.verkauf.filter(x => !x.kontakt);
  assert.ok(anonym.length >= 1);
  assert.ok(anonym.every(x => x.email === undefined && x.adresse === undefined && x.telefon === undefined && x.kaufpreis === undefined));
});

test('Kaufsuche: speichern, Kontakt, beenden; Lead-Liste zeigt nur aktive', opt, async () => {
  const k = await konto(mail('ks'));
  assert.equal((await rufe('/api/me', { cookie: k.cookie, methode: 'PATCH', daten: { kaufsuche: { aktiv: true, art: [] } } })).status, 400);
  const p = await rufe('/api/me', { cookie: k.cookie, methode: 'PATCH', daten: { kaufsuche: { aktiv: true, art: ['wohnung', 'mfh', 'quatsch'], zweck: 'anlage', budget: 450000, wo: 'Ehrenfeld', zeitraum: '0-6', kontakt: true }, telefon: '+49 170 1234567' } });
  assert.equal(p.status, 200, JSON.stringify(p.j));
  assert.deepEqual(p.j.kaufsuche.art, ['wohnung', 'mfh']); assert.equal(p.j.kaufsuche.kontakt, true); assert.equal(p.j.telefon, '+49 170 1234567');
  if (ADMIN) assert.ok((await admin()).j.kauf.some(x => x.email === k.email && x.budget === 450000));
  const x = await rufe('/api/me', { cookie: k.cookie, methode: 'PATCH', daten: { kaufsuche: null } });
  assert.equal(x.j.kaufsuche, null);
  const ex = await rufe('/api/me/export', { cookie: k.cookie });
  assert.deepEqual(ex.j.einwilligungen.filter(e => e.zweck === 'kaufsuche').map(e => e.erteilt), [1, 0]);
  if (ADMIN) assert.ok(!(await admin()).j.kauf.some(x2 => x2.email === k.email));
});

test('Lagefaktor: nur bei Nachbarlage, begrenzt, fließt in den Schnappschuss', opt, async () => {
  const a = await konto(mail('lf'));
  // Zwei echte Adressen derselben Vergleichslage: eine darin, eine ausserhalb (Nachbarlage, Lagefaktor != 100)
  const { drin, nachbar } = await adressPaar();
  const eigen = await rufe('/api/immobilien', { cookie: a.cookie, daten: { ...VORMERKUNG, ...drin, lage_faktor: 120 } });
  const nb = await rufe('/api/immobilien', { cookie: a.cookie, daten: { ...VORMERKUNG, ...nachbar, zone_entf: 0, lage_faktor: 100 } });
  const e = (await rufe('/api/immobilien/' + eigen.j.id, { cookie: a.cookie })).j, n = (await rufe('/api/immobilien/' + nb.j.id, { cookie: a.cookie })).j;
  assert.equal(e.immobilie.lage_faktor, 100, 'Lagefaktor aus dem Browser wird ignoriert');
  assert.equal(n.immobilie.zone_id, e.immobilie.zone_id);
  assert.ok(n.immobilie.zone_entf > 0);
  assert.equal(n.immobilie.lage_faktor, nachbar.lf);
  const we = e.schnappschuesse[0], wn = n.schnappschuesse[0];
  assert.ok(Math.abs(wn.wert / we.wert - nachbar.lf / 100) < 0.01, `${wn.wert} vs ${we.wert}`);
  assert.ok((wn.bis - wn.von) / wn.wert > (we.bis - we.von) / we.wert + 0.05, 'Spanne breiter');
});

test('Details: nur bekannte Werte, kein neuer Schnappschuss, bleiben bei anderen Änderungen erhalten', opt, async () => {
  const a = await konto(mail('dt'));
  const neu = await rufe('/api/immobilien', { cookie: a.cookie, daten: { ...VORMERKUNG, zone_id: await zone(), details: { aufzug: 'ja', heizung: 'quatsch' } } });
  const id = neu.j.id;
  let g = (await rufe('/api/immobilien/' + id, { cookie: a.cookie })).j;
  assert.deepEqual(g.immobilie.details, { aufzug: 'ja' });
  const r = await rufe('/api/immobilien/' + id, { methode: 'PUT', cookie: a.cookie, daten: { details: { aussen: ['garten', 'balkon', 'balkon', 'x'], stellplatz: 'tief', energie: 'C', keller: 'ja', mod: { dach: 2019, bad: '1800', fenster: 'abc', unbekannt: 2020 }, fremd: 1 } } });
  assert.equal(r.status, 200, JSON.stringify(r.j));
  assert.deepEqual(r.j.immobilie.details, { aussen: ['balkon', 'garten'], keller: 'ja', stellplatz: 'tief', energie: 'C', mod: { dach: 2019 } });
  assert.equal(r.j.schnappschuesse.length, 1, 'Details aendern den Wert nicht');
  const r2 = await rufe('/api/immobilien/' + id, { methode: 'PUT', cookie: a.cookie, daten: { kaltmiete: 900 } });
  assert.equal(r2.j.immobilie.details.stellplatz, 'tief');
  const r3 = await rufe('/api/immobilien/' + id, { methode: 'PUT', cookie: a.cookie, daten: { details: {} } });
  assert.equal(r3.j.immobilie.details, null);
  const haus = await rufe('/api/immobilien', { cookie: a.cookie, daten: { ...VORMERKUNG, art: 2, zone_id: String((await (await fetch(BASIS + '/daten/koeln/2026.1/zonenwerte.json')).json()).find(x => x.t === 2).id), angaben: { wf: 130, bj: 1975, zu: 'n', verm: false, fl: 400, keller: true, zfh: false, as: 'mit' }, details: { aufzug: 'ja', keller: 'ja', heizung: 'wp' } } });
  const gh = (await rufe('/api/immobilien/' + haus.j.id, { cookie: a.cookie })).j;
  assert.deepEqual(gh.immobilie.details, { heizung: 'wp' }, 'Aufzug/Kellerraum nur bei Wohnungen');
});

test('Miete: niedrige Kaltmiete senkt den Wert einer vermieteten Wohnung, Widerspruch Marktdaten protokolliert', opt, async () => {
  const a = await konto(mail('mi'));
  const neu = await rufe('/api/immobilien', { cookie: a.cookie, daten: { ...VORMERKUNG, zone_id: await zone(), angaben: { ...VORMERKUNG.angaben, verm: true } } });
  const id = neu.j.id;
  const w0 = (await rufe('/api/immobilien/' + id, { cookie: a.cookie })).j.schnappschuesse[0].wert;
  const tief = await rufe('/api/immobilien/' + id, { methode: 'PUT', cookie: a.cookie, daten: { kaltmiete: 300 } });
  assert.equal(tief.j.schnappschuesse.length, 2, 'Miete ändert die Bewertung');
  assert.ok(tief.j.schnappschuesse[1].wert < w0 * 0.95, `${tief.j.schnappschuesse[1].wert} < ${w0}`);
  assert.ok(tief.j.schnappschuesse[1].wert >= w0 * 0.84, 'Wirkung begrenzt');
  const kp = await rufe('/api/immobilien/' + id, { methode: 'PUT', cookie: a.cookie, daten: { kaufpreis: 210000, kaufjahr: 2018 } });
  assert.equal(kp.j.immobilie.kaufpreis, 210000);
  assert.equal(kp.j.schnappschuesse.length, 2, 'Kaufpreis ändert den Wert nicht');
  /* Marktdaten: erlaubt ohne Häkchen, Widerspruch in den Einstellungen wird protokolliert */
  assert.equal((await rufe('/api/me', { cookie: a.cookie })).j.marktdaten, true);
  await rufe('/api/me', { cookie: a.cookie, methode: 'PATCH', daten: { marktdaten: false } });
  await rufe('/api/me', { cookie: a.cookie, methode: 'PATCH', daten: { marktdaten: false } });
  assert.equal((await rufe('/api/me', { cookie: a.cookie })).j.marktdaten, false);
  const ex = await rufe('/api/me/export', { cookie: a.cookie });
  assert.deepEqual(ex.j.einwilligungen.filter(e => e.zweck === 'kaufpreisdaten').map(e => e.erteilt), [0]);
  /* frei: Miete hat keine Wirkung */
  const frei = await rufe('/api/immobilien', { cookie: a.cookie, daten: { ...VORMERKUNG, zone_id: await zone(), kaltmiete: 300 } });
  const f = (await rufe('/api/immobilien/' + frei.j.id, { cookie: a.cookie })).j.schnappschuesse[0].wert;
  const fOhne = await rufe('/api/immobilien', { cookie: a.cookie, daten: { ...VORMERKUNG, zone_id: await zone() } });
  assert.equal(f, (await rufe('/api/immobilien/' + fOhne.j.id, { cookie: a.cookie })).j.schnappschuesse[0].wert);
});

test('Marktdaten intern: Plausibilität, Widerspruch, nur ohne Hausnummer/E-Mail', { skip: !BASIS || !ADMIN }, async () => {
  const a = await konto(mail('md'));
  const kz = (await rufe('/api/immobilien', { cookie: a.cookie, daten: { ...VORMERKUNG, zone_id: await zone(), kaufpreis: 990000, kaufjahr: 2022 } })).j.id;
  const vor = (await admin()).j;
  const m = vor.marktdaten.find(x => x.kaufpreis === 990000 && x.kaufjahr === 2022);
  assert.ok(m && m.auffaellig && m.abweichung > 40, JSON.stringify(m));
  assert.equal(m.email, undefined); assert.equal(m.hausnr, undefined);
  await rufe('/api/me', { cookie: a.cookie, methode: 'PATCH', daten: { marktdaten: false } });
  const nach = (await admin()).j;
  assert.equal(nach.zahlen.widerspruch, vor.zahlen.widerspruch + 1);
  assert.ok(!nach.marktdaten.some(x => x.kaufpreis === 990000 && x.kaufjahr === 2022 && x.erstellt === m.erstellt));
  await rufe('/api/immobilien/' + kz, { cookie: a.cookie, methode: 'DELETE', daten: {} });
});

test('Luftbild: nur fuer den Eigentuemer, liefert JPEG', opt, async () => {
  const a = await konto(mail('lb')), b = await konto(mail('lb2'));
  const neu = await rufe('/api/immobilien', { cookie: a.cookie, daten: { ...VORMERKUNG, zone_id: await zone() } });
  const url = BASIS + '/api/immobilien/' + neu.j.id + '/luftbild?g=k';
  assert.equal((await fetch(url)).status, 401);
  assert.equal((await fetch(url, { headers: { cookie: b.cookie } })).status, 404);
  const r = await fetch(url, { headers: { cookie: a.cookie } });
  if (r.status === 502) return; // Kartendienst nicht erreichbar: kein Fehler der Plattform
  assert.equal(r.status, 200);
  assert.equal(r.headers.get('content-type'), 'image/jpeg');
  assert.match(r.headers.get('cache-control'), /private/);
  const buf = new Uint8Array(await r.arrayBuffer());
  assert.ok(buf[0] === 0xff && buf[1] === 0xd8 && buf.length > 5000);
});

test('Wert berechnen aus dem Atlas: Anmeldung führt zur Eingabe, legt nichts automatisch an', opt, async () => {
  const a = await konto(mail('eg'), { vormerkung: { ...VORMERKUNG, zone_id: await zone(), strasse: 'Venloer Straße', hausnr: '1', ziel: 'eingeben' } });
  assert.equal(a.weiter, '/konto/neu/#a=' + encodeURIComponent('Venloer Str. 1') + '&t=1');
  const l = await rufe('/api/immobilien', { cookie: a.cookie });
  assert.equal(l.j.immobilien.length, 0);
});
