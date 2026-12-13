/**
 * Gleichheitstest: Das neue Rechenmodul muss exakt dieselben Werte liefern wie
 * der abgenommene Prototyp (Artefakt "Preisatlas Koeln" vom 12.12.2026).
 * Die Referenz unten ist 1:1 aus dem Prototyp kopiert und darf nicht geaendert werden.
 */
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { bewerte, runde, standardwert, verteilung, rang, miete, pruefe, rueckrechnung, seite, zoneFuerPunkt } from '../shared/wert.js';

const K = JSON.parse(readFileSync(new URL('../daten/koeln/2026.1/koeff.json', import.meta.url)));
const IDX = JSON.parse(readFileSync(new URL('../daten/koeln/2026.1/index.json', import.meta.url)));
const ZW = JSON.parse(readFileSync(new URL('../daten/koeln/2026.1/zonenwerte.json', import.meta.url)));
const FC = JSON.parse(readFileSync(new URL('../daten/koeln/2026.1/zonen.json', import.meta.url)));

/* ---------- Referenz: Prototyp, unveraendert ---------- */
const step=(v,t)=>{for(const [m,f] of t)if(v<=m)return f;return t[t.length-1][1]};
const UK={e:{bj:[[1920,1.22],[1940,1.03],[1965,1.07],[1980,1.00],[1990,1.09],[2000,1.20],[2010,1.32],[9999,1.33]],wa:[[6,1.01],[12,1.01],[30,1.00],[65,0.98],[1e9,0.94]],wf:[[40,1.02],[80,1.00],[120,1.02],[1e9,1.07]],gl:{eg:0.98,'12':1.00,'35':1.03,'6':1.00},as:{ein:0.87,mit:1.00,geh:1.23}},
 h:{bj:[[1920,0.95],[1940,1.05],[1965,1.00],[1980,0.98],[1990,1.02],[2000,1.06],[2010,1.13],[9999,1.25]],fl:[[200,0.96],[300,1.00],[400,1.04],[500,1.08],[700,1.17],[900,1.28],[1e9,1.52]],wf:[[90,1.18],[110,1.08],[130,1.00],[150,0.95],[170,0.88],[190,0.85],[1e9,0.80]],as:{ein:0.90,mit:1.00,geh:1.14}}};
const glKey=g=>g===0?'eg':g<=2?'12':g<=5?'35':'6', asKey=g=>g<=4?'ein':g<=6?'mit':'geh';
const ukE=o=>step(o.bj,UK.e.bj)*(o.hoch?0.91:1)*step(o.wa,UK.e.wa)*step(o.wf,UK.e.wf)*UK.e.gl[glKey(o.gl)]*(o.verm?0.94:1)*UK.e.as[o.as];
const ukH=o=>step(o.bj,UK.h.bj)*step(o.fl,UK.h.fl)*step(o.wf,UK.h.wf)*UK.h.as[o.as]*(o.verm?0.95:1)*(o.keller?1:0.95)*(o.zfh?0.96:1);
const zNorm=z=>z.t===1?{bj:z.bj,wf:z.wf,wa:z.wa,hoch:z.ag!=='1-8',gl:z.gl,as:asKey(z.gs),verm:z.ms===2}:{bj:z.bj,wf:z.wf,fl:z.fl,as:asKey(z.gs),verm:z.ms===2,keller:z.ke!==0,zfh:z.ga===17};
const adj=(z,o)=>z.t===1?z.v*ukE(o)/ukE(zNorm(z)):z.v*ukH(o)/ukH(zNorm(z));
const STD={1:{bj:1975,wf:70,wa:10,hoch:false,gl:2,as:'mit',verm:false},2:{bj:1975,wf:130,fl:350,as:'mit',verm:false,keller:true,zfh:false}};
const ZU={u:{l:'unrenoviert',f:.92},n:{l:'normal',f:1},m:{l:'modernisiert',f:1.08}};
function calcRef(z,o){const base=adj(z,o);const m2=base*ZU[o.zu].f;const tot=m2*o.wf;const sp=o.zu==='n'?.08:.1;return{m2,tot,lo:tot*(1-sp),hi:tot*(1+sp)}}
/* ---------- Ende Referenz ---------- */

let seed = 20261213;
const zufall = () => { seed = (seed * 1103515245 + 12345) % 2147483648; return seed / 2147483648; };
const aus = a => a[Math.floor(zufall() * a.length)];
const zz = (a, b) => a + Math.floor(zufall() * (b - a + 1));
function eingabe(t) {
  const o = { wf: zz(15, t === 1 ? 300 : 600), bj: zz(1850, 2026), zu: aus(['u', 'n', 'm']), verm: zufall() < 0.5, as: aus(['ein', 'mit', 'geh']) };
  if (t === 1) Object.assign(o, { gl: zz(0, 12), wa: aus([4, 10, 20, 50, 80, zz(1, 200)]), hoch: zufall() < 0.2 });
  else Object.assign(o, { fl: zz(80, 3000), keller: zufall() < 0.7, zfh: zufall() < 0.3 });
  return o;
}
const nah = (a, b, msg) => assert.ok(Math.abs(a - b) <= 1e-9 * Math.max(1, Math.abs(b)), `${msg}: ${a} != ${b}`);

test('1.000 zufällige Eingaben: gleiches Ergebnis wie der Prototyp', () => {
  for (let i = 0; i < 1000; i++) {
    const z = aus(ZW), o = eingabe(z.t);
    const neu = bewerte(z, o, K), ref = calcRef(z, o);
    nah(neu.eurM2, ref.m2, `€/m² Lage ${z.id}`);
    nah(neu.wert, ref.tot, `Wert Lage ${z.id}`);
    nah(neu.von, ref.lo, 'von'); nah(neu.bis, ref.hi, 'bis');
  }
});

test('Standardwert (Kartenfarbe) gleich dem Prototyp für alle 128 Lagen', () => {
  assert.equal(ZW.length, 128);
  for (const z of ZW) nah(standardwert(z, K), adj(z, STD[z.t]), `Lage ${z.id}`);
});

test('Faktoren erklären den Wert vollständig', () => {
  for (let i = 0; i < 200; i++) {
    const z = aus(ZW), o = eingabe(z.t), b = bewerte(z, o, K);
    const p = b.faktoren.reduce((s, f) => s * f.faktor, z.v);
    nah(p, b.eurM2, 'Produkt der Faktoren');
  }
});

test('jede Koeffizientenstufe wird erreicht', () => {
  for (const [art, feld] of [['e', 'bj'], ['e', 'wa'], ['e', 'wf'], ['h', 'bj'], ['h', 'fl'], ['h', 'wf']]) {
    for (const [grenze, f] of K[art][feld]) {
      const v = Math.min(grenze, 1e6);
      const t = art === 'e' ? 1 : 2;
      const z = ZW.find(x => x.t === t);
      const o = { ...K.standard[t], zu: 'n', [feld]: v };
      nah(bewerte(z, o, K).eurM2, calcRef(z, o).m2, `${art}.${feld} bis ${grenze} (Faktor ${f})`);
    }
  }
});

test('Rundung wie auf der Seite', () => {
  assert.deepEqual(runde({ eurM2: 4567.8, wert: 319746, von: 294166.3, bis: 345325.7 }), { eurM2: 4570, wert: 320000, von: 294000, bis: 345000 });
});

test('Rang und Miete wie im Prototyp', () => {
  const v = verteilung(ZW, 1, K);
  const med = v[Math.floor(v.length / 2)];
  for (const z of ZW.filter(x => x.t === 1)) {
    const s = adj(z, STD[1]); let k = 0; while (k < v.length && v[k] < s) k++;
    assert.equal(rang(z, v, K), Math.round(k / (v.length - 1) * 100));
    nah(miete(z, med, K), 12.4 * Math.sqrt(s / med), 'Miete');
  }
  assert.equal(miete(ZW.find(x => x.t === 2), med, K), null);
});

test('pruefe begrenzt alle Eingaben', () => {
  const o = pruefe({ wf: 99999, bj: 1200, zu: 'x', verm: 'true', as: 'luxus', gl: -3, wa: 'viele', hoch: 1, boese: '<script>' }, 1, K);
  assert.deepEqual(o, { wf: 300, bj: 1850, zu: 'n', verm: true, as: 'mit', gl: 0, wa: 10, hoch: true });
  const h = pruefe({}, 2, K);
  assert.deepEqual(h, { wf: 130, bj: 1975, zu: 'n', verm: false, as: 'mit', fl: 350, keller: true, zfh: false });
  assert.equal(pruefe({ fl: 10 }, 2, K).fl, 80);
});

test('Rückrechnung endet beim heutigen Wert am Stichtag, ab Kaufjahr', () => {
  const z = ZW.find(x => x.t === 1 && seite(x) === 'r');
  const r = rueckrechnung(300000, z, IDX);
  assert.equal(r.length, 12);
  assert.equal(r[r.length - 1].t, 2026);
  assert.equal(r[r.length - 1].wert, 300000);
  assert.equal(r[0].t, 2020.5);
  nah(r[0].wert, 300000 * 100 / 124, 'Anfang rechtsrheinisch');
  assert.equal(rueckrechnung(300000, z, IDX, 2023).every(p => p.t >= 2023), true);
});

test('Lage für Punkt: innerhalb und Nachbarlage', () => {
  const Z = FC.features.map(f => ({ ...f.properties, g: f.geometry }));
  const z = Z.find(x => x.t === 1);
  const r = zoneFuerPunkt(z.lx, z.ly, 1, Z);
  assert.equal(r.zone.id, z.id); assert.equal(r.entf, 0);
  const weit = zoneFuerPunkt(6.75, 51.08, 1, Z);
  assert.ok(weit.zone && weit.entf > 0);
});

/* ---------- Adressen ohne eigene Lage (ENGINE 1.1) ---------- */
import { lagegenauigkeit } from '../shared/wert.js';
test('Lagegenauigkeit: eigene Lage unverändert, Nachbarlage breiter, ab 1,5 km grob', () => {
  const z = ZW.find(x => x.t === 1), o = { ...K.standard[1], zu: 'n' };
  const ohne = bewerte(z, o, K), gleich = bewerte(z, o, K, { entf: 0, lf: 120 });
  assert.equal(ohne.wert, gleich.wert, 'eigene Lage: Faktor wird ignoriert');
  assert.equal(ohne.konfidenz, 'gut');
  const nah = bewerte(z, o, K, { entf: 5, lf: 90 });
  assert.equal(nah.konfidenz, 'mittel');
  assert.ok(Math.abs(nah.wert / ohne.wert - 0.9) < 1e-9);
  assert.ok(Math.abs((nah.bis / nah.wert - 1) - (K.spanne.normal + 0.045)) < 1e-9);
  assert.ok(nah.faktoren.some(f => f.name === 'Lage vor Ort'));
  const weit = bewerte(z, o, K, { entf: 300, lf: 200 });
  assert.equal(weit.konfidenz, 'grob');
  assert.ok(Math.abs(weit.wert / ohne.wert - 1.3) < 1e-9, 'Faktor auf 130 % begrenzt');
  assert.ok(Math.abs((weit.bis / weit.wert - 1) - (K.spanne.normal + 0.12)) < 1e-9, 'Zuschlag höchstens 12 Punkte');
  assert.equal(lagegenauigkeit({ entf: 14 }).konfidenz, 'mittel');
  assert.equal(lagegenauigkeit({ entf: 15 }).konfidenz, 'grob');
});
