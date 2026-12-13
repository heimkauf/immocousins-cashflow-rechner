/**
 * Konto: Uebersicht, Anmeldung, Bestaetigung, Immobilie anlegen, Detail, Einstellungen.
 * Jede Seite setzt <body data-seite="...">. Kein Framework, kein Tracking.
 */
import { api, anmeldeFormular } from '/shared/anmeldung.js';
import { bewerte, runde, pruefe } from '/shared/wert.js';
import { neueSuche, ortAusAdresse, schoen } from '/shared/suche.js';
import { verlaufSVG } from '/shared/verlauf.js';
import { HAFTUNG, INTERESSENKONFLIKT, EINWILLIGUNG } from '/shared/texte.js';

const BASIS = '/daten/koeln/2026.1/';
const $ = id => document.getElementById(id);
const main = $('inhalt');
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const fmt = n => Math.round(n).toLocaleString('de-DE');
const eur = n => fmt(n) + ' €';
const datum = iso => new Date(iso).toLocaleDateString('de-DE');
const holeJSON = u => fetch(u).then(r => (r.ok ? r.json() : null)).catch(() => null);
const titel = p => p.bezeichnung || [schoen(p.strasse || ''), p.hausnr].filter(Boolean).join(' ');
const prozent = (a, b) => { const v = (a / b - 1) * 100; return Math.abs(v) < 1 ? 'unverändert' : (v > 0 ? '+' : '−') + Math.abs(v).toFixed(1).replace('.', ',') + ' %'; };
const klasse = (a, b) => (Math.abs(a / b - 1) < 0.01 ? '' : a > b ? 'plus' : 'minus');

let K = null, IDX = null, ZW = null;
async function daten() {
  if (!K) [K, IDX, ZW] = await Promise.all(['koeff.json', 'index.json', 'zonenwerte.json'].map(f => holeJSON(BASIS + f)));
}
const zoneVon = (id, art) => ZW.find(z => String(z.id) === String(id) && z.t === art);

const merkeKonto = an => { try { if (an) sessionStorage.setItem('ic_konto', '1'); else sessionStorage.removeItem('ic_konto'); } catch (e) { /* egal */ } };
async function brauchtLogin(r) {
  if (r.status === 401) { merkeKonto(false); location.replace('/konto/anmelden/'); return true; }
  if (r.ok) merkeKonto(true);
  if (r.status === 503) { main.innerHTML = '<h1>Bald verfügbar</h1><p class="lead">Das Konto wird gerade freigeschaltet. Der <a href="/preisatlas/koeln/">Preisatlas</a> funktioniert schon ohne Anmeldung.</p>'; return true; }
  if (!r.ok) { main.innerHTML = `<h1>Das hat nicht geklappt</h1><p class="lead">${esc(r.fehler || 'Bitte Seite neu laden.')}</p>`; return true; }
  return false;
}

/* ---------- Angaben-Formular (wie im Atlas) ---------- */
const chip = (k, v, l, an) => `<button type="button" data-k="${k}" data-v="${esc(v)}" aria-pressed="${an}">${l}</button>`;
function angabenHTML(t, o) {
  const opt = (liste, wert) => liste.map(([v, l]) => `<option value="${v}"${wert === v ? ' selected' : ''}>${l}</option>`).join('');
  return `
  <div class="zwei">
   <div><label class="lb" for="f-wf">Wohnfläche (m²)</label><input class="feld" id="f-wf" inputmode="numeric" value="${o.wf}"></div>
   <div><label class="lb" for="f-bj">Baujahr</label><input class="feld" id="f-bj" inputmode="numeric" value="${o.bj}"></div>
  </div>
  <span class="lb">Zustand</span><div class="chips">${[['u', 'Unrenoviert'], ['n', 'Normal'], ['m', 'Modernisiert']].map(([k, l]) => chip('zu', k, l, o.zu === k)).join('')}</div>
  <span class="lb">Aktuell</span><div class="chips">${chip('verm', '0', 'Frei', !o.verm)}${chip('verm', '1', 'Vermietet', o.verm)}</div>
  <span class="lb">Ausstattung</span><div class="chips">${[['ein', 'Einfach'], ['mit', 'Mittel'], ['geh', 'Gehoben']].map(([k, l]) => chip('as', k, l, o.as === k)).join('')}</div>
  ${t === 1 ? `<div class="zwei">
   <div><label class="lb" for="f-gl">Etage</label><select class="feld" id="f-gl">${opt([[0, 'Erdgeschoss'], [1, '1. OG'], [2, '2. OG'], [3, '3. OG'], [4, '4.–5. OG'], [6, '6. OG und höher']], o.gl)}</select></div>
   <div><label class="lb" for="f-wa">Wohnungen im Haus</label><select class="feld" id="f-wa">${opt([[4, 'bis 6'], [10, '7–12'], [20, '13–30'], [50, '31–65'], [80, 'mehr als 65']], o.wa)}</select></div>
  </div>
  <span class="lb">Hochhaus (ab 9 Geschossen)</span><div class="chips">${chip('hoch', '0', 'Nein', !o.hoch)}${chip('hoch', '1', 'Ja', o.hoch)}</div>`
  : `<label class="lb" for="f-fl">Grundstück (m²)</label><input class="feld" id="f-fl" inputmode="numeric" value="${o.fl}">
  <span class="lb">Keller</span><div class="chips">${chip('keller', '1', 'Ja', o.keller)}${chip('keller', '0', 'Nein', !o.keller)}</div>
  <span class="lb">Haustyp</span><div class="chips">${chip('zfh', '0', 'Einfamilienhaus', !o.zfh)}${chip('zfh', '1', 'Zweifamilienhaus', o.zfh)}</div>`}`;
}
/** Chips umschalten und Angaben aus dem Formular lesen. */
function angabenBinden(box, zustand) {
  box.addEventListener('click', e => {
    const b = e.target.closest('button[data-k]'); if (!b) return;
    zustand[b.dataset.k] = ['verm', 'hoch', 'keller', 'zfh'].includes(b.dataset.k) ? b.dataset.v === '1' : b.dataset.v;
    box.querySelectorAll(`button[data-k="${b.dataset.k}"]`).forEach(x => x.setAttribute('aria-pressed', x === b));
    box.dispatchEvent(new Event('angaben'));
  });
  box.addEventListener('input', () => box.dispatchEvent(new Event('angaben')));
}
function angabenLesen(box, t, zustand) {
  const v = id => { const e = box.querySelector('#' + id); return e ? e.value : undefined; };
  return pruefe({ ...zustand, wf: v('f-wf'), bj: v('f-bj'), gl: v('f-gl'), wa: v('f-wa'), fl: v('f-fl') }, t, K);
}
const zusatzHTML = p => `
  <h2>Optional</h2>
  <label class="lb" for="f-bez">Bezeichnung (nur für dich)</label><input class="feld" id="f-bez" maxlength="80" value="${esc(p.bezeichnung || '')}" placeholder="z. B. Wohnung Ehrenfeld">
  <div class="zwei">
   <div><label class="lb" for="f-kj">Kaufjahr</label><input class="feld" id="f-kj" inputmode="numeric" value="${esc(p.kaufjahr ?? '')}"></div>
   <div><label class="lb" for="f-kp">Kaufpreis (€)</label><input class="feld" id="f-kp" inputmode="numeric" value="${esc(p.kaufpreis ?? '')}"></div>
  </div>
  <label class="lb" for="f-km">Kaltmiete pro Monat (€, falls vermietet)</label><input class="feld" id="f-km" inputmode="numeric" value="${esc(p.kaltmiete ?? '')}">
  <p class="hinweis">Bitte keine Namen von Mietern oder Eigentümern eintragen.</p>`;
const zahlOderNull = v => { const n = parseInt(String(v).replace(/\D/g, ''), 10); return Number.isFinite(n) ? n : null; };
const zusatzLesen = () => ({ bezeichnung: $('f-bez').value, kaufjahr: zahlOderNull($('f-kj').value), kaufpreis: zahlOderNull($('f-kp').value), kaltmiete: zahlOderNull($('f-km').value) });

/* ---------- Seiten ---------- */
const SEITEN = {
  async uebersicht() {
    const r = await api('/api/immobilien');
    if (await brauchtLogin(r)) return;
    const l = r.immobilien;
    const summe = l.reduce((s, p) => s + (p.letzter ? p.letzter.wert : 0), 0);
    const kaufSumme = l.reduce((s, p) => s + (p.kaufpreis || 0), 0);
    main.innerHTML = `
    <h1>Deine Immobilien</h1>
    ${l.length ? `<div class="raster">
      <div class="karte"><div class="klein">Geschätzter Gesamtwert</div><div class="zahl">${eur(summe)}</div><div class="klein">${l.length} ${l.length === 1 ? 'Immobilie' : 'Immobilien'}</div></div>
      ${kaufSumme ? `<div class="karte"><div class="klein">Summe Kaufpreise (ohne Nebenkosten)</div><div class="zahl">${eur(kaufSumme)}</div><div class="klein">soweit angegeben</div></div>` : ''}
      <div class="karte"><div class="klein">Datenstand</div><div class="zahl">01.01.2026</div><div class="klein">Aktualisierung jährlich</div></div>
    </div>
    <h2>Übersicht</h2>
    <div class="liste">${l.map(p => {
      const v = p.letzter, a = p.erster;
      const vgl = p.kaufpreis ? `<span class="${klasse(v.wert, p.kaufpreis)}">${prozent(v.wert, p.kaufpreis)} zum Kaufpreis</span>` : a && a.erstellt !== v.erstellt ? `<span class="${klasse(v.wert, a.wert)}">${prozent(v.wert, a.wert)} seit ${datum(a.erstellt)}</span>` : 'seit ' + datum(p.erstellt) + ' gespeichert';
      return `<a class="obj" href="/konto/immobilie/?id=${p.id}"><div><b>${esc(titel(p))}</b><div class="klein">${esc(p.lage)} · ${p.art === 1 ? 'Wohnung' : 'Haus'} · ${p.angaben.wf} m²</div></div><div class="w">${eur(v.wert)}<div class="klein">${eur(v.von)} bis ${eur(v.bis)}</div></div><div class="klein" style="grid-column:1/-1">${vgl}</div></a>`;
    }).join('')}</div>` : `<div class="karte"><b>Noch keine Immobilie gespeichert.</b><p class="klein">Lege deine Wohnung oder dein Haus an und behalte den geschätzten Wert im Blick.</p></div>`}
    <div class="btns">${l.length < r.max ? '<a class="btn p" href="/konto/neu/">Immobilie hinzufügen</a>' : ''}<a class="btn" href="/preisatlas/koeln/">Zum Preisatlas</a><a class="btn" href="/konto/einstellungen/">Einstellungen</a></div>
    <p class="hinweis">${esc(HAFTUNG)}</p>`;
  },

  async anmelden() {
    const vor = await api('/api/me');
    if (vor.ok) { location.replace('/konto/'); return; }
    let vm = null;
    try { vm = JSON.parse(sessionStorage.getItem('ic_vormerkung') || 'null'); } catch (e) { vm = null; }
    main.innerHTML = '<div class="karte" id="box"></div><p class="hinweis">Mit dem Konto speicherst du deine Immobilien und siehst, wie sich ihr geschätzter Wert entwickelt. Wir speichern nur deine E-Mail-Adresse und die Angaben zu deinen Immobilien, in der EU.</p>';
    const f = anmeldeFormular($('box'), {
      vormerkung: vm, titel: 'Anmelden oder Konto anlegen',
      text: vm ? 'Deine Immobilie aus dem Preisatlas wird nach der Anmeldung automatisch gespeichert.' : 'Kein Passwort. Du bekommst einen Link und einen Code per E-Mail.',
    });
    f.fokus();
  },

  async bestaetigen() {
    const m = location.hash.match(/^#t=([A-Za-z0-9_-]{20,100})$/);
    history.replaceState(null, '', location.pathname);
    if (!m) { main.innerHTML = '<h1>Link unvollständig</h1><p class="lead">Bitte öffne den Link aus der Mail noch einmal oder gib den Code ein.</p><a class="btn p" href="/konto/anmelden/">Zur Anmeldung</a>'; return; }
    main.innerHTML = '<h1>Fast geschafft</h1><p class="lead">Tipp auf den Button, um dich anzumelden.</p><button class="btn p" id="los">Jetzt anmelden</button><p class="fehler" id="fe" hidden></p>';
    $('los').onclick = async () => {
      $('los').disabled = true;
      const r = await api('/api/auth/verify', { token: m[1] });
      if (r.ok) { try { sessionStorage.removeItem('ic_vormerkung'); } catch (e) { /* egal */ } location.replace(r.weiter || '/konto/'); return; }
      $('fe').textContent = r.fehler || 'Das hat nicht geklappt.'; $('fe').hidden = false;
      main.insertAdjacentHTML('beforeend', '<div class="btns"><a class="btn" href="/konto/anmelden/">Neuen Code anfordern</a></div>');
    };
  },

  async neu() {
    const me = await api('/api/me');
    if (await brauchtLogin(me)) return;
    await daten();
    const suche = neueSuche(BASIS);
    let ort = null, t = 1;
    const zustand = { 1: { ...K.standard[1], zu: 'n' }, 2: { ...K.standard[2], zu: 'n' } };
    main.innerHTML = `
    <h1>Immobilie hinzufügen</h1>
    <form id="nf" class="karte" novalidate>
     <label class="lb" for="q">Adresse in Köln</label>
     <div class="sbox"><input class="feld" id="q" autocomplete="off" placeholder="Straße und Hausnummer" role="combobox" aria-expanded="false" aria-controls="sug"><div class="sug" id="sug" role="listbox"></div></div>
     <p class="klein" id="lage"></p>
     <span class="lb">Art</span><div class="chips" id="art">${chip('art', '1', 'Wohnung', true)}${chip('art', '2', 'Haus', false)}</div>
     <div id="ang"></div>
     ${zusatzHTML({})}
     <div class="karte" id="vorschau" hidden></div>
     <p class="fehler" id="fe" role="alert" hidden></p>
     <div class="btns"><button class="btn p" type="submit">Speichern</button><a class="btn" href="/konto/">Abbrechen</a></div>
    </form>`;
    const ang = $('ang');
    const zeigeAngaben = () => { ang.innerHTML = angabenHTML(t, zustand[t]); vorschau(); };
    angabenBinden(ang, new Proxy({}, { set: (o, k, v) => { zustand[t][k] = v; return true; } }));
    ang.addEventListener('angaben', vorschau);
    function zoneJetzt() { return ort ? ZW[ort.zz[t - 1]] : null; }
    function vorschau() {
      const z = zoneJetzt(), box = $('vorschau');
      if (!z) { box.hidden = true; return; }
      const r = runde(bewerte(z, angabenLesen(ang, t, zustand[t]), K));
      box.hidden = false;
      box.innerHTML = `<div class="klein">Geschätzter Marktwert</div><div class="zahl">${eur(r.wert)}</div><div class="klein">Spanne ${eur(r.von)} bis ${eur(r.bis)} · ${fmt(r.eurM2)} €/m²</div>`;
      $('lage').textContent = `Lage: ${z.n}${ort.d[t - 1] ? ` (nächste Vergleichslage, ca. ${(ort.d[t - 1] / 10).toFixed(1).replace('.', ',')} km)` : ''}`;
    }
    $('art').addEventListener('click', e => {
      const b = e.target.closest('button[data-k]'); if (!b) return;
      t = +b.dataset.v; $('art').querySelectorAll('button').forEach(x => x.setAttribute('aria-pressed', x === b)); zeigeAngaben();
    });
    zeigeAngaben();
    /* Suche */
    const q = $('q'); let items = [];
    const liste = () => { const s = $('sug'); s.innerHTML = items.map((it, i) => `<button type="button" role="option" data-i="${i}"><i>⌂</i><span><b>${esc(it.label)}</b><small>${esc(it.sub)}</small></span></button>`).join(''); s.style.display = items.length ? 'block' : 'none'; q.setAttribute('aria-expanded', items.length ? 'true' : 'false'); };
    const vorschlagen = () => { const text = q.value; const r = suche.vorschlaege(text); items = r.liste.filter(i => i.ty === 'adr' || i.ty === 'str' || i.ty === 'wait'); liste(); if (r.nachladen) r.nachladen.then(() => { if (q.value === text) vorschlagen(); }); };
    q.addEventListener('focus', () => suche.lade().then(vorschlagen));
    q.addEventListener('input', vorschlagen);
    $('sug').addEventListener('mousedown', e => e.preventDefault());
    $('sug').addEventListener('click', e => {
      const b = e.target.closest('[data-i]'); if (!b) return; const it = items[+b.dataset.i];
      if (it.ty === 'adr') { ort = ortAusAdresse(it.label, it.a, it.st.name); q.value = it.label; items = []; liste(); vorschau(); }
      else if (it.ty === 'str') { q.value = it.label + ' '; q.focus(); suche.nummern(it.st).then(vorschlagen); }
    });
    $('nf').addEventListener('submit', async e => {
      e.preventDefault();
      const fe = x => { $('fe').textContent = x; $('fe').hidden = !x; };
      if (!ort) return fe('Bitte eine Adresse aus der Liste wählen.');
      const z = zoneJetzt();
      const r = await api('/api/immobilien', { art: t, zone_id: String(z.id), zone_entf: ort.d[t - 1] || 0, strasse: ort.strasse, hausnr: ort.hausnr, lon: ort.ll[0], lat: ort.ll[1], angaben: angabenLesen(ang, t, zustand[t]), ...zusatzLesen() });
      if (!r.ok) return fe(r.fehler || 'Speichern hat nicht geklappt.');
      location.href = '/konto/immobilie/?id=' + r.id + '&neu=1';
    });
  },

  async immobilie() {
    const id = new URLSearchParams(location.search).get('id') || '';
    const neu = new URLSearchParams(location.search).has('neu');
    const [r] = await Promise.all([api('/api/immobilien/' + encodeURIComponent(id)), daten()]);
    if (r.status === 404) { main.innerHTML = '<h1>Nicht gefunden</h1><a class="btn" href="/konto/">Zur Übersicht</a>'; return; }
    if (await brauchtLogin(r)) return;
    const p = r.immobilie, s = r.schnappschuesse, letzt = s[s.length - 1];
    const z = zoneVon(p.zone_id, p.art);
    const b = bewerte(z, p.angaben, K);
    const fakt = b.faktoren.map(f => `<li><span>${esc(f.name)}</span><b class="${f.faktor > 1 ? 'plus' : 'minus'}">${f.faktor > 1 ? '+' : '−'}${Math.abs((f.faktor - 1) * 100).toFixed(0)} %</b></li>`).join('');
    document.title = titel(p) + ' | Mein Konto';
    main.innerHTML = `
    ${neu ? '<p class="ok" role="status">Gespeichert. Ab jetzt siehst du hier, wie sich der geschätzte Wert entwickelt.</p>' : ''}
    <p class="klein"><a href="/konto/">← Alle Immobilien</a></p>
    <h1>${esc(titel(p))}</h1>
    <p class="lead">${esc(p.lage)} · ${p.art === 1 ? 'Wohnung' : 'Haus'} · ${p.angaben.wf} m² · Baujahr ${p.angaben.bj} · ${p.angaben.verm ? 'vermietet' : 'frei'}</p>
    <div class="btns" style="margin:0 0 8px"><a class="btn p" href="/konto/bericht/?id=${encodeURIComponent(p.id)}">Wertbericht als PDF</a></div>
    <div class="raster">
     <div class="karte"><div class="klein">Geschätzter Marktwert</div><div class="zahl">${eur(letzt.wert)}</div><div class="klein">Spanne ${eur(letzt.von)} bis ${eur(letzt.bis)}</div></div>
     <div class="karte"><div class="klein">Pro m²</div><div class="zahl">${fmt(letzt.eur_m2)} €</div><div class="klein">Stand ${datum(letzt.erstellt)}</div></div>
     ${p.kaufpreis ? `<div class="karte"><div class="klein">Zum Kaufpreis ${p.kaufjahr || ''}</div><div class="zahl ${klasse(letzt.wert, p.kaufpreis)}">${prozent(letzt.wert, p.kaufpreis)}</div><div class="klein">ohne Kaufnebenkosten</div></div>` : ''}
    </div>
    ${p.zone_entf ? `<p class="hinweis">Für diese Adresse gibt es zu wenige Verkäufe direkt vor Ort. Gerechnet mit der nächsten Vergleichslage ${esc(p.lage)} (ca. ${(p.zone_entf / 10).toFixed(1).replace('.', ',')} km entfernt).</p>` : ''}
    <h2>Wertverlauf</h2>
    ${verlaufSVG(z, s, IDX, { jahr: p.kaufjahr, preis: p.kaufpreis })}
    <h2>So setzt sich der Wert zusammen</h2>
    <p class="klein">Lagewert ${esc(p.lage)}: ${fmt(z.v)} €/m² für das Vergleichsobjekt der Lage. Abweichungen deiner Immobilie:</p>
    <ul class="faktoren">${fakt || '<li><span>Keine, deine Immobilie entspricht dem Vergleichsobjekt.</span></li>'}</ul>
    <details class="karte" id="ae"><summary><b>Angaben ändern</b></summary><form id="ef" novalidate><div id="ang"></div>${zusatzHTML(p)}<p class="fehler" id="fe" hidden></p><div class="btns"><button class="btn p" type="submit">Speichern</button></div></form></details>
    <h2>Nächste Schritte</h2>
    <p><a href="/ankauf/?von=konto">Ankaufsangebot anfragen</a> · <a href="/cashflowrechner/">Cashflow durchrechnen</a></p>
    <p class="hinweis">${esc(INTERESSENKONFLIKT)} ${esc(HAFTUNG)}</p>
    <div class="btns"><button class="btn rot" id="del">Immobilie löschen</button></div>`;
    const zustand = { ...p.angaben };
    const ang = $('ang'); ang.innerHTML = angabenHTML(p.art, zustand); angabenBinden(ang, zustand);
    $('ef').addEventListener('submit', async e => {
      e.preventDefault();
      const r2 = await api('/api/immobilien/' + p.id, { angaben: angabenLesen(ang, p.art, zustand), ...zusatzLesen() }, 'PUT');
      if (!r2.ok) { $('fe').textContent = r2.fehler || 'Speichern hat nicht geklappt.'; $('fe').hidden = false; return; }
      location.reload();
    });
    $('del').onclick = async () => {
      if (!confirm('Diese Immobilie und ihren Verlauf endgültig löschen?')) return;
      const r3 = await api('/api/immobilien/' + p.id, {}, 'DELETE');
      if (r3.ok) location.replace('/konto/');
    };
  },

  async einstellungen() {
    const r = await api('/api/me');
    if (await brauchtLogin(r)) return;
    main.innerHTML = `
    <p class="klein"><a href="/konto/">← Alle Immobilien</a></p>
    <h1>Einstellungen</h1>
    <div class="karte"><div class="klein">Angemeldet als</div><b>${esc(r.email)}</b><div class="klein">Konto seit ${datum(r.erstellt)}</div></div>
    <h2>E-Mails</h2>
    <label class="chk"><input type="checkbox" id="eb"${r.benachrichtigen ? ' checked' : ''}> <span>${esc(EINWILLIGUNG.benachrichtigung.text)}</span></label>
    <label class="chk"><input type="checkbox" id="ew"${r.werbung ? ' checked' : ''}> <span>${esc(EINWILLIGUNG.werbung.text)}</span></label>
    <p class="ok" id="es" role="status" hidden>Gespeichert.</p>
    <h2>Deine Daten</h2>
    <p class="klein">Lade alle gespeicherten Daten als Datei herunter: Konto, Immobilien, Schätzwerte, Einwilligungen.</p>
    <div class="btns"><a class="btn" href="/api/me/export" download>Daten exportieren</a><button class="btn" id="lo">Abmelden</button></div>
    <h2>Konto löschen</h2>
    <p class="klein">Löscht dein Konto und alle Immobilien sofort und endgültig. Zur Bestätigung deine E-Mail-Adresse eintippen.</p>
    <input class="feld" id="dm" type="email" autocomplete="off" aria-label="E-Mail-Adresse zur Bestätigung">
    <p class="fehler" id="df" hidden></p>
    <div class="btns"><button class="btn rot" id="dl">Konto endgültig löschen</button></div>`;
    const setze = async (feld, wert) => {
      const x = await api('/api/me', { [feld]: wert }, 'PATCH');
      $('es').hidden = !x.ok; setTimeout(() => { $('es').hidden = true; }, 2000);
    };
    $('eb').onchange = e => setze('benachrichtigen', e.target.checked);
    $('ew').onchange = e => setze('werbung', e.target.checked);
    $('lo').onclick = async () => { await api('/api/auth/logout', {}); merkeKonto(false); location.replace('/preisatlas/koeln/'); };
    $('dl').onclick = async () => {
      const x = await api('/api/me', { email: $('dm').value }, 'DELETE');
      if (x.ok) { merkeKonto(false); main.innerHTML = '<h1>Konto gelöscht</h1><p class="lead">Alle Daten sind entfernt. Danke, dass du den Preisatlas genutzt hast.</p><a class="btn" href="/preisatlas/koeln/">Zum Preisatlas</a>'; return; }
      $('df').textContent = x.fehler || 'Löschen hat nicht geklappt.'; $('df').hidden = false;
    };
  },
};

const seite = document.body.dataset.seite;
(SEITEN[seite] || SEITEN.uebersicht)().catch(() => {
  main.innerHTML = '<h1>Das hat nicht geklappt</h1><p class="lead">Bitte Seite neu laden.</p>';
});
