-- 0002: Vorhaben je Immobilie (verkaufen?), Kaufsuche je Konto, Kontakt-Einwilligungen
-- Einspielen: npx wrangler d1 migrations apply immocousins-plattform --remote

ALTER TABLE properties ADD COLUMN vorhaben TEXT NOT NULL DEFAULT 'beobachten'
  CHECK (vorhaben IN ('beobachten','verkauf_ueberlegt','verkauf_geplant'));
ALTER TABLE properties ADD COLUMN verkauf_zeitraum TEXT;      -- '0-6','6-12','spaeter'
ALTER TABLE properties ADD COLUMN kontakt INTEGER NOT NULL DEFAULT 0;  -- 1 = "meldet euch mit Angebot"
ALTER TABLE properties ADD COLUMN vorhaben_geaendert TEXT;
CREATE INDEX idx_properties_vorhaben ON properties(vorhaben, vorhaben_geaendert);

ALTER TABLE users ADD COLUMN telefon TEXT;                    -- freiwillig, nur fuer Rueckruf
ALTER TABLE users ADD COLUMN kaufsuche_json TEXT;             -- {aktiv,art[],zweck,budget,wo,zeitraum,kontakt}
ALTER TABLE users ADD COLUMN kaufsuche_geaendert TEXT;

-- consents: neue Zwecke 'kontakt' (Verkauf) und 'kaufsuche'. CHECK laesst sich nur per Neuaufbau aendern.
CREATE TABLE consents_neu (
  id          TEXT PRIMARY KEY,
  user_id     TEXT REFERENCES users(id) ON DELETE SET NULL,
  email_hash  TEXT NOT NULL,
  zweck       TEXT NOT NULL CHECK (zweck IN ('nutzung','benachrichtigung','werbung','kontakt','kaufsuche')),
  erteilt     INTEGER NOT NULL,
  textversion TEXT NOT NULL,
  wortlaut    TEXT NOT NULL,
  weg         TEXT NOT NULL,                     -- auch 'immobilie:<id>', 'kaufsuche'
  zeitpunkt   TEXT NOT NULL
);
INSERT INTO consents_neu (id, user_id, email_hash, zweck, erteilt, textversion, wortlaut, weg, zeitpunkt)
  SELECT id, user_id, email_hash, zweck, erteilt, textversion, wortlaut, weg, zeitpunkt FROM consents;
DROP TABLE consents;
ALTER TABLE consents_neu RENAME TO consents;
CREATE INDEX idx_consents_user ON consents(user_id, zweck, zeitpunkt);
