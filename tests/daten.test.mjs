/** Plausibilitaet der erzeugten Daten (tools/build_data.py). */
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync, readdirSync, statSync } from 'node:fs';
import { norm } from '../shared/suche.js';

const D = new URL('../daten/koeln/2026.1/', import.meta.url);
const lies = f => JSON.parse(readFileSync(new URL(f, D)));
const zonen = lies('zonen.json').features.map(f => f.properties);
const strassen = lies('strassen.json');

test('128 Lagen mit Namen und plausiblen Werten', () => {
  assert.equal(zonen.length, 128);
  assert.equal(zonen.filter(z => z.t === 1).length, 59);
  assert.equal(zonen.filter(z => z.t === 2).length, 69);
  for (const z of zonen) {
    assert.ok(z.n && z.n.trim(), 'Name');
    assert.ok(z.v >= 1000 && z.v <= 15000, `Wert ${z.id}: ${z.v}`);
    assert.equal(z.i, zonen.indexOf(z));
  }
});

test('zonenwerte.json = zonen.json ohne Grenzen', () => {
  assert.deepEqual(lies('zonenwerte.json'), zonen);
});

test('jede Adresse hat gültige Lagen beider Arten', () => {
  let n = 0;
  const dateien = readdirSync(new URL('hausnr/', D));
  for (const f of dateien) {
    const d = lies('hausnr/' + f);
    for (const [st, liste] of Object.entries(d)) {
      assert.ok(st.trim(), 'Straßenname');
      for (const a of liste) {
        n++;
        assert.ok(zonen[a[3]] && zonen[a[3]].t === 1, `${st} ${a[0]}: Wohnlage`);
        assert.ok(zonen[a[4]] && zonen[a[4]].t === 2, `${st} ${a[0]}: Hauslage`);
        assert.ok(a[1] > 0 && a[1] < 60000 && a[2] > 0 && a[2] < 35000, `${st} ${a[0]}: Koordinate`);
      }
    }
    assert.ok(statSync(new URL('hausnr/' + f, D)).size < 1.5e6, `${f} zu groß`);
  }
  assert.equal(n, 165879);
});

test('Straßenindex passt zu den Hausnummer-Dateien und zu norm()', () => {
  assert.equal(strassen.length, 5310);
  const map = {};
  for (const [name, datei] of strassen) {
    const k = norm(name)[0] || '_';
    assert.equal(datei, { 'ä': 'a', 'ö': 'o', 'ü': 'u' }[k] || k, name);
    map[datei] = map[datei] || lies('hausnr/' + datei + '.json');
    assert.ok(map[datei][name], `${name} fehlt in ${datei}.json`);
  }
});

test('Koeffizienten und Index vollständig', () => {
  const K = lies('koeff.json'), I = lies('index.json');
  for (const f of ['bj', 'wa', 'wf']) assert.ok(K.e[f].length > 2);
  for (const f of ['bj', 'fl', 'wf']) assert.ok(K.h[f].length > 2);
  for (const t of ['1', '2']) for (const s of ['l', 'r']) assert.equal(I.werte[t][s].length, 12);
});

test('Lagefaktor: jede Adresse ohne eigene Lage hat fe/fh zwischen 70 und 130', () => {
  const D2 = new URL('../daten/koeln/2026.1/', import.meta.url);
  for (const f of readdirSync(new URL('hausnr/', D2))) {
    const d = JSON.parse(readFileSync(new URL('hausnr/' + f, D2)));
    for (const liste of Object.values(d)) for (const a of liste) {
      if (a.length <= 5) continue;
      assert.equal(a.length, 9, JSON.stringify(a));
      assert.ok(a[7] >= 70 && a[7] <= 130 && a[8] >= 70 && a[8] <= 130, JSON.stringify(a));
    }
  }
});

test('Stadtteil-Seiten: 86 Stadtteile, keine Behörde genannt, Sitemap vollständig', () => {
  const st = JSON.parse(readFileSync(new URL('../daten/koeln/2026.1/stadtteile.json', import.meta.url)));
  assert.equal(st.length, 86);
  const sitemap = readFileSync(new URL('../sitemap.xml', import.meta.url), 'utf8');
  for (const s of st) {
    assert.ok(s.wohnung > 1500 && s.wohnung < 12000 && s.haus > 1500 && s.haus < 12000, s.name);
    const h = readFileSync(new URL(`../preisatlas/koeln/${s.slug}/index.html`, import.meta.url), 'utf8');
    assert.ok(!/gutachter|bodenrichtwert|boris/i.test(h), s.slug + ' nennt die Quelle');
    assert.ok(!/<script(?![^>]*application\/ld\+json)/i.test(h), s.slug + ' hat ausführbares Skript');
    assert.ok(sitemap.includes(`/preisatlas/koeln/${s.slug}/`), s.slug + ' fehlt in sitemap.xml');
  }
});
