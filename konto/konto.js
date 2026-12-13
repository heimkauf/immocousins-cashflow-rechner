/**
 * Konto: Uebersicht, Anmeldung, Bestaetigung, Immobilie anlegen, Detail, Einstellungen.
 * Jede Seite setzt <body data-seite="...">. Kein Framework, kein Tracking.
 */
import { api, anmeldeFormular, vergissVorgang } from '/shared/anmeldung.js';
import { bewerte, runde, pruefe, lageVonImmobilie, marktmieteM2 } from '/shared/wert.js';
import { neueSuche, ortAusAdresse, schoen, lageVon } from '/shared/suche.js';
import { verlaufSVG } from '/shared/verlauf.js';
import { HAFTUNG, INTERESSENKONFLIKT, EINWILLIGUNG, MARKTDATEN_HINWEIS, mietKommentar, VORHABEN, ZEITRAUM, KAUF_ART, KAUF_ZWECK, DETAILS, MODERNISIERT } from '/shared/texte.js';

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
/* Optionale Felder. Auf der Detailseite stehen Kaufpreis, Kaufjahr und Miete
 * in der Karte "Deine Zahlen", im Formular "Angaben ändern" nur die Bezeichnung. */
const zusatzHTML = (p, mitZahlen = true) => `
  <h2>Optional</h2>
  <label class="lb" for="f-bez">Bezeichnung (nur für dich)</label><input class="feld" id="f-bez" maxlength="80" value="${esc(p.bezeichnung || '')}" placeholder="z. B. Wohnung Ehrenfeld">
  ${mitZahlen ? `<div class="zwei">
   <div><label class="lb" for="f-kp">Kaufpreis ohne Nebenkosten (€)</label><input class="feld" id="f-kp" inputmode="numeric" value="${esc(p.kaufpreis ?? '')}"></div>
   <div><label class="lb" for="f-kj">Kaufjahr</label><input class="feld" id="f-kj" inputmode="numeric" value="${esc(p.kaufjahr ?? '')}"></div>
  </div>
  <div id="f-km-box" hidden><label class="lb" for="f-km">Kaltmiete pro Monat (€)</label><input class="feld" id="f-km" inputmode="numeric" value="${esc(p.kaltmiete ?? '')}"><p class="klein" id="f-km-markt"></p></div>
  <p class="hinweis">Bitte keine Namen von Mietern oder Eigentümern eintragen. ${esc(MARKTDATEN_HINWEIS)}</p>` : ''}`;
const zahlOderNull = v => { const n = parseInt(String(v).replace(/\D/g, ''), 10); return Number.isFinite(n) ? n : null; };
const zusatzLesen = () => {
  const o = { bezeichnung: $('f-bez').value };
  if ($('f-kp')) { o.kaufpreis = zahlOderNull($('f-kp').value); o.kaufjahr = zahlOderNull($('f-kj').value); }
  if ($('f-km-box')) o.kaltmiete = $('f-km-box').hidden ? null : zahlOderNull($('f-km').value);
  return o;
};
/** Marktmiete fuer die Lage (nur Wohnungen), gerundet auf 10 €. */
const marktmieteEur = (z, wf) => { const m = z && z.t === 1 ? marktmieteM2(z, ZW, K) : null; return m ? { m2: m, eur: Math.round(m * wf / 10) * 10 } : null; };
const mietVergleich = (ist, mm) => {
  if (!mm || !ist) return mm ? `Marktübliche Kaltmiete hier ca. ${eur(mm.eur)} (${(Math.round(mm.m2 * 10) / 10).toLocaleString('de-DE')} €/m²).` : '';
  return `Marktüblich ca. ${eur(mm.eur)} laut unserer Schätzung.`;
};

/* Karte "Deine Zahlen" auf der Detailseite: Kaufpreis, Kaufjahr, Miete und die
 * freiwillige Freigabe der Kaufpreisdaten. Der Wert mit der eingetippten Miete
 * wird sofort neu gerechnet. */
function zahlenHTML(p, wert) {
  const verm = !!p.angaben.verm;
  const seit = p.kaufpreis ? wert - p.kaufpreis : null;
  return `<section class="karte dz" id="dz" aria-labelledby="dz-h">
    <h2 id="dz-h">Deine Zahlen</h2>
    <p class="klein">Mit deinen echten Zahlen wird die Bewertung genauer. Name, E-Mail-Adresse und Hausnummer sieht niemand.</p>
    ${seit != null ? `<p class="dz-erg"><span>Seit dem Kauf${p.kaufjahr ? ' ' + p.kaufjahr : ''}</span><b class="${klasse(wert, p.kaufpreis)}">${seit >= 0 ? '+' : '−'}${eur(Math.abs(seit))}</b></p>` : '<p class="dz-erg leer">Wie viel ist deine Immobilie seit dem Kauf gestiegen? Trag deinen Kaufpreis ein.</p>'}
    <div class="zwei">
     <div><label class="lb" for="z-kp">Kaufpreis ohne Nebenkosten (€)</label><input class="feld" id="z-kp" inputmode="numeric" value="${esc(p.kaufpreis ?? '')}" placeholder="z. B. 320000"></div>
     <div><label class="lb" for="z-kj">Kaufjahr</label><input class="feld" id="z-kj" inputmode="numeric" maxlength="4" value="${esc(p.kaufjahr ?? '')}" placeholder="z. B. 2019"></div>
    </div>
    ${verm ? `<label class="lb" for="z-km">Kaltmiete pro Monat (€)</label><input class="feld" id="z-km" inputmode="numeric" value="${esc(p.kaltmiete ?? '')}" placeholder="laut Mietvertrag">
    <p class="klein" id="z-mv"></p><p class="dz-wirk" id="z-wirk" hidden></p>` : ''}
    <p class="hinweis">${esc(MARKTDATEN_HINWEIS.split('. ')[0])}. <a href="/konto/einstellungen/#marktdaten">Widerspruch in den Einstellungen</a>.</p>
    <p class="fehler" id="z-fe" role="alert" hidden></p>
    <div class="btns"><button class="btn p" id="z-sp" type="button">Zahlen speichern</button></div>
  </section>`;
}
function zahlenBinden(p, z) {
  const mm = marktmieteEur(z, p.angaben.wf);
  const km = $('z-km');
  const neu = () => {
    if (!km) return;
    const ist = zahlOderNull(km.value);
    $('z-mv').textContent = mietVergleich(ist, mm);
    const w = $('z-wirk');
    if (!ist || !mm) { w.hidden = true; return; }
    const b = runde(bewerte(z, p.angaben, K, lageVonImmobilie({ ...p, kaltmiete: ist }, z, ZW, K)));
    const ohne = runde(bewerte(z, p.angaben, K, lageVonImmobilie({ ...p, kaltmiete: null }, z, ZW, K)));
    const d = b.wert - ohne.wert;
    w.hidden = false;
    const k = mietKommentar(ist, mm.eur);
    w.className = 'dz-wirk ' + k.stufe;
    w.innerHTML = `<p class="dz-kom">${esc(k.text)}</p>Wert mit dieser Miete: <b>${eur(b.wert)}</b>${Math.abs(d) >= 1000 ? ` <span class="${d > 0 ? 'plus' : 'minus'}">(${d > 0 ? '+' : '−'}${eur(Math.abs(d))} durch die Miete)</span>` : ''}${k.stufe === 'tief' ? '<div class="btns"><a class="btn" href="/ankauf/?von=miete">Ankaufsangebot anfragen</a></div>' : ''}`;
  };
  if (km) { km.addEventListener('input', neu); neu(); }
  $('z-sp').onclick = async () => {
    const d = { kaufpreis: zahlOderNull($('z-kp').value), kaufjahr: zahlOderNull($('z-kj').value) };
    if (km) d.kaltmiete = zahlOderNull(km.value);
    const fe = $('z-fe');
    if (d.kaufpreis != null && d.kaufpreis < 10000) { fe.textContent = 'Bitte den ganzen Kaufpreis in Euro eintragen, z. B. 320000.'; fe.hidden = false; return; }
    const r = await api('/api/immobilien/' + p.id, d, 'PUT');
    if (!r.ok) { fe.textContent = r.fehler || 'Speichern hat nicht geklappt.'; fe.hidden = false; return; }
    location.reload();
  };
}


/* ---------- Luftbild und Detailangaben ---------- */
const luftbild = (p, klein) => `/api/immobilien/${encodeURIComponent(p.id)}/luftbild${klein ? '?g=k' : ''}`;
/** Bilder, die nicht laden, verschwinden still (Kartendienst kurz weg). */
const bilderAbsichern = () => main.addEventListener('error', e => {
  const i = e.target; if (!(i instanceof HTMLImageElement)) return;
  const f = i.closest('.lbild'); if (f) f.remove(); else i.classList.add('leer');
}, true);
/* Freischalt-Moment nach der Anmeldung: Luftbild fliegt auf das Haus,
 * der Wert zaehlt hoch. Nur einmal (neu=1 wird aus der Adresse entfernt),
 * ohne Animation bei "Bewegung reduzieren". */
function enthuellen(wert) {
  const q = new URLSearchParams(location.search); q.delete('neu');
  history.replaceState(null, '', location.pathname + '?' + q);
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  const el = $('wz'), img = main.querySelector('.lbild img');
  if (!el) return;
  el.textContent = eur(0);
  main.classList.add('wartet');
  let gestartet = false;
  const los = () => {
    if (gestartet) return; gestartet = true;
    main.classList.remove('wartet'); main.classList.add('enthuellt');
    const dauer = 1600, start = performance.now() + (img && img.isConnected ? 450 : 0);
    const schritt = t => {
      const x = Math.min(1, Math.max(0, (t - start) / dauer));
      el.textContent = eur(x < 1 ? Math.round(wert * (1 - Math.pow(1 - x, 4)) / 1000) * 1000 : wert);
      if (x < 1) requestAnimationFrame(schritt); else el.closest('.lbild').classList.add('glanz');
    };
    requestAnimationFrame(schritt);
  };
  if (!img || img.complete) los();
  else { img.addEventListener('load', los, { once: true }); img.addEventListener('error', los, { once: true }); setTimeout(los, 2500); }
}
const fuerArt = (def, art) => !def.art || def.art === art;
/** Kurze Liste der Details, z. B. "Balkon · Aufzug · Tiefgarage" */
function detailListe(p) {
  const d = p.details; if (!d) return [];
  const l = [];
  for (const [k, def] of Object.entries(DETAILS)) {
    const x = d[k]; if (!x || !fuerArt(def, p.art)) continue;
    if (Array.isArray(x)) l.push(...x.map(w => def.werte[w]));
    else if (k === 'aufzug' || k === 'keller') { if (x === 'ja') l.push(def.titel === 'Aufzug' ? 'Aufzug' : 'Kellerraum'); }
    else if (k === 'stellplatz') { if (x !== 'keiner') l.push(def.werte[x]); }
    else if (k === 'energie') { if (x !== 'unbekannt') l.push('Energieklasse ' + x); }
    else l.push(def.werte[x]);
  }
  if (d.mod) l.push(...Object.entries(d.mod).map(([k, j]) => MODERNISIERT[k] + ' ' + j));
  return l;
}
function detailsHTML(p) {
  const d = p.details || {}, m = d.mod || {};
  const gruppen = Object.entries(DETAILS).filter(([, def]) => fuerArt(def, p.art) && !def.auswahl).map(([k, def]) =>
    `<span class="lb">${esc(def.titel)}${def.mehrfach ? ' <small>(mehrere möglich)</small>' : ''}</span><div class="chips" data-d="${k}"${def.mehrfach ? ' data-m="1"' : ''}>${chipsAus(def.werte, k, d[k] || (def.mehrfach ? [] : ''))}</div>`).join('');
  const en = DETAILS.energie;
  const anzahl = detailListe(p).length;
  return `<details class="karte" id="dt"${anzahl ? '' : ' open'}><summary><b>Details zur Immobilie</b> <span class="klein">${anzahl ? anzahl + ' angegeben' : 'freiwillig'}</span></summary>
    <p class="klein">Fließt nicht in die Schätzung ein. Steht im Wertbericht und hilft bei einem genauen Angebot.</p>
    ${gruppen}
    <label class="lb" for="dt-en">${esc(en.titel)}</label><select class="feld" id="dt-en"><option value="">Keine Angabe</option>${Object.entries(en.werte).map(([v, l]) => `<option value="${esc(v)}"${d.energie === v ? ' selected' : ''}>${esc(l)}</option>`).join('')}</select>
    <span class="lb">Zuletzt modernisiert (Jahr)</span>
    <div class="jahre">${Object.entries(MODERNISIERT).map(([k, l]) => `<label><span>${esc(l)}</span><input class="feld" data-mod="${k}" inputmode="numeric" maxlength="4" placeholder="Jahr" value="${esc(m[k] ?? '')}"></label>`).join('')}</div>
    <p class="ok" id="dt-ok" role="status" hidden></p><p class="fehler" id="dt-fe" hidden></p>
    <div class="btns"><button class="btn p" type="button" id="dt-s">Details speichern</button></div>
  </details>`;
}
function detailsBinden(p) {
  const box = $('dt');
  box.addEventListener('click', e => {
    const b = e.target.closest('.chips[data-d] button[data-v]'); if (!b) return;
    const g = b.parentElement, an = b.getAttribute('aria-pressed') === 'true';
    if (!g.dataset.m) g.querySelectorAll('button').forEach(x => x.setAttribute('aria-pressed', 'false'));
    b.setAttribute('aria-pressed', String(!an)); // nochmal tippen = abwaehlen
  });
  $('dt-s').onclick = async () => {
    const details = { mod: {} };
    box.querySelectorAll('.chips[data-d]').forEach(g => {
      const l = gewaehlt(g); if (!l.length) return;
      details[g.dataset.d] = g.dataset.m ? l : l[0];
    });
    if ($('dt-en').value) details.energie = $('dt-en').value;
    let falsch = false;
    box.querySelectorAll('[data-mod]').forEach(i => {
      const v = i.value.trim(); if (!v) return;
      const j = parseInt(v, 10);
      if (!(j >= 1950 && j <= new Date().getFullYear())) { falsch = true; return; }
      details.mod[i.dataset.mod] = j;
    });
    if (falsch) { $('dt-fe').textContent = 'Bitte ein Jahr zwischen 1950 und heute eintragen.'; $('dt-fe').hidden = false; return; }
    $('dt-s').disabled = true;
    const r = await api('/api/immobilien/' + p.id, { details }, 'PUT');
    $('dt-s').disabled = false;
    $('dt-fe').hidden = r.ok; $('dt-fe').textContent = r.ok ? '' : r.fehler || 'Speichern hat nicht geklappt.';
    if (r.ok) { p.details = r.immobilie.details; zeigeDetails(p); $('dt-ok').textContent = 'Gespeichert.'; $('dt-ok').hidden = false; }
  };
}
function zeigeDetails(p) {
  const l = detailListe(p), box = $('dl-tags');
  box.innerHTML = l.map(t => `<span class="tag hell">${esc(t)}</span>`).join('');
  box.hidden = !l.length;
  const s = $('dt').querySelector('summary .klein'); if (s) s.textContent = l.length ? l.length + ' angegeben' : 'freiwillig';
}

/* ---------- Vorhaben (verkaufen?) und Kaufsuche ---------- */
/** Einfach- oder Mehrfachauswahl in einer Chip-Gruppe. */
function chipGruppe(box, mehrfach, wechsel) {
  box.addEventListener('click', e => {
    const b = e.target.closest('button[data-v]'); if (!b) return;
    if (mehrfach) b.setAttribute('aria-pressed', b.getAttribute('aria-pressed') !== 'true');
    else box.querySelectorAll('button[data-v]').forEach(x => x.setAttribute('aria-pressed', x === b));
    if (wechsel) wechsel();
  });
}
const gewaehlt = box => [...box.querySelectorAll('button[aria-pressed="true"]')].map(b => b.dataset.v);
const chipsAus = (obj, k, an) => Object.entries(obj).map(([v, l]) => chip(k, v, l, Array.isArray(an) ? an.includes(v) : an === v)).join('');
const telHTML = (id, wert) => `<label class="lb" for="${id}">Telefon (freiwillig, für einen Rückruf)</label><input class="feld" id="${id}" type="tel" autocomplete="tel" maxlength="30" value="${esc(wert || '')}">`;
const vorhabenTag = p => (p.vorhaben && p.vorhaben !== 'beobachten' ? `<span class="tag">${esc(VORHABEN[p.vorhaben])}${p.kontakt ? ' · Angebot angefragt' : ''}</span>` : '');

function vorhabenHTML(p, tel) {
  return `<section class="karte" id="vh" aria-labelledby="vh-h">
    <h2 id="vh-h" style="margin-top:0">Was hast du mit der Immobilie vor?</h2>
    <p class="klein">Ohne Häkchen meldet sich niemand bei dir. Du kannst das jederzeit ändern.</p>
    <div class="chips" id="vh-v">${chipsAus(VORHABEN, 'vorhaben', p.vorhaben || 'beobachten')}</div>
    <div id="vh-mehr" hidden>
      <span class="lb">Wann ungefähr?</span><div class="chips" id="vh-z">${chipsAus(ZEITRAUM, 'zeitraum', p.verkauf_zeitraum)}</div>
      <label class="chk" style="margin-top:14px"><input type="checkbox" id="vh-c"${p.kontakt ? ' checked' : ''}> <span>${esc(EINWILLIGUNG.kontakt.text)}</span></label>
      <div id="vh-t"${p.kontakt ? '' : ' hidden'}>${telHTML('vh-tel', tel)}</div>
      <p class="hinweis">${esc(INTERESSENKONFLIKT)}</p>
    </div>
    <p class="ok" id="vh-ok" role="status" hidden></p><p class="fehler" id="vh-fe" hidden></p>
    <div class="btns"><button class="btn p" type="button" id="vh-s">Speichern</button></div>
  </section>`;
}
function vorhabenBinden(p) {
  const mehr = () => { $('vh-mehr').hidden = gewaehlt($('vh-v'))[0] === 'beobachten'; };
  chipGruppe($('vh-v'), false, mehr); chipGruppe($('vh-z'), false); mehr();
  $('vh-c').onchange = e => { $('vh-t').hidden = !e.target.checked; };
  $('vh-s').onclick = async () => {
    const vorhaben = gewaehlt($('vh-v'))[0] || 'beobachten';
    const kontakt = vorhaben !== 'beobachten' && $('vh-c').checked;
    const daten = { vorhaben, verkauf_zeitraum: gewaehlt($('vh-z'))[0] || null, kontakt };
    if (kontakt) daten.telefon = $('vh-tel').value;
    $('vh-s').disabled = true;
    const r = await api('/api/immobilien/' + p.id, daten, 'PUT');
    $('vh-s').disabled = false;
    $('vh-fe').hidden = r.ok; $('vh-fe').textContent = r.ok ? '' : r.fehler || 'Speichern hat nicht geklappt.';
    $('vh-ok').hidden = !r.ok;
    $('vh-ok').textContent = kontakt ? 'Danke! Wir melden uns in der Regel innerhalb von 48 Stunden bei dir.' : 'Gespeichert.';
  };
}

function kaufsucheHTML(k, tel) {
  const a = k && k.aktiv ? k : null;
  return `<details class="karte" id="ks"${a ? ' open' : ''}>
    <summary><b>Du suchst selbst eine Immobilie?</b> ${a ? `<span class="tag">Suche aktiv${a.kontakt ? ' · Angebote erwünscht' : ''}</span>` : '<span class="klein">Wir kaufen und vermitteln in Köln und Umgebung.</span>'}</summary>
    <span class="lb">Was suchst du?</span><div class="chips" id="ks-a">${chipsAus(KAUF_ART, 'art', a ? a.art : [])}</div>
    <span class="lb">Wofür?</span><div class="chips" id="ks-z">${chipsAus(KAUF_ZWECK, 'zweck', a ? a.zweck : null)}</div>
    <div class="zwei">
      <div><label class="lb" for="ks-b">Budget bis (€)</label><input class="feld" id="ks-b" inputmode="numeric" value="${a && a.budget ? fmt(a.budget) : ''}"></div>
      <div><label class="lb" for="ks-w">Wo?</label><input class="feld" id="ks-w" maxlength="120" placeholder="z. B. Ehrenfeld, Nippes" value="${esc(a ? a.wo || '' : '')}"></div>
    </div>
    <span class="lb">Wann?</span><div class="chips" id="ks-t">${chipsAus(ZEITRAUM, 'zeitraum', a ? a.zeitraum : null)}</div>
    <label class="chk" style="margin-top:14px"><input type="checkbox" id="ks-c"${a && a.kontakt ? ' checked' : ''}> <span>${esc(EINWILLIGUNG.kaufsuche.text)}</span></label>
    <div id="ks-tel-box"${a && a.kontakt ? '' : ' hidden'}>${telHTML('ks-tel', tel)}</div>
    <p class="ok" id="ks-ok" role="status" hidden></p><p class="fehler" id="ks-fe" hidden></p>
    <div class="btns"><button class="btn p" type="button" id="ks-s">Suche speichern</button>${a ? '<button class="btn" type="button" id="ks-x">Suche beenden</button>' : ''}</div>
  </details>`;
}
function kaufsucheBinden() {
  chipGruppe($('ks-a'), true); chipGruppe($('ks-z'), false); chipGruppe($('ks-t'), false);
  $('ks-c').onchange = e => { $('ks-tel-box').hidden = !e.target.checked; };
  const melde = (r, text) => {
    $('ks-fe').hidden = r.ok; $('ks-fe').textContent = r.ok ? '' : r.fehler || 'Speichern hat nicht geklappt.';
    $('ks-ok').hidden = !r.ok; $('ks-ok').textContent = text;
  };
  $('ks-s').onclick = async () => {
    const kontakt = $('ks-c').checked;
    const daten = { kaufsuche: { aktiv: true, art: gewaehlt($('ks-a')), zweck: gewaehlt($('ks-z'))[0] || null, budget: zahlOderNull($('ks-b').value), wo: $('ks-w').value, zeitraum: gewaehlt($('ks-t'))[0] || null, kontakt } };
    if (kontakt) daten.telefon = $('ks-tel').value;
    const r = await api('/api/me', daten, 'PATCH');
    melde(r, kontakt ? 'Danke! Wir melden uns, sobald wir etwas Passendes haben.' : 'Gespeichert.');
  };
  if ($('ks-x')) $('ks-x').onclick = async () => { const r = await api('/api/me', { kaufsuche: null }, 'PATCH'); if (r.ok) location.reload(); else melde(r, ''); };
}

/* ---------- Seiten ---------- */
const SEITEN = {
  async uebersicht() {
    const [r, me] = await Promise.all([api('/api/immobilien'), api('/api/me')]);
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
      return `<a class="obj" href="/konto/immobilie/?id=${p.id}"><img class="th" src="${luftbild(p, true)}" alt="" loading="lazy" width="96" height="60"><div><b>${esc(titel(p))}</b><div class="klein">${esc(p.lage)} · ${p.art === 1 ? 'Wohnung' : 'Haus'} · ${p.angaben.wf} m²</div>${vorhabenTag(p)}</div><div class="w">${eur(v.wert)}<div class="klein">${eur(v.von)} bis ${eur(v.bis)}</div></div><div class="klein" style="grid-column:1/-1">${vgl}</div></a>`;
    }).join('')}</div>` : `<div class="karte"><b>Noch keine Immobilie gespeichert.</b><p class="klein">Lege deine Wohnung oder dein Haus an und behalte den geschätzten Wert im Blick.</p></div>`}
    <div class="btns">${l.length < r.max ? '<a class="btn p" href="/konto/neu/">Immobilie hinzufügen</a>' : ''}<a class="btn" href="/preisatlas/koeln/">Zum Preisatlas</a><a class="btn" href="/konto/einstellungen/">Einstellungen</a></div>
    ${me.ok ? kaufsucheHTML(me.kaufsuche, me.telefon) : ''}
    <p class="hinweis">${esc(HAFTUNG)}</p>`;
    if (me.ok) kaufsucheBinden();
    bilderAbsichern();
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
    if (!m) {
      // Ohne Link-Token: Code-Feld zeigen (mit offenem Vorgang oder per Adresse + Code).
      main.innerHTML = '<div class="karte" id="af-box"></div>';
      anmeldeFormular($('af-box'), { nurCode: true });
      return;
    }
    main.innerHTML = '<h1>Fast geschafft</h1><p class="lead">Tipp auf den Button, um dich anzumelden.</p><button class="btn p" id="los">Jetzt anmelden</button><p class="fehler" id="fe" hidden></p>';
    $('los').onclick = async () => {
      $('los').disabled = true;
      const r = await api('/api/auth/verify', { token: m[1] });
      if (r.ok) { vergissVorgang(); try { sessionStorage.removeItem('ic_vormerkung'); sessionStorage.setItem('ic_konto', '1'); } catch (e) { /* egal */ } location.replace(r.weiter || '/konto/'); return; }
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
    const mietfeld = () => { $('f-km-box').hidden = !zustand[t].verm; };
    const zeigeAngaben = () => { ang.innerHTML = angabenHTML(t, zustand[t]); mietfeld(); vorschau(); };
    $('f-km').addEventListener('input', () => vorschau());
    angabenBinden(ang, new Proxy({}, { set: (o, k, v) => { zustand[t][k] = v; return true; } }));
    ang.addEventListener('angaben', () => { mietfeld(); vorschau(); });
    function zoneJetzt() { return ort ? ZW[ort.zz[t - 1]] : null; }
    function vorschau() {
      const z = zoneJetzt(), box = $('vorschau');
      if (!z) { box.hidden = true; return; }
      const a = angabenLesen(ang, t, zustand[t]);
      const l = lageVon(ort, t), ist = $('f-km-box').hidden ? 0 : zahlOderNull($('f-km').value) || 0;
      const mm = marktmieteEur(z, a.wf);
      if (ist && mm) { l.ist = ist; l.marktM2 = mm.m2; }
      $('f-km-markt').textContent = mietVergleich(ist, mm);
      const r = runde(bewerte(z, a, K, l));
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
    /* Aus dem Preisatlas: #a=Strasse Nr&t=1|2 vorbelegen */
    const vor = new URLSearchParams(location.hash.slice(1));
    history.replaceState(null, '', location.pathname);
    if (vor.get('t') === '2') $('art').querySelector('button[data-v="2"]').click();
    if (vor.get('a')) {
      const tr = await suche.finde(vor.get('a'));
      if (tr) { ort = ortAusAdresse(tr.label, tr.a, tr.st.name); q.value = tr.label; vorschau(); }
    }
    if (vor.has('t')) main.querySelector('h1').insertAdjacentHTML('afterend', '<p class="lead">Trag jetzt Wohnfläche, Baujahr und Zustand ein. Dann siehst du den Wert deiner Immobilie und kannst den PDF-Bericht ziehen.</p>');
    $('nf').addEventListener('submit', async e => {
      e.preventDefault();
      const fe = x => { $('fe').textContent = x; $('fe').hidden = !x; };
      if (!ort) return fe('Bitte eine Adresse aus der Liste wählen.');
      const z = zoneJetzt();
      const r = await api('/api/immobilien', { art: t, zone_id: String(z.id), zone_entf: ort.d[t - 1] || 0, lage_faktor: ort.lf[t - 1], strasse: ort.strasse, hausnr: ort.hausnr, lon: ort.ll[0], lat: ort.ll[1], angaben: angabenLesen(ang, t, zustand[t]), ...zusatzLesen() });
      if (!r.ok) return fe(r.fehler || 'Speichern hat nicht geklappt.');
      location.href = '/konto/immobilie/?id=' + r.id + '&neu=1';
    });
  },

  async immobilie() {
    const id = new URLSearchParams(location.search).get('id') || '';
    const neu = new URLSearchParams(location.search).has('neu');
    const [r, me] = await Promise.all([api('/api/immobilien/' + encodeURIComponent(id)), api('/api/me'), daten()]);
    if (r.status === 404) { main.innerHTML = '<h1>Nicht gefunden</h1><a class="btn" href="/konto/">Zur Übersicht</a>'; return; }
    if (await brauchtLogin(r)) return;
    const p = r.immobilie, s = r.schnappschuesse, letzt = s[s.length - 1];
    const z = zoneVon(p.zone_id, p.art);
    const b = bewerte(z, p.angaben, K, lageVonImmobilie(p, z, ZW, K));
    const fakt = b.faktoren.map(f => `<li><span>${esc(f.name)}</span><b class="${f.faktor > 1 ? 'plus' : 'minus'}">${f.faktor > 1 ? '+' : '−'}${Math.abs((f.faktor - 1) * 100).toFixed(0)} %</b></li>`).join('');
    document.title = titel(p) + ' | Mein Konto';
    main.innerHTML = `
    ${neu ? '<p class="ok frei" role="status"><b>Freigeschaltet.</b> Ab jetzt siehst du hier, wie sich der Wert deiner Immobilie entwickelt.</p>' : ''}
    ${me.ok && !me.benachrichtigen ? `<div class="karte bescheid" id="bs"><div><b>Sollen wir dir Bescheid sagen, wenn sich dein Wert ändert?</b><div class="klein">${esc(EINWILLIGUNG.benachrichtigung.text)}</div></div><button class="btn p" id="bs-ja" type="button">Ja, Bescheid sagen</button></div>` : ''}
    <p class="klein"><a href="/konto/">← Alle Immobilien</a></p>
    <figure class="lbild"><img src="${luftbild(p)}" alt="Luftbild: deine Immobilie von oben, in der Bildmitte markiert" width="960" height="600"><span class="pin" aria-hidden="true"></span><figcaption class="lwert"><span>Geschätzter Marktwert</span><b id="wz">${eur(letzt.wert)}</b></figcaption></figure>
    <h1>${esc(titel(p))}</h1>
    <p class="lead">${esc(p.lage)} · ${p.art === 1 ? 'Wohnung' : 'Haus'} · ${p.angaben.wf} m² · Baujahr ${p.angaben.bj} · ${p.angaben.verm ? 'vermietet' : 'frei'}</p>
    <div class="tags" id="dl-tags" hidden></div>
    <div class="btns" style="margin:0 0 8px"><a class="btn p" href="/konto/bericht/?id=${encodeURIComponent(p.id)}">Wertbericht als PDF</a></div>
    <div class="raster">
     <div class="karte wkarte"><div class="klein">Geschätzter Marktwert</div><div class="zahl">${eur(letzt.wert)}</div><div class="klein">Spanne ${eur(letzt.von)} bis ${eur(letzt.bis)}</div></div>
     <div class="karte"><div class="klein">Pro m²</div><div class="zahl">${fmt(letzt.eur_m2)} €</div><div class="klein">Stand ${datum(letzt.erstellt)}</div></div>
     ${p.kaufpreis ? `<div class="karte"><div class="klein">Zum Kaufpreis ${p.kaufjahr || ''}</div><div class="zahl ${klasse(letzt.wert, p.kaufpreis)}">${prozent(letzt.wert, p.kaufpreis)}</div><div class="klein">ohne Kaufnebenkosten</div></div>` : ''}
    </div>
    ${zahlenHTML(p, letzt.wert)}
    ${vorhabenHTML(p, me.ok ? me.telefon : '')}
    ${p.zone_entf ? `<p class="hinweis">${b.konfidenz === 'grob' ? '<b>Grobe Schätzung.</b> ' : ''}Für diese Adresse gibt es zu wenige Verkäufe direkt vor Ort. Gerechnet mit den nächsten Vergleichslagen (${esc(p.lage)}, ca. ${(p.zone_entf / 10).toFixed(1).replace('.', ',')} km entfernt) und angepasst an das Bodenpreisniveau vor Ort. Deshalb ist die Spanne breiter.${b.konfidenz === 'grob' ? ' Für eine genaue Bewertung wähle unten „Verkauf überlegen“ und setz das Häkchen.' : ''}</p>` : ''}
    <h2>Wertverlauf</h2>
    ${verlaufSVG(z, s, IDX, { jahr: p.kaufjahr, preis: p.kaufpreis })}
    <h2>So setzt sich der Wert zusammen</h2>
    <p class="klein">Lagewert ${esc(p.lage)}: ${fmt(z.v)} €/m² für das Vergleichsobjekt der Lage. Abweichungen deiner Immobilie:</p>
    <ul class="faktoren">${fakt || '<li><span>Keine, deine Immobilie entspricht dem Vergleichsobjekt.</span></li>'}</ul>
    ${detailsHTML(p)}
    <details class="karte" id="ae"><summary><b>Angaben ändern</b></summary><form id="ef" novalidate><div id="ang"></div>${zusatzHTML(p, false)}<p class="fehler" id="fe" hidden></p><div class="btns"><button class="btn p" type="submit">Speichern</button></div></form></details>
    <h2>Nächste Schritte</h2>
    <p><a href="/ankauf/?von=konto">Ankaufsangebot anfragen</a> · <a href="/cashflowrechner/">Cashflow durchrechnen</a></p>
    <p class="hinweis">${esc(INTERESSENKONFLIKT)} ${esc(HAFTUNG)}</p>
    <div class="btns"><button class="btn rot" id="del">Immobilie löschen</button></div>`;
    if ($('bs-ja')) $('bs-ja').onclick = async () => {
      const x = await api('/api/me', { benachrichtigen: true }, 'PATCH');
      if (x.ok) $('bs').innerHTML = '<p class="ok" role="status">Alles klar, wir melden uns, sobald es neue Marktdaten gibt.</p>';
    };
    vorhabenBinden(p);
    zahlenBinden(p, z);
    detailsBinden(p); zeigeDetails(p); bilderAbsichern();
    if (neu) enthuellen(letzt.wert);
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
    <h2 id="marktdaten">Marktdaten</h2>
    <p class="klein">${esc(EINWILLIGUNG.kaufpreisdaten.text)}</p>
    <label class="chk"><input type="checkbox" id="em"${r.marktdaten === false ? ' checked' : ''}> <span>Meine Kaufpreise und Mieten nicht für Marktdaten nutzen</span></label>
    <p class="ok" id="es" role="status" hidden>Gespeichert.</p>
    <h2>Telefon</h2>
    <p class="klein">Nur für Rückrufe, wenn du bei einer Immobilie oder deiner Suche um Kontakt gebeten hast. Leer lassen, um sie zu löschen.</p>
    <div class="zwei"><div><input class="feld" id="et" type="tel" autocomplete="tel" maxlength="30" value="${esc(r.telefon || '')}" aria-label="Telefon"></div><div><button class="btn" id="ets">Telefon speichern</button></div></div>
    <p class="fehler" id="etf" hidden></p>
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
    $('em').onchange = e => setze('marktdaten', !e.target.checked);
    $('ets').onclick = async () => {
      const x = await api('/api/me', { telefon: $('et').value }, 'PATCH');
      $('etf').hidden = x.ok; $('etf').textContent = x.ok ? '' : x.fehler || 'Speichern hat nicht geklappt.';
      if (x.ok) { $('es').hidden = false; setTimeout(() => { $('es').hidden = true; }, 2000); }
    };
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
