/**
 * Interne Lead-Liste. Token wird nur im sessionStorage dieses Tabs gehalten
 * und als Bearer an /api/intern/leads geschickt. Kein Tracking, keine Fremdskripte.
 */
import { VORHABEN, ZEITRAUM, KAUF_ART, KAUF_ZWECK } from '/shared/texte.js';

const main = document.getElementById('inhalt');
const $ = id => document.getElementById(id);
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const eur = n => (n || n === 0 ? Math.round(n).toLocaleString('de-DE') + ' €' : '–');
const datum = iso => (iso ? new Date(iso).toLocaleDateString('de-DE') : '');
const ZUSTAND = { u: 'unrenoviert', n: 'normal', m: 'modernisiert' };
const SCHLUESSEL = 'ic_admin';

function anmelden(fehler) {
  main.innerHTML = `<h1>Leads</h1><form id="af" class="karte" novalidate>
    <label class="lb" for="tk">Zugangsschlüssel</label><input class="feld" id="tk" type="password" autocomplete="off">
    ${fehler ? `<p class="fehler">${esc(fehler)}</p>` : ''}
    <div class="btns"><button class="btn p" type="submit">Öffnen</button></div>
    <p class="hinweis">Der Schlüssel bleibt nur in diesem Tab gespeichert.</p></form>`;
  $('tk').focus();
  $('af').onsubmit = e => { e.preventDefault(); try { sessionStorage.setItem(SCHLUESSEL, $('tk').value.trim()); } catch (x) { /* egal */ } laden(); };
}

/* Ampel: Verkauf geplant in 0-6 Monaten = rot (heiss), 6-12 = gelb, sonst grau; Kaufsuche: gruen */
const ampel = v => (v.vorhaben === 'verkauf_geplant' && v.zeitraum === '0-6' ? 'rot' : v.vorhaben === 'verkauf_geplant' ? 'gelb' : '');
const kontaktHTML = x => (x.email ? `<a href="mailto:${esc(x.email)}">${esc(x.email)}</a>${x.telefon ? ` · <a href="tel:${esc(x.telefon.replace(/[^0-9+]/g, ''))}">${esc(x.telefon)}</a>` : ''}` : '<span class="leer">kein Kontaktwunsch, nur Marktinfo</span>');

function verkaufHTML(v) {
  const zr = v.zeitraum ? ZEITRAUM[v.zeitraum] : '';
  return `<div class="ld${v.kontakt ? '' : ' anon'}">
    <div class="amp ${ampel(v)}" title="${esc(VORHABEN[v.vorhaben])}"></div>
    <div><b>${esc(v.adresse || v.lage)}</b>${v.adresse ? `<div class="klein">${esc(v.lage)}</div>` : ''}
      <div class="klein">${esc(v.art)} · ${v.wf} m² · Bj. ${v.bj}${v.grundstueck ? ` · Grundstück ${v.grundstueck} m²` : ''} · ${v.vermietet ? 'vermietet' : 'frei'} · ${ZUSTAND[v.zustand] || ''}</div>
      <div><span class="tag${ampel(v) === 'rot' ? ' heiss' : ''}">${esc(VORHABEN[v.vorhaben])}</span>${zr ? `<span class="tag">${esc(zr)}</span>` : ''}<span class="klein">seit ${datum(v.seit)}</span></div></div>
    <div class="w">${eur(v.wert)}<div class="klein">${eur(v.von)} bis ${eur(v.bis)}</div></div>
    <div class="k">${kontaktHTML(v)}${v.kaufpreis ? ` · <span class="klein">Kaufpreis ${eur(v.kaufpreis)}${v.kaufjahr ? ' (' + v.kaufjahr + ')' : ''}</span>` : ''}${v.kaltmiete ? ` · <span class="klein">Kaltmiete ${eur(v.kaltmiete)}/Monat</span>` : ''}</div>
  </div>`;
}
function kaufHTML(k) {
  return `<div class="ld${k.kontakt ? '' : ' anon'}">
    <div class="amp gruen"></div>
    <div><b>${esc(k.art.map(a => KAUF_ART[a]).join(', '))}${k.wo ? ' · ' + esc(k.wo) : ''}</b>
      <div class="klein">${k.zweck ? esc(KAUF_ZWECK[k.zweck]) + ' · ' : ''}${k.zeitraum ? esc(ZEITRAUM[k.zeitraum]) + ' · ' : ''}seit ${datum(k.seit)}</div></div>
    <div class="w">${k.budget ? 'bis ' + eur(k.budget) : '<span class="klein">Budget offen</span>'}</div>
    <div class="k">${kontaktHTML(k)}</div>
  </div>`;
}

/* CSV (Semikolon, UTF-8 mit BOM, damit Excel Umlaute richtig zeigt) */
function csv(name, kopf, zeilen) {
  const zelle = x => { const s = String(x ?? ''); return /[;"\n]/.test(s) || /^[=+\-@]/.test(s) ? '"' + s.replace(/"/g, '""').replace(/^([=+\-@])/, "'$1") + '"' : s; };
  const text = '﻿' + [kopf, ...zeilen].map(z => z.map(zelle).join(';')).join('\r\n');
  const a = document.createElement('a');
  a.href = URL.createObjectURL(new Blob([text], { type: 'text/csv;charset=utf-8' }));
  a.download = name; document.body.appendChild(a); a.click(); a.remove();
  setTimeout(() => URL.revokeObjectURL(a.href), 1000);
}

const pz = v => (v == null ? '–' : (v > 0 ? '+' : '−') + Math.abs(v).toLocaleString('de-DE') + ' %');
function marktHTML(d) {
  const z = d.zahlen;
  return `<h1>Marktdaten aus den Konten</h1>
  <p class="klein">Kaufpreise und Mieten ohne Name, E-Mail und Hausnummer. Auffällige Angaben (z. B. Kaufpreis mehr als 40 % neben unserem Modell im Kaufjahr) zählen nicht in die Lagen-Auswertung. Öffentlich zeigen wir eine Lage erst ab 5 Fällen.</p>
  <div class="kpi">
    <div class="karte"><div class="klein">Kaufpreise</div><div class="zahl">${z.kaufpreise}</div><div class="klein">${z.mieten} Mieten</div></div>
    <div class="karte"><div class="klein">Auffällig</div><div class="zahl">${z.auffaellig}</div><div class="klein">nicht in Auswertungen</div></div>
    <div class="karte"><div class="klein">Widerspruch</div><div class="zahl">${z.widerspruch}</div><div class="klein">Immobilien ausgeschlossen</div></div>
  </div>
  <div class="filter"><span style="flex:1"></span><button class="btn" id="cm">Marktdaten als CSV</button></div>
  <h2>Je Lage</h2>
  ${d.lagen.length ? `<div class="tab"><table><thead><tr><th>Lage</th><th>Art</th><th>Fälle</th><th>Median €/m²</th><th>Abweichung zum Modell</th><th></th></tr></thead><tbody>${d.lagen.map(l => `<tr><td>${esc(l.lage)}</td><td>${esc(l.art)}</td><td>${l.faelle}</td><td>${eur(l.median_m2)}</td><td>${pz(l.median_abweichung)}</td><td>${l.oeffentlich ? '<span class="tag ok">veröffentlichbar</span>' : ''}</td></tr>`).join('')}</tbody></table></div>` : '<p class="leer">Noch keine Kaufpreise.</p>'}
  <h2>Alle Angaben</h2>
  ${d.marktdaten.length ? `<div class="tab"><table><thead><tr><th>Lage / Straße</th><th>Objekt</th><th>Kauf</th><th>€/m²</th><th>Zum Modell</th><th>Miete</th><th>Prüfung</th></tr></thead><tbody>${d.marktdaten.map(m => `<tr class="${m.auffaellig ? 'auff' : ''}"><td><b>${esc(m.lage)}</b><div class="klein">${esc(m.strasse)}</div></td><td>${esc(m.art)}, ${m.wf} m², Bj. ${m.bj}<div class="klein">${ZUSTAND[m.zustand] || ''} · ${m.vermietet ? 'vermietet' : 'frei'}</div></td><td>${m.kaufpreis ? eur(m.kaufpreis) + (m.kaufjahr ? `<div class="klein">${m.kaufjahr}</div>` : '') : '–'}</td><td>${m.kaufpreis_m2 ? eur(m.kaufpreis_m2) : '–'}</td><td>${pz(m.abweichung)}${m.modell_kaufjahr ? `<div class="klein">Modell ${eur(m.modell_kaufjahr)}</div>` : ''}</td><td>${m.kaltmiete ? eur(m.kaltmiete) + `<div class="klein">${m.miete_m2.toLocaleString('de-DE')} €/m²</div>` : '–'}</td><td>${m.hinweise.length ? m.hinweise.map(h => `<span class="tag heiss">${esc(h)}</span>`).join(' ') : '<span class="tag ok">plausibel</span>'}</td></tr>`).join('')}</tbody></table></div>` : ''}`;
}

async function laden() {
  let token = '';
  try { token = sessionStorage.getItem(SCHLUESSEL) || ''; } catch (e) { /* egal */ }
  if (!token) return anmelden();
  const r = await fetch('/api/intern/leads', { headers: { authorization: 'Bearer ' + token } }).catch(() => null);
  if (!r || r.status === 401 || r.status === 404 || r.status === 429) {
    try { sessionStorage.removeItem(SCHLUESSEL); } catch (e) { /* egal */ }
    return anmelden(!r ? 'Keine Verbindung.' : r.status === 429 ? 'Zu viele Versuche, bitte später.' : 'Schlüssel passt nicht.');
  }
  const d = await r.json();
  const z = d.zahlen;
  let nurKontakt = true;
  const zeichne = () => {
    const vk = d.verkauf.filter(v => !nurKontakt || v.kontakt), kf = d.kauf.filter(k => !nurKontakt || k.kontakt);
    $('vl').innerHTML = vk.map(verkaufHTML).join('') || '<p class="leer">Noch keine Einträge.</p>';
    $('kl').innerHTML = kf.map(kaufHTML).join('') || '<p class="leer">Noch keine Einträge.</p>';
  };
  main.innerHTML = `
  <nav class="reiter" role="tablist"><button role="tab" aria-selected="true" data-r="leads">Leads</button><button role="tab" aria-selected="false" data-r="markt">Marktdaten (${z.kaufpreise} Kaufpreise)</button></nav>
  <section id="r-leads">
  <h1>Leads aus dem Preisatlas</h1>
  <p class="klein">Stand ${new Date(d.stand).toLocaleString('de-DE')} · Kontaktdaten nur bei Einwilligung. Bitte nur zum genannten Anlass melden.</p>
  <div class="kpi">
    <div class="karte"><div class="klein">Verkaufen, Kontakt erwünscht</div><div class="zahl">${z.verkauf_kontakt}</div><div class="klein">+ ${z.verkauf_anonym} ohne Kontaktwunsch</div></div>
    <div class="karte"><div class="klein">Suchen, Kontakt erwünscht</div><div class="zahl">${z.kauf_kontakt}</div><div class="klein">+ ${z.kauf_anonym} ohne Kontaktwunsch</div></div>
    <div class="karte"><div class="klein">Konten</div><div class="zahl">${z.konten}</div><div class="klein">${z.immobilien} Immobilien gespeichert</div></div>
  </div>
  <div class="filter"><label class="chk"><input type="checkbox" id="nk" checked> <span>Nur mit Kontaktwunsch</span></label>
    <span style="flex:1"></span><button class="btn" id="cv">Verkauf als CSV</button><button class="btn" id="ck">Kaufsuche als CSV</button><button class="btn" id="ab">Schließen</button></div>
  <h2>Eigentümer mit Verkaufsabsicht</h2>
  <p class="klein"><span class="tag heiss">rot</span> Verkaufen in 6 Monaten · <span class="tag">gelb</span> Verkaufen später · grau: Verkauf überlegen</p>
  <div id="vl"></div>
  <h2>Kaufsuchen</h2>
  <div id="kl"></div>
  </section>
  <section id="r-markt" hidden>${marktHTML(d)}</section>`;
  main.querySelector('.reiter').onclick = e => {
    const b = e.target.closest('button[data-r]'); if (!b) return;
    main.querySelectorAll('.reiter button').forEach(x => x.setAttribute('aria-selected', x === b));
    $('r-leads').hidden = b.dataset.r !== 'leads'; $('r-markt').hidden = b.dataset.r !== 'markt';
  };
  $('cm').onclick = () => csv('marktdaten.csv',
    ['Erfasst', 'Lage', 'Straße', 'Art', 'Wohnfläche', 'Baujahr', 'Zustand', 'Vermietet', 'Kaufjahr', 'Kaufpreis', 'Kaufpreis €/m²', 'Modell im Kaufjahr', 'Abweichung %', 'Kaltmiete', 'Miete €/m²', 'Schätzwert heute', 'Auffällig', 'Hinweise'],
    d.marktdaten.map(m => [datum(m.erstellt), m.lage, m.strasse, m.art, m.wf, m.bj, ZUSTAND[m.zustand], m.vermietet ? 'ja' : 'nein', m.kaufjahr, m.kaufpreis, m.kaufpreis_m2, m.modell_kaufjahr, m.abweichung, m.kaltmiete, m.miete_m2, m.wert, m.auffaellig ? 'ja' : 'nein', m.hinweise.join(' | ')]));
  zeichne();
  $('nk').onchange = e => { nurKontakt = e.target.checked; zeichne(); };
  $('ab').onclick = () => { try { sessionStorage.removeItem(SCHLUESSEL); } catch (e) { /* egal */ } anmelden(); };
  $('cv').onclick = () => csv('leads-verkauf.csv',
    ['Seit', 'Vorhaben', 'Zeitraum', 'Kontakt', 'Adresse', 'Lage', 'Art', 'Wohnfläche', 'Baujahr', 'Grundstück', 'Zustand', 'Vermietet', 'Schätzwert', 'Von', 'Bis', 'Kaufjahr', 'Kaufpreis', 'Kaltmiete', 'E-Mail', 'Telefon'],
    d.verkauf.map(v => [datum(v.seit), VORHABEN[v.vorhaben], v.zeitraum ? ZEITRAUM[v.zeitraum] : '', v.kontakt ? 'ja' : 'nein', v.adresse, v.lage, v.art, v.wf, v.bj, v.grundstueck, ZUSTAND[v.zustand], v.vermietet ? 'ja' : 'nein', v.wert, v.von, v.bis, v.kaufjahr, v.kaufpreis, v.kaltmiete, v.email, v.telefon]));
  $('ck').onclick = () => csv('leads-kaufsuche.csv',
    ['Seit', 'Sucht', 'Zweck', 'Budget bis', 'Wo', 'Wann', 'Kontakt', 'E-Mail', 'Telefon'],
    d.kauf.map(k => [datum(k.seit), k.art.map(a => KAUF_ART[a]).join(', '), k.zweck ? KAUF_ZWECK[k.zweck] : '', k.budget, k.wo, k.zeitraum ? ZEITRAUM[k.zeitraum] : '', k.kontakt ? 'ja' : 'nein', k.email, k.telefon]));
}

laden();
