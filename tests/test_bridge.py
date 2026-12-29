import base64, json, os, sys, tempfile, threading, unittest, urllib.request, urllib.error
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'desktop'))
import server as s

class BridgeTests(unittest.TestCase):
    def body(self,p):
        return {'provider':p,'model':'test/model','prompt':'Test','images':['data:image/png;base64,'+base64.b64encode(b'\x89PNG\r\n\x1a\n').decode()]}
    def test_requests(self):
        for p in ('gemini','groq','openrouter','ollama'):
            url,h,b,provider=s.build_request(self.body(p),{'GEMINI_API_KEY':'fake','GROQ_API_KEY':'fake','OPENROUTER_API_KEY':'fake'})
            self.assertEqual(p,provider)
            self.assertTrue(url.startswith('https://' if p!='ollama' else 'http://127.0.0.1:11434/'))
            self.assertIn('iVBORw0KGgo=',json.dumps(b))
            self.assertNotIn('fake',json.dumps(b))
    def test_validation(self):
        for name in ('../abc','https://github.com/x/y','x/..','x/y/extra'):
            with self.assertRaises(s.Error):s.valid_repo(name)
        self.assertEqual(s.valid_repo('danielgatis/rembg'),'danielgatis/rembg')
        with self.assertRaises(s.Error):s.image('data:image/png;base64,YQ==')
        with self.assertRaises(s.Error):s.ai(self.body('gemini'))
        with self.assertRaises(s.Error):s.repo_action({'name':'a/b','action':'clone'})
    def test_response(self):
        self.assertEqual(s.extract_response({'candidates':[{'content':{'parts':[{'text':'Test'},{'text':'hidden','thought':True}]}}]},'gemini'),'Test')
        self.assertEqual(s.extract_response({'message':{'content':'Test'}},'ollama'),'Test')
        self.assertEqual(s.extract_response({'choices':[{'message':{'content':'Test'}}]},'groq'),'Test')
    def test_inspect(self):
        with tempfile.TemporaryDirectory() as tmp, patch.dict(os.environ,{'LOLLO_PROJECTS_DIR':tmp}):
            p=Path(tmp)/'a'/'b'; p.mkdir(parents=True);(p/'package.json').write_text('{}')
            info=s.repo_action({'name':'a/b','action':'inspect'})
            self.assertTrue(info['exists']);self.assertEqual(info['plan'][0]['file'],'package.json')
            self.assertFalse(s.repo_action({'name':'a/c','action':'inspect'})['exists'])
    def test_http(self):
        http=s.ThreadingHTTPServer(('127.0.0.1',0),s.Handler)
        t=threading.Thread(target=http.serve_forever,daemon=True);t.start()
        root='http://127.0.0.1:'+str(http.server_port)
        def request(path,headers={},data=None):
            return urllib.request.urlopen(urllib.request.Request(root+path,headers=headers,data=data),timeout=3)
        try:
            with patch.dict(os.environ,{'GEMINI_API_KEY':'secret-test-key'}):
                with request('/api/session') as r:
                    raw=r.read();session=json.loads(raw); self.assertTrue(session['providers']['gemini']);self.assertNotIn(b'secret-test-key',raw)
                for path,headers,body,code in [('/api/session',{'Origin':'https://evil.example'},None,403),('/desktop/open.env',{},None,404),('/api/chat',{'Content-Type':'application/json'},b'{}',403)]:
                    with self.assertRaises(urllib.error.HTTPError) as err:request(path,headers,body)
                    self.assertEqual(err.exception.code,code)
                with request('/studio.js') as r:self.assertEqual(r.status,200)
                with request('/api/repo',{'Content-Type':'application/json','X-Lollo-Session':session['token']},b'{"name":"a/b","action":"inspect"}') as r:self.assertIn('exists',json.load(r))
        finally:http.shutdown();http.server_close();t.join()

if __name__=='__main__':unittest.main()
