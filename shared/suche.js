/**
 * Adress-Suche fuer Koeln, komplett im Browser. Die Eingabe verlaesst das
 * Geraet nicht. Zweistufig geladen:
 *   strassen.json   beim ersten Fokus (Strassennamen, Mitte, Lagen, Ausdehnung)
 *   hausnr/<s>.json sobald eine Strasse feststeht (alle Hausnummern)
 * Aufbau der Dateien: tools/build_data.py.
 */

/** Wie norm() in tools/build_data.py - beide muessen gleich bleiben. */
export const norm = s => s.toLowerCase().replace(/ß/g, 'ss').replace(/stra(ss|ß)e/g, 'str').replace(/str\./g, 'str').replace(/[^a-z0-9äöü]/g, '');
export const schoen = s => s.replace(/str\.(?=\s|$)/g, 'straße').replace(/Str\.(?=\s|$)/g, 'Straße').replace(/ Po$/, ' (Porz)');
export const lonlat = (dx, dy) => [6.7 + dx / 1e5, 50.8 + dy / 1e5];

const holeJSON = u => fetch(u).then(r => (r.ok ? r.json() : null)).catch(() => null);

/**
 * @param basis z. B. '/daten/koeln/2026.1/'
 */
export function neueSuche(basis) {
  let strassen = null, laedt = null;
  const hausnr = {};
  /* Laedt eine Hausnummern-Datei genau einmal; .fertig haelt den Inhalt. */
  const datei = k => {
    if (!hausnr[k]) {
      const p = holeJSON(basis + 'hausnr/' + k + '.json');
      p.then(d => { p.fertig = d || {}; });
      hausnr[k] = p;
    }
    return hausnr[k];
  };

  const s = {
    bereit: () => !!strassen,
    async lade() {
      if (strassen) return;
      laedt = laedt || holeJSON(basis + 'strassen.json').then(d => {
        strassen = (d || []).map(([name, datei, dx, dy, e, h, de, dh, bb, fe, fh]) => ({ name, k: norm(name), datei, mitte: [dx, dy, e, h, de, dh, fe || 100, fh || 100], bb }));
      });
      await laedt;
    },
    /** Hausnummern einer Strasse, laedt die Datei bei Bedarf. */
    async nummern(str) {
      const d = await datei(str.datei);
      return (d && d[str.name]) || [];
    },
    /**
     * Vorschlaege fuer die Eingabe q.
     * @returns {{liste: object[], nachladen: Promise|null}}
     */
    vorschlaege(q, { plz = {}, zonen = [], art = 1, preis = () => '' } = {}) {
      const liste = [];
      let nachladen = null;
      q = q.trim();
      if (q.length < 2) return { liste, nachladen };
      const m = q.match(/^(.*?)[\s,]+(\d+\s*[a-zA-Z]?)$/);
      const sp = norm(m ? m[1] : q), nr = m ? m[2].replace(/\s/g, '').toLowerCase() : null;
      if (/^5\d{0,4}$/.test(q)) for (const [p, ll] of Object.entries(plz)) if (p.startsWith(q)) liste.push({ ty: 'plz', label: p, sub: 'Postleitzahl in Köln', ll });
      if (strassen && sp.length >= 2) {
        const treffer = strassen.filter(x => x.k.startsWith(sp)).concat(strassen.filter(x => !x.k.startsWith(sp) && x.k.includes(sp))).slice(0, 6);
        for (const st of treffer) {
          if (nr) {
            const geladen = datei(st.datei).fertig;
            if (!geladen) {
              const p = datei(st.datei).then(() => {});
              nachladen = nachladen ? Promise.all([nachladen, p]) : p;
            } else {
              const a = (geladen[st.name] || []).find(x => x[0].toLowerCase() === nr);
              if (a) { liste.push({ ty: 'adr', label: schoen(st.name) + ' ' + a[0], sub: 'Adresse', a, st }); continue; }
            }
          }
          liste.push({ ty: 'str', label: schoen(st.name), sub: nr ? (hausnr[st.datei] && hausnr[st.datei].fertig ? 'Hausnummer nicht gefunden, Straße zeigen' : 'Hausnummer wird gesucht …') : 'Straße · Hausnummer ergänzen', st });
        }
      }
      const zq = norm(q);
      for (const z of zonen.filter(z => z.t === art && norm(z.n).includes(zq)).slice(0, 4)) liste.push({ ty: 'zone', label: z.n, sub: 'Lage · ' + preis(z), z });
      if (!strassen) liste.push({ ty: 'wait', label: 'Adressen werden geladen …', sub: '' });
      return { liste: liste.slice(0, 8), nachladen };
    },
    /** Adresse "Strasse Nr" direkt aufloesen (fuer #a=...). */
    async finde(text) {
      await s.lade();
      const m = text.trim().match(/^(.*?)[\s,]+(\d+\s*[a-zA-Z]?)$/);
      if (!m) return null;
      const sp = norm(m[1]), nr = m[2].replace(/\s/g, '').toLowerCase();
      const st = strassen.find(x => x.k === sp);
      if (!st) return null;
      const a = (await s.nummern(st)).find(x => x[0].toLowerCase() === nr);
      return a ? { label: schoen(st.name) + ' ' + a[0], a, st } : null;
    },
  };
  return s;
}

/** Ort-Objekt aus einem Adress-Eintrag [nr, dx, dy, etw, haus, de, dh, fe, fh]. */
export function ortAusAdresse(label, a, strasse) {
  return { label, strasse, hausnr: a[0], ll: lonlat(a[1], a[2]), zz: [a[3], a[4]], d: [a[5] || 0, a[6] || 0], lf: [a[7] || 100, a[8] || 100] };
}
/** Lage-Angabe fuer bewerte() aus einem Ort und der Art (1 Wohnung, 2 Haus). */
export const lageVon = (ort, t) => (ort && ort.d ? { entf: ort.d[t - 1] || 0, lf: ort.lf ? ort.lf[t - 1] : 100 } : undefined);
