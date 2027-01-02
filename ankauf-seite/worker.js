/**
 * Vorgeschaltet vor die fertigen Dateien in ./site (beide Worker, Startseite und Ankauf).
 * Erledigt zwei Dinge, die reine Dateien nicht können:
 *   1. http:// dauerhaft auf https:// umleiten
 *   2. andere Subdomains durchlassen. Die Route der Startseite trifft auch
 *      sanierung.immocousins.de/, dort antwortet das eigene Pages-Projekt.
 */
const EIGENE = ['immocousins.de', 'www.immocousins.de'];

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    const zone = url.hostname === 'immocousins.de' || url.hostname.endsWith('.immocousins.de');
    if (zone && url.protocol === 'http:') {
      url.protocol = 'https:';
      return Response.redirect(url.href, 301);
    }
    if (zone && !EIGENE.includes(url.hostname)) return fetch(request);
    return env.ASSETS.fetch(request);
  },
};
