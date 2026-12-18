"""Local synthetic-only HTTP demonstration; never expose to the internet."""
import json, os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from vendor_intelligence import draft
from app import review

def run_demo(live=False):
    evidence=Path(__file__).with_name('synthetic_assurance.txt').read_text()
    profile=dict(sensitive_data=True,privileged_access=False,critical_service=True)
    model=os.environ['TPRM_MODEL'] if live else None
    result=draft(profile,evidence,model)
    return {'mode':'live_llm' if live else 'manual_no_ai','assessment':result,'status':'pending_human_review'}

class Handler(BaseHTTPRequestHandler):
    def do_POST(self):
        if self.path!='/demo':
            self.send_error(404); return
        try:
            length=int(self.headers.get('Content-Length','0'))
            if not 0<=length<=1024: raise ValueError()
            payload=json.loads(self.rfile.read(length) or b'{}')
            if not isinstance(payload,dict) or set(payload)-{'live'} or type(payload.get('live',False)) is not bool: raise ValueError()
            if payload.get('live') and os.getenv('TPRM_ENABLE_LIVE')!='1': raise ValueError()
            result=run_demo(payload.get('live',False))
            body=json.dumps(result).encode()
            self.send_response(200); self.send_header('Content-Type','application/json'); self.end_headers(); self.wfile.write(body)
        except Exception:
            self.send_error(400,'Demo request failed')
if __name__=='__main__':
    ThreadingHTTPServer(('127.0.0.1',8765),Handler).serve_forever()
