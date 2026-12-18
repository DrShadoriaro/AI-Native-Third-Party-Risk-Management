import unittest, json, threading, urllib.request
from demo_api import Handler,run_demo
from http.server import ThreadingHTTPServer
class IntegrationTests(unittest.TestCase):
    def test_demo(self):
        r=run_demo()
        self.assertEqual(r['assessment']['tier'],'high')
        self.assertEqual(r['assessment']['vendor_approval'],'not granted')
        self.assertEqual(r['mode'],'manual_no_ai')
    def test_http(self):
        server=ThreadingHTTPServer(('127.0.0.1',0),Handler)
        t=threading.Thread(target=server.serve_forever,daemon=True); t.start()
        try:
            req=urllib.request.Request('http://127.0.0.1:%s/demo'%server.server_port,data=b'{}',headers={'Content-Type':'application/json'})
            with urllib.request.urlopen(req,timeout=5) as response:
                self.assertEqual(json.load(response)['status'],'pending_human_review')
        finally:
            server.shutdown(); server.server_close(); t.join()
