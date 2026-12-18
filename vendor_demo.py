import json
from pathlib import Path
import streamlit as st
from vendor_intelligence import draft,pdf_text
from app import review,CONTROLS
st.title('Vendor risk intelligence — synthetic demonstration')
st.warning('Use fictional evidence only. Optional AI sends evidence to an external API.')
profile={k:st.checkbox(k.replace('_',' ')) for k in ('sensitive_data','privileged_access','critical_service')}
upload=st.file_uploader('Optional synthetic text-based PDF',type=['pdf'])
default=Path(__file__).with_name('synthetic_assurance.txt').read_text()
if upload:
    try:
        if upload.size>5_000_000: raise ValueError('PDF exceeds 5 MB')
        default=pdf_text(upload)
    except Exception as e:
        st.error(str(e)); st.stop()
evidence=st.text_area('Evidence',default,height=300)
model=st.text_input('Optional API model')
if st.button('Generate preliminary assessment'):
    try: st.session_state['vendor_draft']=(profile,evidence,model,draft(profile,evidence,model or None))
    except Exception as e: st.error(type(e).__name__)
saved=st.session_state.get('vendor_draft')
if saved and saved[:3]==(profile,evidence,model):
    result=saved[3]; st.json(result)
    reviewer=st.text_input('Reviewer identifier (self-reported)')
    decisions={k:st.selectbox(v,['unknown','supported','gap'],key=k) for k,v in CONTROLS.items()}
    if reviewer.strip():
        record=review(result['findings'],decisions,reviewer,evidence)
        st.download_button('Export analyst review',json.dumps({'assessment':result,'review':record},indent=2),'vendor-review.json')
