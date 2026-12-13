/**
 * Wertbericht (Marktwerteinschaetzung) als druckbares A4-Dokument, 6 Seiten.
 * Alles wird im Browser gerechnet und gezeichnet; das PDF entsteht ueber den
 * Druckdialog. Keine Daten an Dritte. Karten aus den eigenen Kacheln.
 */
import { api } from '/shared/anmeldung.js';
import { bewerte, verteilung, rang, miete, standardwert, rueckrechnung, lageVonImmobilie } from '/shared/wert.js';
import { schoen } from '/shared/suche.js';
import { HAFTUNG, INTERESSENKONFLIKT, MIETHINWEIS, DETAILS, MODERNISIERT } from '/shared/texte.js';

const BASIS = '/daten/koeln/2026.1/';
const KACHELN = '/karten/koeln/v1/';
const $ = id => document.getElementById(id);
const main = $('inhalt');
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const fmt = n => Math.round(n).toLocaleString('de-DE');
const eur = n => fmt(n) + ' €';
const tsd = n => (n >= 1e6 ? (n / 1e6).toFixed(2).replace('.', ',') + ' Mio. €' : fmt(Math.round(n / 1000)) + 'K €');
const pz = (v, d = 1) => (v >= 0 ? '+' : '−') + Math.abs(v).toFixed(d).replace('.', ',') + ' %';
const holeJSON = u => fetch(u).then(r => (r.ok ? r.json() : null)).catch(() => null);
const KX = 111320 * Math.cos(50.94 * Math.PI / 180);
const abst = (a, b) => Math.hypot((a[0] - b[0]) * KX, (a[1] - b[1]) * 110540);
const meter = d => (d < 1000 ? Math.round(d / 10) * 10 + ' m' : (d / 1000).toFixed(1).replace('.', ',') + ' km');
const RAMP = ['#fff1a8', '#fdd384', '#f8ac6c', '#ee8059', '#d85559', '#b03a63', '#6f2a62'];
const ACC = '#0c5c56';

/* ---------- Icons (eigene, schlicht) ---------- */
const I = {
  haus: '<path d="M3 11 12 4l9 7v9h-6v-6H9v6H3z"/>',
  whg: '<path d="M5 21V4h14v17M9 8h2M13 8h2M9 12h2M13 12h2M10 21v-4h4v4"/>',
  pin: '<path d="M12 21s7-6.5 7-12a7 7 0 1 0-14 0c0 5.5 7 12 7 12z"/><circle cx="12" cy="9" r="2.5"/>',
  flaeche: '<path d="M4 9V4h5M15 4h5v5M20 15v5h-5M9 20H4v-5"/>',
  jahr: '<rect x="4" y="5" width="16" height="15" rx="2"/><path d="M4 10h16M9 3v4M15 3v4"/>',
  etage: '<path d="M4 20h5v-5h5v-5h5V5"/>',
  zustand: '<path d="M14 6l4 4-9 9H5v-4z"/>',
  stern: '<path d="m12 4 2.4 5 5.4.6-4 3.7 1.1 5.3L12 16l-4.9 2.6 1.1-5.3-4-3.7 5.4-.6z"/>',
  schluessel: '<circle cx="8" cy="15" r="4"/><path d="m11 12 8-8M16 7l2 2"/>',
  grund: '<path d="M3 19h18M5 19l4-9 4 5 3-4 3 8"/>',
  keller: '<path d="M4 10h16v10H4zM4 10l8-6 8 6M9 14h6"/>',
  wohnungen: '<path d="M4 21V7l8-4 8 4v14M9 21v-5h6v5M8 10h2M14 10h2"/>',
  bahn: '<rect x="6" y="3" width="12" height="14" rx="3"/><path d="M6 11h12M9 20l-2 2M15 20l2 2M9 14h.01M15 14h.01"/>',
  tram: '<rect x="6" y="5" width="12" height="12" rx="2"/><path d="M9 2h6M12 2v3M6 11h12M9 20l-2 2M15 20l2 2"/>',
  bus: '<rect x="5" y="4" width="14" height="13" rx="2"/><path d="M5 10h14M8 20v-3M16 20v-3M8 14h.01M16 14h.01"/>',
};
const ic = (n, s = 16) => `<svg class="ic" width="${s}" height="${s}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${I[n]}</svg>`;
const sterne = (n, von = 3) => `<span class="stufen" aria-hidden="true">${Array.from({ length: von }, (_, i) => `<i${i < n ? ' class="an"' : ''}></i>`).join('')}</span>`;

/* ---------- Nahversorgung ---------- */
const KAT = [
  ['einkaufen', 'Einkaufen', '#d6409f'], ['bildung', 'Bildung', '#6e56cf'], ['freizeit', 'Freizeit', '#30a46c'],
  ['gastronomie', 'Gastronomie', '#e5850b'], ['gesundheit', 'Gesundheit', '#e5484d'],
];
const NAME = {
  playground: 'Spielplatz', park: 'Park', sports_centre: 'Sportanlage', fitness_centre: 'Fitnessstudio', swimming_pool: 'Schwimmbad', stadium: 'Stadion',
  theatre: 'Theater', cinema: 'Kino', museum: 'Museum', supermarket: 'Supermarkt', convenience: 'Kiosk/Laden', bakery: 'Bäckerei', butcher: 'Metzgerei',
  greengrocer: 'Obst und Gemüse', marketplace: 'Wochenmarkt', department_store: 'Kaufhaus', mall: 'Einkaufszentrum', chemist: 'Drogerie',
  kindergarten: 'Kita', school: 'Schule', university: 'Hochschule', college: 'Weiterbildung', library: 'Bücherei', music_school: 'Musikschule',
  restaurant: 'Restaurant', cafe: 'Café', pub: 'Kneipe', bar: 'Bar', biergarten: 'Biergarten', ice_cream: 'Eiscafé', fast_food: 'Imbiss',
  doctors: 'Arztpraxis', pharmacy: 'Apotheke', dentist: 'Zahnarzt', hospital: 'Krankenhaus', clinic: 'Klinik',
};
function naechste(punkt, liste, n) {
  return liste.map(p => ({ name: p[0] || NAME[p[3]] || '', ll: [p[1], p[2]], art: p[3], d: abst(punkt, [p[1], p[2]]) }))
    .sort((a, b) => a.d - b.d).slice(0, n);
}
function note(punkt, liste, q) {
  let roh = 0;
  for (const p of liste) { const d = abst(punkt, [p[1], p[2]]); if (d < 1500) roh += Math.exp(-d / 500); }
  let i = 0; while (i < q.length - 1 && roh > q[i + 1]) i++;
  const anteil = i >= q.length - 1 ? 1 : (i + (q[i + 1] > q[i] ? (roh - q[i]) / (q[i + 1] - q[i]) : 0)) / (q.length - 1);
  return Math.round((1 + 4 * Math.max(0, Math.min(1, anteil))) * 10) / 10;
}
/** Note 1-5 als Balken mit Zahl (eigener Stil statt Kreisdiagramm). */
const balken = (n, name) => `<div class="note"><span class="note-n">${n.toFixed(1).replace('.', ',')}</span><div class="note-r"><b>${esc(name)}</b><div class="note-b"><i style="width:${(n / 5 * 100).toFixed(0)}%;background:${ringFarbe(n)}"></i></div></div></div>`;
const ringFarbe = n => (n >= 3.5 ? '#30a46c' : n >= 2.5 ? '#e5a50b' : '#e5484d');
function ring(n, gross = 58) {
  const r = gross / 2 - 5, u = 2 * Math.PI * r, a = u * (n / 5);
  return `<svg class="ring" width="${gross}" height="${gross}" viewBox="0 0 ${gross} ${gross}" aria-label="Note ${String(n).replace('.', ',')} von 5"><circle cx="${gross / 2}" cy="${gross / 2}" r="${r}" fill="#fff" stroke="#e6e8eb" stroke-width="4"/><circle cx="${gross / 2}" cy="${gross / 2}" r="${r}" fill="none" stroke="${ringFarbe(n)}" stroke-width="4" stroke-linecap="round" stroke-dasharray="${a} ${u}" transform="rotate(-90 ${gross / 2} ${gross / 2})"/><text x="50%" y="50%" dy=".35em" text-anchor="middle" font-size="${gross * 0.3}" font-weight="600" fill="#1d2630">${n.toFixed(1).replace('.', ',')}</text></svg>`;
}

/* ---------- Kartenbilder (eigene Kacheln, wird als Bild eingebettet) ---------- */
async function kachel(p) {
  const m = p.url.match(/^ick:\/\/(\d+)\/(\d+)\/(\d+)$/);
  if (!m) return { data: new ArrayBuffer(0) };
  try {
    const r = await fetch(`${KACHELN}${m[1]}/${m[2]}/${m[3]}.pbf.gz`, { signal: p.signal });
    if (!r.ok) return { data: new ArrayBuffer(0) };
    const b = new Uint8Array(await r.arrayBuffer());
    if (b[0] === 0x1f && b[1] === 0x8b) return { data: await new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer() };
    return { data: b.buffer };
  } catch (e) { return { data: new ArrayBuffer(0) }; }
}
const PARK = ['park', 'forest', 'wood', 'grass', 'cemetery', 'garden', 'nature_reserve', 'golf_course', 'meadow', 'recreation_ground', 'allotments', 'village_green', 'playground', 'scrub'];
function stil(zonen, mitBeschriftung) {
  return {
    version: 8, glyphs: location.origin + '/karten/schrift/{fontstack}/{range}.pbf',
    sources: {
      b: { type: 'vector', tiles: ['ick://{z}/{x}/{y}'], minzoom: 10, maxzoom: 15, bounds: [6.76, 50.82, 7.17, 51.09] },
      z: { type: 'geojson', data: zonen || { type: 'FeatureCollection', features: [] } },
    },
    layers: [
      { id: 'bg', type: 'background', paint: { 'background-color': '#f6f6f4' } },
      { id: 'green', type: 'fill', source: 'b', 'source-layer': 'landuse', filter: ['in', ['get', 'kind'], ['literal', PARK]], paint: { 'fill-color': '#e7eee0' } },
      { id: 'water', type: 'fill', source: 'b', 'source-layer': 'water', filter: ['==', ['geometry-type'], 'Polygon'], paint: { 'fill-color': '#d5e3eb' } },
      { id: 'zf', type: 'fill', source: 'z', paint: { 'fill-color': ['get', 'col'], 'fill-opacity': ['get', 'op'] } },
      { id: 'rc', type: 'line', source: 'b', 'source-layer': 'roads', filter: ['in', ['get', 'kind'], ['literal', ['highway', 'major_road', 'minor_road']]], layout: { 'line-cap': 'round', 'line-join': 'round' }, paint: { 'line-color': '#e2e2de', 'line-width': ['interpolate', ['exponential', 1.6], ['zoom'], 11, 1, 14, 5, 17, 20] } },
      { id: 'rd', type: 'line', source: 'b', 'source-layer': 'roads', filter: ['in', ['get', 'kind'], ['literal', ['highway', 'major_road', 'minor_road']]], layout: { 'line-cap': 'round', 'line-join': 'round' }, paint: { 'line-color': '#ffffff', 'line-width': ['interpolate', ['exponential', 1.6], ['zoom'], 11, 0.5, 14, 3.4, 17, 17] } },
      { id: 'rail', type: 'line', source: 'b', 'source-layer': 'roads', filter: ['==', ['get', 'kind'], 'rail'], minzoom: 11, paint: { 'line-color': '#c4c4bf', 'line-width': 1, 'line-dasharray': [3, 2] } },
      { id: 'bld', type: 'fill', source: 'b', 'source-layer': 'buildings', minzoom: 13, paint: { 'fill-color': zonen ? 'rgba(255,255,255,.38)' : '#e4e4e0', 'fill-outline-color': zonen ? 'rgba(80,70,60,.18)' : '#d4d4cf' } },
      { id: 'zl', type: 'line', source: 'z', paint: { 'line-color': ['get', 'rand'], 'line-width': ['get', 'rb'] } },
      ...(mitBeschriftung ? [
        { id: 'rlab', type: 'symbol', source: 'b', 'source-layer': 'roads', minzoom: 14, filter: ['has', 'name'], layout: { 'symbol-placement': 'line', 'text-field': ['get', 'name'], 'text-font': ['noto-regular'], 'text-size': 10.5, 'text-max-angle': 30 }, paint: { 'text-color': '#8d8d88', 'text-halo-color': '#fff', 'text-halo-width': 1.2 } },
        { id: 'plab', type: 'symbol', source: 'b', 'source-layer': 'places', filter: ['in', ['get', 'kind'], ['literal', ['neighbourhood', 'locality', 'suburb', 'macrohood']]], layout: { 'text-field': ['upcase', ['get', 'name']], 'text-font': ['noto-medium'], 'text-size': 11, 'text-letter-spacing': 0.12, 'text-padding': 8 }, paint: { 'text-color': '#8a8a85', 'text-halo-color': 'rgba(255,255,255,.9)', 'text-halo-width': 1.4 } },
      ] : []),
    ],
  };
}
let mlFehler = false, mlBereit = false;
/** Rendert eine Karte w x h (CSS-px) und gibt {bild, xy(ll)} zurueck oder null. */
async function kartenbild({ w, h, center, zoom, bounds, zonen, beschriftung = true }) {
  if (mlFehler || !window.maplibregl) return null;
  if (!mlBereit) { maplibregl.setWorkerUrl('/vendor/maplibre/5.6.0/maplibre-gl-csp-worker.js'); maplibregl.addProtocol('ick', kachel); mlBereit = true; }
  const box = document.createElement('div');
  box.style.cssText = `position:fixed;left:-${w + 200}px;top:0;width:${w}px;height:${h}px`;
  document.body.appendChild(box);
  let map;
  try {
    map = new maplibregl.Map({ container: box, style: stil(zonen, beschriftung), center, zoom, interactive: false, attributionControl: false, preserveDrawingBuffer: true, pixelRatio: 2, fadeDuration: 0, maxZoom: 18 });
    if (bounds) map.fitBounds(bounds, { padding: 40, duration: 0, maxZoom: 16 });
    await new Promise((ok, nein) => { const t = setTimeout(() => nein(new Error('Zeit')), 20000); map.once('idle', () => { clearTimeout(t); ok(); }); map.once('error', e => { if (String(e && e.error && e.error.message).includes('WebGL')) { clearTimeout(t); nein(e.error); } }); });
    const bild = map.getCanvas().toDataURL('image/jpeg', 0.9);
    const xy = ll => { const p = map.project(ll); return [p.x / w * 100, p.y / h * 100]; };
    const ergebnis = { bild, xy: ll => xy(ll) };
    const cache = new Map();
    ergebnis.xy = ll => { const k = ll.join(','); if (!cache.has(k)) cache.set(k, xy(ll)); return cache.get(k); };
    ergebnis.fertig = () => { map.remove(); box.remove(); };
    return ergebnis;
  } catch (e) {
    mlFehler = true;
    try { map && map.remove(); } catch (x) { /* egal */ }
    box.remove();
    return null;
  }
}
const nadel = (xy, gross) => `<span class="nadel${gross ? ' g' : ''}" style="left:${xy[0]}%;top:${xy[1]}%">${ic('haus', gross ? 18 : 15)}</span>`;
const nummer = (xy, n, farbe) => `<span class="nr" style="left:${xy[0]}%;top:${xy[1]}%;background:${farbe}">${n}</span>`;
const imBild = xy => xy[0] > 1 && xy[0] < 99 && xy[1] > 1 && xy[1] < 99;

/* ---------- Seite ---------- */
export async function bericht() {
  const id = new URLSearchParams(location.search).get('id') || '';
  const [r, K, IDX, ZW, zonen, NV] = await Promise.all([
    api('/api/immobilien/' + encodeURIComponent(id)),
    ...['koeff.json', 'index.json', 'zonenwerte.json', 'zonen.json', 'nahversorgung.json'].map(f => holeJSON(BASIS + f)),
  ]);
  if (r.status === 401) { try { sessionStorage.removeItem('ic_konto'); } catch (e) { /* egal */ } location.replace('/konto/anmelden/'); return; }
  if (r.status === 404 || !r.ok) { main.innerHTML = `<section class="blatt"><h1 class="h1">${r.status === 404 ? 'Nicht gefunden' : 'Das hat nicht geklappt'}</h1><p><a href="/konto/">Zur Übersicht</a></p></section>`; return; }
  try { sessionStorage.setItem('ic_konto', '1'); } catch (e) { /* egal */ }

  const p = r.immobilie, s = r.schnappschuesse, letzt = s[s.length - 1], o = p.angaben, t = p.art;
  const z = ZW.find(q => String(q.id) === String(p.zone_id) && q.t === t);
  const b = bewerte(z, o, K, lageVonImmobilie(p, z, ZW, K));
  const werte = verteilung(ZW, t, K), med = werte[Math.floor(werte.length / 2)];
  const pct = rang(z, werte, K);
  const heute = new Date();
  const datumLang = heute.toLocaleDateString('de-DE', { day: 'numeric', month: 'long', year: 'numeric' });
  const datumKurz = heute.toLocaleDateString('de-DE');
  const nr = 'IC-' + String(p.id).replace(/[^a-z0-9]/gi, '').slice(0, 8).toUpperCase();
  const ll = [p.lon, p.lat];
  const adresse = [schoen(p.strasse || ''), p.hausnr].filter(Boolean).join(' ');
  const titel = p.bezeichnung || adresse;
  const artText = t === 1 ? 'Wohnung' : (o.zfh ? 'Zweifamilienhaus' : 'Einfamilienhaus');
  $('zurueck').href = '/konto/immobilie/?id=' + encodeURIComponent(p.id);
  document.title = `Wertreport ${titel} ${datumKurz}`;
  main.innerHTML = '<p class="laden">Karten werden gezeichnet …</p>';

  /* Kennzahlen */
  const konfidenz = { gut: 'Gut', mittel: 'Mittel', grob: 'Gering' }[b.konfidenz];
  const rt = t === 1 ? miete(z, med, K) : null;
  const marktmiete = rt ? Math.round(rt * o.wf / 10) * 10 : null;
  const mf = b.faktoren.find(f => f.name.startsWith('Miete '));
  const mietSatz = o.verm && p.kaltmiete && marktmiete ? (() => {
    const abw = (p.kaltmiete / marktmiete - 1) * 100;
    const lageText = Math.abs(abw) < 10 ? 'liegt im üblichen Rahmen der Marktmiete' : `liegt ${Math.abs(abw).toFixed(0)} % ${abw < 0 ? 'unter' : 'über'} der Marktmiete`;
    const wirkung = mf ? ` Im Marktwert ist das mit ${mf.faktor < 1 ? '−' : '+'}${Math.abs((mf.faktor - 1) * 100).toFixed(0)} % eingerechnet${mf.faktor < 1 ? ', weil eine niedrige Miete nur schrittweise angehoben werden darf (höchstens 15 % in drei Jahren)' : ''}.` : '';
    return `<p class="lesen">Deine Kaltmiete von ${eur(p.kaltmiete)} ${lageText}.${wirkung}</p>`;
  })() : '';
  const spLo = letzt.von * 0.94, spHi = letzt.bis * 1.06, spPos = v => ((v - spLo) / (spHi - spLo) * 100).toFixed(1);

  /* Wertentwicklung: Rueckrechnung ueber den Marktindex bis zum Stichtag, dann heutiger Schaetzwert */
  const rueck = rueckrechnung(letzt.wert, z, IDX, null);
  const n = rueck.length - 1;
  const ver3 = (rueck[n].wert / rueck[Math.max(0, n - 6)].wert - 1) * 100;
  const ver1 = (rueck[n].wert / rueck[Math.max(0, n - 2)].wert - 1) * 100;
  const ver0 = (rueck[n].wert / rueck[0].wert - 1) * 100;

  /* Nachbarlagen */
  const zonenArt = zonen.features.filter(f => f.properties.t === t);
  const br = [1, 2, 3, 4, 5, 6].map(k => werte[Math.floor(werte.length * k / 7)]);
  const klasse = zz => { const sv = standardwert(zz, K); let c = 0; while (c < 6 && sv >= br[c]) c++; return c; };
  const nachbarn = ZW.filter(q => q.t === t && q.id !== z.id).map(q => ({ q, d: abst(ll, [q.lx, q.ly]) })).sort((a, b2) => a.d - b2.d).slice(0, 7);
  const eigenSw = standardwert(z, K);

  /* Nahversorgung */
  const nah = KAT.map(([k, name, farbe]) => ({ k, name, farbe, note: NV ? note(ll, NV.kat[k], NV.q[k]) : null, liste: NV ? naechste(ll, NV.kat[k], 5) : [] }));
  const mobil = NV ? [['bahn', 'Bahnhof', 'bahn'], ['stadtbahn', 'Stadtbahn', 'tram'], ['bus', 'Bushaltestelle', 'bus']].map(([k, l, icon]) => {
    const x = naechste(ll, NV.kat[k], 1)[0];
    const um = NV.kat[k].filter(q => abst(ll, [q[1], q[2]]) < 1000).length;
    return { l, icon, x, um };
  }) : [];

  /* Karten */
  const zfc = (fs, eigenId, op) => ({ type: 'FeatureCollection', features: fs.map(f => ({ type: 'Feature', properties: { col: RAMP[klasse(f.properties)], op, rand: String(f.properties.id) === String(eigenId) ? '#1d2630' : 'rgba(255,255,255,.9)', rb: String(f.properties.id) === String(eigenId) ? 2.6 : 0.8 }, geometry: f.geometry })) });
  const deck = await kartenbild({ w: 560, h: 440, center: ll, zoom: 16.4 });
  const heat = await kartenbild({ w: 380, h: 392, center: ll, zoom: 13.6, zonen: zfc(zonenArt, z.id, 0.62) });
  let bb = [ll[0], ll[1], ll[0], ll[1]];
  for (const x of nachbarn) bb = [Math.min(bb[0], x.q.lx), Math.min(bb[1], x.q.ly), Math.max(bb[2], x.q.lx), Math.max(bb[3], x.q.ly)];
  const lage = await kartenbild({ w: 720, h: 330, bounds: [[bb[0], bb[1]], [bb[2], bb[3]]], zonen: zfc(zonenArt, z.id, 0.55) });
  const nahPunkte = nah.flatMap(k => k.liste.map(x => x.ll));
  let nb = [ll[0], ll[1], ll[0], ll[1]];
  for (const q of nahPunkte) nb = [Math.min(nb[0], q[0]), Math.min(nb[1], q[1]), Math.max(nb[2], q[0]), Math.max(nb[3], q[1])];
  const nahKarte = await kartenbild({ w: 720, h: 330, bounds: [[nb[0], nb[1]], [nb[2], nb[3]]] });

  const kartenFallback = '<div class="kfehlt">Karte in diesem Browser nicht verfügbar.</div>';
  const fig = (k, inhalt, klasse = '') => (k ? `<div class="karte ${klasse}"><img src="${k.bild}" alt="">${inhalt}<span class="osm">© OpenStreetMap</span></div>` : kartenFallback);

  /* ---------- Seiten ---------- */
  const SEITEN = 7;
  const kopf = `<div class="b-ramp">${RAMP.map(c => `<span style="background:${c}"></span>`).join('')}</div><header class="b-kopf"><span class="logo">immo<span>.</span>cousins</span><span class="b-art">Wertreport · ${esc(adresse)}</span></header>`;
  const kap = (n, text) => `<h2 class="h2"><span class="kap">${String(n).padStart(2, '0')}</span>${text}</h2>`;
  const fuss = nrS => `<footer class="b-fuss"><div>Dieser Bericht wurde am ${datumLang} erstellt · ${nr}</div><div>Schätzung auf Basis von Marktdaten aus beurkundeten Kaufpreisen, Stand 01.01.2026. Kein Gutachten im Sinne des § 194 BauGB.</div><b>${nrS} / ${SEITEN}</b></footer>`;

  const eck = [
    ['flaeche', 'Wohnfläche', o.wf + ' m²'], ['jahr', 'Baujahr', o.bj], ['zustand', 'Zustand', { u: 'Unrenoviert', n: 'Normal', m: 'Modernisiert' }[o.zu] || 'Normal'],
    ['stern', 'Ausstattung', { ein: 'Einfach', mit: 'Mittel', geh: 'Gehoben' }[o.as] || 'Mittel'], ['schluessel', 'Nutzung', o.verm ? 'Vermietet' : 'Frei'],
    ...(t === 1
      ? [['etage', 'Etage', +o.gl === 0 ? 'Erdgeschoss' : +o.gl >= 6 ? '6. OG und höher' : +o.gl >= 4 ? '4.–5. OG' : o.gl + '. OG'], ['wohnungen', 'Wohnungen im Haus', o.wa <= 6 ? 'bis 6' : o.wa <= 12 ? '7–12' : o.wa <= 30 ? '13–30' : o.wa <= 65 ? '31–65' : 'über 65'], ['whg', 'Hochhaus', o.hoch ? 'Ja' : 'Nein']]
      : [['grund', 'Grundstück', fmt(o.fl) + ' m²'], ['keller', 'Keller', o.keller ? 'Ja' : 'Nein'], ['haus', 'Haustyp', artText]]),
  ];

  /* Seite 3: Luftbild und Detailangaben des Eigentuemers */
  const det = p.details || {};
  const detZeilen = Object.entries(DETAILS).filter(([k, d]) => det[k] && (!d.art || d.art === t))
    .map(([k, d]) => [d.titel, Array.isArray(det[k]) ? det[k].map(w => d.werte[w]).join(', ') : d.werte[det[k]]]);
  if (det.mod) detZeilen.push(...Object.entries(det.mod).map(([k, j]) => ['Modernisiert: ' + MODERNISIERT[k], String(j)]));

  /* Seite 4: Diagramm Wertentwicklung im Stil Linie + Punkte, Jahresbaender */
  const pts = rueck.map(q => ({ t: q.t, w: q.wert }));
  const x0 = Math.floor(pts[0].t), x1 = Math.ceil(pts[n].t) + 0.15;
  const ymin = Math.min(...pts.map(q => q.w)) * 0.9, ymax = Math.max(...pts.map(q => q.w)) * 1.06;
  const W = 470, H = 170, L = 58, B = 22;
  const X = tt => L + (tt - x0) / (x1 - x0) * (W - L - 8), Y = v => 6 + (1 - (v - ymin) / (ymax - ymin)) * (H - B - 6);
  let bander = '';
  for (let j = x0; j < x1; j++) if ((j - x0) % 2 === 0) bander += `<rect x="${X(j)}" y="6" width="${X(j + 1) - X(j)}" height="${H - B - 6}" fill="#f4f5f6"/>`;
  const jahre = Array.from({ length: Math.ceil(x1) - x0 }, (_, i) => x0 + i).map(j => `<text x="${(X(j) + X(j + 1)) / 2}" y="${H - 6}" text-anchor="middle" font-size="10" fill="#7b8490">${j}</text>`).join('');
  const yAch = [0, 1, 2, 3, 4].map(k => { const v = ymin + (ymax - ymin) * k / 4; return `<text x="${L - 8}" y="${Y(v) + 3}" text-anchor="end" font-size="10" fill="#7b8490">${tsd(v)}</text>`; }).join('');
  const linie = pts.map((q, i) => `${i ? 'L' : 'M'}${X(q.t).toFixed(1)},${Y(q.w).toFixed(1)}`).join('');
  const punkte = pts.map(q => `<circle cx="${X(q.t).toFixed(1)}" cy="${Y(q.w).toFixed(1)}" r="3" fill="${ACC}"/>`).join('');
  const kauf = p.kaufpreis && p.kaufpreis > ymin && p.kaufpreis < ymax ? `<line x1="${L}" x2="${W - 8}" y1="${Y(p.kaufpreis)}" y2="${Y(p.kaufpreis)}" stroke="#b03a63" stroke-dasharray="4 3"/><text x="${W - 10}" y="${Y(p.kaufpreis) - 5}" text-anchor="end" font-size="10" fill="#b03a63">Kaufpreis ${p.kaufjahr || ''}</text>` : '';
  const diagramm = `<svg viewBox="0 0 ${W} ${H}" class="dia" role="img" aria-label="Wertentwicklung über den Marktindex">${bander}${yAch}${jahre}<path d="${linie}" fill="none" stroke="${ACC}" stroke-width="2"/>${punkte}${kauf}</svg>`;
  const stat = (v, abs, text) => `<div class="stat"><b class="${v >= 0 ? 'plus' : 'minus'}">${pz(v, 2)}</b> <span>(${abs >= 0 ? '+' : '−'}${tsd(Math.abs(abs)).replace(' €', '')} €)</span><small>${text}</small></div>`;

  const maxAbw = Math.max(0.2, ...b.faktoren.map(f => Math.abs(f.faktor - 1)));
  const faktZeilen = b.faktoren.map(f => { const a = f.faktor - 1, w = (Math.abs(a) / maxAbw * 50).toFixed(1); return `<tr><td>${esc(f.name)}</td><td class="achse"><div><i class="${a > 0 ? 'plus' : 'minus'}" style="width:${w}%"></i></div></td><td class="w ${a > 0 ? 'plus' : 'minus'}">${a > 0 ? '+' : '−'}${Math.abs(a * 100).toFixed(0)} %</td></tr>`; }).join('');

  const nahListe = k => `<div class="nah"><div class="nah-k"><h3>${k.name}</h3>${k.note != null ? `<span class="nah-n" style="color:${ringFarbe(k.note)}">${k.note.toFixed(1).replace('.', ',')}<small> / 5</small></span>` : ''}</div><ol>${k.liste.map((x, i) => `<li><span class="nr s" style="background:${k.farbe}">${KAT.findIndex(q => q[0] === k.k) * 5 + i + 1}</span><b>${esc(x.name)}</b><em>${meter(x.d)}</em></li>`).join('') || '<li><b>Keine Einträge im Umkreis</b></li>'}</ol></div>`;

  main.innerHTML = `
  <section class="blatt deckblatt">
    <div class="d-bild">
      ${deck ? `<img class="d-ersatz" src="${deck.bild}" alt="">` : ''}
      <canvas class="d-kat" width="1240" height="1075" aria-label="Liegenschaftskarte rund um die Immobilie"></canvas>
      <span class="d-pin"></span>
      <div class="d-oben"><span class="logo hell">immo<span>.</span>cousins</span><span>Wertreport</span></div>
      <span class="d-quelle">Liegenschaftskarte: Geobasis NRW</span>
      <div class="d-unten"><p class="d-art">${artText} · ${esc(z.n)}</p><h1 class="d-adr">${esc(adresse)}</h1><p class="d-ort">Köln · ${datumLang}</p></div>
    </div>
    <div class="d-wert">
      <div><span class="d-k">Geschätzter Marktwert</span><b class="d-v">${eur(letzt.wert)}</b><span class="d-s">Spanne ${eur(letzt.von)} bis ${eur(letzt.bis)}</span></div>
      <div class="d-kz"><div><b>${fmt(letzt.eur_m2)} €</b><span>pro m²</span></div><div><b>${pct} %</b><span>der Lagen günstiger</span></div><div><b>${konfidenz}</b><span>Genauigkeit</span></div></div>
    </div>
    <ol class="d-inhalt">
      <li><b>01</b>Bewertung</li><li><b>02</b>Deine Immobilie</li><li><b>03</b>Wert und Entwicklung</li><li><b>04</b>Lage im Vergleich</li><li><b>05</b>Nahversorgung</li><li><b>06</b>Mobilität und Rendite</li>
    </ol>
    <div class="d-band"><div class="d-ramp">${RAMP.map(c => `<span style="background:${c}"></span>`).join('')}</div><div class="d-band-in"><b>Preisatlas Köln</b><span>immocousins.de/preisatlas · ${nr}</span></div></div>
  </section>

  <section class="blatt">
    ${kopf}
    <div class="s2">
      <div class="s2-panel">
        <p class="chips">${ic(t === 1 ? 'whg' : 'haus', 14)} ${artText} <span class="chip">${o.verm ? 'vermietet' : 'frei'}</span></p>
        <p class="adr">${ic('pin', 14)} ${esc(adresse)}, Köln</p>
        <h2 class="h2g"><span class="kap">01</span>Bewertung</h2>
        <div class="mw-k">Geschätzter Marktwert</div>
        <div class="mw">${eur(letzt.wert)}</div>
        <div class="mw-m">${fmt(letzt.eur_m2)} € / m²</div>
        <div class="spanne"><div class="bahn"></div><div class="band" style="left:${spPos(letzt.von)}%;width:${(spPos(letzt.bis) - spPos(letzt.von)).toFixed(1)}%"></div><i style="left:${spPos(letzt.wert)}%"></i></div>
        <p class="mw-z">Marktwertspanne <b>${eur(letzt.von)} – ${eur(letzt.bis)}</b><br>Konfidenz der Bewertung: <b>${konfidenz}</b><br>Datum der Bewertung: ${datumKurz}</p>
      </div>
      <div class="s2-karte">${fig(heat, (heat ? nadel(heat.xy(ll)) : '') + `<div class="legende-k"><b>Kaufpreis / m²</b><div class="rampe">${RAMP.map(c => `<span style="background:${c}"></span>`).join('')}</div><div class="enden"><span>Niedrig</span><span>Hoch</span></div></div>`)}</div>
    </div>
    <h3 class="h3">Details zur Immobilie</h3>
    <div class="details">${eck.map(([icon, k, v]) => `<div>${ic(icon)}<span>${esc(k)}: <b>${esc(v)}</b></span></div>`).join('')}</div>
    <h3 class="h3">Lage</h3>
    <div class="noten">${nah.filter(k => k.note != null).map(k => balken(k.note, k.name)).join('')}</div>
    <p class="fein">Die Noten von 1 bis 5 zeigen, wie gut Angebote der jeweiligen Kategorie zu Fuß erreichbar sind, im Vergleich zu allen Kölner Wohnadressen (3,0 = Kölner Mitte). Die Farben der Karte zeigen das Preisniveau der Kölner Lagen für ein typisches Vergleichsobjekt, unabhängig von dieser Immobilie.${p.zone_entf ? ` Für diese Adresse gibt es zu wenige Verkäufe direkt vor Ort, gerechnet wurde mit den nächsten Vergleichslagen (${esc(z.n)}, ca. ${(p.zone_entf / 10).toFixed(1).replace('.', ',')} km), angepasst an das Bodenpreisniveau vor Ort; die Spanne ist entsprechend breiter.` : ''}</p>
    ${fuss(2)}
  </section>

  <section class="blatt">
    ${kopf}
    ${kap(2, 'Deine Immobilie')}
    <div class="luft-karte${detZeilen.length ? '' : ' hoch'}"><figure class="luftfoto"><img src="/api/immobilien/${encodeURIComponent(p.id)}/luftbild" alt="Luftbild: deine Immobilie von oben, in der Bildmitte markiert"><span class="lf-pin"></span><figcaption>Luftbild</figcaption></figure><div class="lf-ersatz" hidden>${fig(deck, deck ? nadel(deck.xy(ll), true) : '')}</div></div>
    <h3 class="h3">Angaben des Eigentümers</h3>
    ${detZeilen.length ? `<table class="qz">${detZeilen.map(([k, v]) => `<tr><td><b>${esc(k)}</b></td><td></td><td>${esc(v)}</td></tr>`).join('')}</table>
    <p class="fein">Diese Angaben stammen vom Eigentümer, wurden nicht geprüft und fließen nicht in die Schätzung ein. Bei einem Ankaufsangebot berücksichtigen wir sie.</p>`
    : '<p class="fein">Weitere Details wie Außenbereich, Stellplatz, Heizung, Energieklasse und Modernisierungen kannst du im Konto ergänzen. Sie erscheinen dann hier.</p>'}
    ${p.kaufpreis || p.kaltmiete ? `<table class="qz">${p.kaufpreis ? `<tr><td><b>Kaufpreis${p.kaufjahr ? ' (' + p.kaufjahr + ')' : ''}</b></td><td></td><td>${eur(p.kaufpreis)}</td></tr>` : ''}${p.kaltmiete ? `<tr><td><b>Kaltmiete</b></td><td></td><td>${eur(p.kaltmiete)} pro Monat</td></tr>` : ''}</table>` : ''}
    ${fuss(3)}
  </section>

  <section class="blatt">
    ${kopf}
    ${kap(3, 'Wert und Entwicklung')}<h3 class="h3 erst">Ausstattung und Zustand</h3>
    <table class="qz">
      <tr><td>${ic('stern')} <b>Ausstattung</b></td><td>${sterne({ ein: 1, mit: 2, geh: 3 }[o.as] || 2)}</td><td>${{ ein: 'Einfach', mit: 'Mittel', geh: 'Gehoben' }[o.as] || 'Mittel'}</td></tr>
      <tr><td>${ic('zustand')} <b>Zustand</b></td><td>${sterne({ u: 1, n: 2, m: 3 }[o.zu] || 2)}</td><td>${{ u: 'Unrenoviert', n: 'Normal, gepflegt', m: 'Modernisiert' }[o.zu] || 'Normal'}</td></tr>
      <tr><td>${ic('jahr')} <b>Baujahr</b></td><td></td><td>${o.bj}</td></tr>
      <tr><td>${ic('schluessel')} <b>Nutzung</b></td><td></td><td>${o.verm ? 'Vermietet (Marktabschlag eingerechnet)' : 'Frei, bezugsfertig'}</td></tr>
    </table>
    <h3 class="h3">So setzt sich der Wert zusammen</h3>
    <table class="fakt">
      <tr class="basis"><td>Lagewert ${esc(z.n)}</td><td class="klein">typisches Vergleichsobjekt der Lage</td><td class="w">${fmt(z.v)} €/m²</td></tr>
      ${faktZeilen || '<tr><td colspan="3" class="klein">Keine Abweichungen vom Vergleichsobjekt der Lage.</td></tr>'}
      <tr class="summe"><td>Ergebnis</td><td class="klein">${fmt(letzt.eur_m2)} €/m² × ${o.wf} m²</td><td class="w">${eur(letzt.wert)}</td></tr>
    </table>
    <h3 class="h3">Wertentwicklung</h3>
    <div class="we">${diagramm}<div class="stats">${stat(ver3, rueck[n].wert - rueck[Math.max(0, n - 6)].wert, 'In den letzten 3 Jahren')}${stat(ver1, rueck[n].wert - rueck[Math.max(0, n - 2)].wert, 'Im letzten Jahr')}${stat(ver0, rueck[n].wert - rueck[0].wert, 'Seit ' + IDX.start)}</div></div>
    <p class="fein">Rückrechnung des heutigen Schätzwerts über den Kölner Marktindex für ${t === 1 ? 'Wohnungen' : 'Häuser'} (${z.id[0] >= '7' ? 'rechtsrheinisch' : 'linksrheinisch'}), halbjährlich bis zum Stichtag 01.01.2026. Zeigt die Marktbewegung, nicht den individuellen Verlauf dieser Immobilie. Keine Prognose.</p>
    ${fuss(4)}
  </section>

  <section class="blatt">
    ${kopf}
    ${kap(4, 'Lage im Vergleich')}
    <p class="chips2"><span>${esc(z.n)}</span><span>${t === 1 ? 'Wohnungen' : 'Häuser'}</span><span>Stand 01.01.2026</span></p>
    ${fig(lage, (lage ? nadel(lage.xy(ll)) : '') + (lage ? nachbarn.map((x, i) => (imBild(lage.xy([x.q.lx, x.q.ly])) ? nummer(lage.xy([x.q.lx, x.q.ly]), i + 1, '#1d2630') : '')).join('') : ''), 'breit')}
    <table class="vgl">
      <tr class="eigen"><td><span class="nr s" style="background:${ACC}">${ic('haus', 11)}</span></td><td><b>${esc(z.n)}</b><small>Deine Lage</small></td><td>–</td><td><b>${fmt(Math.round(eigenSw / 10) * 10)} €/m²</b></td><td></td></tr>
      ${nachbarn.map((x, i) => { const sw = standardwert(x.q, K), d = (sw / eigenSw - 1) * 100; return `<tr><td><span class="nr s" style="background:#1d2630">${i + 1}</span></td><td><b>${esc(x.q.n)}</b><small>Nachbarlage</small></td><td>${meter(x.d)}</td><td><b>${fmt(Math.round(sw / 10) * 10)} €/m²</b></td><td class="${d >= 0 ? 'plus' : 'minus'}">${Math.abs(d) < 0.5 ? '±0 %' : pz(d, 0)}</td></tr>`; }).join('')}
    </table>
    <div class="rang"><div><b>Teurer als ${pct} % der Kölner ${t === 1 ? 'Wohnlagen' : 'Hauslagen'}</b><span>Kölner Mitte: ${fmt(Math.round(med / 10) * 10)} €/m²</span></div><div class="rang-bahn">${RAMP.map(c => `<span style="background:${c}"></span>`).join('')}<i style="left:${Math.max(1, Math.min(99, pct))}%"></i></div></div>
    <p class="fein">Preise pro m² für ein typisches Vergleichsobjekt (${t === 1 ? 'Wohnung 70 m², Baujahr 1975' : 'Haus 130 m², Baujahr 1975'}), abgeleitet aus notariell beurkundeten Kaufpreisen. So sind die Lagen direkt vergleichbar. Entfernung zum Mittelpunkt der jeweiligen Lage.</p>
    ${fuss(5)}
  </section>

  <section class="blatt">
    ${kopf}
    ${kap(5, 'Nahversorgung')}
    ${fig(nahKarte, (nahKarte ? nadel(nahKarte.xy(ll)) : '') + (nahKarte ? nah.flatMap((k, ki) => k.liste.map((x, i) => nummer(nahKarte.xy(x.ll), ki * 5 + i + 1, k.farbe))).join('') : '') + `<div class="legende-k klein"><b>Nahversorgung</b>${KAT.map(([, nm, f]) => `<span><i style="background:${f}"></i>${nm}</span>`).join('')}</div>`, 'breit')}
    <div class="nah-raster">${nah.map(nahListe).join('')}</div>
    <p class="fein">Luftlinie zur Adresse. Datenquelle: © OpenStreetMap-Mitwirkende (ODbL), Stand Dezember 2026. Einträge können unvollständig sein.</p>
    ${fuss(6)}
  </section>

  <section class="blatt">
    ${kopf}
    ${kap(6, 'Mobilität und Rendite')}
    <div class="mobil">${mobil.map(m => `<div>${ic(m.icon, 22)}<span><b>${m.x ? esc(m.x.name || m.l) : '–'}</b><small>${m.l}${m.x ? ' · ' + meter(m.x.d) : ''} · ${m.um} im Umkreis von 1 km</small></span></div>`).join('')}</div>
    ${t === 1 ? `<h3 class="h3">Miete und Rendite</h3>
    <div class="kz">
      <div><span>Marktmiete ca.</span><b>${eur(marktmiete)}</b><small>${fmt(Math.round(rt * 10) / 10)} €/m² kalt pro Monat</small></div>
      <div><span>Kaufpreisfaktor</span><b>${(letzt.wert / (marktmiete * 12)).toFixed(1).replace('.', ',')}-fach</b><small>Marktwert ÷ Jahresmarktmiete</small></div>
      <div><span>Bruttorendite</span><b>${((p.kaltmiete || marktmiete) * 12 / letzt.wert * 100).toFixed(1).replace('.', ',')} %</b><small>${p.kaltmiete ? `mit deiner Kaltmiete ${eur(p.kaltmiete)}` : 'mit der Marktmiete gerechnet'}</small></div>
    </div>
    ${mietSatz}
    <p class="fein">Miete: ${esc(MIETHINWEIS)}</p>` : ''}
    <h3 class="h3">So rechnen wir</h3>
    <ol class="schritte">
      <li><b>Lagewert.</b> Ausgangspunkt ist der Wert pro m² für ein typisches Vergleichsobjekt in deiner Lage, abgeleitet aus echten, notariell beurkundeten Kaufpreisen (Stand 01.01.2026).</li>
      <li><b>Anpassung.</b> Mit den Kölner Umrechnungsfaktoren wird er an Wohnfläche, Baujahr, ${t === 1 ? 'Etage, Größe des Hauses, ' : 'Grundstück, Keller, Haustyp, '}Ausstattung und Vermietung angepasst.</li>
      <li><b>Zustand und Spanne.</b> Der Zustand fließt mit plus oder minus 8 % ein. Die Spanne zeigt, wie stark Kaufpreise in der Praxis um den Mittelwert schwanken.</li>
    </ol>
    <div class="cta"><div><b>${o.verm ? 'Kapitalanlage im Blick?' : 'Du überlegst zu verkaufen?'}</b><p>${o.verm ? 'Rechne den Cashflow durch oder sprich mit uns in einem kostenlosen Erstgespräch.' : 'Wir kaufen Immobilien in Köln direkt an. Ankaufsangebot in 48 Stunden, ohne Makler.'}</p></div><span>${o.verm ? 'immocousins.de/cashflowrechner' : 'immocousins.de/ankauf'}</span></div>
    <h3 class="h3">Wichtige Hinweise</h3>
    <p class="fein">${esc(HAFTUNG)} ${esc(INTERESSENKONFLIKT)} Die Angaben zur Immobilie stammen vom Nutzer und wurden nicht geprüft. Die Konfidenz ist „Gut“, wenn für die Lage ausreichend Verkäufe vorliegen, sonst „Mittel“. Kartendaten © OpenStreetMap-Mitwirkende, Protomaps. Liegenschaftskarte und Luftbild: Geobasis NRW, Datenlizenz Deutschland Zero 2.0.</p>
    ${fuss(7)}
  </section>`;
  // Deckblatt hat keinen Fuss mit Seitenzahl; Seiten 2-6 schon.
  [deck, heat, lage, nahKarte].forEach(k => k && k.fertig());
  kataster(p.id);
  const lf = main.querySelector('.luftfoto img');
  if (lf) {
    const weg = () => { lf.closest('.luftfoto').remove(); main.querySelector('.lf-ersatz').hidden = false; };
    lf.addEventListener('error', weg);
    if (lf.complete && !lf.naturalWidth) weg();
  }
  const knopf = $('pdf'); knopf.disabled = false; knopf.onclick = () => window.print();
  skaliere();
}

/**
 * Deckblatt: Liegenschaftskarte, eigenes Gebaeude in Akzentfarbe. Die Karte
 * kommt grau vom Landesdienst; wir faerben im Browser um: Gebaeude warm-hell,
 * das Gebaeude unter der Adresse (Bildmitte, sonst das naechste) dunkel.
 */
function kataster(id) {
  const cv = main.querySelector('.d-kat'); if (!cv) return;
  const img = new Image();
  img.onload = () => {
    const ctx = cv.getContext('2d', { willReadFrequently: true });
    const W = cv.width, H = cv.height;
    ctx.drawImage(img, 0, 0, W, H);
    const d = ctx.getImageData(0, 0, W, H), px = d.data;
    const grau = i => px[i] === 178 && px[i + 1] === 178 && px[i + 2] === 178;
    // Startpunkt: Mitte oder naechstes Gebaeudepixel im Umkreis von 60 px
    const cx = W >> 1, cy = H >> 1;
    let start = -1;
    for (let r = 0; r <= 60 && start < 0; r += 2) {
      for (let a = 0; a < 32 && start < 0; a++) {
        const x = Math.round(cx + r * Math.cos(a / 32 * 2 * Math.PI)), y = Math.round(cy + r * Math.sin(a / 32 * 2 * Math.PI));
        if (x >= 0 && y >= 0 && x < W && y < H && grau((y * W + x) * 4)) start = y * W + x;
      }
    }
    const eigen = new Uint8Array(W * H);
    if (start >= 0) {
      const st = [start]; eigen[start] = 1;
      while (st.length) {
        const q = st.pop(), x = q % W, y = (q - x) / W;
        for (const n of [x > 0 ? q - 1 : -1, x < W - 1 ? q + 1 : -1, y > 0 ? q - W : -1, y < H - 1 ? q + W : -1]) {
          if (n >= 0 && !eigen[n] && grau(n * 4)) { eigen[n] = 1; st.push(n); }
        }
      }
    }
    for (let q = 0, i = 0; q < W * H; q++, i += 4) {
      const r = px[i];
      if (eigen[q]) { px[i] = 12; px[i + 1] = 92; px[i + 2] = 86; }
      else if (r === 178 && px[i + 1] === 178) { px[i] = 226; px[i + 1] = 220; px[i + 2] = 208; }
      else if (r === 255 && px[i + 1] === 255) { px[i] = 250; px[i + 1] = 248; px[i + 2] = 243; }
      else if (r < 90) { px[i] = 70 + r * 0.3; px[i + 1] = 72 + r * 0.3; px[i + 2] = 76 + r * 0.3; }
    }
    ctx.putImageData(d, 0, 0);
    const blatt = main.querySelector('.deckblatt');
    blatt.classList.add('mit-kat');
    if (start >= 0) blatt.classList.add('mit-haus');
  };
  img.onerror = () => cv.remove();
  img.src = `/api/immobilien/${encodeURIComponent(id)}/luftbild?g=kat`;
}

function skaliere() {
  const f = Math.min(1, (innerWidth - 24) / 794);
  document.documentElement.style.setProperty('--z', f.toFixed(3));
}
addEventListener('resize', skaliere);

bericht().catch(e => {
  console.error(e);
  main.innerHTML = '<section class="blatt"><h1 class="h2">Der Bericht konnte nicht erstellt werden</h1><p>Bitte Seite neu laden.</p></section>';
});
