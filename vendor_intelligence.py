"""Illustrative risk policy, not a SOC 2 certification or approval engine."""
import re
from datetime import date
from app import assess

def tier(profile):
    keys=('sensitive_data','privileged_access','critical_service')
    if any(type(profile.get(k)) is not bool for k in keys):
        return 'unclassified'
    return 'high' if profile['privileged_access'] or profile['critical_service'] else 'medium' if profile['sensitive_data'] else 'low'

def extract_metadata(text):
    fields={}
    for key in ('Report period start','Report period end','Opinion','Scope','Exceptions','Complementary user entity controls','Subservice organizations'):
        match=re.search(r'^'+re.escape(key)+r':\s*([^\n]+)',text,re.M|re.I)
        fields[key]={'value':match.group(1).strip(),'quote':match.group(0)} if match else {'value':None,'quote':None}
    try:
        start=date.fromisoformat(fields['Report period start']['value'])
        end=date.fromisoformat(fields['Report period end']['value'])
        period_valid=start<=end<=date.today()
    except (ValueError,TypeError):
        period_valid=False
    return {'fields':fields,'period_valid':period_valid,'requires_analyst_verification':True}

def draft(profile,evidence,model=None):
    findings=assess(evidence,model)
    return {'tier':tier(profile),'metadata':extract_metadata(evidence),'findings':findings,
            'review_required':True,'vendor_approval':'not granted',
            'follow_up':[{'control':f['control'],'action':'Analyst verify and request evidence if needed'} for f in findings if f['status']!='supported']}

def pdf_text(upload):
    from pypdf import PdfReader
    reader=PdfReader(upload)
    if reader.is_encrypted or len(reader.pages)>100:
        raise ValueError('Encrypted or oversized PDF')
    text='\n'.join(f'[Page {i+1}]\n'+(p.extract_text() or '') for i,p in enumerate(reader.pages))
    if not text.strip() or not any(p.strip() for p in re.sub(r'\[Page \d+\]','',text).splitlines()):
        raise ValueError('No extractable text; OCR not supported')
    return text
