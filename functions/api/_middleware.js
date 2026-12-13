/**
 * Gilt fuer alle /api/*-Aufrufe (nicht fuer statische Dateien wie Kacheln).
 * Schreibende Aufrufe nur von den eigenen Seiten (Origin-Pruefung, CSRF-Schutz
 * zusaetzlich zu SameSite=Lax). Fehler werden nie mit Details nach aussen gegeben.
 */
import { herkunftOk, fehler } from '../../server/plattform.js';

export async function onRequest(context) {
  const { request, env } = context;
  const m = request.method;
  const pfad = new URL(request.url).pathname;
  /* lead.js prueft seine Herkunft selbst (bestehendes Verhalten, erlaubt fehlenden Origin) */
  if (m !== 'GET' && m !== 'HEAD' && pfad !== '/api/lead' && !herkunftOk(request, env)) {
    return fehler('Ungültige Herkunft.', 403);
  }
  try {
    const antwort = await context.next();
    if (pfad !== '/api/lead' && !antwort.headers.has('cache-control')) {
      const a = new Response(antwort.body, antwort);
      a.headers.set('cache-control', 'no-store');
      return a;
    }
    return antwort;
  } catch (e) {
    console.error('api-fehler', pfad, e && e.message);
    return fehler('Da ist etwas schiefgelaufen. Bitte später erneut versuchen.', 500);
  }
}
