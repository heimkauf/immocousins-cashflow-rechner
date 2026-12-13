-- Freiwillige Detailangaben (Aussenbereich, Aufzug, Stellplatz, Heizung,
-- Energieklasse, Modernisierungen) als JSON. Fliessen nicht in die Schaetzung ein.
ALTER TABLE properties ADD COLUMN details_json TEXT;
