-- Plattform-Datenbank immocousins-plattform (D1, Jurisdiktion EU)
-- Anlegen:  npx wrangler d1 create immocousins-plattform --jurisdiction=eu
-- Einspielen: npx wrangler d1 migrations apply immocousins-plattform --remote
-- D1 prueft Fremdschluessel standardmaessig (ON DELETE CASCADE greift).
-- Zeiten: ISO-8601 in UTC. IDs: crypto.randomUUID().

-- Konten -------------------------------------------------------------
CREATE TABLE users (
  id              TEXT PRIMARY KEY,
  email           TEXT NOT NULL UNIQUE,          -- kleingeschrieben, getrimmt
  erstellt        TEXT NOT NULL,
  letzter_login   TEXT,
  benachrichtigen INTEGER NOT NULL DEFAULT 0,    -- 1 = Mail bei neuen Daten
  warnung_inaktiv TEXT                           -- Zeitpunkt der Loesch-Vorwarnung
);

-- Einmal-Tokens fuer Magic Link und Code ----------------------------
CREATE TABLE login_tokens (
  id          TEXT PRIMARY KEY,
  email       TEXT NOT NULL,
  token_hash  TEXT NOT NULL UNIQUE,              -- SHA-256 des Link-Tokens
  code_hash   TEXT NOT NULL,                     -- SHA-256(code || id)
  fehlversuche INTEGER NOT NULL DEFAULT 0,
  einwilligung_json TEXT,                        -- beim Start angekreuzte Haekchen
  vormerkung_json   TEXT,                        -- Immobilie aus dem Schnell-Check
  erstellt    TEXT NOT NULL,
  laeuft_ab   TEXT NOT NULL,
  benutzt     TEXT
);
CREATE INDEX idx_tokens_email ON login_tokens(email, erstellt);

CREATE TABLE sessions (
  id_hash     TEXT PRIMARY KEY,                  -- SHA-256 der Sitzungs-ID
  user_id     TEXT NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  erstellt    TEXT NOT NULL,
  zuletzt     TEXT NOT NULL,
  laeuft_ab   TEXT NOT NULL
);
CREATE INDEX idx_sessions_user ON sessions(user_id);

-- Immobilien ---------------------------------------------------------
CREATE TABLE properties (
  id          TEXT PRIMARY KEY,
  user_id     TEXT NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  bezeichnung TEXT,                              -- "Wohnung Ehrenfeld"
  region      TEXT NOT NULL DEFAULT 'koeln',
  strasse     TEXT NOT NULL,
  hausnr      TEXT,
  plz         TEXT,
  ort         TEXT NOT NULL DEFAULT 'Köln',
  lon         REAL NOT NULL,
  lat         REAL NOT NULL,
  art         INTEGER NOT NULL CHECK (art IN (1,2)),   -- 1 Wohnung, 2 Haus
  zone_id     TEXT NOT NULL,                     -- Zonennummer der gewaehlten Art
  zone_entf   INTEGER NOT NULL DEFAULT 0,        -- Entfernung in 100 m, wenn Nachbarlage
  angaben_json TEXT NOT NULL,                    -- {wf,bj,zu,verm,gl,wa,hoch,as} bzw. {wf,bj,zu,verm,fl,keller,zfh,as}
  kaufjahr    INTEGER,
  kaufpreis   INTEGER,
  kaltmiete   INTEGER,                           -- Euro/Monat, Angabe des Nutzers
  erstellt    TEXT NOT NULL,
  geaendert   TEXT NOT NULL
);
CREATE INDEX idx_properties_user ON properties(user_id);

-- Schnappschuesse (nie ueberschreiben, nur anfuegen) -----------------
CREATE TABLE valuations (
  id            TEXT PRIMARY KEY,
  property_id   TEXT NOT NULL REFERENCES properties(id) ON DELETE CASCADE,
  erstellt      TEXT NOT NULL,
  anlass        TEXT NOT NULL CHECK (anlass IN ('anlage','daten','angaben','ereignis','methodik')),
  datenstand    TEXT NOT NULL,                   -- z. B. 'koeln-2026.1'
  engine        TEXT NOT NULL,                   -- Version des Rechenmoduls
  angaben_json  TEXT NOT NULL,                   -- Eingaben zum Zeitpunkt
  zone_id       TEXT NOT NULL,
  eur_m2        INTEGER NOT NULL,
  wert          INTEGER NOT NULL,
  von           INTEGER NOT NULL,
  bis           INTEGER NOT NULL
);
CREATE INDEX idx_valuations_property ON valuations(property_id, erstellt);

CREATE TABLE property_events (
  id          TEXT PRIMARY KEY,
  property_id TEXT NOT NULL REFERENCES properties(id) ON DELETE CASCADE,
  datum       TEXT NOT NULL,                     -- 'JJJJ' oder 'JJJJ-MM'
  art         TEXT NOT NULL CHECK (art IN ('modernisierung','vermietet','frei','kauf','sonstiges')),
  notiz       TEXT,
  kosten      INTEGER,
  vorher_json TEXT,                              -- Angaben vor dem Ereignis
  erstellt    TEXT NOT NULL
);
CREATE INDEX idx_events_property ON property_events(property_id, datum);

-- Einwilligungen (Protokoll, nur anfuegen) ---------------------------
CREATE TABLE consents (
  id          TEXT PRIMARY KEY,
  user_id     TEXT REFERENCES users(id) ON DELETE SET NULL,
  email_hash  TEXT NOT NULL,                     -- SHA-256, bleibt als Nachweis nach Loeschung
  zweck       TEXT NOT NULL CHECK (zweck IN ('nutzung','benachrichtigung','werbung')),
  erteilt     INTEGER NOT NULL,                  -- 1 erteilt, 0 widerrufen
  textversion TEXT NOT NULL,                     -- z. B. 'werbung-2027-01'
  wortlaut    TEXT NOT NULL,                     -- angezeigter Text im Volltext
  weg         TEXT NOT NULL,                     -- 'registrierung','einstellungen','abmeldelink'
  zeitpunkt   TEXT NOT NULL
);
CREATE INDEX idx_consents_user ON consents(user_id, zweck, zeitpunkt);

-- Leads (Obermenge der bisherigen Tabelle) ---------------------------
CREATE TABLE leads (
  id           INTEGER PRIMARY KEY AUTOINCREMENT,
  erstellt     TEXT NOT NULL,
  quelle       TEXT NOT NULL,                    -- 'rechner','kontakt','ankauf','atlas','konto'
  user_id      TEXT REFERENCES users(id) ON DELETE SET NULL,
  vorname      TEXT,
  nachname     TEXT,
  email        TEXT NOT NULL,
  telefon      TEXT,
  nachricht    TEXT,
  objekt_json  TEXT,                             -- nur wenn "Angaben mitsenden" angekreuzt
  einwilligung INTEGER NOT NULL
);
CREATE INDEX idx_leads_erstellt ON leads(erstellt);

-- Datenstaende und Mail-Warteschlange --------------------------------
CREATE TABLE data_releases (
  id          TEXT PRIMARY KEY,                  -- 'koeln-2026.1'
  region      TEXT NOT NULL,
  stichtag    TEXT NOT NULL,                     -- '2026-01-01'
  art         TEXT NOT NULL CHECK (art IN ('lagewerte','index','methodik')),
  eingespielt TEXT NOT NULL,
  notiz       TEXT
);

CREATE TABLE mail_outbox (
  id          TEXT PRIMARY KEY,
  user_id     TEXT NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  art         TEXT NOT NULL,                     -- 'neue_daten','inaktiv_warnung'
  release_id  TEXT,
  erstellt    TEXT NOT NULL,
  gesendet    TEXT,
  fehler      TEXT,
  UNIQUE (user_id, art, release_id)              -- nie doppelt senden
);

-- Rate-Limit (kurzlebig) ---------------------------------------------
CREATE TABLE rate_limits (
  schluessel  TEXT NOT NULL,                     -- 'mail:<hash>' oder 'ip:<hmac>'
  fenster     TEXT NOT NULL,                     -- z. B. '2027-01-15T10'
  anzahl      INTEGER NOT NULL DEFAULT 0,
  PRIMARY KEY (schluessel, fenster)
);
