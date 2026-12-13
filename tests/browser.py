#!/usr/bin/env python3
"""Browser-Test (Handy 390 px) gegen den lokalen Server mit ENTWICKLUNG=1.

Ablauf: Adresse suchen -> Wert sichtbar -> Speichern -> Anmeldung mit Code
-> Immobilie im Konto mit Wertverlauf. Prueft: keine Konsolenfehler, keine
CSP-Meldung, kein Abruf fremder Hosts. Speichert Bildschirmfotos nach <ausgabe>.

Aufruf: python3 -I tests/browser.py http://127.0.0.1:8788 /tmp/shots [chrome-pfad]
"""
import json, os, sys, time
from urllib.parse import urlparse
from playwright.sync_api import sync_playwright

BASIS, AUS = sys.argv[1], sys.argv[2]
CHROME = sys.argv[3] if len(sys.argv) > 3 else None
os.makedirs(AUS, exist_ok=True)
fehler, fremd, codes = [], [], {}
host = urlparse(BASIS).netloc


def pruefe(bed, text):
    if not bed:
        raise AssertionError(text)
    print('ok  ', text)


with sync_playwright() as p:
    args = ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist']
    b = p.chromium.launch(executable_path=CHROME, args=args) if CHROME else p.chromium.launch(args=args)
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=2, is_mobile=True, has_touch=True)
    pg = ctx.new_page()
    pg.on('console', lambda m: m.type == 'error' and fehler.append(m.text[:300]))
    pg.on('pageerror', lambda e: fehler.append('PAGEERR ' + str(e)[:300]))
    pg.on('request', lambda r: urlparse(r.url).netloc not in (host, '') and not r.url.startswith(('data:', 'blob:')) and fremd.append(r.url))

    def antwort(r):
        if r.url.endswith('/api/auth/start'):
            try:
                codes['start'] = r.json()
            except Exception:
                pass
    pg.on('response', antwort)

    pg.goto(BASIS + '/preis')
    pg.wait_for_function("() => !document.getElementById('load')", timeout=30000)
    pg.wait_for_timeout(2500)
    pg.screenshot(path=f'{AUS}/1-start.png')
    pruefe('/preisatlas/koeln/' in pg.url, 'Kurzlink /preis leitet auf den Atlas')
    pruefe('Was kostet Köln' in pg.inner_text('#sum'), 'Startansicht mit Ø-Preis')

    pg.click('#q')
    pg.type('#q', 'Venloer Str 1', delay=40)
    pg.wait_for_selector('#sug button:has-text("Venloer Straße 1")', timeout=15000)
    pg.screenshot(path=f'{AUS}/2-suche.png')
    pg.click('#sug button:has-text("Venloer Straße 1")')
    pg.wait_for_timeout(2500)
    pruefe('Venloer Straße 1' in pg.inner_text('#sum'), 'Adresse gewählt, Preis pro m² im Blatt')
    pg.screenshot(path=f'{AUS}/3-adresse.png')

    pg.click('#sum')
    pg.wait_for_timeout(800)
    lp = pg.inner_text('.res .v')
    pruefe(lp.endswith('€/m²'), f'Ohne Konto nur Lagepreis pro m²: {lp}')
    pruefe(pg.locator('#body button[data-k="wf"]').count() == 0 and pg.locator('#iwf').count() == 0, 'Ohne Konto keine Eingabe von Wohnfläche, Baujahr usw.')
    pruefe(pg.locator('#rechnen').count() == 1, 'Knopf "Kostenlos Wert berechnen" da')
    pg.screenshot(path=f'{AUS}/4-lagepreis.png', full_page=False)
    pg.evaluate("document.querySelector('.gate').scrollIntoView({block:'center'})"); pg.wait_for_timeout(300)
    pg.screenshot(path=f'{AUS}/4b-gate.png')

    pg.click('#share')
    pg.wait_for_timeout(1500)
    src = pg.get_attribute('#shot', 'src') or ''
    pruefe(src.startswith('data:image/png') and len(src) > 50000, 'Story-Bild erzeugt')
    pg.screenshot(path=f'{AUS}/5-teilen.png')
    pg.click('#mx')

    pruefe(pg.evaluate("localStorage.getItem('ic_atlas')") is None, 'Ohne Häkchen nichts im localStorage')
    pruefe(pg.evaluate("sessionStorage.getItem('ic_atlas')") is not None, 'Eingaben nur im sessionStorage')

    pg.click('#rechnen')
    pg.wait_for_selector('#am')
    email = f'browser-{int(time.time())}@beispiel.de'
    pg.fill('#am', email)
    pg.check('#cn')
    pg.screenshot(path=f'{AUS}/6-anmelden.png')
    pg.click('#af button[type=submit]')
    pg.wait_for_selector('#cc', state='visible', timeout=10000)
    code = codes['start']['entwicklung']['code']
    pg.fill('#cc', code)
    pg.click('#cf button[type=submit]')
    pg.wait_for_url('**/konto/neu/**', timeout=15000)
    pg.wait_for_selector('#vorschau:not([hidden])', timeout=15000)
    pruefe('Venloer Straße 1' in pg.input_value('#q'), 'Nach Anmeldung: Adresse aus dem Atlas vorbelegt')
    pg.fill('#f-wf', '82'); pg.fill('#f-bj', '1962'); pg.wait_for_timeout(300)
    pg.screenshot(path=f'{AUS}/6b-neu-vorbelegt.png', full_page=True)
    pg.click('#nf button[type=submit]')
    pg.wait_for_url('**/konto/immobilie/**', timeout=15000)
    pg.wait_for_selector('.diagramm svg', timeout=10000)
    pruefe('Venloer' in pg.inner_text('h1') and '82 m²' in pg.inner_text('.lead'), 'Immobilie mit eigenen Angaben gespeichert')
    pg.screenshot(path=f'{AUS}/7-konto-immobilie.png', full_page=True)

    # Mit Konto: voller Rechner im Atlas
    pg.goto(BASIS + '/preisatlas/koeln/#a=Venloer Str. 1')
    pg.wait_for_function("() => !document.getElementById('load')", timeout=30000)
    pg.wait_for_timeout(2500)
    pg.click('#sum'); pg.wait_for_timeout(800)
    wert = pg.inner_text('.res .v')
    pruefe(wert.endswith('€') and not wert.endswith('m²'), f'Mit Konto: Marktwert im Atlas {wert}')
    pg.click('button[data-k="verm"][data-v="1"]'); pg.wait_for_timeout(300)
    pruefe(pg.inner_text('.res .v') != wert, 'Vermietet ändert den Wert')
    pruefe('Kapitalanlage' in pg.inner_text('.cta'), 'Bei vermietet: Kapitalanlage-Hinweis statt Ankauf')
    pg.click('button[data-k="verm"][data-v="0"]'); pg.wait_for_timeout(300)

    pg.goto(BASIS + '/konto/')
    pg.wait_for_selector('.obj')
    pruefe(pg.locator('.obj').count() == 1, 'Übersicht zeigt 1 Immobilie')
    pg.screenshot(path=f'{AUS}/8-konto.png', full_page=True)

    pg.goto(BASIS + '/konto/neu/')
    pg.wait_for_selector('#q')
    pg.click('#q'); pg.type('#q', 'Venloer Str 2', delay=30)
    pg.wait_for_selector('#sug button:has-text("Venloer Straße 2")', timeout=15000)
    pg.click('#sug button:has-text("Venloer Straße 2")')
    pg.click('#art button[data-v="2"]')
    pg.wait_for_selector('#vorschau:not([hidden])')
    pg.fill('#f-kp', '450000'); pg.fill('#f-kj', '2018')
    pg.screenshot(path=f'{AUS}/9-neu.png', full_page=True)
    pg.click('#nf button[type=submit]')
    pg.wait_for_url('**/konto/immobilie/**', timeout=15000)
    pg.wait_for_selector('.diagramm svg')
    pruefe('Kaufpreis' in pg.inner_text('.diagramm'), 'Kaufpreis-Linie im Verlauf')
    pg.screenshot(path=f'{AUS}/10-haus.png', full_page=True)

    pg.goto(BASIS + '/konto/einstellungen/')
    pg.wait_for_selector('#dm')
    pg.screenshot(path=f'{AUS}/11-einstellungen.png', full_page=True)
    pg.fill('#dm', email)
    pg.click('#dl')
    pg.wait_for_selector('h1:has-text("Konto gelöscht")')
    pruefe(True, 'Konto gelöscht')

    # Desktop
    pg2 = b.new_page(viewport={'width': 1280, 'height': 800})
    pg2.on('console', lambda m: m.type == 'error' and fehler.append(m.text[:300]))
    pg2.goto(BASIS + '/preisatlas/koeln/#a=Venloer Str. 1')
    pg2.wait_for_function("() => !document.getElementById('load')", timeout=30000)
    pg2.wait_for_timeout(3500)
    pruefe('Venloer Straße 1' in pg2.inner_text('#sum'), 'Direktlink #a= öffnet die Adresse')
    pg2.screenshot(path=f'{AUS}/12-desktop.png')

    b.close()

echte = [f for f in fehler if 'favicon' not in f]
print('Konsolenfehler:', json.dumps(echte, ensure_ascii=False, indent=1))
print('Fremde Hosts:', fremd)
if echte or fremd:
    sys.exit(1)
print('ALLES OK')
