/**
 * Preisatlas Koeln - Schnell-Check ohne Konto.
 * Alles wird im Browser gerechnet. Adresse und Angaben verlassen das Geraet
 * nur, wenn der Nutzer "Immobilie speichern" waehlt.
 * Aufbau und Verhalten wie im abgenommenen Prototyp (Artefakt 12.12.2026).
 */
import { bewerte, runde, standardwert, verteilung, rang, miete, seite, zoneFuerPunkt, imPolygon } from '/shared/wert.js';
import { neueSuche, ortAusAdresse, lonlat, norm, lageVon, schoen } from '/shared/suche.js';
import { anmeldeFormular, api } from '/shared/anmeldung.js';
import { HAFTUNG, INTERESSENKONFLIKT, MIETHINWEIS, RUECKRECHNUNG } from '/shared/texte.js';

const STAND = '2026.1';
const BASIS = `/daten/koeln/${STAND}/`;
const KACHELN = '/karten/koeln/v1/';
const RAMP = ['#fff1a8', '#fdd384', '#f8ac6c', '#ee8059', '#d85559', '#b03a63', '#6f2a62'];
// Altbau bis 1919 eigene Stufe: die Kölner Faktoren bewerten Gründerzeit deutlich höher als 1920–49.
const BJC = [['bis 1919', 1905], ['1920–49', 1935], ['1950–79', 1965], ['1980–99', 1990], ['2000–09', 2005], ['ab 2010', 2015]];
const BJS = [[1919, 1905], [1949, 1935], [1979, 1965], [1999, 1990], [2009, 2005], [9999, 2015]];
const DEF = { t: 1, o: { 1: { wf: 70, bj: 1975, zu: 'n', verm: false, gl: 2, wa: 10, hoch: false, as: 'mit' }, 2: { wf: 130, bj: 1975, zu: 'n', verm: false, fl: 350, keller: true, zfh: false, as: 'mit' } } };

const fmt = n => Math.round(n).toLocaleString('de-DE');
const eur = n => fmt(Math.round(n / 1000) * 1000) + ' €';
const m2t = n => fmt(Math.round(n / 10) * 10);
const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const $ = id => document.getElementById(id);
const holeJSON = u => fetch(u).then(r => (r.ok ? r.json() : null)).catch(() => null);
const stufe = (v, t) => { for (const [m, f] of t) if (v <= m) return f; return t[t.length - 1][1]; };

/* ---------- Geraetespeicher: Sitzung, dauerhaft nur mit Haekchen ---------- */
const SPEICHER_SCHLUESSEL = 'ic_atlas';
const speicher = {
  dauerhaft() { try { return localStorage.getItem(SPEICHER_SCHLUESSEL) !== null; } catch (e) { return false; } },
  get() {
    for (const s of [() => sessionStorage, () => localStorage]) {
      try { const v = s().getItem(SPEICHER_SCHLUESSEL); if (v) return JSON.parse(v); } catch (e) { /* weiter */ }
    }
    return null;
  },
  set(v, dauerhaft) {
    const j = JSON.stringify(v);
    try { sessionStorage.setItem(SPEICHER_SCHLUESSEL, j); } catch (e) { /* egal */ }
    try { if (dauerhaft) localStorage.setItem(SPEICHER_SCHLUESSEL, j); else localStorage.removeItem(SPEICHER_SCHLUESSEL); } catch (e) { /* egal */ }
  },
};
let merken = speicher.dauerhaft();
const alt = speicher.get();
const S = alt && alt.o ? { t: alt.t || 1, det: !!alt.det, o: { 1: { ...DEF.o[1], ...alt.o[1] }, 2: { ...DEF.o[2], ...alt.o[2] } } } : structuredClone(DEF);
const speichern = () => speicher.set({ t: S.t, o: S.o, det: S.det }, merken);

let K = null, IDX = null, Z = [], ZB = { 1: [], 2: [] }, BR = { 1: [], 2: [] }, MED = {}, PLZ = {};
let sel = null, ort = null, map = null, marker = null, karteOk = true;
const suche = neueSuche(BASIS);

/* ---------- Karte ---------- */
const PARK = ['park', 'forest', 'wood', 'grass', 'cemetery', 'garden', 'nature_reserve', 'golf_course', 'meadow', 'recreation_ground', 'allotments', 'village_green', 'playground', 'scrub', 'farmland', 'orchard'];
const style = {
  version: 8, glyphs: location.origin + '/karten/schrift/{fontstack}/{range}.pbf',
  sources: {
    b: { type: 'vector', tiles: ['ick://{z}/{x}/{y}'], minzoom: 10, maxzoom: 15, bounds: [6.76, 50.82, 7.17, 51.09], attribution: '© <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> · <a href="https://protomaps.com">Protomaps</a>' },
    z: { type: 'geojson', data: { type: 'FeatureCollection', features: [] }, promoteId: 'i' },
    haus: { type: 'geojson', data: { type: 'FeatureCollection', features: [] } },
  },
  layers: [
    { id: 'bg', type: 'background', paint: { 'background-color': '#f1f0ec' } },
    { id: 'earth', type: 'fill', source: 'b', 'source-layer': 'earth', paint: { 'fill-color': '#f1f0ec' } },
    { id: 'green', type: 'fill', source: 'b', 'source-layer': 'landuse', filter: ['in', ['get', 'kind'], ['literal', PARK]], paint: { 'fill-color': '#e1e9d6' } },
    { id: 'water', type: 'fill', source: 'b', 'source-layer': 'water', filter: ['==', ['geometry-type'], 'Polygon'], paint: { 'fill-color': '#c6dae6' } },
    { id: 'zf', type: 'fill', source: 'z', paint: { 'fill-color': ['get', 'col'], 'fill-opacity': ['interpolate', ['linear'], ['zoom'], 10, 0.82, 13, 0.7, 15, 0.55, 17, 0.48] } },
    { id: 'bld', type: 'fill', source: 'b', 'source-layer': 'buildings', minzoom: 13.5, paint: { 'fill-color': 'rgba(255,255,255,.42)', 'fill-opacity': ['interpolate', ['linear'], ['zoom'], 13.5, 0, 14.5, 1], 'fill-outline-color': 'rgba(60,50,40,.18)' } },
    { id: 'haus-f', type: 'fill', source: 'haus', paint: { 'fill-color': '#14202c', 'fill-opacity': 0.78 } },
    { id: 'haus-l', type: 'line', source: 'haus', paint: { 'line-color': '#ffffff', 'line-width': 2 } },
    { id: 'rail', type: 'line', source: 'b', 'source-layer': 'roads', filter: ['==', ['get', 'kind'], 'rail'], minzoom: 12, paint: { 'line-color': '#bdb9b1', 'line-width': 1 } },
    { id: 'rc', type: 'line', source: 'b', 'source-layer': 'roads', filter: ['in', ['get', 'kind'], ['literal', ['highway', 'major_road', 'minor_road']]], minzoom: 13, layout: { 'line-cap': 'round', 'line-join': 'round' }, paint: { 'line-color': 'rgba(120,110,100,.28)', 'line-width': ['interpolate', ['exponential', 1.6], ['zoom'], 13, ['match', ['get', 'kind'], 'highway', 4, 'major_road', 3, 1.6], 18, ['match', ['get', 'kind'], 'highway', 30, 'major_road', 26, 18]] } },
    { id: 'rd', type: 'line', source: 'b', 'source-layer': 'roads', filter: ['in', ['get', 'kind'], ['literal', ['highway', 'major_road', 'minor_road']]], layout: { 'line-cap': 'round', 'line-join': 'round' }, paint: { 'line-color': '#ffffff', 'line-opacity': ['interpolate', ['linear'], ['zoom'], 10, 0.7, 13, 1], 'line-width': ['interpolate', ['exponential', 1.6], ['zoom'], 10, ['match', ['get', 'kind'], 'highway', 1.4, 'major_road', 0.9, 0], 13, ['match', ['get', 'kind'], 'highway', 3, 'major_road', 2.2, 0.9], 18, ['match', ['get', 'kind'], 'highway', 28, 'major_road', 24, 16]] } },
    { id: 'path', type: 'line', source: 'b', 'source-layer': 'roads', filter: ['==', ['get', 'kind'], 'path'], minzoom: 15, paint: { 'line-color': '#ffffff', 'line-width': 1.2, 'line-dasharray': [2, 1.5] } },
    { id: 'zl', type: 'line', source: 'z', paint: { 'line-color': 'rgba(255,255,255,.85)', 'line-width': ['interpolate', ['linear'], ['zoom'], 10, 0.6, 15, 1.4] } },
    { id: 'zsel', type: 'line', source: 'z', filter: ['==', ['get', 'i'], -1], paint: { 'line-color': '#14202c', 'line-width': ['interpolate', ['linear'], ['zoom'], 10, 2, 15, 3.2] } },
    { id: 'rlab', type: 'symbol', source: 'b', 'source-layer': 'roads', minzoom: 14, filter: ['has', 'name'], layout: { 'symbol-placement': 'line', 'text-field': ['get', 'name'], 'text-font': ['noto-regular'], 'text-size': ['interpolate', ['linear'], ['zoom'], 14, 10.5, 18, 14], 'text-max-angle': 30 }, paint: { 'text-color': '#5e5a54', 'text-halo-color': 'rgba(255,255,255,.95)', 'text-halo-width': 1.4 } },
    { id: 'plab', type: 'symbol', source: 'b', 'source-layer': 'places', filter: ['in', ['get', 'kind'], ['literal', ['neighbourhood', 'locality', 'suburb', 'macrohood']]], minzoom: 11, layout: { 'text-field': ['get', 'name'], 'text-font': ['noto-medium'], 'text-size': ['interpolate', ['linear'], ['zoom'], 11, 11.5, 15, 15], 'text-padding': 6 }, paint: { 'text-color': '#2b2a28', 'text-halo-color': 'rgba(255,255,255,.9)', 'text-halo-width': 1.6 } },
  ],
};

/** Kacheln liegen als gzip-Dateien auf dem eigenen Server. Fehlt eine, bleibt sie leer. */
async function kachel(p) {
  const m = p.url.match(/^ick:\/\/(\d+)\/(\d+)\/(\d+)$/);
  if (!m) return { data: new ArrayBuffer(0) };
  try {
    const r = await fetch(`${KACHELN}${m[1]}/${m[2]}/${m[3]}.pbf.gz`, { signal: p.signal });
    if (!r.ok) return { data: new ArrayBuffer(0) };
    const b = new Uint8Array(await r.arrayBuffer());
    if (b[0] === 0x1f && b[1] === 0x8b) {
      return { data: await new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer() };
    }
    return { data: b.buffer };
  } catch (e) {
    if (e && e.name === 'AbortError') throw e;
    return { data: new ArrayBuffer(0) };
  }
}

const bboxVon = g => { let a = [180, 90, -180, -90]; for (const p of g.coordinates) for (const [x, y] of p[0]) { a = [Math.min(a[0], x), Math.min(a[1], y), Math.max(a[2], x), Math.max(a[3], y)]; } return a; };
const zoneAn = (pt, t) => Z.find(z => z.t === t && imPolygon(pt, z.g));
const naechste = (pt, t) => { const r = zoneFuerPunkt(pt[0], pt[1], t, Z); return r && r.zone; };

/* ---------- Daten ---------- */
function vorbereiten(fc) {
  Z = fc.features.map(f => ({ ...f.properties, g: f.geometry }));
  for (const t of [1, 2]) {
    const zs = Z.filter(z => z.t === t);
    for (const z of zs) z.s = standardwert(z, K);
    const v = verteilung(Z, t, K); ZB[t] = v;
    BR[t] = [1, 2, 3, 4, 5, 6].map(k => v[Math.floor(v.length * k / 7)]);
    MED[t] = v[Math.floor(v.length / 2)];
    for (const z of zs) { let c = 0; while (c < 6 && z.s >= BR[t][c]) c++; z.c = c; }
  }
}
function zonenMalen() {
  const t = S.t;
  if (map) map.getSource('z').setData({ type: 'FeatureCollection', features: Z.filter(z => z.t === t).map(z => ({ type: 'Feature', id: z.i, properties: { i: z.i, col: RAMP[z.c] }, geometry: z.g })) });
  const v = ZB[t];
  $('legend').innerHTML = `<div>${t === 1 ? 'Wohnung 70 m²' : 'Haus 130 m²'} · €/m²</div><div class="bar">${RAMP.map(c => `<span style="background:${c}"></span>`).join('')}</div><div class="ends"><span>${m2t(v[0])}</span><span>${m2t(v[v.length - 1])}</span></div>`;
}

/* ---------- Auswahl ---------- */
function waehle(z, opt = {}) {
  sel = z;
  if (map && map.getLayer('zsel')) map.setFilter('zsel', ['==', ['get', 'i'], z ? z.i : -1]);
  if (z && opt.fly && map) map.fitBounds(bboxVon(z.g), { padding: rand(), maxZoom: 15.2, duration: 900 });
  zeige();
  if (z) { speichern(); merkeVor(); }
}
function rand() {
  if (innerWidth >= 900) return { top: 110, bottom: 40, left: 450, right: 40 };
  const halb = $('sheet').classList.contains('halb');
  return { top: 150, bottom: halb ? Math.round(innerHeight * 0.55) + 20 : (parseFloat(getComputedStyle($('sheet')).getPropertyValue('--peek')) || 148) + 30, left: 30, right: 30 };
}
function nadel(ll) {
  if (!map) return;
  if (!marker) { const el = document.createElement('div'); el.innerHTML = '<svg class="pin" viewBox="0 0 30 40" aria-hidden="true"><path d="M15 39C15 39 28 24 28 14A13 13 0 1 0 2 14C2 24 15 39 15 39Z" fill="#14202c"/><circle cx="15" cy="14" r="5" fill="#fff"/></svg>'; marker = new maplibregl.Marker({ element: el, anchor: 'bottom' }); }
  marker.setLngLat(ll).addTo(map);
  hausMarkieren(ll);
}
const nadelWeg = () => { if (marker) marker.remove(); hausSetzen([]); };

/* Eigenes Gebaeude hervorheben: der Gebaeudeumriss aus der Karte, in dem die
 * Adresse liegt (sonst der naechste in wenigen Metern). Nur Kartendaten. */
const hausSetzen = f => { if (map && map.getSource('haus')) map.getSource('haus').setData({ type: 'FeatureCollection', features: f }); };
function hausMarkieren(ll) {
  if (!map) return;
  hausSetzen([]);
  const ziel = ll.slice();
  map.once('idle', () => {
    if (!marker || marker.getLngLat().lng !== ziel[0] || map.getZoom() < 15) return;
    const pt = map.project(ziel), r = 14;
    const fs = map.queryRenderedFeatures([[pt.x - r, pt.y - r], [pt.x + r, pt.y + r]], { layers: ['bld'] })
      .filter(f => f.geometry && (f.geometry.type === 'Polygon' || f.geometry.type === 'MultiPolygon'));
    if (!fs.length) return;
    const mp = g => g.type === 'Polygon' ? { coordinates: [g.coordinates] } : g;
    let treffer = fs.find(f => imPolygon(ziel, mp(f.geometry)));
    if (!treffer) {
      const mitte = g => { const ring = mp(g).coordinates[0][0]; let x = 0, y = 0; for (const c of ring) { x += c[0]; y += c[1]; } return [x / ring.length, y / ring.length]; };
      let d = Infinity;
      for (const f of fs) { const m = map.project(mitte(f.geometry)), dd = (m.x - pt.x) ** 2 + (m.y - pt.y) ** 2; if (dd < d) { d = dd; treffer = f; } }
    }
    hausSetzen([{ type: 'Feature', properties: {}, geometry: treffer.geometry }]);
  });
}
const fliege = (o) => { if (map) map.flyTo({ ...o, padding: rand() }); };

/* ---------- Rechnen ---------- */
const rechne = z => bewerte(z, S.o[z.t], K, z === sel ? lageVon(ort, z.t) : undefined);
/** Lagepreis: typisches Vergleichsobjekt der Lage (ohne eigene Angaben), mit Lagefaktor der Adresse. */
const lagepreis = z => { const st = K.standard[z.t], r = bewerte(z, st, K, z === sel ? lageVon(ort, z.t) : undefined); return { ...r, vonM2: r.von / st.wf, bisM2: r.bis / st.wf }; };
/** Eigene Angaben (Wohnflaeche, Baujahr ...) erst mit Konto. Hinweis kommt aus der Anmeldung im selben Tab. */
const mitKonto = () => { try { return sessionStorage.getItem('ic_konto') === '1'; } catch (e) { return false; } };
const mieteM2 = z => miete(z, MED[1], K);
const prozent = z => rang(z, ZB[z.t], K);

/* ---------- Darstellung ---------- */
const chip = (k, v, l, an) => `<button data-k="${k}" data-v="${esc(v)}" aria-pressed="${an}">${l}</button>`;
const fuss = () => `${mitKonto() ? `<label class="merken"><input type="checkbox" id="merk"${merken ? ' checked' : ''}> <span>Meine Eingaben auf diesem Gerät merken. Ohne Häkchen ist alles weg, sobald du den Tab schließt.</span></label>` : ''}
 <p class="fine">${esc(HAFTUNG)} Abgeleitet aus echten, notariell beurkundeten Kaufpreisen in Köln. <a href="/preisatlas/methodik/">So rechnen wir</a> · <a href="/datenschutz/#preisatlas">Datenschutz</a> · <a href="/impressum/">Impressum</a>. Kartendaten © OpenStreetMap-Mitwirkende, Protomaps. PLZ-Zentren: GeoNames (CC BY 4.0).</p>`;

function zeige() {
  const t = S.t, o = S.o[t];
  $('tE').setAttribute('aria-pressed', t === 1); $('tH').setAttribute('aria-pressed', t === 2);
  if (!Z.length) return;
  if (!sel) {
    const zs = Z.filter(z => z.t === t).sort((a, b) => b.s - a.s), mx = zs[0].s;
    $('sum').innerHTML = `<div><h1>Was kostet Köln?</h1><p>Adresse suchen oder auf die Karte tippen</p></div><div class="pr"><b>${m2t(MED[t])} €</b><small>Ø €/m² ${t === 1 ? 'Wohnung' : 'Haus'}</small></div><div class="more">Teuerste und günstigste Veedel ansehen</div>`;
    const li = a => a.map(z => `<button data-z="${z.i}"><b>${esc(z.n)}</b><span>${m2t(z.s)} €/m²</span><div class="bar"><span style="width:${z.s / mx * 100}%;background:${RAMP[z.c]}"></span></div></button>`).join('');
    $('body').innerHTML = `<h2>Die 5 teuersten Lagen</h2><div class="list">${li(zs.slice(0, 5))}</div><h2>Die 5 günstigsten Lagen</h2><div class="list">${li(zs.slice(-5).reverse())}</div>
    <p class="note">Preis pro m² für eine ${t === 1 ? '70-m²-Wohnung' : 'Haus mit 130 m² Wohnfläche'}, Baujahr 1975, normaler Zustand. So sind alle Lagen direkt vergleichbar.</p><p><a href="/preisatlas/koeln/stadtteile/">Alle 86 Stadtteile im Vergleich</a></p>${fuss()}`;
    return;
  }
  if (!mitKonto()) return zeigeLage();
  const z = sel, r = rechne(z), pct = prozent(z), rt = mieteM2(z), titel = ort && ort.label ? ort.label : z.n;
  $('sum').innerHTML = `<div><h1>${esc(titel)}</h1><p>${ort && ort.label ? (ort.d && ort.d[t - 1] ? 'nahe ' : '') + esc(z.n) + ' · ' : ''}${t === 1 ? 'Kaufpreis Wohnung' : 'Kaufpreis Haus'}</p></div><div class="pr"><b>${m2t(r.eurM2)} €/m²</b><small>${o.wf} m² · Bj. ${o.bj}${o.verm ? ' · vermietet' : ''}</small></div><div class="more">Deinen Wert berechnen</div>`;
  const weit = ort && ort.d && ort.d[t - 1] ? ort.d[t - 1] : 0;
  $('body').innerHTML = `
  <h2>Deine ${t === 1 ? 'Wohnung' : 'Immobilie'}</h2>
  <div class="f"><div class="lb">Wohnfläche <b>${o.wf} m²</b></div><div class="row"><div class="chips">${(t === 1 ? [50, 70, 90, 120] : [100, 130, 160, 200]).map(n => chip('wf', n, n + ' m²', o.wf === n)).join('')}</div><div class="num"><input id="iwf" inputmode="numeric" value="${o.wf}" aria-label="Wohnfläche in m²"><span>m²</span></div></div></div>
  <div class="f"><div class="lb">Baujahr <b>${o.bj}</b></div><div class="row"><div class="chips">${BJC.map(([l, y]) => chip('bj', y, l, stufe(o.bj, BJS) === y)).join('')}</div><div class="num"><input id="ibj" inputmode="numeric" value="${o.bj}" aria-label="Baujahr"></div></div></div>
  <div class="f"><div class="lb">Zustand</div><div class="chips">${Object.entries(K.zustand).map(([k, v]) => chip('zu', k, v.l[0].toUpperCase() + v.l.slice(1), o.zu === k)).join('')}</div></div>
  <div class="f"><div class="lb">Aktuell</div><div class="chips">${chip('verm', '0', 'Frei', !o.verm)}${chip('verm', '1', 'Vermietet', o.verm)}</div></div>
  <details id="det"${S.det ? ' open' : ''}><summary>Genauer rechnen</summary>
  ${t === 1 ? `
   <div class="f"><label for="sgl">Etage</label><select id="sgl">${[[0, 'Erdgeschoss'], [1, '1. OG'], [2, '2. OG'], [3, '3. OG'], [4, '4.–5. OG'], [6, '6. OG und höher']].map(([v, l]) => `<option value="${v}"${o.gl === v ? ' selected' : ''}>${l}</option>`).join('')}</select></div>
   <div class="f"><label for="swa">Wohnungen im Haus</label><select id="swa">${[[4, 'bis 6'], [10, '7–12'], [20, '13–30'], [50, '31–65'], [80, 'mehr als 65']].map(([v, l]) => `<option value="${v}"${o.wa === v ? ' selected' : ''}>${l}</option>`).join('')}</select></div>
   <div class="f"><div class="lb">Hochhaus (ab 9 Geschossen)</div><div class="chips">${chip('hoch', '0', 'Nein', !o.hoch)}${chip('hoch', '1', 'Ja', o.hoch)}</div></div>` : `
   <div class="f"><div class="lb">Grundstück <b>${o.fl} m²</b></div><div class="row"><div class="chips">${[200, 350, 500, 800].map(n => chip('fl', n, n + ' m²', o.fl === n)).join('')}</div><div class="num"><input id="ifl" inputmode="numeric" value="${o.fl}" aria-label="Grundstück in m²"><span>m²</span></div></div></div>
   <div class="f"><div class="lb">Keller</div><div class="chips">${chip('keller', '1', 'Ja', o.keller)}${chip('keller', '0', 'Nein', !o.keller)}</div></div>
   <div class="f"><div class="lb">Haustyp</div><div class="chips">${chip('zfh', '0', 'Einfamilienhaus', !o.zfh)}${chip('zfh', '1', 'Zweifamilienhaus', o.zfh)}</div></div>`}
   <div class="f"><div class="lb">Ausstattung</div><div class="chips">${[['ein', 'Einfach'], ['mit', 'Mittel'], ['geh', 'Gehoben']].map(([k, l]) => chip('as', k, l, o.as === k)).join('')}</div></div>
  </details>
  <div class="res" aria-live="polite">
   <div class="k">Geschätzter Marktwert</div>
   <div class="v">${eur(r.wert)}</div>
   <div class="rg">Spanne ${eur(r.von)} bis ${eur(r.bis)} · Genauigkeit <b>${{ gut: 'gut', mittel: 'mittel', grob: 'grob' }[r.konfidenz]}</b></div>
   <div class="meta"><span><b>${m2t(r.eurM2)} €</b>pro m²</span>${rt ? `<span><b>ca. ${m2t(rt * o.wf)} €</b>Kaltmiete/Monat</span><span><b>${(r.wert / (rt * o.wf * 12)).toFixed(1).replace('.', ',')}-fach</b>Jahresmiete</span>` : ''}</div>
   ${rt ? `<p class="hinweis">Miete: ${esc(MIETHINWEIS)}</p>` : ''}
   <div class="scale" aria-hidden="true"><i style="left:${Math.max(1, Math.min(99, pct))}%"></i></div>
   <p>Teurer als <b>${pct} %</b> der Kölner ${t === 1 ? 'Wohnlagen' : 'Hauslagen'}.</p>
   ${o.verm ? `<p class="note">Vermietet: ${t === 1 ? '6' : '5'} % Abschlag gegenüber frei eingerechnet, wie es der Markt in Köln zeigt.</p>` : ''}
   ${weit ? `<div class="genau ${r.konfidenz}"><b>${r.konfidenz === 'grob' ? 'Grobe Schätzung' : 'Schätzung mit Nachbarlagen'}</b><p>Direkt an dieser Adresse gibt es zu wenige ${t === 1 ? 'Wohnungs' : 'Haus'}verkäufe. Gerechnet mit den nächsten Vergleichslagen (${esc(z.n)}, ca. ${(weit / 10).toFixed(1).replace('.', ',')} km entfernt) und angepasst an das Bodenpreisniveau vor Ort. Deshalb ist die Spanne breiter.</p>${r.konfidenz === 'grob' ? '<a class="btn" id="genau" href="/ankauf/?von=atlas-genau">Genaue Bewertung anfragen</a>' : ''}</div>` : ''}
   ${ort && ort.mitte ? '<p class="note">Ohne Hausnummer rechnen wir mit der Mitte der Straße. Mit Hausnummer wird es genauer.</p>' : ''}
   <p class="hinweis">${esc(HAFTUNG)}</p>
   <div class="btns"><button class="btn p" id="share">Ergebnis teilen</button><button class="btn" id="copy">Kopieren</button></div>
  </div>
  <div class="save"><div><b>Wertbericht als PDF</b><small>Mit Lagekarte und Wertverlauf. Oder speichern und den Wert beobachten. Kostenlos, nur E-Mail-Adresse.</small></div><div class="sbtn"><button class="btn p" id="pdfb">PDF-Bericht</button><button class="btn" id="save">Speichern</button></div></div>
  ${verlauf(z)}
  ${o.verm
    ? `<div class="cta"><h3>Kapitalanlage im Blick?</h3><p>Rechne den Cashflow deiner Wohnung durch oder sprich mit uns in einem kostenlosen Erstgespräch.</p><a class="btn" href="/cashflowrechner/">Cashflow berechnen</a><p class="hinweis">Keine Anlageberatung. ${esc(INTERESSENKONFLIKT)}</p></div>`
    : `<div class="cta"><h3>Du willst verkaufen?</h3><p>Wir kaufen Immobilien in Köln direkt an. Ankaufsangebot in 48 Stunden, ohne Makler.</p><a class="btn" href="/ankauf/?von=atlas">Ankaufsangebot anfragen</a><p class="hinweis">${esc(INTERESSENKONFLIKT)}</p></div>`}
  <details><summary>So rechnen wir</summary><ol class="steps"><li>Ausgangspunkt ist der Lagewert pro m², abgeleitet aus echten, notariell beurkundeten Kaufpreisen in dieser Lage (Stand 01.01.2026).</li><li>Dann passen wir ihn mit den Kölner Umrechnungsfaktoren an deine Wohnfläche, dein Baujahr, Etage, Ausstattung und Vermietung an.</li><li>Den Zustand rechnen wir mit plus oder minus 8 %. Die Spanne zeigt, wie stark Preise in der Praxis schwanken.</li></ol><p class="note"><a href="/preisatlas/methodik/">Ausführlich: Methodik und Grenzen</a></p></details>
  ${fuss()}`;
}

/** Ohne Konto: nur Lagepreis pro m², Spanne, Rang, Entwicklung. Eigener Wert nach kostenloser Anmeldung. */
function zeigeLage() {
  const z = sel, t = S.t, o = S.o[t], r = lagepreis(z), pct = prozent(z), rt = mieteM2(z), titel = ort && ort.label ? ort.label : z.n;
  const weit = ort && ort.d && ort.d[t - 1] ? ort.d[t - 1] : 0, wort = t === 1 ? 'Wohnung' : 'Haus';
  $('sum').innerHTML = `<div><h1>${esc(titel)}</h1><p>${ort && ort.label ? (weit ? 'nahe ' : '') + esc(z.n) + ' · ' : ''}Lagepreis ${wort}</p></div><div class="pr"><b>${m2t(r.eurM2)} €/m²</b><small>Stand 01.01.2026</small></div><div class="more">Deinen Wert berechnen</div>`;
  $('body').innerHTML = `
  <div class="gate" id="gate">
   <span class="gate-badge">Kostenlos</span>
   <h3>Was ist deine ${t === 1 ? 'Wohnung' : 'Immobilie'} wert?</h3>
   <div class="zu-wert">
    <div class="k">Dein Marktwert</div>
    <div class="maske" aria-label="Wert nach Anmeldung sichtbar"><span aria-hidden="true">${'8'.repeat(Math.max(3, String(Math.round(o.wf * r.eurM2 / 1000)).length))}.000 €</span><i aria-hidden="true"><svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/></svg></i></div>
    <div class="rg">Mit Spanne, für ${o.wf} m², Baujahr ${o.bj}, ${o.verm ? 'vermietet' : 'frei'}</div>
   </div>
   <button class="btn p" id="freischalten">Wert kostenlos freischalten</button>
   <small class="gate-vertrauen">Nur E-Mail-Adresse, kein Passwort. Daten bleiben in der EU, jederzeit löschbar.</small>
   <p class="gate-sub">Deine Eckdaten machen den Wert genauer:</p>
   <div class="f"><div class="lb">Wohnfläche <b>${o.wf} m²</b></div><div class="row"><div class="chips">${(t === 1 ? [50, 70, 90, 120] : [100, 130, 160, 200]).map(n => chip('wf', n, n + ' m²', o.wf === n)).join('')}</div><div class="num"><input id="iwf" inputmode="numeric" value="${o.wf}" aria-label="Wohnfläche in m²"><span>m²</span></div></div></div>
   <div class="f"><div class="lb">Baujahr <b>${o.bj}</b></div><div class="row"><div class="chips">${BJC.map(([l, y]) => chip('bj', y, l, stufe(o.bj, BJS) === y)).join('')}</div><div class="num"><input id="ibj" inputmode="numeric" value="${o.bj}" aria-label="Baujahr"></div></div></div>
   <div class="f"><div class="lb">Zustand</div><div class="chips">${Object.entries(K.zustand).map(([k, v]) => chip('zu', k, v.l[0].toUpperCase() + v.l.slice(1), o.zu === k)).join('')}</div></div>
   <div class="f"><div class="lb">Ausstattung</div><div class="chips">${[['ein', 'Einfach'], ['mit', 'Mittel'], ['geh', 'Gehoben']].map(([k, l]) => chip('as', k, l, o.as === k)).join('')}</div></div>
   <div class="f"><div class="lb">Aktuell</div><div class="chips">${chip('verm', '0', 'Frei', !o.verm)}${chip('verm', '1', 'Vermietet', o.verm)}</div></div>
   <figure class="mini-bericht"><img src="/preisatlas/bericht-vorschau.webp" alt="Vorschau: Wertbericht als PDF mit Lagekarte und Luftbild" width="720" height="420" loading="lazy"></figure>
   <ul><li><b>Dein Marktwert mit Spanne</b>, berechnet für deine Angaben</li><li><b>Wertbericht als PDF</b> mit Lagekarte, Luftbild und Vergleichslagen</li><li><b>Wertentwicklung im Blick:</b> wir sagen dir Bescheid, wenn es neue Marktdaten gibt</li></ul>
  </div>
  <div class="res" aria-live="polite">
   <div class="k">Lagepreis pro m², ${wort}</div>
   <div class="v">${m2t(r.eurM2)} €/m²</div>
   <div class="rg">Spanne ${m2t(r.vonM2)} bis ${m2t(r.bisM2)} €/m² · Genauigkeit <b>${{ gut: 'gut', mittel: 'mittel', grob: 'grob' }[r.konfidenz]}</b></div>
   <div class="meta">${rt ? `<span><b>ca. ${(Math.round(rt * 10) / 10).toFixed(1).replace('.', ',')} €</b>Kaltmiete pro m²</span>` : ''}<span><b>${pct} %</b>der Kölner Lagen sind günstiger</span></div>
   <div class="scale" aria-hidden="true"><i style="left:${Math.max(1, Math.min(99, pct))}%"></i></div>
   <p class="note">Für ${t === 1 ? 'eine typische Wohnung: 70 m², Baujahr 1975' : 'ein typisches Haus: 130 m² Wohnfläche, 350 m² Grundstück, Baujahr 1975'}, normaler Zustand, frei. Deine Immobilie kann deutlich darüber oder darunter liegen.</p>
   ${weit ? `<div class="genau ${r.konfidenz}"><b>${r.konfidenz === 'grob' ? 'Grobe Schätzung' : 'Schätzung mit Nachbarlagen'}</b><p>Direkt an dieser Adresse gibt es zu wenige ${t === 1 ? 'Wohnungs' : 'Haus'}verkäufe. Gerechnet mit den nächsten Vergleichslagen (${esc(z.n)}, ca. ${(weit / 10).toFixed(1).replace('.', ',')} km entfernt) und angepasst an das Bodenpreisniveau vor Ort.</p></div>` : ''}
   ${ort && ort.mitte ? '<p class="note">Ohne Hausnummer rechnen wir mit der Mitte der Straße. Mit Hausnummer wird es genauer.</p>' : ''}
   <div class="btns"><button class="btn" id="share">Teilen</button><button class="btn" id="copy">Kopieren</button></div>
   <details class="warum"><summary>Warum liegt das unter Angebotspreisen?</summary><p>Portale zeigen meist Angebotspreise, also das, was Verkäufer verlangen. Wir rechnen mit echten, notariell beurkundeten Kaufpreisen, also mit dem, was tatsächlich gezahlt wurde. Nach Verhandlung liegt der Kaufpreis oft spürbar darunter. <a href="/preisatlas/methodik/#angebotspreise">Mehr dazu</a></p></details>
  </div>
  ${verlauf(z)}
  <div class="cta"><h3>Du willst verkaufen?</h3><p>Wir kaufen Immobilien in Köln direkt an. Ankaufsangebot in 48 Stunden, ohne Makler.</p><a class="btn" href="/ankauf/?von=atlas">Ankaufsangebot anfragen</a><p class="hinweis">${esc(INTERESSENKONFLIKT)}</p></div>
  <details><summary>So rechnen wir</summary><ol class="steps"><li>Der Lagepreis ist der Wert pro m² für ein typisches Vergleichsobjekt in dieser Lage, abgeleitet aus echten, notariell beurkundeten Kaufpreisen (Stand 01.01.2026).</li><li>Für deinen eigenen Wert passen wir ihn an Wohnfläche, Baujahr, Etage, Ausstattung, Zustand und Vermietung an. Das geht nach der kostenlosen Anmeldung.</li></ol><p class="note"><a href="/preisatlas/methodik/">Ausführlich: Methodik und Grenzen</a></p></details>
  ${fuss()}`;
}

function verlauf(z) {
  const reihe = IDX.werte[z.t][seite(z)], rechts = seite(z) === 'r';
  const W = 300, H = 84, mn = Math.min(...reihe) - 3, mx = Math.max(...reihe) + 3, n = reihe.length - 1;
  const pts = reihe.map((v, i) => [i * (W / n), H - (v - mn) / (mx - mn) * H]);
  const jahr = (reihe[n] / reihe[n - 2] - 1) * 100;
  return `<div class="trend"><h2>Preisentwicklung seit ${IDX.start}</h2><svg viewBox="0 0 ${W} ${H}" preserveAspectRatio="none" role="img" aria-label="Marktindex ${IDX.start} bis 2025"><polyline points="${pts.map(p => p.join(',')).join(' ')}" fill="none" stroke="var(--acc)" stroke-width="2.5" stroke-linejoin="round" vector-effect="non-scaling-stroke"/></svg><p>${reihe[n] - 100 >= 0 ? '+' : ''}${reihe[n] - 100} % seit ${IDX.start} · ${jahr >= 0 ? '+' : '−'}${Math.abs(jahr).toFixed(1).replace('.', ',')} % im letzten Jahr (${rechts ? 'rechtsrheinisch' : 'linksrheinisch'}, ${z.t === 1 ? 'Wohnungen' : 'Häuser'}, bis Ende 2025)</p><p class="hinweis">Marktindex für ganz ${rechts ? 'rechtsrheinisches' : 'linksrheinisches'} Köln, kein Verlauf dieser einzelnen Lage.</p></div>`;
}

/* ---------- Vormerkung fuers Konto (nur Sitzung, nur wenn Speichern geklickt wird verschickt) ---------- */
function vormerkung() {
  if (!sel) return null;
  const ll = ort && ort.ll ? ort.ll : [sel.lx, sel.ly];
  return {
    art: S.t, zone_id: String(sel.id), zone_entf: ort && ort.d ? ort.d[S.t - 1] || 0 : 0, lage_faktor: ort && ort.lf ? ort.lf[S.t - 1] : 100,
    strasse: ort && ort.strasse ? ort.strasse : '', hausnr: ort && ort.hausnr ? ort.hausnr : '',
    lon: Math.round(ll[0] * 1e5) / 1e5, lat: Math.round(ll[1] * 1e5) / 1e5,
    lage: sel.n, angaben: S.o[S.t],
  };
}
function merkeVor() { try { sessionStorage.setItem('ic_vormerkung', JSON.stringify(vormerkung())); } catch (e) { /* egal */ } }

/* ---------- Eingaben ---------- */
const body = $('body');
body.addEventListener('click', e => {
  const zb = e.target.closest('[data-z]');
  if (zb) { ort = null; waehle(Z[+zb.dataset.z], { fly: true }); nadelWeg(); return; }
  if (e.target.id === 'genau') merkeVor();
  if (e.target.id === 'share') return teilen();
  if (e.target.id === 'copy') return kopiere(e.target);
  if (e.target.id === 'save') return anmelden();
  if (e.target.id === 'pdfb') return anmelden('bericht');
  if (e.target.id === 'rechnen') return anmelden('eingeben');
  if (e.target.closest('#freischalten, .maske')) return anmelden();
  const b = e.target.closest('button[data-k]'); if (!b) return;
  const o = S.o[S.t], k = b.dataset.k, v = b.dataset.v;
  o[k] = ['verm', 'hoch', 'keller', 'zfh'].includes(k) ? v === '1' : ['wf', 'bj', 'fl'].includes(k) ? +v : v;
  zeige(); speichern(); merkeVor();
});
body.addEventListener('change', e => {
  const o = S.o[S.t], id = e.target.id;
  const zahl = (v, a, b) => Math.max(a, Math.min(b, parseInt(v, 10) || a));
  if (id === 'merk') { merken = e.target.checked; speichern(); return; }
  if (id === 'iwf') o.wf = zahl(e.target.value, 15, S.t === 1 ? 300 : 600);
  else if (id === 'ibj') o.bj = zahl(e.target.value, 1850, 2026);
  else if (id === 'ifl') o.fl = zahl(e.target.value, 80, 3000);
  else if (id === 'sgl') o.gl = +e.target.value;
  else if (id === 'swa') o.wa = +e.target.value;
  else return;
  zeige(); speichern(); merkeVor();
});
body.addEventListener('toggle', e => { if (e.target.id === 'det') { S.det = e.target.open; speichern(); } }, true);

function artWechsel(t) {
  if (S.t === t) return;
  S.t = t; zonenMalen();
  if (sel) {
    const pt = ort && ort.ll ? ort.ll : [sel.lx, sel.ly];
    let z = ort && ort.zz ? Z[ort.zz[t - 1]] : zoneAn(pt, t);
    if (!z) z = naechste(pt, t);
    waehle(z);
  } else zeige();
  speichern();
}
$('tE').onclick = () => artWechsel(1); $('tH').onclick = () => artWechsel(2);
const sheet = $('sheet');
const blatt = f => {
  if (innerWidth >= 900) return;
  // 'halb': nach Adresswahl, Karte mit Haus bleibt oben sichtbar, Wert und Knopf darunter
  if (f === 'halb') { sheet.classList.remove('open'); sheet.classList.add('halb'); return; }
  const auf = f ?? (sheet.classList.contains('halb') || !sheet.classList.contains('open'));
  sheet.classList.remove('halb'); sheet.classList.toggle('open', auf);
};
$('grip').onclick = () => blatt(); $('sum').onclick = () => blatt();
// halb offen: wer im Blatt scrollt, will mehr sehen → ganz öffnen
sheet.addEventListener('scroll', () => { if (sheet.classList.contains('halb')) blatt(true); }, { capture: true, passive: true });
const peek = () => { const h = $('sum').offsetHeight + 22; sheet.style.setProperty('--peek', h + 'px'); document.documentElement.style.setProperty('--peek', h + 'px'); };
new ResizeObserver(peek).observe($('sum'));

/* ---------- Teilen ---------- */
function ergebnisText() {
  if (!mitKonto()) { const r = lagepreis(sel); return `${sel.n}: Lagepreis ${S.t === 1 ? 'Wohnung' : 'Haus'} ca. ${m2t(r.eurM2)} €/m² (Stand 01.01.2026). Was ist deine wert? Preisatlas Köln: immocousins.de/preisatlas`; }
  const z = sel, r = rechne(z), o = S.o[S.t];
  return `${z.n}: ${S.t === 1 ? 'Wohnung' : 'Haus'} ${o.wf} m², Baujahr ${o.bj}, ${o.verm ? 'vermietet' : 'frei'} – geschätzt ${eur(r.wert)} (${m2t(r.eurM2)} €/m²). Preisatlas Köln: immocousins.de/preisatlas`;
}
async function kopiere(b) {
  const vorher = b.textContent;
  try { await navigator.clipboard.writeText(ergebnisText() + '\n' + teilLink()); b.textContent = 'Kopiert'; } catch (e) { b.textContent = 'Kopieren nicht möglich'; }
  setTimeout(() => { b.textContent = vorher; }, 1800);
}
/** Geteilter Link enthaelt Lage und Eckdaten, nie die Adresse. */
function teilLink() {
  const o = S.o[S.t];
  const s = [S.t, sel.id, o.wf, o.bj, o.zu, o.verm ? 1 : 0].join('.');
  return `${location.origin}/preisatlas/koeln/?s=${encodeURIComponent(s)}`;
}
let bildBlob = null;
$('cpy').onclick = e => kopiere(e.target);
$('mx').onclick = () => schliesse('modal');
$('madr').onchange = () => teilen(true);
$('snd').onclick = async () => {
  const datei = bildBlob && new File([bildBlob], 'preisatlas-koeln.png', { type: 'image/png' });
  if (datei && navigator.canShare && navigator.canShare({ files: [datei] })) {
    try { await navigator.share({ files: [datei], text: ergebnisText() }); return; } catch (e) { if (e.name === 'AbortError') return; }
  }
  if (navigator.share) { try { await navigator.share({ title: 'Preisatlas Köln', text: ergebnisText(), url: teilLink() }); return; } catch (e) { return; } }
  kopiere($('cpy'));
};
for (const id of ['modal', 'login']) $(id).addEventListener('click', e => { if (e.target.id === id) schliesse(id); });
document.addEventListener('keydown', e => { if (e.key === 'Escape') { schliesse('modal'); schliesse('login'); } });
let fokusVorher = null;
function oeffne(id, fokus) { fokusVorher = document.activeElement; $(id).classList.add('on'); (fokus || $(id).querySelector('button')).focus(); }
function schliesse(id) { if (!$(id).classList.contains('on')) return; $(id).classList.remove('on'); if (fokusVorher) fokusVorher.focus(); }

async function teilen(nurNeuZeichnen) {
  await document.fonts.ready;
  const z = sel, r = rechne(z), o = S.o[S.t], pct = prozent(z), mitAdresse = $('madr').checked && ort && ort.label;
  const c = document.createElement('canvas'); c.width = 1080; c.height = 1920; const x = c.getContext('2d');
  x.fillStyle = '#fff'; x.fillRect(0, 0, 1080, 1920);
  const g = x.createLinearGradient(0, 0, 1080, 0); RAMP.forEach((col, i) => g.addColorStop(i / 6, col)); x.fillStyle = g; x.fillRect(0, 0, 1080, 28);
  const F = (w, s) => `${w} ${s}px "DM Sans", sans-serif`;
  const nurLage = !mitKonto(), lp = nurLage ? lagepreis(z) : null;
  let y = 230; x.fillStyle = '#5d6672'; x.font = F(500, 44); x.fillText(nurLage ? (S.t === 1 ? 'Wohnungen in' : 'Häuser in') : S.t === 1 ? 'Meine Wohnung in' : 'Mein Haus in', 90, y);
  x.fillStyle = '#12161b'; x.font = F(700, 92); y = umbruch(x, mitAdresse ? ort.label : z.n, 90, y + 105, 900, 100);
  if (mitAdresse) { x.fillStyle = '#5d6672'; x.font = F(500, 44); y += 70; x.fillText('Köln-' + z.n, 90, y); }
  y += 190; x.fillStyle = '#12161b'; x.font = F(700, 160); x.fillText(nurLage ? m2t(lp.eurM2) + ' €/m²' : eur(r.wert), 82, y);
  y += 80; x.fillStyle = '#5d6672'; x.font = F(500, 44); x.fillText(nurLage ? 'Lagepreis · Stand 01.01.2026' : `${m2t(r.eurM2)} €/m² · ${o.wf} m² · Bj. ${o.bj} · ${o.verm ? 'vermietet' : 'bezugsfrei'}`, 90, y);
  const zs = Z.filter(q => q.t === S.t); let bb = [180, 90, -180, -90];
  for (const q of zs) { const e = bboxVon(q.g); bb = [Math.min(bb[0], e[0]), Math.min(bb[1], e[1]), Math.max(bb[2], e[2]), Math.max(bb[3], e[3])]; }
  const k = 0.63, mw = 900, mh = 1540 - (y + 70), sc = Math.min(mw / ((bb[2] - bb[0]) * k), mh / (bb[3] - bb[1])), ox = 90 + (mw - (bb[2] - bb[0]) * k * sc) / 2, oy = y + 70;
  const P = ([lo, la]) => [ox + (lo - bb[0]) * k * sc, oy + (bb[3] - la) * sc];
  for (const q of zs) {
    x.beginPath();
    for (const p of q.g.coordinates) for (const ring of p) { ring.forEach((cc, i) => { const [X, Y] = P(cc); if (i) x.lineTo(X, Y); else x.moveTo(X, Y); }); x.closePath(); }
    x.fillStyle = q === z ? '#12161b' : RAMP[q.c]; x.globalAlpha = q === z ? 1 : 0.9; x.fill('evenodd'); x.globalAlpha = 1; x.strokeStyle = '#fff'; x.lineWidth = 2; x.stroke();
  }
  if (mitAdresse) { const pp = P(ort.ll); x.fillStyle = '#12161b'; x.beginPath(); x.arc(pp[0], pp[1], 16, 0, 7); x.fill(); x.fillStyle = '#fff'; x.beginPath(); x.arc(pp[0], pp[1], 6, 0, 7); x.fill(); }
  y = oy + mh + 90; x.font = F(600, 46); x.fillStyle = '#12161b'; x.fillText(`Teurer als ${pct} % der Kölner Lagen`, 90, y);
  x.fillStyle = '#12161b'; x.fillRect(0, 1700, 1080, 220); x.fillStyle = '#fff'; x.font = F(700, 54); x.fillText('Preisatlas Köln', 90, 1795);
  x.font = F(500, 38); x.fillStyle = 'rgba(255,255,255,.75)'; x.fillText('immocousins.de/preisatlas   @immo.cousins', 90, 1858);
  $('shot').src = c.toDataURL('image/png');
  c.toBlob(b => { bildBlob = b; }, 'image/png');
  $('madr').disabled = !(ort && ort.label);
  if (!nurNeuZeichnen) oeffne('modal', $('snd'));
}
function umbruch(x, t, X, Y, W, L) { const w = t.split(' '); let l = '', y = Y; for (const s of w) { const tt = l ? l + ' ' + s : s; if (x.measureText(tt).width > W && l) { x.fillText(l, X, y); l = s; y += L; } else l = tt; } x.fillText(l, X, y); return y; }

/* ---------- Speichern = Anmeldung ---------- */
const eingabeZiel = vm => '/konto/neu/' + (vm.strasse && vm.hausnr ? '#a=' + encodeURIComponent(schoen(vm.strasse) + ' ' + vm.hausnr) + '&t=' + vm.art : '#t=' + vm.art);
let formular = null;
async function anmelden(ziel) {
  const vm = vormerkung(); if (!vm) return;
  const mitBericht = ziel === 'bericht';
  /* Schon angemeldet: direkt anlegen, ohne Formular */
  let angemeldet = false; try { angemeldet = sessionStorage.getItem('ic_konto') === '1'; } catch (e) { /* egal */ }
  const me = angemeldet ? await api('/api/me') : { ok: false };
  if (me.ok && ziel === 'eingeben') { location.href = eingabeZiel(vm); return; }
  if (me.ok) {
    const r = await api('/api/immobilien', vm);
    if (r.ok) { location.href = mitBericht ? '/konto/bericht/?id=' + r.id : '/konto/immobilie/?id=' + r.id + '&neu=1'; return; }
  }
  formular = anmeldeFormular($('loginform'), ziel === 'eingeben'
    ? { vormerkung: { ...vm, ziel: 'eingeben' }, titel: 'Deinen Wert berechnen', text: 'Kostenlos. Wir schicken dir einen Anmeldelink und einen Code. Danach gibst du Wohnfläche, Baujahr und Zustand ein. Kein Passwort.' }
    : mitBericht
      ? { vormerkung: { ...vm, ziel: 'bericht' }, titel: 'Wertbericht als PDF', text: 'Kostenlos. Wir schicken dir einen Anmeldelink, danach lädst du den Bericht herunter. Kein Passwort.' }
      : { vormerkung: vm, titel: 'Deinen Wert freischalten', text: 'Kostenlos. Wir schicken dir einen Link und einen Code. Danach siehst du deinen Wert und kannst den PDF-Bericht laden. Kein Passwort.' });
  oeffne('login'); formular.fokus();
}
$('lx').onclick = () => schliesse('login');

/* ---------- Suche ---------- */
let ai = -1, items = [];
const q = $('q');
function vorschlagen() {
  const text = q.value.trim(); $('qx').style.display = text ? 'block' : 'none';
  const { liste, nachladen } = suche.vorschlaege(text, { plz: PLZ, zonen: Z, art: S.t, preis: z => m2t(z.s) + ' €/m²' });
  items = liste; ai = -1; liste_zeigen();
  if (nachladen) nachladen.then(() => { if (q.value.trim() === text) vorschlagen(); });
}
function liste_zeigen() {
  const s = $('sug');
  if (!items.length) { s.style.display = 'none'; q.setAttribute('aria-expanded', 'false'); return; }
  s.innerHTML = items.map((it, i) => `<button role="option" data-i="${i}" class="${i === ai ? 'on' : ''}" aria-selected="${i === ai}"><i>${it.ty === 'plz' ? 'PLZ' : it.ty === 'zone' ? '◐' : '⌂'}</i><span><b>${esc(it.label)}</b><small>${esc(it.sub)}</small></span></button>`).join('');
  s.style.display = 'block'; q.setAttribute('aria-expanded', 'true');
}
async function nimm(it) {
  if (!it || it.ty === 'wait') return;
  $('sug').style.display = 'none';
  if (it.ty === 'adr') {
    ort = ortAusAdresse(it.label, it.a, it.st.name);
    q.value = it.label; nadel(ort.ll); waehle(Z[it.a[S.t + 2]]); blatt('halb'); fliege({ center: ort.ll, zoom: 17, duration: 1300 }); q.blur();
  } else if (it.ty === 'str') {
    const st = it.st, [dx, dy, e, h, de, dh] = st.mitte, bb = st.bb;
    q.value = it.label + ' '; q.focus();
    if (map) map.fitBounds([lonlat(bb[0], bb[1]), lonlat(bb[2], bb[3])], { padding: rand(), maxZoom: 16, duration: 900 });
    ort = { label: it.label, strasse: st.name, hausnr: '', ll: lonlat(dx, dy), zz: [e, h], d: [de, dh], lf: [st.mitte[6], st.mitte[7]], mitte: true };
    nadel(ort.ll); waehle(Z[S.t === 1 ? e : h]);
    suche.nummern(st).then(() => vorschlagen());
  } else if (it.ty === 'plz') {
    q.value = it.label; const z = zoneAn(it.ll, S.t) || naechste(it.ll, S.t);
    ort = { label: 'PLZ ' + it.label, ll: it.ll }; nadelWeg(); waehle(z); fliege({ center: it.ll, zoom: 14, duration: 1000 }); q.blur();
  } else if (it.ty === 'zone') {
    q.value = it.label; ort = null; nadelWeg(); waehle(it.z, { fly: true }); q.blur();
  }
}
q.addEventListener('focus', () => { suche.lade().then(() => { if (q.value.trim().length >= 2) vorschlagen(); }); });
q.addEventListener('input', vorschlagen);
q.addEventListener('keydown', e => {
  if (e.key === 'ArrowDown') { ai = Math.min(items.length - 1, ai + 1); liste_zeigen(); e.preventDefault(); }
  else if (e.key === 'ArrowUp') { ai = Math.max(0, ai - 1); liste_zeigen(); e.preventDefault(); }
  else if (e.key === 'Enter') { nimm(items[ai < 0 ? 0 : ai]); e.preventDefault(); }
  else if (e.key === 'Escape') $('sug').style.display = 'none';
});
$('sug').addEventListener('mousedown', e => e.preventDefault());
$('sug').addEventListener('click', e => { const b = e.target.closest('[data-i]'); if (b) nimm(items[+b.dataset.i]); });
$('qx').onclick = () => { q.value = ''; ort = null; nadelWeg(); vorschlagen(); waehle(null); q.focus(); };
document.addEventListener('click', e => { if (!e.target.closest('.sbox')) $('sug').style.display = 'none'; });

/* ---------- Start ---------- */
function karteStarten() {
  if (typeof maplibregl === 'undefined') return Promise.resolve(false);
  try {
    maplibregl.setWorkerUrl('/vendor/maplibre/5.6.0/maplibre-gl-csp-worker.js');
    maplibregl.addProtocol('ick', kachel);
    map = new maplibregl.Map({ container: 'map', style, center: [6.958, 50.94], zoom: innerWidth < 600 ? 10.4 : 11, minZoom: 9.8, maxZoom: 18, maxBounds: [[6.6, 50.74], [7.35, 51.16]], attributionControl: { compact: true }, dragRotate: false, pitchWithRotate: false });
  } catch (e) {
    map = null; return Promise.resolve(false);
  }
  map.touchZoomRotate.disableRotation();
  map.addControl(new maplibregl.NavigationControl({ showCompass: false }), 'bottom-right');
  map.on('click', 'zf', e => {
    const f = e.features[0]; if (!f) return;
    const ll = [e.lngLat.lng, e.lngLat.lat]; ort = { label: '', ll }; nadel(ll); waehle(Z[f.properties.i]); q.value = ''; $('qx').style.display = 'none';
  });
  map.on('mouseenter', 'zf', () => { map.getCanvas().style.cursor = 'pointer'; });
  map.on('mouseleave', 'zf', () => { map.getCanvas().style.cursor = ''; });
  return new Promise(r => { map.on('load', () => r(true)); map.on('error', e => { if (e && e.error && /webgl/i.test(String(e.error.message))) r(false); }); });
}

async function start() {
  const kartePromise = karteStarten();
  const [zf, orte, koeff, idx] = await Promise.all(['zonen.json', 'orte.json', 'koeff.json', 'index.json'].map(f => holeJSON(BASIS + f)));
  if (!zf || !koeff || !idx) { $('load').remove(); $('sum').innerHTML = '<div><h1>Daten konnten nicht geladen werden</h1><p>Bitte Seite neu laden.</p></div>'; return; }
  K = koeff; IDX = idx; PLZ = orte ? orte.plz : {};
  vorbereiten(zf);
  // Text und Suche sofort zeigen, nicht erst wenn die Karte fertig ist (langsames Netz)
  zeige(); peek();
  karteOk = await Promise.race([kartePromise, new Promise(r => setTimeout(() => r(!!map), 8000))]);
  $('load').remove();
  if (!map || !karteOk) {
    const n = document.createElement('div'); n.className = 'nokarte';
    n.textContent = 'Die Karte kann in diesem Browser nicht angezeigt werden. Suche und Rechner funktionieren trotzdem.';
    document.body.appendChild(n); setTimeout(() => n.remove(), 6000);
  }
  zonenMalen();
  if (sel && map && map.getLayer('zsel')) map.setFilter('zsel', ['==', ['get', 'i'], sel.i]);
  await einstiegAusLink();
  peek();
}

/** #a=Strasse Nr, #z=Zonennummer (auch alt: #z1234), ?s=geteiltes Ergebnis, ?q=... Suchfeld fokussieren */
async function einstiegAusLink() {
  const p = new URLSearchParams(location.search);
  const h = decodeURIComponent(location.hash.slice(1));
  const s = p.get('s');
  if (s) {
    const [t, id, wf, bj, zu, verm] = s.split('.');
    const z = Z.find(x => String(x.id) === id && x.t === +t);
    if (z) {
      S.t = z.t; Object.assign(S.o[z.t], { wf: +wf || S.o[z.t].wf, bj: +bj || S.o[z.t].bj, zu: ['u', 'n', 'm'].includes(zu) ? zu : 'n', verm: verm === '1' });
      zonenMalen(); waehle(z, { fly: true }); return;
    }
  }
  const zm = h.match(/^z=?(\d+)$/);
  if (zm) {
    const z = Z.find(x => String(x.id) === zm[1]);
    if (z) { if (z.t !== S.t) { S.t = z.t; zonenMalen(); } waehle(z, { fly: true }); return; }
  }
  if (h.startsWith('a=')) {
    const t = await suche.finde(h.slice(2));
    if (t) { q.value = t.label; return nimm({ ty: 'adr', ...t }); }
  }
  zeige();
  if (p.has('q') && innerWidth < 900) setTimeout(() => q.focus(), 300);
  else if (p.has('q')) q.focus();
}

start();
