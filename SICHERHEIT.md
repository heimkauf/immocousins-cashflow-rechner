# Sicherheit und Datenschutz – Preisatlas und Nutzerkonto

Stand: 13.12.2026. Gilt für `/preisatlas/*`, `/konto/*`, `/ankauf/*` und `/api/*`.

## Was wir speichern

| Daten | Wo | Wie lange |
|---|---|---|
| E-Mail-Adresse | D1 `immocousins-plattform` (Jurisdiktion EU), Tabelle `users` | bis zur Löschung des Kontos |
| Immobilien (Adresse, Merkmale, optional Kaufjahr/-preis/Kaltmiete) | `properties` | bis zur Löschung |
| Schätzwerte (Schnappschüsse, nur anfügen) | `valuations` | bis zur Löschung |
| Einwilligungen mit Wortlaut, Version, Zeitpunkt, Weg | `consents` | nach Kontolöschung nur noch mit E-Mail-Hash (Frist: Anwalt) |
| Login-Token und Code | `login_tokens`, nur SHA-256 | 15 Minuten gültig, nach 1 Stunde gelöscht |
| Sitzung | `sessions`, nur SHA-256 der Kennung | 30 Tage, verlängert bei Nutzung |
| Rate-Limit-Zähler | `rate_limits`, E-Mail als Hash, IP als HMAC mit täglichem Schlüssel | 24 Stunden |

Nicht gespeichert: Passwörter, IP-Adressen im Klartext, Browserkennung, Tracking. Der Schnell-Check rechnet im Browser; Adresse und Angaben verlassen das Gerät nur beim Speichern oder im Ankauf-Formular mit Häkchen.

## Schutzmaßnahmen

- Anmeldung ohne Passwort: Link (32 Zufallsbytes) oder 6-stelliger Code, 15 Minuten, einmal nutzbar, höchstens 5 Fehlversuche je Code.
- Antwort von `/api/auth/start` ist für bekannte und unbekannte Adressen gleich.
- Rate-Limit: je Adresse 3 Mails in 15 Minuten und 10 am Tag, je IP 10 Anfragen pro Stunde. Zusätzlich im Cloudflare-Dashboard eine WAF-Rate-Limit-Regel auf `/api/auth/*` anlegen.
- Cookie `__Host-ic_sitzung`: HttpOnly, Secure, SameSite=Lax, Path=/.
- Schreibende API-Aufrufe nur mit eigenem `Origin` (`functions/api/_middleware.js`), nur `application/json`, Größe begrenzt.
- Jede Abfrage auf Konto-Daten enthält `user_id = ?`; IDs sind UUIDs. Fremde Immobilien liefern 404 (Test vorhanden).
- Der Server rechnet Schätzwerte selbst (`shared/wert.js`), Werte vom Browser werden nie übernommen.
- CSP für Atlas, Konto, Ankauf: nur eigene Skripte, keine Inline-Skripte, keine fremden Hosts. Konto: `frame-ancestors 'none'`, `no-store`, `noindex`.
- Honeypot im Anmelde- und Ankauf-Formular.

## Geheimnisse (nur als Secret im Pages-Projekt, nie im Repo)

`RESEND_API_KEY` (besteht), `HMAC_SCHLUESSEL` (neu, mindestens 32 Zufallszeichen), `ADMIN_TOKEN` (mindestens 32 Zufallszeichen, schuetzt `/api/intern/leads`; ohne Secret antwortet die Route mit 404), optional `MAIL_VON_KONTO`, `MAIL_AN` (Empfaenger der Lead-Mails, Standard verwaltung@heimkauf.de).

Leads (Verkauf/Kaufsuche): Kontaktdaten erscheinen in der internen Liste und in der Lead-Mail nur mit Kontakt-Einwilligung (Protokoll in `consents`, Zwecke `kontakt` und `kaufsuche`). Ohne Einwilligung nur Lage, Art, Groesse, Schaetzwert. Hoechstens 6 Lead-Mails je Konto und Tag. Admin-Fehlversuche: 10 je IP und Stunde.
`ENTWICKLUNG=1` nur lokal: Der Code steht dann in der API-Antwort. Niemals im Pages-Projekt setzen.

## Vor dem Go-live (Pflicht)

1. Anwalt: Datenschutzerklärung (Abschnitte 3a, 3b), Nutzungsbedingungen, Impressum, Einwilligungstexte (`shared/texte.js`), Haftungshinweis, Wording zur Datenquelle, Interessenkonflikt.
2. Textversionen in `shared/texte.js` von `…-2026-12-entwurf` auf die Freigabe-Version setzen; Entwurfsvermerke entfernen. `deploy.sh` bricht sonst ab.
3. Auftragsverarbeitung Cloudflare und Resend abgeschlossen und abgelegt.
4. D1 `immocousins-plattform` mit `--jurisdiction=eu` anlegen, im Dashboard prüfen, Migration einspielen, Binding `PDB` in `wrangler.toml`.
5. `HMAC_SCHLUESSEL` setzen, WAF-Regel anlegen, Resend Pro buchen.
6. Vorschau-Deploy, `tests/browser.py` und Abnahme am Handy (Safari iOS, Chrome Android, Instagram-Browser).
7. Hinweis: Die bestehende Datenschutzerklärung nennt für die alte Lead-Datenbank `immocousins-leads` „Speicherort EU“. Die Datenbank hat nur einen Standort-Hinweis (EEUR), keine EU-Jurisdiktion. Mit dem Anwalt klären oder Leads in Phase 2 umziehen.

## Datenpanne

1. Sofort: betroffene Zugänge sperren (Secret rotieren, Sitzungen löschen: `DELETE FROM sessions`).
2. Navid Chenari informieren. Er entscheidet über die Meldung.
3. Meldung an die Aufsicht binnen 72 Stunden ab Kenntnis (Art. 33 DSGVO): Landesbeauftragte für Datenschutz und Informationsfreiheit NRW, Kavalleriestr. 2–4, 40213 Düsseldorf, https://www.ldi.nrw.de.
4. Bei hohem Risiko Betroffene informieren (Art. 34 DSGVO).
5. Vorgang dokumentieren (was, wann, wer betroffen, Maßnahmen).
