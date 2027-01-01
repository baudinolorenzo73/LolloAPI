"""Mock OAuth and Google REST; real Chromium, no live Google access."""
import json, threading, functools, os
from pathlib import Path
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
server=ThreadingHTTPServer(('127.0.0.1',0),functools.partial(SimpleHTTPRequestHandler,directory=str(root)))
thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start()
folder='1xJdWi53oM9a5qNOJtcYijCGSx9Nh2Trp'
pack={'format':'LolloAPI','schema':1,'repos':[{'name':'example/drive'}],'custom':[],'meta':{'repo:example/drive':{'note':'originale','favorite':True}},'analysis':[{'id':'repo:example/drive','priority':'alta','reviewed_at':'2027-01-01','instructions':['Test Drive']}]}
encoded=json.dumps(pack)
try:
 with sync_playwright() as p:
  browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),args=['--no-sandbox'])
  page=browser.new_page(viewport={'width':390,'height':844}); errors=[]; requests=[]; denied=[False]; confirm=[True]
  page.on('pageerror',lambda e: errors.append(str(e)));page.on('dialog',lambda d:d.accept() if confirm[0] else d.dismiss())
  page.route('https://accounts.google.com/gsi/client',lambda r:r.fulfill(content_type='application/javascript',body='window.google={accounts:{oauth2:{initTokenClient:c=>({requestAccessToken:()=>setTimeout(()=>c.callback({access_token:"mock-token",scope:"https://www.googleapis.com/auth/drive.readonly"}),0)})}}};'))
  def rest(r):
   u=urlparse(r.request.url);q=parse_qs(u.query);requests.append((u.path,q));assert r.request.headers.get('authorization')=='Bearer mock-token'
   if denied[0]:r.fulfill(status=403,body='{}');return
   if u.path.endswith('/files'):
    assert q['q']==[f"'{folder}' in parents and trashed = false"]
    obj={'files':[{'id':'json1','name':'a.json','size':str(len(encoded)),'mimeType':'application/json'},{'id':'skip','name':'not.txt','size':'9','mimeType':'text/plain'}],'nextPageToken':'p2'} if 'pageToken' not in q else {'files':[{'id':'json2','name':'b.json','size':str(len(encoded)),'mimeType':'application/json'}]}
    r.fulfill(json=obj)
   else:
    assert u.path.endswith(('json1','json2')) and q['alt']==['media'];r.fulfill(content_type='application/json',body=encoded)
  page.route('https://www.googleapis.com/drive/v3/**',rest)
  page.goto(f'http://127.0.0.1:{server.server_port}/index.html');page.wait_for_function("document.getElementById('repoCount').textContent==='19'")
  page.click('#importDriveQuick');assert page.locator('#backup').evaluate('(el)=>el.open');assert page.locator('#driveSettings').evaluate('(el)=>el.open')
  page.fill('#driveClientId','test.apps.googleusercontent.com');page.click('#saveDriveConfig');page.click('#importDrive');page.wait_for_function("document.getElementById('driveStatus').textContent.includes('Google pronto')")
  page.click('#importDrive');page.wait_for_function("document.getElementById('repoCount').textContent==='20'");assert '2 file validi' in page.locator('#importReport').inner_text();assert len(requests)==4
  stored=page.evaluate("JSON.parse(localStorage.getItem('lolloapi.v1'))");assert stored['meta']['repo:example/drive']['note']=='originale'
  page.evaluate("let s=JSON.parse(localStorage.getItem('lolloapi.v1'));s.meta['repo:example/drive'].note='mia nota';localStorage.setItem('lolloapi.v1',JSON.stringify(s))")
  page.reload();page.wait_for_function("document.getElementById('repoCount').textContent==='20'");page.click('#importDriveQuick');page.wait_for_function("document.getElementById('driveQuickStatus').textContent.includes('Google pronto')");page.click('#importDriveQuick');page.wait_for_function("document.getElementById('driveQuickStatus').textContent.includes('voci già presenti')");assert not page.locator('#backup').evaluate('(el)=>el.open');assert page.evaluate("JSON.parse(localStorage.getItem('lolloapi.v1')).meta['repo:example/drive'].note")=='mia nota'
  confirm[0]=False;page.click('#importDriveQuick');page.wait_for_function("document.getElementById('importReport').textContent.includes('annullata')");assert page.locator('#repoCount').inner_text()=='20';denied[0]=True;page.click('#importDriveQuick');page.wait_for_function("document.getElementById('driveStatus').textContent.includes('403')")
  assert 'mock-token' not in page.evaluate('JSON.stringify(localStorage)');assert not errors,errors
  browser.close();print('Drive: OAuth simulato, paginazione, filtro JSON, deduplica, note preservate, annullamento, errore 403 e token non persistente: OK')
finally:server.shutdown();server.server_close();thread.join()
