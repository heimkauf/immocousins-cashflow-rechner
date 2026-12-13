/** POST /api/auth/logout - loescht die Sitzung auf dem Server */
import { json, cookieWert, sha256, cookieLoeschen, COOKIE } from '../../../server/plattform.js';

export async function onRequestPost({ request, env }) {
  const id = cookieWert(request, COOKIE);
  if (id && env.PDB) await env.PDB.prepare('DELETE FROM sessions WHERE id_hash = ?').bind(await sha256(id)).run();
  return json({ ok: true }, 200, { 'set-cookie': cookieLoeschen() });
}
