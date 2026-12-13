/**
 * Anmeldung per E-Mail: Link oder 6-stelliger Code. Registrierung und
 * Anmeldung sind derselbe Weg. Wird im Atlas (als Dialog) und auf
 * /konto/anmelden/ (eingebettet) genutzt.
 */
import { EINWILLIGUNG } from './texte.js';

const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

export async function api(pfad, daten, methode) {
  const r = await fetch(pfad, {
    method: methode || (daten === undefined ? 'GET' : 'POST'),
    headers: daten === undefined ? {} : { 'content-type': 'application/json' },
    body: daten === undefined ? undefined : JSON.stringify(daten),
    credentials: 'same-origin',
  });
  let j = null;
  try { j = await r.json(); } catch (e) { /* leer */ }
  return { status: r.status, ok: r.ok && j && j.ok !== false, ...(j || {}) };
}

/* Der laufende Anmeldevorgang bleibt 15 Minuten im Browser, damit das
 * Code-Feld nach App-Wechsel oder Neuladen noch da ist. Gespeichert wird nur
 * die Vorgangs-ID (ohne Code wertlos) und die Adresse zur Anzeige. */
const VK = 'ic_vorgang', VDAUER = 15 * 60e3;
function merkeVorgang(vorgang, email) {
  try { localStorage.setItem(VK, JSON.stringify({ vorgang, email, bis: Date.now() + VDAUER })); } catch (e) { /* egal */ }
}
export function offenerVorgang() {
  try {
    const v = JSON.parse(localStorage.getItem(VK) || 'null');
    if (v && v.bis > Date.now() && /^[0-9a-f-]{36}$/.test(v.vorgang)) return v;
    localStorage.removeItem(VK);
  } catch (e) { /* egal */ }
  return null;
}
export function vergissVorgang() { try { localStorage.removeItem(VK); } catch (e) { /* egal */ } }

/**
 * Baut das Formular in ziel. vormerkung = Immobilie aus dem Schnell-Check
 * (wird nach der Anmeldung automatisch angelegt). weiter = Ziel nach Erfolg.
 */
export function anmeldeFormular(ziel, { vormerkung = null, titel = 'Immobilie speichern', text = 'Kostenlos. Nur deine E-Mail-Adresse, kein Passwort.', weiter = '/konto/', nurCode = false } = {}) {
  ziel.innerHTML = `
  <form id="af" novalidate>
   <h2>${esc(titel)}</h2>
   <p class="lead">${esc(text)}</p>
   <label for="am" class="lb">E-Mail-Adresse</label>
   <input class="feld" id="am" type="email" autocomplete="email" inputmode="email" required>
   <div class="hp" aria-hidden="true"><label>Webseite <input id="aw" tabindex="-1" autocomplete="off"></label></div>
   <label class="chk"><input type="checkbox" id="cn" required> <span>Ich akzeptiere die <a href="/nutzungsbedingungen/" target="_blank">Nutzungsbedingungen</a> und habe den <a href="/datenschutz/#konto" target="_blank">Datenschutzhinweis</a> gelesen. <small>(Pflicht)</small></span></label>
   <label class="chk"><input type="checkbox" id="cb"> <span>${esc(EINWILLIGUNG.benachrichtigung.text)} <small>(freiwillig)</small></span></label>
   <label class="chk"><input type="checkbox" id="cw"> <span>${esc(EINWILLIGUNG.werbung.text)} <small>(freiwillig)</small></span></label>
   <p class="fehler" id="af-f" role="alert" hidden></p>
   <div class="btns"><button class="btn p" type="submit">Anmeldelink schicken</button></div>
  </form>
  <form id="cf" hidden novalidate>
   <h2>Schau in dein Postfach</h2>
   <p class="lead" id="cf-l">Wir haben dir einen Link und einen 6-stelligen Code geschickt. Tipp entweder auf den Link oder gib den Code hier ein. Beides gilt 15 Minuten.</p>
   <div id="cf-m" hidden><label for="ce" class="lb">E-Mail-Adresse</label>
   <input class="feld" id="ce" type="email" autocomplete="email" inputmode="email"></div>
   <label for="cc" class="lb">Code</label>
   <input class="feld code" id="cc" inputmode="numeric" autocomplete="one-time-code" maxlength="6" pattern="[0-9]{6}">
   <p class="fehler" id="cf-f" role="alert" hidden></p>
   <div class="btns"><button class="btn p" type="submit">Anmelden</button><button class="btn" type="button" id="cz">Neuen Code anfordern</button></div>
   <p class="hinweis">Keine Mail? Schau im Spam-Ordner nach. Die Mail kommt von immocousins.de.</p>
  </form>`;
  const $ = id => ziel.querySelector('#' + id);
  let vorgang = null;
  const fehler = (id, t) => { const e = $(id); e.textContent = t; e.hidden = !t; };
  const zeigeCode = () => { $('af').hidden = true; $('cf').hidden = false; ($('cf-m').hidden ? $('cc') : $('ce')).focus(); };

  // Offener Vorgang (z. B. nach App-Wechsel oder Neuladen): direkt das Code-Feld zeigen.
  const offen = offenerVorgang();
  if (offen) {
    vorgang = offen.vorgang;
    $('cf-l').textContent = `Wir haben dir einen Code an ${offen.email} geschickt. Gib ihn hier ein oder tipp auf den Link in der Mail.`;
    $('cf').hidden = false; $('af').hidden = true;
  } else if (nurCode) {
    // Code ohne Vorgang in diesem Browser: Adresse + Code reichen.
    $('cf-m').hidden = false;
    $('cf-l').textContent = 'Gib deine E-Mail-Adresse und den 6-stelligen Code aus der Mail ein.';
    $('cf').hidden = false; $('af').hidden = true;
  }

  $('af').addEventListener('submit', async e => {
    e.preventDefault();
    const email = $('am').value.trim();
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email)) return fehler('af-f', 'Bitte eine gültige E-Mail-Adresse eingeben.');
    if (!$('cn').checked) return fehler('af-f', 'Bitte die Nutzungsbedingungen akzeptieren.');
    fehler('af-f', '');
    const b = $('af').querySelector('button[type=submit]'); b.disabled = true; b.textContent = 'Wird gesendet …';
    const r = await api('/api/auth/start', {
      email, website: $('aw').value,
      einwilligungen: {
        nutzung: EINWILLIGUNG.nutzung.version,
        benachrichtigung: $('cb').checked ? EINWILLIGUNG.benachrichtigung.version : null,
        werbung: $('cw').checked ? EINWILLIGUNG.werbung.version : null,
      },
      vormerkung,
    });
    b.disabled = false; b.textContent = 'Anmeldelink schicken';
    if (!r.ok) return fehler('af-f', r.fehler || 'Das hat nicht geklappt. Bitte gleich noch einmal versuchen.');
    vorgang = r.vorgang;
    merkeVorgang(vorgang, email);
    $('cf-m').hidden = true;
    $('cf-l').textContent = `Wir haben dir einen Link und einen 6-stelligen Code an ${email} geschickt. Tipp auf den Link oder gib den Code hier ein. Beides gilt 15 Minuten.`;
    zeigeCode();
  });
  $('cz').addEventListener('click', () => { vergissVorgang(); vorgang = null; $('cf').hidden = true; $('af').hidden = false; $('am').focus(); });
  $('cf').addEventListener('submit', async e => {
    e.preventDefault();
    const code = $('cc').value.replace(/\D/g, '');
    if (code.length !== 6) return fehler('cf-f', 'Der Code hat 6 Ziffern.');
    let daten = { vorgang, code };
    if (!vorgang) {
      const email = $('ce').value.trim();
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email)) return fehler('cf-f', 'Bitte deine E-Mail-Adresse eingeben.');
      daten = { email, code };
    }
    const b = $('cf').querySelector('button[type=submit]'); b.disabled = true;
    const r = await api('/api/auth/verify', daten);
    b.disabled = false;
    if (!r.ok) return fehler('cf-f', r.fehler || 'Code stimmt nicht.');
    vergissVorgang();
    try { sessionStorage.removeItem('ic_vormerkung'); sessionStorage.setItem('ic_konto', '1'); } catch (x) { /* egal */ }
    location.href = r.weiter || weiter;
  });
  return { fokus: () => $('am').focus() };
}
