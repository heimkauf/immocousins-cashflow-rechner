/**
 * Rechenmodul des Preisatlas. Ein Modul fuer Browser (Atlas, Konto),
 * Pages Functions (Schnappschuss beim Speichern) und Node (Tests).
 * Ohne DOM, ohne Netz. Alle Zahlen kommen aus koeff.json und index.json,
 * damit die jaehrliche Aktualisierung eine reine Datenaenderung bleibt.
 *
 * Begriffe:
 *   Lage (zone)  ein Eintrag aus zonenwerte.json (t 1 = Wohnung, 2 = Haus)
 *   Angaben      Eingaben des Nutzers, siehe pruefe()
 *   K            Inhalt von koeff.json
 */

export const ENGINE = '1.2.0';

const stufe = (v, t) => { for (const [m, f] of t) if (v <= m) return f; return t[t.length - 1][1]; };
const glSchluessel = g => g === 0 ? 'eg' : g <= 2 ? '12' : g <= 5 ? '35' : '6';
const asSchluessel = g => g <= 4 ? 'ein' : g <= 6 ? 'mit' : 'geh';

/** Vergleichsobjekt der Lage in Angaben-Form (Normobjekt laut Datensatz). */
export function normobjekt(z) {
  return z.t === 1
    ? { bj: z.bj, wf: z.wf, wa: z.wa, hoch: z.ag !== '1-8', gl: z.gl, as: asSchluessel(z.gs), verm: z.ms === 2 }
    : { bj: z.bj, wf: z.wf, fl: z.fl, as: asSchluessel(z.gs), verm: z.ms === 2, keller: z.ke !== 0, zfh: z.ga === 17 };
}

/** Einzelfaktoren in fester Reihenfolge: [schluessel, bezeichnung, faktor]. */
function faktorliste(t, o, K) {
  if (t === 1) {
    const e = K.e;
    return [
      ['bj', 'Baujahr', stufe(o.bj, e.bj)],
      ['hoch', 'Hochhaus', o.hoch ? e.hoch : 1],
      ['wa', 'Wohnungen im Haus', stufe(o.wa, e.wa)],
      ['wf', 'Wohnfläche', stufe(o.wf, e.wf)],
      ['gl', 'Etage', e.gl[glSchluessel(o.gl)]],
      ['verm', 'Vermietet', o.verm ? e.verm : 1],
      ['as', 'Ausstattung', e.as[o.as]],
    ];
  }
  const h = K.h;
  return [
    ['bj', 'Baujahr', stufe(o.bj, h.bj)],
    ['fl', 'Grundstück', stufe(o.fl, h.fl)],
    ['wf', 'Wohnfläche', stufe(o.wf, h.wf)],
    ['as', 'Ausstattung', h.as[o.as]],
    ['verm', 'Vermietet', o.verm ? h.verm : 1],
    ['keller', 'Keller', o.keller ? 1 : h.ohneKeller],
    ['zfh', 'Zweifamilienhaus', o.zfh ? h.zfh : 1],
  ];
}

const produkt = l => l.reduce((p, [, , f]) => p * f, 1);

/** €/m² der Lage, umgerechnet auf die Angaben o (ohne Zustand). */
export function lagewert(z, o, K) {
  return z.v * produkt(faktorliste(z.t, o, K)) / produkt(faktorliste(z.t, normobjekt(z), K));
}

/** €/m² fuers Vergleichsobjekt der Art (Kartenfarbe, Rang, Bestenliste). */
export function standardwert(z, K) {
  return lagewert(z, K.standard[z.t], K);
}

/**
 * Lage ausserhalb einer eigenen Lage (Adresse liegt in keiner):
 *   entf  Entfernung zur naechsten Lage in 100 m (0 = eigene Lage)
 *   lf    Lagefaktor in Prozent aus dem Bodenpreisniveau vor Ort (tools/build_data.py), 100 = keiner
 * Liefert Faktor, Zuschlag zur Spanne und Konfidenz ('gut' | 'mittel' | 'grob').
 * Zuschlag: 4 Prozentpunkte plus 1 je km, hoechstens 12. Grob ab 1,5 km.
 */
export function lagegenauigkeit(lage = {}) {
  const entf = Math.max(0, +lage.entf || 0);
  const lf = Math.max(70, Math.min(130, +lage.lf || 100));
  if (!entf) return { faktor: 1, zuschlag: 0, konfidenz: 'gut', km: 0 };
  const km = entf / 10;
  return { faktor: lf / 100, zuschlag: Math.min(0.12, 0.04 + 0.01 * km), konfidenz: km >= 1.5 ? 'grob' : 'mittel', km };
}

/**
 * Schaetzung fuer eine Immobilie.
 * @param lage optional {entf, lf}, siehe lagegenauigkeit()
 * @returns {{eurM2:number, wert:number, von:number, bis:number, konfidenz:string, faktoren:{name:string, faktor:number}[]}}
 *   ungerundet; zum Anzeigen und Speichern runde().
 */
export function bewerte(z, angaben, K, lage) {
  const o = angaben;
  const norm = faktorliste(z.t, normobjekt(z), K);
  const eigen = faktorliste(z.t, o, K);
  const faktoren = [];
  eigen.forEach(([k, name, f], i) => {
    const r = f / norm[i][2];
    if (Math.abs(r - 1) > 1e-9) faktoren.push({ name, faktor: r });
  });
  const zu = K.zustand[o.zu] || K.zustand.n;
  if (zu.f !== 1) faktoren.push({ name: 'Zustand ' + zu.l, faktor: zu.f });
  const lg = lagegenauigkeit(lage);
  if (Math.abs(lg.faktor - 1) > 1e-9) faktoren.push({ name: 'Lage vor Ort', faktor: lg.faktor });
  let eurM2 = lagewert(z, o, K) * zu.f * lg.faktor;
  const mw = o.verm && lage && lage.ist > 0 && lage.marktM2 > 0 ? mietwirkung(lage.ist, lage.marktM2, o.wf, eurM2 * o.wf) : null;
  if (mw && Math.abs(mw.faktor - 1) > 1e-9) { faktoren.push({ name: mw.faktor < 1 ? 'Miete unter Marktniveau' : 'Miete über Bestandsniveau', faktor: mw.faktor }); eurM2 *= mw.faktor; }
  const wert = eurM2 * o.wf;
  const sp = (o.zu === 'n' ? K.spanne.normal : K.spanne.sonst) + lg.zuschlag;
  return { eurM2, wert, von: wert * (1 - sp), bis: wert * (1 + sp), konfidenz: lg.konfidenz, faktoren };
}

/**
 * Wirkung der tatsaechlichen Kaltmiete auf den Wert einer vermieteten Wohnung.
 * Der amtliche Abschlag "vermietet" bildet eine typische Bestandsmiete ab
 * (hier 90 % der Marktmiete). Liegt die Miete darunter, zieht ein Anleger die
 * entgangene Miete ab, bis sie erhoeht werden darf (Kappungsgrenze Koeln:
 * hoechstens 15 % in 3 Jahren), abgezinst mit 3 %. Liegt sie darueber, zaehlt
 * nur ein kleiner Zuschlag fuer 3 Jahre und hoechstens bis 110 % der Marktmiete,
 * weil eine hohe Miete auch ein Risiko ist. Dazu die Sicht "Vielfaches der
 * heutigen Miete" (halber Mietrueckstand), beides gemittelt. Wirkung begrenzt
 * auf -15 % / +5 %.
 * @param ist Kaltmiete €/Monat  @param marktM2 Marktmiete €/m²  @param basiswert Wert ohne Mietwirkung
 */
export function mietwirkung(ist, marktM2, wf, basiswert) {
  const markt = marktM2 * wf, ref = 0.9 * markt;
  let summe = 0;
  if (ist < ref) {
    let cur = ist;
    for (let j = 1; j <= 15 && cur < ref; j++) {
      if (j > 1 && (j - 1) % 3 === 0) cur = Math.min(ref, cur * 1.15);
      summe -= (ref - cur) * 12 / 1.03 ** j;
    }
  } else {
    const ueber = Math.min(ist, 1.1 * markt) - ref;
    for (let j = 1; j <= 3; j++) summe += ueber * 12 / 1.03 ** j;
  }
  // Anleger rechnen zusaetzlich mit dem Vielfachen der heutigen Miete: halber Mietrueckstand als Abschlag.
  // Beide Sichten zu gleichen Teilen.
  const dcf = 1 + summe / basiswert;
  const vielfach = ist < ref ? 1 - 0.5 * (ref - ist) / ref : dcf;
  const faktor = Math.max(0.85, Math.min(1.05, (dcf + vielfach) / 2));
  return { faktor, betrag: basiswert * (faktor - 1), markt, ref };
}

/** Marktmiete €/m² fuer eine Lage (Wohnung), Median der Lagen zwischengespeichert. */
const medianCache = new WeakMap();
export function marktmieteM2(z, zonen, K) {
  if (z.t !== 1) return null;
  let m = medianCache.get(zonen);
  if (m == null) { const v = verteilung(zonen, 1, K); m = v[Math.floor(v.length / 2)]; medianCache.set(zonen, m); }
  return miete(z, m, K);
}

/** Lage-Angaben fuer bewerte() aus einer gespeicherten Immobilie (inkl. Miete). */
export function lageVonImmobilie(p, z, zonen, K) {
  const l = { entf: p.zone_entf || 0, lf: p.lage_faktor || 100 };
  if (p.kaltmiete > 0 && z && z.t === 1) { l.ist = p.kaltmiete; l.marktM2 = marktmieteM2(z, zonen, K); }
  return l;
}

/** Rundung wie auf der Seite: Werte auf 1.000 €, €/m² auf 10 €. */
export function runde(b) {
  const r1000 = n => Math.round(n / 1000) * 1000;
  return { eurM2: Math.round(b.eurM2 / 10) * 10, wert: r1000(b.wert), von: r1000(b.von), bis: r1000(b.bis) };
}

/** Kaltmiete €/m², grobe Orientierung, nur Wohnung. median = Median der Standardwerte (Wohnung). */
export function miete(z, median, K) {
  if (z.t !== 1) return null;
  return K.miete.basis * Math.sqrt(standardwert(z, K) / median);
}

/** Sortierte Standardwerte aller Lagen einer Art. */
export function verteilung(zonen, t, K) {
  return zonen.filter(z => z.t === t).map(z => standardwert(z, K)).sort((a, b) => a - b);
}

/** Prozentrang der Lage unter allen Lagen ihrer Art (0-100). werte = verteilung(). */
export function rang(z, werte, K) {
  const s = standardwert(z, K);
  let k = 0;
  while (k < werte.length && werte[k] < s) k++;
  return Math.round(k / (werte.length - 1) * 100);
}

/** Rechts- oder linksrheinisch, aus der Zonennummer (7xxx-9xxx = rechts). */
export const seite = z => (String(z.id)[0] >= '7' ? 'r' : 'l');

/**
 * Rueckrechnung ueber den Marktindex: W(t) = W(heute) * I(t) / I(letzter Wert).
 * Jeder Indexwert steht fuer ein Halbjahr und wird an dessen Ende gezeichnet
 * (erster Wert 1. Halbjahr 2020 -> 2020,5; letzter Wert 2. Halbjahr 2025 -> 2026,0
 * = Stichtag der Lagewerte, dort trifft die Linie den heutigen Schaetzwert).
 * @param ab Jahr, ab dem die Linie beginnt (Kaufjahr oder Indexbeginn)
 * @returns [{t:Jahr als Dezimalzahl, wert}]
 */
export function rueckrechnung(wert, z, IDX, ab) {
  const reihe = IDX.werte[z.t][seite(z)];
  const basis = reihe[reihe.length - 1];
  const out = [];
  reihe.forEach((v, i) => {
    const t = IDX.start + (i + 1) * IDX.schritt;
    if (ab == null || t >= ab) out.push({ t, wert: wert * v / basis });
  });
  return out;
}

const ganz = (v, min, max, ersatz) => {
  const n = typeof v === 'number' ? v : parseInt(v, 10);
  if (!Number.isFinite(n)) return ersatz;
  return Math.max(min, Math.min(max, Math.round(n)));
};
const ja = v => v === true || v === 1 || v === '1' || v === 'true';

/**
 * Prueft und begrenzt Angaben. Unbekannte Felder fallen weg, fehlende bekommen
 * den Wert des Vergleichsobjekts. Gleiche Grenzen wie die Eingabefelder.
 */
export function pruefe(angaben, t, K) {
  const a = angaben && typeof angaben === 'object' ? angaben : {};
  const g = K.grenzen[t], s = K.standard[t];
  const o = {
    wf: ganz(a.wf, g.wf[0], g.wf[1], s.wf),
    bj: ganz(a.bj, g.bj[0], g.bj[1], s.bj),
    zu: ['u', 'n', 'm'].includes(a.zu) ? a.zu : 'n',
    verm: ja(a.verm),
    as: ['ein', 'mit', 'geh'].includes(a.as) ? a.as : 'mit',
  };
  if (t === 1) {
    o.gl = ganz(a.gl, 0, 30, s.gl);
    o.wa = ganz(a.wa, 1, 500, s.wa);
    o.hoch = ja(a.hoch);
  } else {
    o.fl = ganz(a.fl, g.fl[0], g.fl[1], s.fl);
    o.keller = a.keller === undefined ? true : ja(a.keller);
    o.zfh = ja(a.zfh);
  }
  return o;
}

/* ---------- Geometrie ---------- */
const imRing = (pt, r) => {
  let c = false;
  for (let i = 0, j = r.length - 1; i < r.length; j = i++) {
    const [xi, yi] = r[i], [xj, yj] = r[j];
    if ((yi > pt[1]) !== (yj > pt[1]) && pt[0] < (xj - xi) * (pt[1] - yi) / (yj - yi) + xi) c = !c;
  }
  return c;
};
export const imPolygon = (pt, g) => g.coordinates.some(p => imRing(pt, p[0]) && !p.slice(1).some(h => imRing(pt, h)));

/**
 * Lage fuer einen Punkt: zuerst die Lage, in der der Punkt liegt; sonst die
 * naechste nach Mittelpunkt (Entfernung grob in 100 m).
 * @param zonen Liste mit Geometrie unter .g
 */
export function zoneFuerPunkt(lon, lat, t, zonen) {
  const pt = [lon, lat];
  const drin = zonen.find(z => z.t === t && imPolygon(pt, z.g));
  if (drin) return { zone: drin, entf: 0 };
  let best = null, d = Infinity;
  for (const z of zonen) {
    if (z.t !== t) continue;
    const dd = ((z.lx - lon) * 70.2) ** 2 + ((z.ly - lat) * 111.2) ** 2;
    if (dd < d) { d = dd; best = z; }
  }
  return best ? { zone: best, entf: Math.max(1, Math.round(Math.sqrt(d) * 10)) } : null;
}
