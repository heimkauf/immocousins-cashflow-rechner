-- 0003: Lagefaktor fuer Adressen ohne eigene Lage (Bodenpreisniveau vor Ort, siehe tools/build_data.py)
-- 100 = keine Anpassung. Bestehende Immobilien behalten 100, bis die Lage neu gewaehlt wird.
ALTER TABLE properties ADD COLUMN lage_faktor INTEGER NOT NULL DEFAULT 100;
