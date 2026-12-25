-- Investor-Brief: Eintragungen mit Bestätigung per E-Mail (Double-Opt-in).
-- Anlegen:  npx wrangler d1 execute immocousins-leads-eu --remote --file=schema-brief.sql
CREATE TABLE IF NOT EXISTS brief (
  id             INTEGER PRIMARY KEY AUTOINCREMENT,
  email          TEXT    NOT NULL UNIQUE,   -- klein geschrieben
  status         TEXT    NOT NULL,          -- 'offen', 'aktiv' oder 'abgemeldet'
  textfassung    TEXT    NOT NULL,          -- welcher Einwilligungstext galt
  seite          TEXT,                      -- auf welcher Seite eingetragen
  angemeldet     TEXT    NOT NULL,
  bestaetigt     TEXT,
  abgemeldet     TEXT,
  letzte_mail    TEXT,
  mails          INTEGER NOT NULL DEFAULT 0, -- Bestätigungsmails seit der Anmeldung
  bestaetigung   TEXT,                      -- SHA-256 des Schlüssels aus der Bestätigungsmail
  abmeldung      TEXT    NOT NULL UNIQUE    -- Schlüssel für den Abmeldelink
);
CREATE UNIQUE INDEX IF NOT EXISTS idx_brief_bestaetigung ON brief(bestaetigung);
CREATE INDEX IF NOT EXISTS idx_brief_status ON brief(status, angemeldet);
