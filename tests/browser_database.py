"""Integration test: Python playwright + Chromium installed, no network requests."""
import json, tempfile, threading, functools, os
from pathlib import Path
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
server=ThreadingHTTPServer(('127.0.0.1',0),functools.partial(SimpleHTTPRequestHandler,directory=str(ROOT)))
thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start()
url=f'http://127.0.0.1:{server.server_port}/index.html'
try:
 with sync_playwright() as p, tempfile.TemporaryDirectory() as tmp:
    browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),args=['--no-sandbox'])
    page=browser.new_page(accept_downloads=True,viewport={'width':390,'height':844})
    errors=[];page.on('pageerror',lambda e: errors.append(str(e)));page.on('dialog',lambda d:d.accept())
    page.goto(url);page.locator('#repoCount').wait_for()
    page.wait_for_function("document.getElementById('repoCount').textContent==='19'")
    count=int(page.locator('#apiCount').inner_text().replace('.',''))
    assert count>=2718
    with page.expect_download() as dl: page.click('#exportAiQuick')
    full=json.loads(Path(dl.value.path()).read_text())
    assert full['kind']=='analysis-export' and len(full['catalog'])==count
    page.click('#backupBtn')
    with page.expect_download() as dl: page.click('#export')
    backup=json.loads(Path(dl.value.path()).read_text())
    assert backup['kind']=='full-backup' and len(backup['catalog'])==count
    for name,obj in [('repo.json',{'format':'LolloAPI','schema':1,'repos':[{'name':'example/new'}],'custom':[],'meta':{'repo:example/new':{'note':'prima nota','favorite':True}},'analysis':[{'id':'repo:example/new','reviewed_at':'2026-12-29','priority':'alta','instructions':['Verifica repo']}]}),('resource.json',{'format':'LolloAPI','schema':1,'repos':[],'custom':[],'meta':{},'analysis':[{'id':'resource:demo','name':'Demo tool','reviewed_at':'2026-12-29','priority':'media','instructions':['Test offline']} ]})]:
        (Path(tmp)/name).write_text(json.dumps(obj))
    page.locator('#import').set_input_files([str(Path(tmp)/'repo.json'),str(Path(tmp)/'resource.json')])
    page.wait_for_function("document.getElementById('analysisCount').textContent==='2'")
    assert page.locator('#repoCount').inner_text()=='20'
    assert '2 file validi' in page.locator('#importReport').inner_text()
    page.locator('#import').set_input_files([str(Path(tmp)/'repo.json'),str(Path(tmp)/'resource.json')])
    page.wait_for_function("document.getElementById('importReport').textContent.includes('voci già presenti')")
    assert page.locator('#repoCount').inner_text()=='20'
    page.locator('[data-close=backup]').click()
    page.click('#analysisBtn');assert page.locator('#analysisItems').inner_text().count('Test offline')==1
    page.fill('#analysisQuery','Demo tool');assert page.locator('#analysisItems article').count()==1
    page.locator('[data-close=analysisDialog]').click()
    page.reload();page.wait_for_function("document.getElementById('analysisCount').textContent==='2'")
    with page.expect_download() as dl: page.click('#exportAiQuick')
    final=json.loads(Path(dl.value.path()).read_text());assert len(final['analysis'])==2 and len(final['repos'])==20 and final['meta']['repo:example/new']['favorite']
    assert not errors,errors
    browser.close();print(f'Browser Chromium: {count} API, download reale JSON, import multiplo, deduplica, filtro e persistenza: OK')
finally: server.shutdown();server.server_close();thread.join()
