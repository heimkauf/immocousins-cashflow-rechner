#!/usr/bin/env python3
"""PDF-Wertbericht: Atlas -> Wert berechnen -> Anmeldung -> Angaben -> Bericht -> A4-PDF (7 Seiten).
Aufruf: python3 -I tests/bericht.py http://127.0.0.1:8788 /tmp/bericht [chrome-pfad]
"""
import sys, time
from urllib.parse import urlparse
from playwright.sync_api import sync_playwright
import os
B = sys.argv[1]; A = sys.argv[2]; os.makedirs(A, exist_ok=True)
CHROME = sys.argv[3] if len(sys.argv) > 3 else None
fehler=[]; codes={}
with sync_playwright() as p:
    args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']
    b=p.chromium.launch(executable_path=CHROME, args=args) if CHROME else p.chromium.launch(args=args)
    ctx=b.new_context(viewport={'width':390,'height':844}, device_scale_factor=2, is_mobile=True, has_touch=True)
    pg=ctx.new_page()
    pg.on('console', lambda m: m.type=='error' and fehler.append(m.text[:300]))
    pg.on('pageerror', lambda e: fehler.append('PAGEERR '+str(e)[:300]))
    def antwort(r):
        if r.url.endswith('/api/auth/start'):
            try: codes['start']=r.json()
            except Exception: pass
    pg.on('response', antwort)
    pg.goto(B+'/preisatlas/koeln/')
    pg.wait_for_function("() => !document.getElementById('load')", timeout=30000)
    pg.wait_for_timeout(2000)
    pg.click('#q'); pg.type('#q','Venloer Str 1', delay=40)
    pg.wait_for_selector('#sug button:has-text("Venloer Straße 1")', timeout=15000)
    pg.click('#sug button:has-text("Venloer Straße 1")'); pg.wait_for_timeout(2000)
    pg.click('#sum'); pg.wait_for_timeout(800)
    pg.evaluate("document.querySelector('.gate').scrollIntoView({block:'center'})"); pg.wait_for_timeout(300)
    pg.screenshot(path=f'{A}/1-atlas-gate.png')
    pg.click('#rechnen'); pg.wait_for_selector('#am')
    pg.screenshot(path=f'{A}/2-login.png')
    pg.fill('#am', f'pdf-{int(time.time())}@beispiel.de'); pg.check('#cn')
    pg.click('#af button[type=submit]'); pg.wait_for_selector('#cc', state='visible', timeout=10000)
    pg.fill('#cc', codes['start']['entwicklung']['code']); pg.click('#cf button[type=submit]')
    pg.wait_for_url('**/konto/neu/**', timeout=15000)
    pg.wait_for_selector('#vorschau:not([hidden])', timeout=15000)
    pg.click('button[data-k="verm"][data-v="1"]'); pg.wait_for_timeout(200)
    pg.click('#nf button[type=submit]'); pg.wait_for_url('**/konto/immobilie/**', timeout=15000)
    pg.click('a[href^="/konto/bericht/"]'); pg.wait_for_url('**/konto/bericht/**', timeout=15000)
    pg.wait_for_selector('.blatt .mw', timeout=10000); pg.wait_for_timeout(800)
    print('URL', pg.url)
    pg.screenshot(path=f'{A}/3-bericht-handy.png', full_page=True)
    url=pg.url
    # Desktop + PDF
    ctx2=b.new_context(viewport={'width':1280,'height':900}, storage_state=ctx.storage_state())
    d=ctx2.new_page(); d.on('pageerror', lambda e: fehler.append('PAGEERR2 '+str(e)[:300]))
    d.goto(url); d.wait_for_selector('.blatt .mw'); d.wait_for_timeout(800)
    d.screenshot(path=f'{A}/4-bericht-desktop.png', full_page=True)
    d.emulate_media(media='print')
    print('pages-fit', d.evaluate("[...document.querySelectorAll('.blatt')].map(b=>[b.scrollHeight,b.clientHeight])"))
    d.pdf(path=f'{A}/bericht.pdf', format='A4', print_background=True, prefer_css_page_size=True)
    # Wieder anmelden -> direkter Weg ohne Formular
    pg.goto(B+'/preisatlas/koeln/'); pg.wait_for_function("() => !document.getElementById('load')", timeout=30000); pg.wait_for_timeout(1500)
    pg.click('#q'); pg.type('#q','Venloer Str 1', delay=30)
    pg.wait_for_selector('#sug button:has-text("Venloer Straße 1")', timeout=15000)
    pg.click('#sug button:has-text("Venloer Straße 1")'); pg.wait_for_timeout(1500); pg.click('#sum'); pg.wait_for_timeout(600)
    pg.click('#pdfb'); pg.wait_for_url('**/konto/bericht/**', timeout=15000); print('angemeldet direkt ok')
    print('FEHLER', fehler)
