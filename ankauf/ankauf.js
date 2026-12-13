/* Ankauf-Formular. Angaben aus dem Preisatlas gehen nur mit, wenn das Haekchen gesetzt ist. */
const $ = id => document.getElementById(id);
let vor = null;
try { vor = JSON.parse(sessionStorage.getItem('ic_vormerkung') || 'null'); } catch (e) { vor = null; }
const fmt = n => Math.round(n).toLocaleString('de-DE');
if (vor && vor.angaben) {
  const a = vor.angaben;
  $('ot').textContent = `${vor.strasse ? vor.strasse + ' ' + (vor.hausnr || '') + ', ' : ''}${vor.lage || ''} · ${vor.art === 1 ? 'Wohnung' : 'Haus'} ${fmt(a.wf)} m², Baujahr ${a.bj}, ${a.verm ? 'vermietet' : 'frei'}`;
  $('obj').hidden = false;
}
$('f').addEventListener('submit', async e => {
  e.preventDefault();
  const fe = t => { $('fe').textContent = t; $('fe').hidden = !t; };
  const daten = {
    quelle: 'ankauf',
    vorname: $('vn').value, nachname: $('nn').value, email: $('em').value, telefon: $('tel').value,
    nachricht: $('na').value, website: $('ws').value, einwilligung: $('ds').checked,
    objekt: vor && $('om').checked ? vor : null,
  };
  if (!daten.vorname.trim() || !daten.nachname.trim()) return fe('Bitte Vor- und Nachnamen angeben.');
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(daten.email.trim())) return fe('Bitte eine gültige E-Mail-Adresse angeben.');
  if (!daten.einwilligung) return fe('Bitte den Datenschutzhinweis bestätigen.');
  fe('');
  const b = $('f').querySelector('button[type=submit]'); b.disabled = true; b.textContent = 'Wird gesendet …';
  try {
    const r = await fetch('/api/lead', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(daten) });
    const j = await r.json().catch(() => ({}));
    if (!r.ok || j.ok === false) throw new Error(j.fehler || 'Fehler');
    $('f').hidden = true; $('danke').hidden = false; $('danke').scrollIntoView({ behavior: 'smooth' });
  } catch (x) {
    fe(x.message && x.message !== 'Fehler' ? x.message : 'Senden hat nicht geklappt. Bitte später erneut versuchen.');
    b.disabled = false; b.textContent = 'Anfrage senden';
  }
});
