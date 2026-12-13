-- Kaufpreisdaten: urspruenglich Einwilligung je Immobilie. Seit 13.12.2026 berechtigtes
-- Interesse mit Widerspruch je Konto (consents, zweck 'kaufpreisdaten', erteilt = 0).
-- properties.kaufpreis_freigabe wird nicht mehr genutzt.
-- consents: neuer Zweck 'kaufpreisdaten'. CHECK laesst sich nur per Neuaufbau aendern.
CREATE TABLE consents_neu (
  id          TEXT PRIMARY KEY,
  user_id     TEXT REFERENCES users(id) ON DELETE SET NULL,
  email_hash  TEXT NOT NULL,
  zweck       TEXT NOT NULL CHECK (zweck IN ('nutzung','benachrichtigung','werbung','kontakt','kaufsuche','kaufpreisdaten')),
  erteilt     INTEGER NOT NULL,
  textversion TEXT NOT NULL,
  wortlaut    TEXT NOT NULL,
  weg         TEXT NOT NULL,
  zeitpunkt   TEXT NOT NULL
);
INSERT INTO consents_neu (id, user_id, email_hash, zweck, erteilt, textversion, wortlaut, weg, zeitpunkt)
  SELECT id, user_id, email_hash, zweck, erteilt, textversion, wortlaut, weg, zeitpunkt FROM consents;
DROP TABLE consents;
ALTER TABLE consents_neu RENAME TO consents;
CREATE INDEX idx_consents_user ON consents(user_id, zweck, zeitpunkt);

ALTER TABLE properties ADD COLUMN kaufpreis_freigabe INTEGER NOT NULL DEFAULT 0;
